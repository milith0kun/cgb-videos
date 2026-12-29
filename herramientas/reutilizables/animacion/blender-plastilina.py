"""Taller de plastilina: materiales, piezas y la papa. Blender (bpy) + Cycles."""
import bpy, math, random
from math import sin, cos, pi, radians as rad
from pathlib import Path
from mathutils import Vector as V, Matrix, noise
from mathutils.bvhtree import BVHTree
AQ = Path(__file__).resolve().parent
def limpia():
    bpy.ops.wm.read_factory_settings(use_empty=True)
P = lambda t, a, d: max(0., min(1., (t - a) / d))
suave = lambda x: x * x * (3 - 2 * x)
S = lambda t, a, d=.6: suave(P(t, a, d))
lerp = lambda a, b, k: a + (b - a) * k
def pop(t, a, d=.5):
    """aparición: crece, se pasa apenas y asienta"""
    k = P(t, a, d)
    if k <= 0: return 0.
    return 1 + 1.9 * (k - 1) ** 3 + .9 * (k - 1) ** 2 if k < 1 else 1.
def salto(t, a, h=1., d=.5):
    k = P(t, a, d); return 4 * h * k * (1 - k) if 0 < k < 1 else 0.
def clave(t, ks):
    """ks = [(t, valor)...] con paso suave entre poses; el valor puede ser tupla"""
    if t <= ks[0][0]: return ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t < b:
            k = suave((t - a) / (b - a)); return tuple(lerp(p, q, k) for p, q in zip(x, y)) if isinstance(x, tuple) else lerp(x, y, k)
    return ks[-1][1]
def hexa(h):
    f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)) + (1,)
C = dict(papa='#D79A57', papaS='#9C6230', oro='#FFB81C', navy='#082257', acero='#146287', cian='#3FC6D8', rojo='#E8462F', coral='#FF5A3C', crema='#FFF1D6', blanco='#FFFFFF', verde='#58B647', verdeO='#2F8F4E', tierra='#8A4B2A', tierraO='#5F3220', madera='#C98A4B', maderaO='#8E5527', noche='#12336E', negro='#15161C', amar='#FFD21A', cielo='#7FD3EE', lila='#4A3F8F', gris='#8C9BB3', rosa='#F58A8F', vino='#5A0F22', teal='#17A2A8', durazno='#FFB27A')
# ---------- materiales ----------
_m = {}; HERVOR = []
def grupo():
    g = bpy.data.node_groups.get('Huellas')
    if g: return g
    g = bpy.data.node_groups.new('Huellas', 'ShaderNodeTree'); I = g.interface
    for n, v in (('Fuerza', .25), ('Escala', 1.)): s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = v
    I.new_socket('Normal', in_out='OUTPUT', socket_type='NodeSocketVector'); N, L = g.nodes, g.links
    i, o = N.new('NodeGroupInput'), N.new('NodeGroupOutput'); tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); HERVOR.append(mp.inputs['Location'])
    sc = N.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], sc.inputs[0]); L.new(i.outputs['Escala'], sc.inputs['Scale'])
    a = N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 1.7; a.inputs['Detail'].default_value = 2.5
    b = N.new('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = 26; b.inputs['Detail'].default_value = 3
    w = N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 5.5; w.inputs['Distortion'].default_value = 5; w.inputs['Detail'].default_value = 0; w.inputs['Detail Scale'].default_value = .7; w.wave_type = 'RINGS'
    k = N.new('ShaderNodeTexNoise'); k.inputs['Scale'].default_value = .85; r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = .56; r.inputs[2].default_value = .68
    for x in (a, b, w, k): L.new(sc.outputs[0], x.inputs['Vector'])
    L.new(k.outputs[0], r.inputs[0]); m = N.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; L.new(w.outputs[1], m.inputs[0]); L.new(r.outputs[0], m.inputs[1])
    def bump(h, d, f, ant=None):
        n = N.new('ShaderNodeBump'); n.inputs['Distance'].default_value = d; L.new(h, n.inputs['Height']); x = N.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; L.new(i.outputs['Fuerza'], x.inputs[0]); x.inputs[1].default_value = f; L.new(x.outputs[0], n.inputs['Strength'])
        if ant: L.new(ant.outputs[0], n.inputs['Normal'])
        return n
    n = bump(m.outputs[0], .02, .8, bump(b.outputs[0], .02, 1., bump(a.outputs[0], .16, 1.2))); L.new(n.outputs[0], o.inputs[0]); return g
def mat(col, rug=.5, f=.3, esc=1., metal=0., emi=0., sss=.06, var=.05, nombre=None):
    k = (col, rug, f, esc, metal, emi, sss, nombre)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(nombre or 'm'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); c = hexa(C.get(col, col))
    b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal; b.inputs['Base Color'].default_value = c
    if var:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .9; tc = N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'], n.inputs['Vector']); h = N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = c; r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value = 1 - var * 2; r.inputs[4].default_value = 1 + var * 2; L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], h.inputs['Value']); L.new(h.outputs[0], b.inputs['Base Color'])
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.5, .28, .16); b.inputs['Subsurface Scale'].default_value = .35
    if f: g = N.new('ShaderNodeGroup'); g.node_tree = grupo(); g.inputs[0].default_value = f; g.inputs[1].default_value = esc; L.new(g.outputs[0], b.inputs['Normal'])
    if emi: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emi
    _m[k] = m; return m
