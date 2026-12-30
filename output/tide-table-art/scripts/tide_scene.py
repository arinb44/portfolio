"""Tide Table's scene: a stone tide gauge in a harbour, built from nothing and rendered with Cycles.

Run from the project root (stills go to --out, the full loop to the painter's source folder):
  blender --background --factory-startup --python output/tide-table-art/scripts/tide_scene.py -- --out <dir> --frames 1,121 --pct 50
  blender --background --factory-startup --python output/tide-table-art/scripts/tide_scene.py -- --out art-src/project-visuals/tide/frames --frames 1-240
Existing frames are skipped, so a stopped render resumes. Everything that moves is a whole number of cycles in 240 frames,
so frame 241 would equal frame 1. Units are metres; the camera looks along +Y, mean water is z = 0.
"""
import argparse, math, os, random, sys, time
import bpy, bmesh
import numpy as np
from mathutils import Matrix, Vector

ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True); ap.add_argument('--frames', default='1'); ap.add_argument('--pct', type=int, default=100)
ap.add_argument('--samples', type=int, default=64)
A = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
OUT = os.path.abspath(A.out); os.makedirs(OUT, exist_ok=True)

N = 240
TIDE = 2.1                       # half the tidal range: high water +2.1, low water -2.1
CAM = Vector((0, 0, 5.6)); POST = Vector((6.4, 39, 0)); POST_ROT = math.radians(50)
random.seed(4); rng = np.random.default_rng(4)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; col = sc.collection

# --- Materials -------------------------------------------------------------------------------------------------------
HAZE = (.36, .335, .33)
class Mat:
    """A few lines of node wiring: m.n(type, input=value | socket)."""
    def __init__(self, name):
        self.m = bpy.data.materials.new(name); self.m.use_nodes = True; self.t = self.m.node_tree; self.t.nodes.clear()
    def n(self, kind, props=None, **inputs):
        nd = self.t.nodes.new(kind)
        for k, v in (props or {}).items(): setattr(nd, k, v)
        for k, v in inputs.items():
            s = nd.inputs[int(k[1:])] if k[0] == 'i' and k[1:].isdigit() else nd.inputs[k.replace('_', ' ')]
            if isinstance(v, bpy.types.NodeSocket): self.t.links.new(v, s)
            else: s.default_value = (*v, 1) if isinstance(v, tuple) and s.type == 'RGBA' else v
        return nd
    def math(self, op, a, b=0.0): return self.n('ShaderNodeMath', {'operation': op}, i0=a, i1=b).outputs[0]
    def step(self, v, lo, hi): return self.n('ShaderNodeMapRange', {'interpolation_type': 'SMOOTHSTEP'}, Value=v, From_Min=lo, From_Max=hi).outputs[0]
    def mix(self, f, a, b):
        nd = self.t.nodes.new('ShaderNodeMix'); nd.data_type = 'RGBA'
        for s, v in ((nd.inputs[0], f), (nd.inputs[6], a), (nd.inputs[7], b)):
            if isinstance(v, bpy.types.NodeSocket): self.t.links.new(v, s)
            else: s.default_value = (*v, 1) if isinstance(v, tuple) else v
        return nd.outputs[2]
    def noise(self, scale, detail=3, vec=None):
        nd = self.n('ShaderNodeTexNoise', Scale=scale, Detail=detail)
        if vec: self.t.links.new(vec, nd.inputs['Vector'])
        return nd.outputs[0]
    def out(self, shader, depth):
        """Air between the camera and the surface: the shader fades to the haze with distance (no noisy volume)."""
        d = self.n('ShaderNodeCameraData').outputs['View Distance']
        f = self.math('SUBTRACT', 1.0, self.math('EXPONENT', self.math('DIVIDE', d, -float(depth))))
        air = self.n('ShaderNodeEmission', Color=HAZE, Strength=.8).outputs[0]
        self.n('ShaderNodeOutputMaterial', Surface=self.n('ShaderNodeMixShader', i0=f, i1=shader, i2=air).outputs[0])
        return self.m

