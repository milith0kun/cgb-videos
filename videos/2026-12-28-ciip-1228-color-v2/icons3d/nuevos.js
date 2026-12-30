const rojo = M(0xd94343, 0.2, 0.35), verde = M(0x2e9e6b, 0.2, 0.4), crema = M(0xfff4e0, 0.05, 0.5), piel = M(0xffc93c, 0.3, 0.3), cafe = M(0x6b3a22, 0.1, 0.5);
const cal = mes => () => {
  mesh(caja(3.1, 3.0, 0.4, 0.25), blanco); mesh(caja(3.1, 0.8, 0.5, 0.2), rojo, 0, 1.15, 0.02);
  [-0.8, 0.8].forEach(x => mesh(toro(0.25, 0.09), acero, x, 1.6, 0.1));
  rotulo(mes, 190, '#1a213f', 2.8, 2.8, 0, -0.35, 0.23);
};
Object.assign(ICONOS, {
  regalo() {
    mesh(caja(2.6, 2.0, 2.2, 0.15), rojo, 0, -0.4); mesh(caja(2.85, 0.55, 2.45, 0.12), rojo, 0, 0.85);
    mesh(caja(0.45, 2.65, 2.5, 0.05), piel, 0, -0.08);
    [-0.45, 0.45].forEach(x => { const t = mesh(toro(0.42, 0.15), piel, x, 1.45, 0); t.rotation.z = x > 0 ? -0.5 : 0.5; t.scale.y = 0.75; });
  },
  tarjeta() {
    mesh(caja(3.6, 2.3, 0.22, 0.2), azul); mesh(caja(3.62, 0.45, 0.24, 0.02), oscuro, 0, 0.55);
    mesh(caja(0.6, 0.45, 0.1, 0.08), piel, -1.15, -0.15, 0.12);
    rotulo('•••• 5000', 76, '#ffffff', 3.2, 3.2, 0, -0.72, 0.13);
  },
  calendario_dic: cal('DIC'), calendario_ene: cal('ENE'),
  polo() {
    mesh(ext(poli([[-0.55, 1.5], [-1.9, 0.9], [-1.4, -0.05], [-0.95, 0.15], [-0.95, -1.6], [0.95, -1.6], [0.95, 0.15], [1.4, -0.05], [1.9, 0.9], [0.55, 1.5], [0, 0.95]]), 0.5, 0.12), cian);
    mesh(toro(0.55, 0.12, Math.PI), blanco, 0, 1.45, 0.25).rotation.z = Math.PI;
  },
  taza() {
    mesh(cil(1.15, 1.0, 2.2), rojo, 0, -0.3); mesh(cil(1.02, 1.02, 0.08), cafe, 0, 0.82);
    mesh(toro(0.65, 0.18), rojo, 1.3, -0.25);
    [-0.45, 0.25].forEach((x, i) => mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[x, 1.1, 0], [x + 0.25, 1.5, 0], [x, 1.9, 0]].map(p => new THREE.Vector3(...p))), 30, 0.1, 12), blanco));
  },
  estrella() {
    const pts = Array.from({length: 16}, (_, i) => { const t = i * Math.PI / 8, q = i % 2 ? 0.75 : 1.9; return [Math.sin(t) * q, Math.cos(t) * q]; });
    const e = mesh(ext(poli(pts), 0.4, 0.12), piel); anima = f => e.rotation.z = f * 0.5;
  },
  huevo() {
    const s = new THREE.Shape(); s.absellipse(0, 0, 1.9, 1.5, 0, Math.PI * 2);
    mesh(ext(s, 0.2, 0.18), blanco);
    const y = mesh(esf(0.75), M(0xffb21f, 0.1, 0.25), 0.15, 0.05, 0.3); y.scale.z = 0.7;
  },
  bolsa() {
    mesh(caja(2.6, 2.6, 1.2, 0.2), cian, 0, -0.4); mesh(toro(0.75, 0.14, Math.PI), navy, 0, 0.9, 0.4);
    rotulo('S/', 220, '#1a213f', 2.4, 2.4, 0, -0.45, 0.62);
  },
  billetes() {
    [[0, -0.7, -0.12], [0.15, -0.1, 0.08], [-0.05, 0.5, -0.03]].forEach(([x, y, a], i) => { const g = grupo(x, y, i * 0.28); g.rotation.z = a; mesh(caja(3.5, 1.7, 0.18, 0.08), verde, 0, 0, 0, g); mesh(toro(0.45, 0.08), crema, 0, 0, 0.12, g); rotulo('S/', 150, '#ffffff', 1.6, 1.6, 0, 0, 0.13, g); });
  },
  moneda() {
    mesh(cil(1.75, 1.75, 0.45), piel).rotation.x = Math.PI / 2; mesh(toro(1.45, 0.11), crema, 0, 0, 0.25);
    rotulo('S/', 250, '#8a5a00', 2.6, 2.6, 0, 0, 0.3);
  },
  alerta() {
    mesh(ext(poli([[0, 1.8], [-2, -1.5], [2, -1.5]]), 0.5, 0.2), piel);
    mesh(caja(0.36, 1.35, 0.2, 0.15), navy, 0, 0.15, 0.48); mesh(esf(0.24), navy, 0, -0.95, 0.48);
  },
  libreta() {
    mesh(caja(2.7, 3.3, 0.35, 0.15), navy); mesh(caja(2.35, 2.95, 0.2, 0.05), blanco, 0.05, 0, 0.15);
    [0.9, 0.2, -0.5].forEach(y => { mesh(caja(1.3, 0.16, 0.08, 0.04), azul, 0.3, y, 0.28); mesh(esf(0.14), verde, -0.75, y, 0.28); });
  },
  barras() {
    mesh(caja(3.4, 0.25, 1.0, 0.08), navy, 0, -1.6);
    [1.0, 1.8, 2.8].forEach((h, i) => mesh(caja(0.75, h, 0.75, 0.12), [azul, cian, verde][i], -1.05 + i * 1.05, -1.5 + h / 2));
  },
  birrete() {
    mesh(cil(0.95, 1.05, 0.95), navy, 0, -0.35);
    const t = mesh(caja(3.2, 0.22, 3.2, 0.06), navy2, 0, 0.3); t.rotation.y = Math.PI / 4; t.rotation.x = 0.0;
    mesh(cil(0.06, 0.06, 1.2), piel, 1.6, -0.2); mesh(cil(0.12, 0.26, 0.5), piel, 1.6, -0.95); mesh(esf(0.16), piel, 0, 0.45);
  }
});
for (const k of ['camion', 'servidor', 'rayo', 'ventilador', 'catodos', 'cu', 'roca', 'chip', 'casco', 'engranaje']) delete ICONOS[k];