def mat_img(ruta, nombre):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(str(ruta)); L.new(i.outputs[0], b.inputs['Base Color']); L.new(i.outputs[1], b.inputs['Alpha']); b.inputs['Roughness'].default_value = .7; b.inputs['Specular IOR Level'].default_value = .15; return m, i.image.size[0] / i.image.size[1]
# ---------- piezas ----------
COL = [None]
def ob(datos, m=None, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), esc=1., liso=True, nombre='o'):
    o = bpy.data.objects.new(nombre, datos); COL[0].objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = (esc,) * 3 if not hasattr(esc, '__len__') else esc
    if padre: o.parent = padre
    if m is not None and hasattr(datos, 'materials'):
        if not len(datos.materials): datos.materials.append(m)
        elif datos.materials[0] is not m: o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
    if liso and isinstance(datos, bpy.types.Mesh) and len(datos.polygons): datos.polygons.foreach_set('use_smooth', [True] * len(datos.polygons))
    return o
vacio = lambda padre=None, loc=(0, 0, 0), rot=(0, 0, 0), esc=1.: ob(None, None, padre, loc, rot, esc)
def malla(v, c, nombre='g'): m = bpy.data.meshes.new(nombre); m.from_pydata(v, [], c); m.validate(); m.update(); return m
_g = {}
def esfera(n=5):
    if ('e', n) not in _g:
        import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=n, radius=1); m = bpy.data.meshes.new('esf'); b.to_mesh(m); b.free(); _g['e', n] = m
    return _g['e', n].copy()
def fusion(o, voxel, liso=6):
    """funde las piezas como plastilina amasada y devuelve la malla"""
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = liso
    bpy.context.view_layer.update(); m = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return m
def bolas(L, voxel=.06, liso=6, n=3):
    """L = [(x,y,z,rx,ry,rz[,giro_y])]"""
    v, c = [], []; e = esfera(n); ev = [x.co.copy() for x in e.vertices]; ec = [tuple(p.vertices) for p in e.polygons]
    for q in L:
        x, y, z, a, b, d = q[:6]; g = Matrix.Rotation(q[6], 3, 'Y') if len(q) > 6 else Matrix.Identity(3); k = len(v); v += [g @ V((p.x * a, p.y * b, p.z * d)) + V((x, y, z)) for p in ev]; c += [tuple(i + k for i in f) for f in ec]
    return fusion(ob(malla(v, c)), voxel, liso)
def caja(a, b, c, r=.12, seg=4):
    import bmesh; k = ('c', a, b, c, r)
    if k not in _g:
        m = bmesh.new(); bmesh.ops.create_cube(m, size=1); [setattr(v, 'co', V((v.co.x * a, v.co.y * b, v.co.z * c))) for v in m.verts]
        if r: bmesh.ops.bevel(m, geom=m.edges[:], offset=min(r, a * .49, b * .49, c * .49), segments=seg, affect='EDGES', profile=.5)
        d = bpy.data.meshes.new('caja'); m.to_mesh(d); m.free(); _g[k] = d
    return _g[k].copy()