def stone(name, dry, dry2):
    m = Mat(name); pos = m.n('ShaderNodeNewGeometry').outputs['Position']; z = m.n('ShaderNodeSeparateXYZ', Vector=pos).outputs[2]
    tone = m.n('ShaderNodeAttribute', {'attribute_name': 'tone'}).outputs['Fac']
    stain = m.step(m.noise(.35, 4, pos), .35, .65)
    c = m.mix(m.math('ADD', m.math('MULTIPLY', tone, .6), m.math('MULTIPLY', stain, .4)), dry, dry2)
    edge = m.math('ADD', z, m.math('MULTIPLY', m.math('SUBTRACT', m.noise(.8, 3, pos), .5), 1.1))   # ragged tide mark
    salt = m.math('MULTIPLY', m.step(edge, TIDE + .2, TIDE + .55), m.math('SUBTRACT', 1.0, m.step(edge, TIDE + .6, TIDE + 1.5)))
    c = m.mix(m.math('MULTIPLY', salt, .45), c, (.80, .74, .62))
    wet = m.math('SUBTRACT', 1.0, m.step(edge, TIDE + .1, TIDE + .35))
    weed = m.math('SUBTRACT', 1.0, m.step(edge, -TIDE - .3, TIDE - .6))
    c = m.mix(wet, c, m.mix(weed, m.mix(tone, (.070, .058, .042), (.048, .040, .030)), (.026, .046, .024)))
    bump = m.n('ShaderNodeBump', Strength=.6, Distance=.25, Height=m.noise(1.3, 4, pos)).outputs[0]
    b = m.n('ShaderNodeBsdfPrincipled', Base_Color=c, Roughness=m.math('SUBTRACT', .9, m.math('MULTIPLY', wet, .45)), Normal=bump)
    return m.out(b.outputs[0], 900)

def plain(name, c, depth, rough=.8):
    m = Mat(name); return m.out(m.n('ShaderNodeBsdfPrincipled', Base_Color=c, Roughness=rough).outputs[0], depth)

STONE = stone('Travertine', (.62, .50, .34), (.44, .33, .21))
SLATE = stone('Slate', (.030, .022, .020), (.045, .032, .026))

# --- Masonry ---------------------------------------------------------------------------------------------------------
def box(name, size, loc, mat, rot=0, chip=.10, bevel=.09, cuts=3):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.attributes.new('tone', 'FLOAT', 'POINT').data.foreach_set('value', [random.random()] * 8)
    ob = bpy.data.objects.new(name, me); col.objects.link(ob); ob.location = loc; ob.rotation_euler[2] = rot; me.materials.append(mat)
    if bevel:
        b = ob.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'NONE'
    if chip:
        s = ob.modifiers.new('s', 'SUBSURF'); s.subdivision_type = 'SIMPLE'; s.levels = s.render_levels = cuts
        d = ob.modifiers.new('d', 'DISPLACE'); d.texture = ROUGH; d.texture_coords = 'GLOBAL'; d.strength = chip * 2; d.mid_level = .5
    return ob
ROUGH = bpy.data.textures.new('rough', 'CLOUDS'); ROUGH.noise_scale = .9

def rot(v, a): c, s = math.cos(a), math.sin(a); return Vector((v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]))
def masonry(centre, a, zs, width):
    """Courses of four blocks each, the joint moving from course to course."""
    for i, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        w = width(z0); j = (.14 if i % 2 else -.14) * w
        for sx in (-1, 1):
            for sy in (-1, 1):
                x0, x1 = (-w / 2, j) if sx < 0 else (j, w / 2); y0, y1 = (-w / 2, -j) if sy < 0 else (-j, w / 2)
                p = rot(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), a)
                box('block', (x1 - x0 - .03, y1 - y0 - .03, z1 - z0 - .03), centre + p, STONE, a + random.uniform(-.006, .006))

