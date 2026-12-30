"""Utilería del atraco: materiales pulidos, papa realista, personajes, bóveda, vehículos. Unidades ≈ metros, frente = -y."""
import bpy, math, random
from math import sin, cos, pi
import taller as T
from taller import V, Matrix, noise, ob, vacio, malla, esfera, bolas, caja, torno, cilindro, tubo, texto, roca, lerp, hexa
_k = {}
def suav(p, k=6):
    """perfil de torno suavizado (Catmull-Rom)"""
    R = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]
        for j in range(k): u = j / k; R.append(tuple(max(1e-4, .5 * (2 * b[q] + (c[q] - a[q]) * u + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * u * u + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * u ** 3)) if q == 0 else .5 * (2 * b[q] + (c[q] - a[q]) * u + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * u * u + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * u ** 3) for q in (0, 1)))
    return R + [p[-1]]
def liso(col, rug=.35, metal=0., emi=0., sss=0., capa=0.):
    k = ('l', col, rug, metal, emi, sss, capa)
    if k in _k: return _k[k]
    m = bpy.data.materials.new('l'); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); c = hexa(T.C.get(col, col)); b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = capa; b.inputs['Coat Roughness'].default_value = .08
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .4, .25); b.inputs['Subsurface Scale'].default_value = .05
    if emi: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emi
    _k[k] = m; return m