def torno(perfil, n=48, cerrado=False):
    """perfil [(r,z)] girado sobre z"""
    v, c = [], []; k = len(perfil)
    for i in range(n): a = 2 * pi * i / n; v += [(r * cos(a), r * sin(a), z) for r, z in perfil]
    for i in range(n):
        j = (i + 1) % n
        for q in range(k - 1 + cerrado): p = (q + 1) % k; c.append((i * k + q, j * k + q, j * k + p, i * k + p))
    return malla(v, c)
def cilindro(r, h, b=.1, r2=None):
    r2 = r2 if r2 is not None else r; arc = [(sin(pi / 2 * i / 5), 1 - cos(pi / 2 * i / 5)) for i in range(6)]
    return torno([(1e-4, 0)] + [(r - b + b * s, b * z) for s, z in arc] + [(r2 - b + b * s, h - b * z) for s, z in arc[::-1]] + [(1e-4, h)])
def tubo(pts, r, n=10, cerrado=False, tapas=True):
    pts = [V(p) for p in pts]; k = len(pts); v, c = [], []; R = r if callable(r) else (lambda u: r); u0 = None
    ext = [(pts[0], 0)] if cerrado else []
    for i, p in enumerate(pts):
        d = (pts[(i + 1) % k] - pts[i - 1]) if cerrado else (pts[min(i + 1, k - 1)] - pts[max(i - 1, 0)]); d.normalize()
        a = (u0 - d * u0.dot(d)).normalized() if u0 else d.orthogonal().normalized(); u0 = a; b = d.cross(a); q = R(i / max(1, k - 1)); v += [p + (a * cos(2 * pi * j / n) + b * sin(2 * pi * j / n)) * q for j in range(n)]
    for i in range(k if cerrado else k - 1):
        for j in range(n): c.append((i * n + j, i * n + (j + 1) % n, ((i + 1) % k) * n + (j + 1) % n, ((i + 1) % k) * n + j))
    m = malla([tuple(x) for x in v], c)
    if tapas and not cerrado:
        import bmesh; bm = bmesh.new(); bm.from_mesh(m); bm.verts.ensure_lookup_table()
        for q, s in ((0, -1), (k - 1, 1)):
            d = (pts[1] - pts[0]).normalized() * -1 if q == 0 else (pts[-1] - pts[-2]).normalized(); an = [bm.verts[q * n + j] for j in range(n)]; ce = pts[q]; rr = R(q / max(1, k - 1))
            for h in (.35, .7, .92): nu = [bm.verts.new(ce + (V(x.co) - ce).normalized() * rr * math.sqrt(1 - h * h) + d * rr * h) for x in [bm.verts[q * n + j] for j in range(n)]]; [bm.faces.new((an[j], an[(j + 1) % n], nu[(j + 1) % n], nu[j])) for j in range(n)]; an = nu; bm.verts.ensure_lookup_table()
            bm.faces.new(an)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(m); bm.free()
    return m
_f = {}
def texto(s, tam, m, padre=None, loc=(0, 0, 0), rot=(pi / 2, 0, 0), peso=900, gros=.13, al='CENTER', bis=.045):
    if peso not in _f: _f[peso] = bpy.data.fonts.load(str(AQ / f'm{peso}.ttf'))
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.font = _f[peso]; c.size = tam; c.align_x = al; c.align_y = 'CENTER'; c.extrude = gros * tam * .5; c.bevel_depth = bis * tam * .55; c.offset = -bis * tam * .5; c.bevel_resolution = 3; c.resolution_u = 8; c.space_character = 1.03
    return ob(c, m, padre, loc, rot)