W0 = 5.6
width = lambda z: W0 - .055 * (z + 6)                      # a slight batter: broader at the foot
masonry(POST, POST_ROT, [-6 + 1.5 * i for i in range(12)], width)       # -6 .. 10.5
box('necking', (4.95, 4.95, .5), POST + Vector((0, 0, 10.75)), SLATE, POST_ROT)
box('cornice', (6.3, 6.3, .95), POST + Vector((0, 0, 11.45)), STONE, POST_ROT, bevel=.2)
box('cap', (5.2, 5.2, .8), POST + Vector((0, 0, 12.3)), STONE, POST_ROT, bevel=.3)

# The gauge: plain slate bars let into the two faces that meet at the near corner, every third one long. No figures.
for face in (0, 1):
    for i in range(16):
        z = -5.2 + 1.0 * i; w = width(z); L = 3.1 if i % 3 == 0 else 1.55
        near = -w / 2 + .35 + L / 2                          # both start from the near corner
        p = (near, -w / 2 - .02, z) if face == 0 else (-w / 2 - .02, near, z)
        size = (L, .22, .46) if face == 0 else (.22, L, .46)
        box('bar', size, POST + rot(p, POST_ROT), SLATE, POST_ROT, chip=.03, bevel=.04)

# --- The quay on the right, running back toward the ships --------------------------------------------------------------
for k in range(9):                                           # blocks of the near wall face, 7 courses
    for i in range(7):
        w = 5.0; y = 25 + k * w + (2.2 if i % 2 else 0); x = 19.2 + .05 * i + (y - 25) * .13
        box('quay', (6, w - .05, 1.47), Vector((x + 3 + random.uniform(-.06, .06), y, -5.2 + i * 1.5)), STONE, -.13, cuts=2)
for k in range(10): box('coping', (7, 4.95, .7), Vector((21.8 + k * .65, 24 + k * 5, 4.9)), STONE, -.13, cuts=2)

