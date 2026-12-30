import re
from pathlib import Path
p = Path(__file__).with_name('escena.html'); s = p.read_text(encoding='utf-8')
# paleta de voladura: naranja, ámbar, dorado, carbón y metal
a = s.index('const amarillo = M('); b = s.index('function mesh(')
s = s[:a] + '''const amarillo = M(0xffaa00), oro = M(0xffd000, {metalness: 0.85, roughness: 0.22}), cian = M(0xff6a00), azul = M(0x3a3c44, {metalness: 0.6, roughness: 0.3}),
  navy = M(0x1a1a1d), rojo = M(0xff3b00), blanco = M(0xf6f3ee), negro = M(0x141417, {roughness: 0.55}), acero = M(0xc3c8d0, {metalness: 0.95, roughness: 0.25}),
  naranja = M(0xff5500), tierra = M(0x9a6438, {roughness: 0.8, clearcoat: 0}), roca = M(0x57504c, {roughness: 0.85, clearcoat: 0, flatShading: true});
''' + s[b:]
s = s.replace('const T = 360,', 'const T = 440,').replace('DirectionalLight(0x4dc4d3, 2.6)', 'DirectionalLight(0xff7a1a, 3.2)')
s = s.replace('M(0x4de8f5, {emissive: 0x17a9bd, emissiveIntensity: 0.8})', 'M(0xffc21a, {emissive: 0xff7a00, emissiveIntensity: 0.9})')
s = s.replace("M(0x0a1830, {roughness: 0.15})", "M(0x101014, {roughness: 0.15})").replace('M(0x8fd8ee,', 'M(0xffd9a0,').replace('M(0xbfeaf5,', 'M(0xffe2b8,').replace('M(0xdff8ff,', 'M(0xffeccc,')
s = s.replace('const ICONOS = {', '''const ICONOS = {
  gratis() {
    [-1, 1].forEach(s => { const c = mesh(ext(poli([[-0.42, 0], [0.42, 0], [0.42, -1.7], [0, -1.35], [-0.42, -1.7]]), 0.14, 0.04), naranja, s * 0.6, -0.55, -0.35); c.rotation.z = s * 0.32; });
    mesh(ext(estrella(20, 1.85, 1.62), 0.3, 0.08), oro, 0, 0.25);
    mesh(cil(1.45, 1.45, 0.3, 64), M(0x1a1a1d, {roughness: 0.3}), 0, 0.25, 0.18).rotation.x = Math.PI / 2;
    mesh(toro(1.45, 0.11), amarillo, 0, 0.25, 0.34);
    const tex = lienzo(g => { g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#ffd000'; g.font = '900 128px Arial Black, Arial'; g.fillText('GRATIS', 256, 262); g.fillStyle = '#fff'; g.font = '900 70px Arial'; g.fillText('★ ★ ★', 256, 150); g.fillText('★', 256, 385); });
    mesh(new THREE.PlaneGeometry(2.75, 2.75), new THREE.MeshBasicMaterial({map: tex, transparent: true, toneMapped: false}), 0, 0.25, 0.47);
  },
  escudo() {
    const forma = k => { const s = new THREE.Shape(); s.moveTo(0, 1.75 * k); s.quadraticCurveTo(0.8 * k, 1.35 * k, 1.6 * k, 1.3 * k); s.quadraticCurveTo(1.6 * k, -0.9 * k, 0, -1.85 * k); s.quadraticCurveTo(-1.6 * k, -0.9 * k, -1.6 * k, 1.3 * k); s.quadraticCurveTo(-0.8 * k, 1.35 * k, 0, 1.75 * k); return s; };
    mesh(ext(forma(1), 0.35, 0.12), oro); mesh(ext(forma(0.82), 0.2, 0.06), M(0x1a1a1d), 0, 0, 0.25);
    mesh(esf(0.82, 0, Math.PI * 2, 0, Math.PI / 2), amarillo, 0, -0.15, 0.55);
    mesh(cil(1.02, 1.06, 0.13), amarillo, 0, -0.18, 0.62).scale.z = 0.75;
    mesh(toro(0.82, 0.08, Math.PI), amarillo, 0, -0.15, 0.55).rotation.y = Math.PI / 2;
    mesh(esf(0.2), M(0xffffff, {emissive: 0xfff0b0, emissiveIntensity: 1.8}), 0, 0.27, 1.32);
    linea([[-0.55, -0.75, 0.6], [-0.15, -1.1, 0.6], [0.6, -0.5, 0.6]], 0.11, naranja);
  },
  ganancia() {
    [[-1.25, 4], [-0.15, 6]].forEach(([x, n]) => { for (let i = 0; i < n; i++) { mesh(cil(0.55, 0.55, 0.2), oro, x + (i % 2) * 0.05, -1.45 + i * 0.25, 0.2); mesh(toro(0.38, 0.03), amarillo, x, -1.34 + i * 0.25, 0.2).rotation.x = Math.PI / 2; } });
    [[0.85, 1.9], [1.6, 2.8]].forEach(([x, h]) => mesh(caja(0.55, h, 0.55, 0.12), naranja, x, -1.55 + h / 2, -0.3));
    linea([[-1.7, 0.15, 0.7], [-0.6, 0.8, 0.7], [0.25, 0.5, 0.7], [1.4, 1.65, 0.7]], 0.14, amarillo);
    const c = mesh(new THREE.ConeGeometry(0.4, 0.7, 32), amarillo, 1.65, 1.9, 0.7); c.rotation.z = -0.78;
  },''')
a = s.index('window.NOMBRES'); 
s = s.replace("window.NOMBRES = Object.keys(ICONOS);", "window.NOMBRES = ['reloj','alerta','malla','tajo','tunel','vibra','ganancia','regalo','gratis','escudo','casco','chip','perforadora','blast','tools','libro','perfil','momento','monitor'];")
p.write_text(s, encoding='utf-8')
r = Path(__file__).with_name('render.mjs'); t = r.read_text(encoding='utf-8')
a = t.index('const logos = '); b = t.index('for (const [n, f] of lista)')
t = t[:a] + "const lista = (await pag.evaluate('window.NOMBRES')).map(n => [n, null]);\n" + t[b:]
r.write_text(t, encoding='utf-8')