def roca(sem, n=4, amp=.28):
    m = esfera(n); random.seed(sem); d = V((random.random() * 50, random.random() * 50, 3)); pl = [V((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized() for _ in range(11)]
    for v in m.vertices:
        u = v.co.normalized(); k = min([1.] + [(.76 + .1 * noise.noise(q * 9 + d)) / max(.05, u.dot(q)) for q in pl]); v.co = u * k
    return m
# ---------- la papa ----------
_c = {}
def cuerpo_papa():
    if 'cuerpo' in _c: return _c['cuerpo'], _c['bvh']
    m = esfera(6)
    for v in m.vertices:
        x, y, z = v.co; k = (abs(x) ** 2.35 + abs(y) ** 2.2 + abs(z) ** 2.35) ** (-1 / 2.3); x, y, z = x * k, y * k, z * k
        an = 1.93 * (1 - .085 * z - .05 * z * z); q = V((x * an + .10 * sin(z * 2.2), y * 1.6 * (1 - .06 * z), z * 2.62)); v.co = q + V((x, y, z)) * .11 * noise.noise(q * .75 + V((3.1, 7, 1)))
    # yemas de la papa
    for a, b, r in ((1.25, 1.75, .2), (-1.35, -1.2, .22), (.9, -1.75, .18), (-1.0, 1.9, .16), (1.62, -.5, .17)):
        for v in m.vertices:
            if v.co.y < 0:
                d = ((v.co.x - a) ** 2 + ((v.co.z - b) * 1.9) ** 2) ** .5
                if d < r * 2: v.co.y += .13 * (1 - d / r / 2) ** 2 * (1 + 0 * d)
    m.update(); _c['cuerpo'] = m; _c['bvh'] = BVHTree.FromPolygons([v.co.copy() for v in m.vertices], [tuple(p.vertices) for p in m.polygons]); return m, _c['bvh']
def frente(x, z, d=0.):
    h = cuerpo_papa()[1].ray_cast(V((x, -9, z)), V((0, 1, 0))); p, n = h[0], h[1]
    if p is None: return V((x, 0, z))
    if n.y > 0: n = -n
    return p + n * d
APER = [0, .18, .4, .68, 1.]; MZ = -.42
def boca(ap, animo, an=.72):
    """bocas de reemplazo, como en stop motion"""
    k = (ap, animo, an)
    if k in _c: return _c[k]
    base = lambda u: MZ + animo * .30 * (u * u - .35); v, c, mi = [], [], []
    def mete(m, i):
        q = len(v); v.extend(tuple(x.co) for x in m.vertices); c.extend(tuple(j + q for j in p.vertices) for p in m.polygons); mi.extend([i] * len(m.polygons))
    if ap == 0:
        mete(tubo([frente(u / 12 * an * .8, base(u / 12), .015) for u in range(-12, 13)], lambda s: .055 + .02 * sin(pi * s), 10), 0)
    else:
        w = an * (1 - .16 * ap); arr = lambda u: base(u) + .13 * ap * (1 - u * u) ** .5 + .03; aba = lambda u: base(u) - (.12 + .86 * ap) * (1 - abs(u) ** 2.4) ** .62 - .0
        def parche(f0, f1, of, i, um=1., n=26, q=8):
            vv = [frente(um * (2 * a / n - 1) * w, lerp(f0(um * (2 * a / n - 1)), f1(um * (2 * a / n - 1)), b / q), of) for a in range(n + 1) for b in range(q + 1)]; mete(malla([tuple(x) for x in vv], [(a * (q + 1) + b, (a + 1) * (q + 1) + b, (a + 1) * (q + 1) + b + 1, a * (q + 1) + b + 1) for a in range(n) for b in range(q)]), i)
        parche(aba, arr, .012, 1)
        borde = [frente(cos(a) * w, (arr(cos(a)) if sin(a) >= 0 else aba(cos(a))), .012) for a in [2 * pi * i / 56 for i in range(56)]]; mete(tubo(borde, .05, 10, True), 0)
        if ap > .3:
            le = lambda u: max(aba(u) + .0, aba(0) + (.40 * ap) * (1 - (u / .72) ** 2) ** .5 if abs(u) < .72 else -9); parche(aba, lambda u: max(aba(u), min(arr(u), MZ - .0 + aba(0) - MZ + .42 * ap * max(0, 1 - (u / .75) ** 2) ** .5)), .035, 2, .74)
            parche(lambda u: max(aba(u), arr(u) - .20), arr, .035, 3, .8)
    m = malla(v, c); [m.materials.append(x) for x in (mat('#7A4420', .5, .1), mat('vino', .45, 0, var=0), mat('rosa', .4, .1), mat('blanco', .3, 0, var=0))]; m.polygons.foreach_set('material_index', mi); _c[k] = m; return m
def mano(tipo):
    if ('m', tipo) in _c: return _c['m', tipo]
    # palma hacia la cámara, dedos hacia +z, pulgar hacia +x
    L = [(0, 0, .30, .33, .2, .34), (0, 0, .02, .2, .17, .14)]
    ded = lambda x, z, g, l, r=.115: [(x + sin(g) * l * i / 5, 0, z + cos(g) * l * i / 5, r, r, r) for i in range(6)]
    if tipo == 'abierta': L += ded(-.2, .5, -.32, .42) + ded(0, .56, 0, .5) + ded(.2, .5, .3, .42) + ded(.26, .24, 1.05, .34)
    if tipo == 'senala': L += ded(.04, .5, .04, .66) + [(-.17, -.14, .44, .13, .14, .15), (-.02, -.17, .4, .13, .13, .15), (.2, -.13, .4, .12, .13, .14)] + ded(.2, .18, .2, .16)
    if tipo == 'puno': L += [(-.2, -.12, .46, .13, .16, .16), (0, -.14, .5, .13, .16, .16), (.2, -.12, .46, .13, .16, .16)] + ded(.24, .2, .5, .2)
    m = bolas(L, .035, 5); _c['m', tipo] = m; return m
def zapato():
    if 'zap' not in _c: _c['zap'] = bolas([(0, -.22, .22, .36, .5, .24), (0, .12, .3, .3, .32, .32), (0, -.3, .12, .38, .5, .12)], .04, 5)
    return _c['zap']
class Papa:
    """Papa articulada. pose() fija todo para un instante; las bocas y manos se cambian por piezas."""
    def __init__(s, padre=None, loc=(0, 0, 0), esc=1., rot=0., sem=0, piernas=True, brazos=True, col=None):
        s.raiz = vacio(padre, loc, (0, 0, rot), esc); s.x0 = V(loc); s.e0 = esc; s.cu = vacio(s.raiz, (0, 0, 3.35)); s.sem = sem
        s.piel = mat(col or 'papa', .52, .32, 1., sss=.1, var=.06); s.oro = mat('#FFC02E', .3, .2, metal=.85, sss=0, var=0); s.b = ob(cuerpo_papa()[0].copy(), s.piel, s.cu)
        s.osc = mat(col or 'papa', .52, .3, 1.7, sss=.1); s.ojos = []
        for q in (-1, 1):
            c = frente(q * .62, .72, -.22); e = vacio(s.cu, c); ob(esfera(4), mat('blanco', .12, 0, sss=0, var=0), e, esc=(.56, .5, .64)); pu = vacio(e); ob(esfera(4), mat('negro', .12, 0, sss=0, var=0), pu, (0, -.43, 0), esc=(.27, .13, .31)); ob(esfera(3), mat('blanco', .2, 0, emi=1., sss=0, var=0), pu, (.10, -.56, .13), esc=.075)
            lid = []; pa = vacio(e, esc=(.61, .56, .69))
            for sg in (1, -1):
                m = esfera(5); import bmesh; bm = bmesh.new(); bm.from_mesh(m); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.02], context='VERTS'); bm.to_mesh(m); bm.free(); o = ob(m, s.piel, pa); so = o.modifiers.new('g', 'SOLIDIFY'); so.thickness = .1; so.offset = 1; lid.append(o)
            ce = ob(tubo([(x * .42, -.06 * (1 - x * x), .13 * (1 - x * x)) for x in [i / 5 - 1 for i in range(11)]], lambda u: .075 + .045 * sin(pi * u), 10), mat('#6B3A1A', .5, .3), s.cu); s.ojos.append((e, pu, lid, ce, q))
        s.boca = ob(boca(0, 1), None, s.cu); s.cach = [ob(esfera(4), mat('#EE8A5E', .55, .2), s.cu, frente(q * 1.18, .02, -.05), esc=(.3, .05, .2)) for q in (-1, 1)]
        s.br = []; s.pi = []
        for q in (-1, 1):
            if brazos: c = bpy.data.curves.new('br', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .175; c.bevel_resolution = 5; c.use_fill_caps = True; c.resolution_u = 14; p = c.splines.new('BEZIER'); p.bezier_points.add(1); o = ob(c, s.osc, s.raiz); h = ob(mano('abierta').copy(), mat('blanco', .5, .2, 1.6, var=.01), s.raiz); s.br.append((c, h, q))
            if piernas: c = bpy.data.curves.new('pi', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .2; c.bevel_resolution = 5; c.resolution_u = 10; p = c.splines.new('BEZIER'); p.bezier_points.add(1); ob(c, s.osc, s.raiz); z = ob(zapato().copy(), mat('rojo', .38, .25, 1.6), s.raiz); s.pi.append((c, z, q))
        s.piernas = piernas; s.sombreros = {}; s.pose(0)
    def sombrero(s, n):
        v = vacio(s.cu); s.sombreros[n] = v
        if n == 'casco':
            y = mat('amar', .3, .2); q = [(1e-4, 1.18)] + [(1.5 * sin(a), 1.18 * cos(a)) for a in [pi / 2 * i / 14 for i in range(1, 15)]]; ob(torno(q + [(1.42, -.02), (1e-4, -.02)]), y, v, esc=(1.03, .98, 1)); ob(torno([(1.35, .06), (1.85, -.02), (1.9, -.08), (1.85, -.13), (1.35, -.08)], cerrado=True), y, v, esc=(1, 1.02, 1))
            for x in (-.0,): ob(tubo([(x, 1.5 * cos(a), 1.2 * sin(a) + .02) for a in [pi * i / 20 for i in range(21)]], .13), y, v)
            ob(cilindro(.42, .3, .07), mat('gris', .3, .1, metal=.6), v, (0, -1.3, .42), (pi / 2, 0, 0)); s.lampara = ob(esfera(3), mat('#E9FBFF', .2, 0, emi=1.2, sss=0, var=0, nombre='lamp'), v, (0, -1.6, .42), esc=(.33, .1, .33)); v.location = (.02, 0, 1.72); v.rotation_euler = (-.07, 0, 0)
        if n == 'chullo':
            r = mat('rojo', .8, .9, 3.); q = [(1e-4, 1.65)] + [(1.72 * sin(a) ** .9, 1.65 * cos(a)) for a in [pi / 2 * i / 14 for i in range(1, 15)]]; ob(torno(q + [(1.66, -.3), (1.5, -.3)]), r, v); 
            for z, co, g in ((.02, 'crema', .13), (.34, 'cian', .12), (.66, 'amar', .1)): rr = 1.72 * math.sqrt(max(0, 1 - (z / 1.65) ** 2)) + .02; ob(tubo([(rr * cos(a), rr * sin(a), z) for a in [2 * pi * i / 40 for i in range(40)]], g, 10, True), mat(co, .8, .7, 3.), v)
            ob(roca(3, 4), mat('amar', .85, 1., 4.), v, (0, 0, 1.8), esc=.42)
            for q in (-1, 1): ob(esfera(4), r, v, (q * 1.7, -.1, -.62), (0, q * .12, 0), (.16, .55, .75)); ob(tubo([(q * 1.75, -.1, -1.2), (q * 1.82, -.15, -1.9)], .07), mat('crema', .8, .6, 3.), v); ob(esfera(3), mat('amar', .8, .6), v, (q * 1.83, -.15, -2.), esc=.16)
            v.location = (.02, .02, 1.55); v.rotation_euler = (-.10, 0, 0)
        if n == 'copa':
            k = mat('navy', .45, .25); ob(cilindro(1.0, 1.75, .12, 1.12), k, v); ob(cilindro(1.62, .16, .08), k, v); ob(torno([(1.02, .16), (1.08, .2), (1.09, .48), (1.03, .52)]), mat('coral', .5, .2), v); v.location = (.02, 0, 2.38); v.rotation_euler = (-.05, .06, 0)
        if n == 'oro':
            k = mat('negro', .15, .05, sss=0, var=0)
            for q in (-1, 1): ob(caja(1.08, .16, .62, .07), k, v, (q * .64, -1.98, .74)); ob(caja(.2, .05, .12, .02), mat('blanco', .3, 0, var=0), v, (q * .64 - .25, -2.08, .9))
            ob(caja(.4, .14, .2, .05), k, v, (0, -1.98, .92)); s.lentes = [o for o in v.children]
        v.scale = (0, 0, 0); return v
    def cadena(s):
        v = vacio(s.cu); g = mat('oro', .2, .1, metal=1., sss=0, var=0); n = 22
        for i in range(n + 1): u = 2 * i / n - 1; p = frente(u * 1.45, -1.25 - .75 * (1 - u * u), .08); ob(esfera(3), g, v, p, esc=.12)
        p = frente(0, -2.15, .14); ob(cilindro(.36, .14, .05), g, v, p, (pi / 2 - .35, 0, 0)); s.cad = v; return v
    def pose(s, t, ap=0., animo=1., mira=(0, 0), par=0., ceja=0., enojo=0., cu=(0, 0, 0), lean=0., nod=0., gira=0., sq=0., mi=(-2.5, -.5, 2.2), md=(2.5, -.5, 2.2), ti='abierta', td='abierta', gi=None, gd=None, pie=(0, 0), loc=None, sep=.72, oro=False, esc=1.):
        """ap apertura de boca 0–1 · sq aplasta(+)/estira(−) · mi/md manos en coordenadas de la papa"""
        if loc is not None: s.raiz.location = loc
        s.raiz.scale = (s.e0 * esc,) * 3
        s.cu.location = (cu[0], cu[1], (3.35 if s.piernas else 2.45) + cu[2] - 2.4 * sq); s.cu.scale = (1 + sq * .5, 1 + sq * .5, 1 - sq); s.cu.rotation_euler = (nod, lean, gira); M = Matrix.LocRotScale(s.cu.location, s.cu.rotation_euler, s.cu.scale)
        s.b.material_slots[0].link = 'OBJECT'; s.b.material_slots[0].material = s.oro if oro else s.piel
        a = min(APER, key=lambda x: abs(x - ap)); s.boca.data = boca(a, round(animo * 2) / 2)
        for e, pu, lid, ce, q in s.ojos:
            pu.rotation_euler = (-mira[1] * .55, 0, mira[0] * .6); k = max(0, min(1, par)); lid[0].rotation_euler = (lerp(-1.45, .28, k), 0, 0); lid[1].rotation_euler = (pi + lerp(1.05, .20, k), 0, 0)
            for l in lid: l.material_slots[0].link = 'OBJECT'; l.material_slots[0].material = s.oro if oro else s.piel
            p = frente(q * .66, 1.55 + ceja * .22 - enojo * .12, .06); ce.location = p; ce.rotation_euler = (0, q * (.08 - ceja * .05) + q * enojo * .42, 0)
        for (c, h, q), m, tp, g in zip(s.br, (mi, md), (ti, td), (gi, gd)):
            a = M @ V((q * 1.72, -.35, -.35)); b = V(m); d = (b - a); L = d.length; medio = V((q * .9, .1, -.75)) * max(0, 1.6 - L * .42); p = c.splines[0].bezier_points; p[0].co = a; p[1].co = b
            for x in p: x.handle_left_type = x.handle_right_type = 'FREE'
            p[0].handle_right = a + V((q * .55, -.1, 0)) + d * .12 + medio * .6; p[0].handle_left = a * 2 - p[0].handle_right; ang = g if g is not None else math.atan2(d.x, d.z + .9) * .75; ej = V((sin(ang), 0, cos(ang))); p[1].handle_left = b - ej * min(.9, L * .4) + medio * .25; p[1].handle_right = b + ej * .1
            h.data = mano(tp) if not h.get(tp) else h.data; h.location = b - ej * .06; h.rotation_euler = (0, ang, 0); h.scale = (-q * 1.18 if True else 1, 1.18, 1.18)
            if not len(h.data.materials): h.data.materials.append(mat('blanco', .5, .2, 1.6, var=.01))
        for (c, z, q), al in zip(s.pi, pie):
            f = V((q * sep, -.1, max(0, al))); a = M @ V((q * .62, 0, -2.2)); p = c.splines[0].bezier_points; p[0].co = a; p[1].co = f + V((0, .1, .38))
            for x in p: x.handle_left_type = x.handle_right_type = 'FREE'
            p[0].handle_right = a + V((0, -.05, -.3)); p[0].handle_left = a + V((0, 0, .3)); p[1].handle_left = p[1].co + V((0, 0, .3)); p[1].handle_right = p[1].co - V((0, 0, .1)); z.location = f; z.rotation_euler = (0, 0, q * .22)