# --- Ships at anchor --------------------------------------------------------------------------------------------------
def hull(length, beam, depth):
    """A bulk carrier's side: plumb stern, raked bow, a little sheer."""
    bm = bmesh.new(); rings = []
    for i in range(25):
        u = i / 24; b = beam / 2 * (1 - max(0, (u - .82) / .18) ** 2.2) * (1 - .25 * max(0, (.08 - u) / .08))
        top = depth * (1 + .30 * max(0, (u - .86) / .14) + .08 * max(0, (.1 - u) / .1)); x = length * (u - .5); r = .045 * length * max(0, (u - .86) / .14)
        rings.append([bm.verts.new((x + (r if z > 0 else 0), y, z)) for y, z in ((-b * .92, -4), (-b, top), (b, top), (b * .92, -4))])
    for a, b in zip(rings[:-1], rings[1:]):
        for j in range(4): bm.faces.new((a[j], b[j], b[(j + 1) % 4], a[(j + 1) % 4]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('hull'); bm.to_mesh(me); bm.free(); return me
SHIPS = []
def ship(x, y, length, heading, hue, boxes, depth):
    s = length / 180; root = bpy.data.objects.new('ship', None); col.objects.link(root); root.location = (x, y, 0); root.rotation_euler[2] = heading
    H = plain('hull', hue, depth); U = plain('house', (.62, .56, .46), depth); D = plain('dark', (.09, .07, .06), depth)
    parts = [bpy.data.objects.new('hull', hull(length, 28 * s, 13 * s))]; col.objects.link(parts[0]); parts[0].data.materials.append(H)
    def add(sz, loc, m): parts.append(box('part', tuple(v * s for v in sz), Vector(loc) * s, m, chip=0, bevel=0))
    add((14, 24, 22), (-74, 0, 24), U); add((8, 30, 4), (-72, 0, 33), U); add((7, 9, 12), (-77, 0, 40), H)      # house, bridge, funnel
    cargo = [plain(f'cargo{i}', c, depth) for i, c in enumerate([(.34, .10, .05), (.42, .27, .10), (.10, .16, .22), (.24, .20, .13)])]
    if boxes:
        for i in range(8):
            for lvl in range(random.choice((2, 3, 3, 4))): add((13.2, 25, 5.4), (-56 + i * 15.2, 0, 16 + lvl * 5.6), random.choice(cargo))
    else:
        for i in range(4): add((3, 3, 26), (-48 + i * 32, 0, 24), D); add((22, 2, 2), (-40 + i * 32, 0, 33), D)     # deck cranes
    add((1.6, 1.6, 22), (78, 0, 25), D)
    for p in parts: p.parent = root
    SHIPS.append((root, len(SHIPS)))
ship(330, 890, 150, math.radians(8), (.20, .055, .035), True, 2600)      # whole, between the post and the frame's edge
ship(-32, 900, 175, math.radians(186), (.035, .035, .045), False, 2600)   # its house clears the card's shade

# --- Sky: a painted vault in the world shader, not cloud geometry --------------------------------------------------------
# u = across, v = up (tangents of the view direction). One big cloud is composed left of the post, a lower one right of
# it, a bank on the horizon, and deep blue is left behind the post's head. Clouds are modelled from the left like the
# stone: a place is lit where the cloud thins toward the sun. The noise moves round a small circle in its 3rd and 4th
# dimensions, so the billows turn over slowly and close.
w = bpy.data.worlds.new('sky'); sc.world = w; w.use_nodes = True
w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 256
S = Mat.__new__(Mat); S.t = w.node_tree; S.t.nodes.clear(); M = S.math
d = S.n('ShaderNodeSeparateXYZ', Vector=S.n('ShaderNodeTexCoord').outputs['Generated']).outputs
near = M('MAXIMUM', M('ABSOLUTE', d[1]), .15); u, v = M('DIVIDE', d[0], near), M('MAXIMUM', M('DIVIDE', d[2], near), 0.0)
TURN = [S.n('ShaderNodeValue') for _ in range(2)]
def bump(cu, cv, ru, rv):                                    # a soft oval on the sky
    a, b = M('DIVIDE', M('SUBTRACT', u, cu), ru), M('DIVIDE', M('SUBTRACT', v, cv), rv)
    return M('EXPONENT', M('MULTIPLY', M('ADD', M('MULTIPLY', a, a), M('MULTIPLY', b, b)), -1.0))
def density(du, dv):
    p = S.n('ShaderNodeCombineXYZ', X=M('MULTIPLY', M('ADD', u, du), 3.4), Y=M('MULTIPLY', M('ADD', v, dv), 6.2), Z=TURN[0].outputs[0]).outputs[0]
    return S.n('ShaderNodeTexNoise', {'noise_dimensions': '4D'}, Vector=p, W=TURN[1].outputs[0], Scale=1.0, Detail=3.0, Roughness=.48, Distortion=.35).outputs[0]
here = density(0, 0)
cover = M('ADD', M('MULTIPLY', bump(-.08, .16, .20, .20), .30), M('ADD', M('MULTIPLY', bump(.46, .10, .16, .12), .26), M('MULTIPLY', bump(-.45, .06, .20, .09), .18)))
thick = S.step(M('ADD', here, cover), .60, .74)
lit = S.step(M('SUBTRACT', here, density(-.055, .035)), -.09, .13)
cloud = S.mix(S.step(lit, .5, 1.0), S.mix(S.step(lit, 0.0, .55), (.085, .095, .15), (.30, .27, .27)), (.95, .80, .60))
blue = S.mix(S.step(v, 0.0, .20), (.16, .20, .28), S.mix(S.step(v, .12, .40), (.045, .095, .22), (.018, .045, .13)))
sky = S.mix(M('MULTIPLY', M('EXPONENT', M('DIVIDE', v, -.035)), .9), S.mix(thick, blue, cloud), (.50, .37, .24))      # warm air at the horizon
S.n('ShaderNodeOutputWorld', Surface=S.n('ShaderNodeBackground', Color=sky, Strength=M('SUBTRACT', 1.0, M('MULTIPLY', S.n('ShaderNodeLightPath').outputs['Is Diffuse Ray'], .55))).outputs[0])
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 5.2; sun.color = (1, .80, .55); sun.angle = math.radians(2)
so = bpy.data.objects.new('sun', sun); col.objects.link(so); so.rotation_euler = Vector((.90, .26, -.40)).to_track_quat('-Z', 'Y').to_euler()   # from the upper left, behind the viewer

# --- Water: a fan of points from the camera, moved by hand every frame --------------------------------------------------
NX, NY = 720, 620
ang = np.linspace(-.62, .62, NX); dist = np.geomspace(5, 9000, NY)
X0 = (np.tan(ang)[None, :] * dist[:, None]).ravel(); Y0 = np.repeat(dist, NX)
# (cycles in the loop, wavelength, height, heading): long slow swells, so the paint shows forms and not ripples
WAVES = [(2, 31, .30, 1.95), (3, 17, .20, 1.25), (3, 14, .15, 2.45), (4, 9.5, .10, 1.65), (5, 6.4, .055, .95), (5, 5.6, .045, 2.2)]
PH = rng.uniform(0, 2 * math.pi, len(WAVES))
def tide(t): return -TIDE * math.cos(2 * math.pi * t)       # low water at frame 1, high at frame 121
def value_noise(x, y, seed):
    g = np.random.default_rng(seed).random((256, 256)); xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); fx, fy = x - xi, y - yi
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy); G = lambda a, b: g[a % 256, b % 256]
    return (G(xi, yi) * (1 - fx) + G(xi + 1, yi) * fx) * (1 - fy) + (G(xi, yi + 1) * (1 - fx) + G(xi + 1, yi + 1) * fx) * fy