def textura(col, col2, rug=.6, esc=3., bump=.3, metal=0., det=6., estira=(1, 1, 1), dist=.05, corte=(.35, .65)):
    k = ('t', col, col2, rug, esc, bump, metal, det, estira, dist, corte)
    if k in _k: return _k[k]
    m = bpy.data.materials.new('t'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = estira; L.new(tc.outputs['Object'], mp.inputs[0])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = det; L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = corte; r.color_ramp.elements[0].color = hexa(col); r.color_ramp.elements[1].color = hexa(col2); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    if bump: u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = dist; L.new(n.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    _k[k] = m; return m
acero = lambda: textura('#5E7690', '#8FA6BC', .3, 6., .06, .9, 4., (1, 1, 14), .01)
aceroO = lambda: textura('#1B2F4B', '#2A4366', .34, 5., .06, .75, 4., (1, 1, 10), .01)
oro = lambda: liso('#FFB52E', .2, 1.)
def luzhaz(col, fuerza):
    """cono de luz visible: transparente con emisión que se apaga hacia abajo y en los bordes"""
    m = bpy.data.materials.new('haz'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); t = N.new('ShaderNodeBsdfTransparent'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = hexa(col); a = N.new('ShaderNodeAddShader'); L.new(t.outputs[0], a.inputs[0]); L.new(e.outputs[0], a.inputs[1]); L.new(a.outputs[0], o.inputs[0])
    tc = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], s.inputs[0]); w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; i = N.new('ShaderNodeMath'); i.operation = 'SUBTRACT'; i.inputs[0].default_value = 1; L.new(w.outputs[1], i.inputs[1]); p = N.new('ShaderNodeMath'); p.operation = 'POWER'; L.new(i.outputs[0], p.inputs[0]); p.inputs[1].default_value = 2.2
    z = N.new('ShaderNodeMath'); z.operation = 'POWER'; L.new(s.outputs[2], z.inputs[0]); z.inputs[1].default_value = 1.6; q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; L.new(p.outputs[0], q.inputs[0]); L.new(z.outputs[0], q.inputs[1]); f = N.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; L.new(q.outputs[0], f.inputs[0]); f.inputs[1].default_value = fuerza; L.new(f.outputs[0], e.inputs[1]); return m, f.inputs[1]
def haz(padre, loc, r0, r1, h, col='#CFF4FF', fuerza=.25, rot=(0, 0, 0)):
    m, f = luzhaz(col, fuerza); o = ob(torno([(r1, -h), (r0, 0)], 64), m, padre, loc, rot); o.visible_shadow = False; o.visible_glossy = False; o.visible_diffuse = False; return o, f
def mat_foto(ruta, emi=1.):
    m = bpy.data.materials.new('foto'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(str(ruta)); L.new(i.outputs[0], e.inputs[0]); e.inputs[1].default_value = emi; L.new(e.outputs[0], o.inputs[0]); return m, e.inputs[1]
def plano(w, h, m, padre, loc, rot=(pi / 2, 0, 0)):
    d = malla([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [(0, 1, 2, 3)]); u = d.uv_layers.new()
    for l, c in zip(u.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    return ob(d, m, padre, loc, rot, liso=False)
def logo(archivo, alto, padre, loc, emi=0.):
    m, r = T.mat_img(T.AQ.parent / 'assets/marca' / archivo, 'logo')
    if emi: b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); i = next(n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'); m.node_tree.links.new(i.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emi
    return plano(alto * r, alto, m, padre, loc)
# ---------- papa realista ----------
def malla_papa(sem=1, n=6):
    k = ('mp', sem, n)
    if k in _k: return _k[k]
    m = esfera(n); random.seed(sem * 7); d = V((sem * 3.1, sem * 1.7, .4)); an = random.uniform(1.25, 1.5); al = random.uniform(.86, 1.); ye = [V((random.gauss(0, 1), random.gauss(-.4, 1), random.gauss(0, 1))).normalized() for _ in range(13)]
    for v in m.vertices:
        u = v.co.normalized(); r = 1 + .16 * noise.noise(u * 1.1 + d) + .05 * noise.noise(u * 2.6 + d) + .008 * noise.noise(u * 13 + d)
        for q in ye:
            a = u.angle(q)
            if a < .2: r -= .045 * (1 - a / .2) ** 2 - .018 * math.exp(-((a - .13) / .035) ** 2)
        v.co = V((u.x * an, u.y * .96, u.z * al)) * r
    _k[k] = m; return m
def piel_papa(nueva=False):
    """cáscara con manchas; el valor devuelto (0–1) la convierte en oro de abajo hacia arriba"""
    if not nueva and 'pp' in _k: return _k['pp']
    m = bpy.data.materials.new('papa'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); tc = N.new('ShaderNodeTexCoord')
    def nz(e, d): n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = e; n.inputs['Detail'].default_value = d; L.new(tc.outputs['Object'], n.inputs['Vector']); return n
    def rampa(n, *p):
        r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = p[0][0], hexa(p[0][1]); e[1].position, e[1].color = p[-1][0], hexa(p[-1][1])
        for q in p[1:-1]: x = e.new(q[0]); x.color = hexa(q[1])
        L.new(n.outputs[0], r.inputs[0]); return r
    a, c, f = nz(2.2, 8), nz(22, 4), nz(60, 3); r1 = rampa(a, (.3, '#A8733A'), (.5, '#D09A55'), (.72, '#E3B878')); r2 = rampa(c, (.28, '#6E4420'), (.4, '#FFFFFF')); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .75; L.new(r1.outputs[0], mx.inputs[6]); L.new(r2.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .55; b.inputs['Subsurface Weight'].default_value = .08; b.inputs['Subsurface Scale'].default_value = .05; u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .35; u.inputs['Distance'].default_value = .03; s = N.new('ShaderNodeMath'); L.new(c.outputs[0], s.inputs[0]); L.new(f.outputs[0], s.inputs[1]); L.new(s.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    g = N.new('ShaderNodeBsdfPrincipled'); g.inputs['Base Color'].default_value = hexa('#FFB01F'); g.inputs['Metallic'].default_value = 1; g.inputs['Roughness'].default_value = .34; g.inputs['Emission Color'].default_value = hexa('#FF9A10'); g.inputs['Emission Strength'].default_value = .22; u2 = N.new('ShaderNodeBump'); u2.inputs['Strength'].default_value = .12; u2.inputs['Distance'].default_value = .02; L.new(c.outputs[0], u2.inputs['Height']); L.new(u2.outputs[0], g.inputs['Normal'])
    sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sp.inputs[0]); su = N.new('ShaderNodeMath'); L.new(sp.outputs[2], su.inputs[0]); nb = nz(3, 2); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(nb.outputs[0], mu.inputs[0]); mu.inputs[1].default_value = .5; L.new(mu.outputs[0], su.inputs[1])
    mr = N.new('ShaderNodeMapRange'); L.new(su.outputs[0], mr.inputs[0]); k = N.new('ShaderNodeValue'); k.outputs[0].default_value = -2; k2 = N.new('ShaderNodeMath'); k2.inputs[1].default_value = .16; L.new(k.outputs[0], k2.inputs[0]); L.new(k.outputs[0], mr.inputs[1]); L.new(k2.outputs[0], mr.inputs[2]); mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0
    ms = N.new('ShaderNodeMixShader'); L.new(mr.outputs[0], ms.inputs[0]); L.new(b.outputs[0], ms.inputs[1]); L.new(g.outputs[0], ms.inputs[2]); o = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); L.new(ms.outputs[0], o.inputs[0]); R = (m, k.outputs[0])
    if not nueva: _k['pp'] = R
    return R
def papa(padre, loc, r=.2, sem=1, rot=(0, 0, 0), m=None, n=5): return ob(malla_papa(sem, n), m or piel_papa()[0], padre, loc, rot, r)
# ---------- personajes de vinilo ----------
def mano(tipo, m):
    k = ('mano', tipo)
    if k not in _k: _k[k] = T.mano(tipo)
    d = _k[k].copy(); d.materials.clear(); d.materials.append(m); return d
def semiesfera(z0=-.02, n=5):
    import bmesh; m = esfera(n); b = bmesh.new(); b.from_mesh(m); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < z0], context='VERTS'); b.to_mesh(m); b.free(); return m
def casco(padre, col='#FFC21A', e=1.):
    """casco de minero, radio interior ≈ .29"""
    v = vacio(padre, esc=e); y = liso(col, .22, capa=.6); q = [(1e-4, .27)] + [(.31 * sin(a), .27 * cos(a)) for a in [pi / 2 * i / 16 for i in range(1, 17)]]; ob(torno(q + [(.31, -.03), (.29, -.03)]), y, v); ob(torno([(.29, .0), (.395, -.02), (.40, -.035), (.395, -.045), (.29, -.03)], cerrado=True), y, v, esc=(1, 1.08, 1))
    for x in (-.07, 0, .07): ob(tubo([(x, .315 * cos(a), .272 * sin(a)) for a in [pi * (.06 + .88 * i / 24) for i in range(25)]], .016), y, v)
    ob(caja(.13, .06, .12, .02), liso('#20242C', .4), v, (0, -.31, .10)); ob(cilindro(.062, .05, .01), liso('#C9D2DC', .2, 1.), v, (0, -.33, .10), (pi / 2, 0, 0)); v['lampara'] = 1; ob(esfera(4), liso('#EAFBFF', .2, emi=9.), v, (0, -.385, .10), esc=(.047, .014, .047)); return v
class Persona:
    def __init__(s, padre, ropa, piel='#E0A06E', guante='#23262E', zapato='#1B1C22', encap=False, bigote=None, gorro=None, pantalon=None, detalle=None):
        s.raiz = vacio(padre); s.cu = vacio(s.raiz, (0, 0, .62)); s.ca = vacio(s.cu, (0, 0, .63)); r = liso(ropa, .62); pi_ = liso(piel, .45, sss=.15); s.pi_ = pi_; pa = liso(pantalon or ropa, .65)
        ob(torno(suav([(1e-4, -.12), (.17, -.115), (.25, -.05), (.29, .08), (.295, .2), (.27, .36), (.225, .5), (.15, .585), (.08, .62), (1e-4, .62)]), 72), r, s.cu, esc=(1, .84, 1)); ob(torno([(.29, .02), (.305, .03), (.305, .085), (.29, .095)], 56, True), liso('#15171D', .4), s.cu, esc=(1, .85, 1)); ob(caja(.1, .03, .07, .012), oro(), s.cu, (0, -.262, .057))
        if detalle: detalle(s)
        cab = liso('#26324F', .8) if encap else pi_; ob(esfera(5), cab, s.ca, (0, 0, .2), esc=(.262, .25, .27))
        if encap: ob(esfera(5), pi_, s.ca, (0, -.055, .225), esc=(.222, .206, .098))
        else:
            for q in (-1, 1): ob(esfera(3), pi_, s.ca, (q * .262, .02, .19), esc=(.04, .055, .07))
            ob(esfera(4), liso(piel, .4, sss=.3), s.ca, (0, -.268, .165), esc=(.055, .05, .05))
        s.ojos = []
        for q in (-1, 1):
            e = vacio(s.ca, (q * .098, -.198, .228)); ob(esfera(4), liso('#FFFFFF', .12), e, esc=(.075, .062, .083)); pu = vacio(e); ob(esfera(4), liso('#1A1410', .08), pu, (0, -.052, 0), esc=(.037, .014, .042)); ob(esfera(3), liso('#FFFFFF', .2, emi=1.5), pu, (.014, -.067, .017), esc=.0095); pa_ = vacio(e, esc=(.080, .069, .088)); lid = [ob(semiesfera(), pi_, pa_) for _ in (0, 1)]
            ce = ob(tubo([(x * .062, -.01 * (1 - x * x), .016 * (1 - x * x)) for x in [i / 5 - 1 for i in range(11)]], lambda u: .011 + .008 * sin(pi * u), 10), liso('#2A1A12', .7), s.ca); s.ojos.append((pu, lid, ce, q))
        s.big = None
        if bigote: s.big = ob(bolas([(0, 0, 0, .05, .03, .032)] + [(q * (.03 + .024 * i), .004 * i, -.007 * i + .0024 * i * i, .042 - .0055 * i, .03 - .002 * i, .032 - .004 * i) for q in (-1, 1) for i in range(6)], .007, 4), liso(bigote, .7), s.ca, (0, -.262, .105)); s.boc = ob(esfera(4), liso('#4A1218', .5), s.ca, (0, -.232, .055), esc=(.055, .02, .001))
        if gorro: s.gorro = gorro(s.ca)
        s.br, s.pe = [], []; g = liso(guante, .5)
        for q in (-1, 1):
            c = bpy.data.curves.new('b', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .073; c.bevel_resolution = 6; c.use_fill_caps = True; c.resolution_u = 18; c.splines.new('BEZIER').bezier_points.add(1); ob(c, r, s.raiz); ob(esfera(4), r, s.cu, (q * .235, 0, .46), esc=.088); h = ob(mano('abierta', g), None, s.raiz); s.br.append((c, h, q))
            c = bpy.data.curves.new('p', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .095; c.bevel_resolution = 6; c.resolution_u = 14; c.splines.new('BEZIER').bezier_points.add(1); ob(c, pa, s.raiz); z = ob(T.zapato().copy(), liso(zapato, .3, capa=.4), s.raiz, esc=.36); s.pe.append((c, z, q))
        s.m = {t: mano(t, g) for t in ('abierta', 'puno', 'senala')}
    def pose(s, loc=(0, 0, 0), rot=(0, 0, 0), esc=1., torso=(0, 0, 0), sube=0., cab=(0, 0, 0), mira=(0, 0), par=0., ceja=0., enojo=0., mi=(-.42, -.1, .62), md=(.42, -.1, .62), ti='abierta', td='abierta', gi=None, gd=None, pies=((-.15, 0, 0), (.15, 0, 0)), boca=0., codo=.14):
        s.raiz.location = loc; s.raiz.rotation_euler = rot; s.raiz.scale = (esc,) * 3; s.cu.location = (0, 0, .62 + sube); s.cu.rotation_euler = torso; s.ca.rotation_euler = cab; M = Matrix.LocRotScale(s.cu.location, s.cu.rotation_euler, None)
        for pu, lid, ce, q in s.ojos:
            pu.rotation_euler = (-mira[1] * .5, 0, mira[0] * .55); k = max(0, min(1, par)); lid[0].rotation_euler = (lerp(-1.25, .25, k), 0, 0); lid[1].rotation_euler = (pi + lerp(1.15, .25, k), 0, 0); ce.location = (q * .1, -.247, .328 + ceja * .035 - enojo * .02); ce.rotation_euler = (0, q * enojo * .42 - q * ceja * .08, 0)
        if s.big: s.big.location.z = .105 + boca * .012; s.big.rotation_euler = (0, 0, 0); s.big.scale = (1 + boca * .06, 1, 1 - boca * .05); s.boc.scale = (.055, .02, .001 + .034 * boca); s.boc.location.z = .068 - .03 * boca
        for (c, h, q), m, tp, g in zip(s.br, (mi, md), (ti, td), (gi, gd)):
            a = M @ V((q * .235, 0, .46)); b = V(m); d = b - a; L = d.length; p = c.splines[0].bezier_points; p[0].co = a; fl = max(0., .62 - L); cod = V((q * (codo + fl * .5), .10, -.10 - fl * .5))
            for x in p: x.handle_left_type = x.handle_right_type = 'FREE'
            ang = g if g is not None else math.atan2(d.x, d.z + .25) * .7; ej = V((sin(ang), 0, cos(ang))); mu = b - ej * .03; p[1].co = mu; p[0].handle_right = a + d * .3 + cod; p[0].handle_left = a * 2 - p[0].handle_right; p[1].handle_left = mu - ej * .10 + cod * .4; p[1].handle_right = mu + ej * .02; h.data = s.m[tp]; h.location = mu; h.rotation_euler = (0, ang, 0); h.scale = (-q * .235, .235, .235)
        for (c, z, q), f in zip(s.pe, pies):
            f = V(f); a = M @ V((q * .13, 0, -.03)); p = c.splines[0].bezier_points; p[0].co = a; p[1].co = f + V((0, .03, .13))
            for x in p: x.handle_left_type = x.handle_right_type = 'FREE'
            p[0].handle_right = a + V((0, -.03, -.16)); p[0].handle_left = a + V((0, 0, .1)); p[1].handle_left = p[1].co + V((0, -.02, .14)); p[1].handle_right = p[1].co - V((0, 0, .06)); z.location = f; z.rotation_euler = (0, 0, q * .2)
def ladron(padre): return Persona(padre, '#33456B', encap=True, gorro=lambda c: _pon(casco(c), (0, .01, .335)))
def _pon(v, loc, rot=(-.06, 0, 0)): v.location = loc; v.rotation_euler = rot; return v
def gorra(c):
    v = vacio(c); a = liso('#0D2C66', .5); ob(torno(suav([(1e-4, .2), (.2, .195), (.31, .165), (.345, .125), (.29, .06), (.268, -.02), (.255, -.02)]), 72), a, v); ob(torno([(.27, -.02), (.282, -.01), (.282, .045), (.27, .05)], 56, True), liso('#0A1020', .3), v); w = ob(esfera(5), liso('#0A1020', .12, capa=1.), v, (0, -.2, -.02), (.32, 0, 0), (.21, .17, .018)); ob(cilindro(.05, .02, .006), oro(), v, (0, -.31, .105), (pi / 2 - .2, 0, 0)); v.location = (0, .012, .335); v.rotation_euler = (-.05, 0, 0); return v
def paja(c):
    v = vacio(c); p = textura('#D9A441', '#F2CC74', .8, 40, .4, 0., 2., (1, 1, 5), .01); ob(torno(suav([(1e-4, .24), (.15, .235), (.225, .19), (.262, .05), (.3, .02), (.42, .01), (.5, .035), (.505, .02), (.42, -.012), (.26, .0), (1e-4, .0)]), 80), p, v); ob(torno([(.262, .035), (.282, .04), (.275, .09), (.256, .095)], 56, True), liso('#C9302C', .6), v); v.location = (0, .01, .335); v.rotation_euler = (-.09, 0, 0); return v
# ---------- escenografía ----------
def muro(padre, loc, rotz, nx, nz, w=.62, h=.42, m=None):
    """muro de cajas de seguridad mirando a -y"""
    v = vacio(padre, loc, (0, 0, rotz)); c = caja(w * .955, .1, h * .94, .018, 3); m = m or aceroO(); k = cilindro(.034, .035, .008); c.materials.append(m); k.materials.append(oro()); ob(caja(w * nx, .06, h * nz, 0), liso('#0A1424', .6), v, (0, .06, h * nz / 2)); random.seed(4)
    for i in range(nx):
        for j in range(nz): x, z = (i - nx / 2 + .5) * w, (j + .5) * h; ob(c, None, v, (x, -random.choice((0, 0, .006, .012)), z)); ob(k, None, v, (x + w * .3, -.05, z), (pi / 2, 0, 0))
    return v
def puerta(padre, loc, R=1.6):
    """puerta redonda de bóveda; devuelve (bisagra, rueda, pernos)"""
    v = vacio(padre, loc); a, o = acero(), aceroO(); ob(torno([(R * 1.0, -.25), (R * 1.24, -.25), (R * 1.28, -.2), (R * 1.28, .3), (R * 1.0, .3)], 96, True), a, v, rot=(pi / 2, 0, 0))
    for i in range(20): g = 2 * pi * i / 20; ob(cilindro(.05, .05, .015), oro(), v, (R * 1.14 * cos(g), -.24, R * 1.14 * sin(g)), (pi / 2, 0, 0))
    b = vacio(v, (-R * 1.05, -.12, 0)); p = vacio(b, (R * 1.05, 0, 0)); ob(torno([(1e-4, .16), (R * .5, .16), (R * .52, .13), (R * .78, .13), (R * .8, .1), (R * .985, .1), (R * .985, -.3), (R * .9, -.42), (1e-4, -.42)], 96), a, p, rot=(pi / 2, 0, 0)); ob(torno([(R * .86, .1), (R * .88, .13), (R * .92, .13), (R * .94, .1)], 96, True), oro(), p, rot=(pi / 2, 0, 0)); per = []
    for i in range(12): g = 2 * pi * i / 12; q = vacio(p, rot=(0, -g, 0)); per.append(ob(cilindro(.075, .5, .02), liso('#C9D4E0', .15, 1.), q, (R * .5, -.13, 0), (0, pi / 2, 0)))
    r = vacio(p, (0, -.42, 0)); ob(tubo([(R * .36 * cos(g), 0, R * .36 * sin(g)) for g in [2 * pi * i / 64 for i in range(64)]], .045, 14, True), oro(), r); ob(cilindro(.17, .3, .04), a, r, (0, .28, 0), (pi / 2, 0, 0))
    for i in range(5): g = 2 * pi * i / 5 + pi / 2; ob(tubo([(0, 0, 0), (R * .45 * cos(g), 0, R * .45 * sin(g))], .032, 12), liso('#C9D4E0', .15, 1.), r); ob(esfera(4), liso('#C9302C', .2, capa=.6), r, (R * .47 * cos(g), 0, R * .47 * sin(g)), esc=.075)
    return b, r, per
def pedestal(padre, loc, r=.42, h=1., m=None, anillo='#4DC4D3', emi=5.):
    v = vacio(padre, loc); m = m or liso('#10203A', .25, .3, capa=.5); ob(torno([(1e-4, 0), (r * 1.12, 0), (r * 1.12, .06), (r * .92, .1), (r * .86, h - .12), (r, h - .06), (r, h - .015), (r * .985, h), (1e-4, h)], 72), m, v); ob(torno([(r * .865, h - .115), (r * .905, h - .115), (r * .925, h - .09), (r * .88, h - .09)], 72, True), liso(anillo, .4, emi=emi), v); return v
def cojin(padre, loc, l=.52):
    c = liso('#A3122B', .75, sss=.05); m = esfera(5)
    for p in m.vertices:
        x, y, z = p.co; k = (abs(x) ** 3.6 + abs(y) ** 3.6 + abs(z) ** 2) ** (-1 / 3.0); x, y, z = x * k, y * k, z * k; f = 1 - .55 * min(1, max(abs(x), abs(y))) ** 5; p.co = V((x * l / 2, y * l / 2, z * .075 * f - .022 * math.exp(-(x * x + y * y) * 5) * (z > 0)))
    v = vacio(padre, loc); ob(m, c, v)
    for a in (-1, 1):
        for b in (-1, 1): ob(esfera(3), oro(), v, (a * l * .47, b * l * .47, 0), esc=.022)
    return v
def lingote(): 
    if 'lin' not in _k:
        import bmesh; a, b, h = .17, .075, .075; m = malla([(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a * .86, -b * .7, h), (a * .86, -b * .7, h), (a * .86, b * .7, h), (-a * .86, b * .7, h)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); bm = bmesh.new(); bm.from_mesh(m); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.011, segments=4, affect='EDGES'); bm.to_mesh(m); bm.free(); m.materials.append(oro()); _k['lin'] = m
    return _k['lin']
def rueda(padre, loc, r, an, llanta='#C9302C', tacos=16):
    v = vacio(padre, loc); g = vacio(v); n = liso('#17181C', .75); ob(torno([(r * .55, -an / 2), (r * .93, -an / 2), (r, -an * .36), (r, an * .36), (r * .93, an / 2), (r * .55, an / 2)], 56, True), n, g, rot=(0, pi / 2, 0)); ob(torno([(1e-4, -an * .3), (r * .5, -an * .34), (r * .57, -an * .5), (r * .6, -an * .4), (r * .6, an * .4), (r * .57, an * .5), (r * .5, an * .34), (1e-4, an * .3)], 48), liso(llanta, .3, capa=.5), g, rot=(0, pi / 2, 0))
    c = caja(an * 1.0, r * .13, r * .1, r * .03, 2)
    for i in range(tacos): a = 2 * pi * i / tacos; ob(c, n, g, (0, r * cos(a), r * sin(a)), (a, 0, 0))
    return g
def tractor(padre):
    """visto de frente (-y); ancho ≈ 1.1"""
    v = vacio(padre); r = liso('#2FA84F', .28, capa=.7); k = liso('#1A1D23', .5); ob(caja(.42, .8, .42, .09), r, v, (0, -.2, .72)); ob(caja(.34, .05, .3, .03), k, v, (0, -.61, .7))
    for i in range(5): ob(caja(.3, .03, .018, .006), liso('#C9D4E0', .2, 1.), v, (0, -.64, .6 + i * .05))
    v_o = [ob(esfera(4), liso('#FFF3CF', .2, emi=2.), v, (q * .15, -.6, .9), esc=(.075, .04, .075)) for q in (-1, 1)]
    for q in (-1, 1): ob(torno([(.075, -.02), (.095, -.02), (.095, .03), (.075, .03)], 32, True), liso('#C9D4E0', .2, 1.), v, (q * .15, -.61, .9), (pi / 2, 0, 0)); rueda(v, (q * .33, -.45, .27), .27, .16, '#FFC21A', 14); rueda(v, (q * .47, .42, .5), .5, .27, '#FFC21A', 18); ob(caja(.3, .62, .05, .02), r, v, (q * .43, .42, 1.06)); [ob(tubo([(q * .3, y, 1.0), (q * .27, y, 1.72)], .022), k, v) for y in (.12, .72)]
    ob(caja(.76, .84, .07, .03), r, v, (0, .42, 1.75)); ob(tubo([(.16, -.2, .9), (.16, -.2, 1.36)], .03), k, v); ob(caja(.5, .5, .12, .04), k, v, (0, .45, .95)); return v
def camion(padre):
    v = vacio(padre); r = liso('#E8562A', .28, capa=.7); k = liso('#1A1D23', .5); w = liso('#F4F6F8', .4); ob(caja(.86, .6, .78, .1), r, v, (0, -.3, .86)); ob(caja(.72, .05, .34, .04), liso('#16304F', .06, capa=1.), v, (0, -.6, 1.02)); ob(caja(.5, .04, .13, .02), k, v, (0, -.61, .7)); ob(caja(.94, .12, .13, .04), liso('#C9D4E0', .2, 1.), v, (0, -.62, .47)); ob(caja(1.0, 1.5, 1.2, .05), w, v, (0, .82, 1.15)); ob(caja(.9, .1, .05, .02), r, v, (0, -.56, 1.27))
    [ob(esfera(4), liso('#FFF3CF', .2, emi=2.), v, (q * .32, -.6, .69), esc=(.08, .04, .065)) for q in (-1, 1)]
    for q in (-1, 1): rueda(v, (q * .4, -.28, .25), .25, .16, '#C9D4E0', 0); rueda(v, (q * .4, 1.1, .25), .25, .18, '#C9D4E0', 0); ob(caja(.07, .04, .2, .02), k, v, (q * .5, -.55, 1.08)); ob(tubo([(q * .42, -.5, 1.0), (q * .5, -.53, 1.05)], .012), k, v)
    return v