STREAK = .6 * value_noise(X0 / 5.5, Y0 / 2.6, 1) + .4 * value_noise(X0 / 2.2, Y0 / 1.1, 2)
def water(t):
    x, y, z, pinch = X0.copy(), Y0.copy(), np.full(X0.shape, tide(t)), np.zeros(X0.shape)
    for (n, lam, a, h), p in zip(WAVES, PH):
        k = 2 * math.pi / lam; dx, dy = math.cos(h), math.sin(h); q = k * (dx * X0 + dy * Y0) + 2 * math.pi * n * t + p
        fade = np.clip(1.4 - Y0 / (lam * 14), 0, 1)          # waves finer than the grid's far spacing are left out
        x -= .8 * a * dx * np.sin(q) * fade; y -= .8 * a * dy * np.sin(q) * fade; z += a * np.cos(q) * fade; pinch += k * a * np.cos(q) * fade
    # Foam: on pinched crests, broken by a still noise the crests run through; and a wash around the post.
    foam = np.clip((pinch - .13) / .10, 0, 1) * np.clip((STREAK - .47) / .10, 0, 1)
    c, s = math.cos(-POST_ROT), math.sin(-POST_ROT); u, v = x - POST.x, y - POST.y; u, v = np.abs(u * c - v * s), np.abs(u * s + v * c)
    half = width(tide(t)) / 2; d = np.hypot(np.maximum(u - half, 0), np.maximum(v - half, 0)); th = np.arctan2(y - POST.y, x - POST.x)
    reach = .55 + .30 * np.sin(3 * th + 2 * math.pi * 2 * t) + .22 * np.sin(7 * th - 2 * math.pi * 3 * t + 1) + .9 * (STREAK - .5)
    foam = np.maximum(foam, np.clip((reach - d) / .25, 0, 1))
    ring = .55 * np.exp(-((d - 1.9 - .5 * np.sin(5 * th + 2 * math.pi * t)) / .28) ** 2) * np.clip((STREAK - .45) / .1, 0, 1)
    return np.stack([x, y, z], 1).astype(np.float32), np.maximum(foam, ring).astype(np.float32)
i = np.arange(NX * NY).reshape(NY, NX); quads = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
wm = bpy.data.meshes.new('water'); wm.vertices.add(NX * NY); wm.loops.add(quads.size); wm.polygons.add(len(quads))
wm.loops.foreach_set('vertex_index', quads.ravel()); wm.polygons.foreach_set('loop_start', np.arange(0, quads.size, 4)); wm.polygons.foreach_set('use_smooth', np.ones(len(quads), bool))
wm.attributes.new('foam', 'FLOAT', 'POINT'); wm.update(); wob = bpy.data.objects.new('water', wm); col.objects.link(wob)
m = Mat('Water'); f = m.n('ShaderNodeAttribute', {'attribute_name': 'foam'}).outputs['Fac']
sea = m.n('ShaderNodeBsdfPrincipled', Base_Color=(.022, .062, .062), Roughness=.22, IOR=1.33).outputs[0]
wm.materials.append(m.out(m.n('ShaderNodeMixShader', i0=f, i1=sea, i2=m.n('ShaderNodeBsdfDiffuse', Color=(.72, .68, .58)).outputs[0]).outputs[0], 1100))

def pose(frame):
    t = (frame - 1) / N; a = 2 * math.pi * t
    co, foam = water(t); wm.vertices.foreach_set('co', co.ravel()); wm.attributes['foam'].data.foreach_set('value', foam); wm.update()
    for s, k in SHIPS: s.location.z = tide(t); s.rotation_euler[0] = .012 * math.sin(2 * a + k); s.rotation_euler[1] = .004 * math.sin(a + 2 * k)
    TURN[0].outputs[0].default_value, TURN[1].outputs[0].default_value = 3.2 + .04 * math.cos(a), 7.4 + .04 * math.sin(a)

# --- Camera and render ---------------------------------------------------------------------------------------------------
cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); col.objects.link(co); sc.camera = co
co.location = CAM; co.rotation_euler = (math.radians(90), 0, 0); cam.lens = 36; cam.clip_end = 20000; cam.shift_y = -.008
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = 1600, 900, A.pct; r.use_persistent_data = True
cy = sc.cycles; cy.device = 'GPU'; cy.samples = A.samples; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03; cy.use_denoising = True
cy.max_bounces = 5; cy.transparent_max_bounces = 12; cy.sample_clamp_indirect = 3; cy.caustics_reflective = False
prefs = bpy.context.preferences.addons['cycles'].preferences
for kind in ('OPTIX', 'CUDA'):
    prefs.compute_device_type = kind; prefs.get_devices()
    if any(d.type == kind for d in prefs.devices):
        for d in prefs.devices: d.use = d.type == kind
        break
else: cy.device = 'CPU'
if prefs.compute_device_type == 'OPTIX': cy.denoiser = 'OPTIX'
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = -.35
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'

a, b = water(0.0), water(1.0); assert np.allclose(a[0], b[0], atol=1e-3) and np.allclose(a[1], b[1], atol=1e-3), 'the loop does not close'
for part in A.frames.split(','):
    lo, _, hi = part.partition('-')
    for fr in range(int(lo), int(hi or lo) + 1):
        path = f'{OUT}/tide_{fr:04d}.png'
        if os.path.exists(path): continue
        t0 = time.time(); pose(fr); r.filepath = path + '.part.png'; bpy.ops.render.render(write_still=True); os.replace(path + '.part.png', path)
        print(f'FRAME {fr} {time.time() - t0:.1f}s', flush=True)
