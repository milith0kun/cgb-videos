// Robot 3D propio del taller. Todo es función del tiempo: draw(t) usa el estado R que anima GSAP.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const K = 256; // px por unidad en z = 0
const NAVY = 0x092a60, CIAN = 0x4dc4d3, ACERO = 0x146287;

// Superelipsoide con normales analíticas (sin costura)
function sup(a, b, c, p, seg = 72) {
  const g = new THREE.SphereGeometry(1, seg, Math.round(seg * 0.7));
  const P = g.attributes.position, N = g.attributes.normal;
  for (let i = 0; i < P.count; i++) {
    const d = [P.getX(i), P.getY(i), P.getZ(i)], s = [a, b, c];
    const r = Math.pow(d.reduce((m, v, k) => m + Math.pow(Math.abs(v / s[k]), p), 0), -1 / p);
    const q = d.map(v => v * r);
    P.setXYZ(i, ...q);
    const n = q.map((v, k) => Math.sign(v) * Math.pow(Math.abs(v / s[k]), p - 1) / s[k]);
    const l = Math.hypot(...n) || 1;
    N.setXYZ(i, n[0] / l, n[1] / l, n[2] / l);
  }
  return g;
}
const supZ = (x, y, a, b, c, p) => c * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(x / a), p) - Math.pow(Math.abs(y / b), p)), 1 / p);

function radial(stops) {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const x = c.getContext('2d'), g = x.createRadialGradient(128, 128, 0, 128, 128, 128);
  stops.forEach(([o, col]) => g.addColorStop(o, col));
  x.fillStyle = g; x.fillRect(0, 0, 256, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

export function crear(canvas) {
  const ren = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true });
  ren.setPixelRatio(1); ren.setSize(1080, 1920, false);
  ren.toneMapping = THREE.ACESFilmicToneMapping; ren.toneMappingExposure = 1.05;
  const sc = new THREE.Scene();
  const D = 14, cam = new THREE.PerspectiveCamera(2 * Math.atan(1920 / K / 2 / D) * 180 / Math.PI, 1080 / 1920, .1, 60);
  cam.position.z = D;
  const pm = new THREE.PMREMGenerator(ren);
  sc.environment = pm.fromScene(new RoomEnvironment(), .04).texture; sc.environmentIntensity = .5;
  const key = new THREE.DirectionalLight(0xffffff, 1.9); key.position.set(-4, 6, 8); sc.add(key);
  const rim = new THREE.DirectionalLight(CIAN, 2.4); rim.position.set(6, 2, -4); sc.add(rim);
  const rim2 = new THREE.DirectionalLight(0x7fb6ff, 1.6); rim2.position.set(-6, 0, -5); sc.add(rim2);

  const blanco = new THREE.MeshPhysicalMaterial({ color: 0xeef3f8, roughness: .32, clearcoat: .8, clearcoatRoughness: .18 });
  const oscuro = new THREE.MeshPhysicalMaterial({ color: 0x0c1f45, roughness: .45, clearcoat: .4 });
  const pantalla = new THREE.MeshPhysicalMaterial({ color: 0x04102b, roughness: .22, clearcoat: 1, clearcoatRoughness: .08, envMapIntensity: .55 });
  const acero = new THREE.MeshPhysicalMaterial({ color: ACERO, roughness: .35, clearcoat: .7 });
  const luz = new THREE.MeshBasicMaterial({ color: 0x5fe3f2, toneMapped: false });
  const M = (g, m, p) => { const o = new THREE.Mesh(g, m); if (p) o.position.set(...p); return o; };
  const halo = (tam, op = .6) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloT, transparent: true, depthWrite: false, opacity: op, blending: THREE.AdditiveBlending, toneMapped: false })); s.scale.set(tam, tam, 1); return s; };
  const haloT = radial([[0, 'rgba(95,227,242,.9)'], [.3, 'rgba(77,196,211,.35)'], [1, 'rgba(77,196,211,0)']]);

  // sombra
  const sombra = M(new THREE.PlaneGeometry(3.6, .8), new THREE.MeshBasicMaterial({ map: radial([[0, 'rgba(3,14,40,.75)'], [.5, 'rgba(3,14,40,.3)'], [1, 'rgba(3,14,40,0)']]), transparent: true, depthWrite: false, toneMapped: false }));
  sc.add(sombra);

  const bot = new THREE.Group(); sc.add(bot);
  // cuerpo
  const cuerpo = new THREE.Group(); cuerpo.position.y = -1.15; bot.add(cuerpo);
  cuerpo.add(M(sup(.86, .82, .68, 2.7), blanco));
  const cinto = M(new THREE.TorusGeometry(.62, .06, 20, 80), oscuro, [0, -.62, 0]); cinto.rotation.x = Math.PI / 2; cinto.scale.y = .82; cuerpo.add(cinto);
  const base = M(sup(.52, .22, .44, 2.2), oscuro, [0, -.8, 0]); cuerpo.add(base);
  const aro = M(new THREE.TorusGeometry(.2, .035, 16, 60), luz, [0, .12, .685]); cuerpo.add(aro);
  const nucleo = M(new THREE.CircleGeometry(.12, 40), luz, [0, .12, .69]); cuerpo.add(nucleo);
  const hNucleo = halo(1.1, .5); hNucleo.position.set(0, .12, .75); cuerpo.add(hNucleo);
  const jet = halo(1.5, .55); jet.scale.set(1.5, .8, 1); jet.position.set(0, -1.05, 0); cuerpo.add(jet);
  bot.add(M(new THREE.CylinderGeometry(.26, .32, .3, 40), oscuro, [0, -.35, 0]));
  // cabeza
  const cab = new THREE.Group(); cab.position.y = .52; bot.add(cab);
  cab.add(M(sup(1.22, .92, .92, 3.1, 96), blanco));
  const FC = [.98, .66, .3, 3.4];
  const cara = new THREE.Group(); cara.position.z = .68; cab.add(cara);
  cara.add(M(sup(...FC, 96), pantalla));
  for (const s of [-1, 1]) {
    const o = M(new THREE.CylinderGeometry(.3, .34, .2, 48), acero, [s * 1.24, 0, 0]); o.rotation.z = Math.PI / 2; cab.add(o);
    const l = M(new THREE.TorusGeometry(.19, .035, 14, 48), luz, [s * 1.35, 0, 0]); l.rotation.y = Math.PI / 2; cab.add(l);
  }
  const ant = new THREE.Group(); ant.position.y = .88; cab.add(ant);
  ant.add(M(new THREE.CylinderGeometry(.035, .05, .42, 20), oscuro, [0, .2, 0]));
  ant.add(M(new THREE.SphereGeometry(.13, 32, 24), luz, [0, .48, 0]));
  const hAnt = halo(.9, .6); hAnt.position.set(0, .48, .1); ant.add(hAnt);
  // ojos y boca
  const ojos = [-1, 1].map(s => {
    const g = new THREE.Group();
    const ab = M(sup(.15, .235, .03, 2.4, 40), luz); const fe = M(new THREE.TorusGeometry(.17, .052, 16, 40, Math.PI), luz);
    [[1, 0], [-1, 0]].forEach(([k]) => { const p = M(new THREE.SphereGeometry(.052, 16, 12), luz, [k * .17, 0, 0]); fe.add(p); });
    const h = halo(.95, .5); h.position.z = .05; g.add(ab, fe, h); cara.add(g); return { g, ab, fe, s };
  });
  const boca = M(new THREE.TorusGeometry(.15, .034, 14, 40, Math.PI), luz); boca.rotation.z = Math.PI; cara.add(boca);
  const bocaA = M(sup(.12, .1, .03, 2.2, 32), luz); cara.add(bocaA);
  // brazos
  const brazos = [-1, 1].map(s => {
    const h = new THREE.Group(); h.position.set(s * .9, -.78, 0); bot.add(h);
    h.add(M(new THREE.SphereGeometry(.21, 32, 24), oscuro));
    const su = new THREE.Group(); h.add(su);
    su.add(M(new THREE.CapsuleGeometry(.15, .34, 12, 28), blanco, [0, -.32, 0]));
    const codo = new THREE.Group(); codo.position.y = -.62; su.add(codo);
    codo.add(M(new THREE.SphereGeometry(.15, 28, 20), oscuro));
    codo.add(M(new THREE.CapsuleGeometry(.16, .26, 12, 28), blanco, [0, -.3, 0]));
    const puno = M(new THREE.TorusGeometry(.15, .03, 12, 40), luz, [0, -.5, 0]); puno.rotation.x = Math.PI / 2; codo.add(puno);
    const mano = new THREE.Group(); mano.position.y = -.62; codo.add(mano);
    mano.add(M(sup(.17, .17, .13, 2.4, 40), oscuro));
    [-.1, 0, .1].forEach(x => mano.add(M(new THREE.CapsuleGeometry(.05, .12, 8, 16), oscuro, [x, -.2, 0])));
    const pul = M(new THREE.CapsuleGeometry(.05, .1, 8, 16), oscuro, [-s * .19, -.04, .02]); pul.rotation.z = -s * .9; mano.add(pul);
    return { s, h, su, codo, mano };
  });

  // regalo
  const reg = new THREE.Group(); sc.add(reg);
  const cajaM = new THREE.MeshPhysicalMaterial({ color: 0x1b8fb8, roughness: .3, clearcoat: .8 });
  const box = (w, h, d, m, p) => M(new THREE.BoxGeometry(w, h, d), m, p);
  reg.add(box(1.7, 1.25, 1.7, cajaM, [0, 0, 0]), box(.34, 1.27, 1.73, blanco, [0, 0, 0]), box(1.73, 1.27, .34, blanco, [0, 0, 0]));
  reg.add(box(1.5, .02, 1.5, new THREE.MeshBasicMaterial({ color: 0xc9f6fb, toneMapped: false }), [0, .64, 0]));
  const tapa = new THREE.Group(); tapa.position.y = .78; reg.add(tapa);
  tapa.add(box(1.9, .34, 1.9, cajaM, [0, 0, 0]), box(.36, .36, 1.93, blanco, [0, 0, 0]), box(1.93, .36, .36, blanco, [0, 0, 0]));
  const lazo = new THREE.Group(); tapa.add(lazo);
  for (const s of [-1, 1]) { const l = M(new THREE.TorusGeometry(.3, .09, 18, 48), blanco, [s * .3, .4, 0]); l.scale.set(1.15, .8, 1.5); l.rotation.z = s * .45; lazo.add(l); }
  tapa.add(M(new THREE.SphereGeometry(.16, 28, 20), blanco, [0, .28, 0]));

  // piso de puntos que ondula
  const nx = 46, nz = 34, pos = new Float32Array(nx * nz * 3), piso = new THREE.BufferGeometry();
  piso.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const pisoM = new THREE.PointsMaterial({ map: radial([[0, '#fff'], [.6, '#fff'], [.75, 'rgba(255,255,255,0)'], [1, 'rgba(255,255,255,0)']]), color: CIAN, size: .07, transparent: true, depthWrite: false, toneMapped: false });
  const puntos = new THREE.Points(piso, pisoM); puntos.frustumCulled = false; puntos.renderOrder = -2; sc.add(puntos);

  // estado animable (x, y en px del lienzo)
  const R = { x: 540, y: 1200, s: 1, rx: 0, ry: 0, rz: 0, hx: 0, hy: 0, hz: 0, aL: .25, aR: .25, cL: .3, cR: .3, fL: 0, fR: 0, ojo: 1, feliz: 0, mx: 0, my: 0, boca: 0, flota: 1, vis: 1, piso: 1, pisoCol: 0, sombra: 1, nuc: 1 };
  const G = { x: 540, y: 1300, s: 0, ry: .5, rx: .28, tapa: 0, vis: 0 };
  const parpadeos = [.9, 2.7, 4.6, 7.1, 10.4, 12.2, 14.3, 16.7, 19.4, 21.1, 24.4, 25.8, 27.6, 32.6, 34.1];
  const cA = new THREE.Color(CIAN), cB = new THREE.Color(ACERO);

  function draw(t) {
    const fl = Math.sin(t * 2.4) * .06 * R.flota;
    bot.visible = R.vis > .01 && R.s > .01;
    bot.position.set((R.x - 540) / K, (960 - R.y) / K + fl * R.s, 0);
    bot.scale.setScalar(Math.max(.001, R.s));
    bot.rotation.set(R.rx, R.ry, R.rz + Math.sin(t * 1.7) * .015 * R.flota);
    cab.rotation.set(R.hx + Math.sin(t * 1.9) * .025 * R.flota, R.hy + Math.sin(t * 1.3) * .04 * R.flota, R.hz);
    ant.rotation.z = -R.rz * .8 + Math.sin(t * 5) * .06 * R.flota;
    let pa = 1; for (const b of parpadeos) { const d = Math.abs(t - b); if (d < .09) pa = Math.min(pa, .08 + .92 * d / .09); }
    for (const o of ojos) {
      const x = o.s * .4 + R.mx * .1, y = .1 + R.my * .08;
      o.g.position.set(x, y, supZ(x, y, ...FC) + .004);
      o.ab.visible = R.feliz < .5; o.fe.visible = !o.ab.visible;
      o.ab.scale.set(1, Math.max(.06, R.ojo * pa), 1);
      o.fe.position.y = -.06; 
    }
    const by = -.27 + R.my * .08, bx = R.mx * .1;
    boca.position.set(bx, by + .05, supZ(bx, by, ...FC) + .004); bocaA.position.set(bx, by, supZ(bx, by, ...FC) + .004);
    const hab = R.boca * (.45 + .55 * Math.abs(Math.sin(t * 17)));
    boca.visible = R.boca < .1; bocaA.visible = !boca.visible; bocaA.scale.set(1, .25 + hab, 1);
    for (const b of brazos) {
      const a = b.s < 0 ? R.aL : R.aR, c = b.s < 0 ? R.cL : R.cR, f = b.s < 0 ? R.fL : R.fR;
      b.h.rotation.x = -f; b.su.rotation.z = b.s * a; b.codo.rotation.z = b.s * c;
    }
    const nu = R.nuc * (.85 + .15 * Math.sin(t * 6)); hNucleo.scale.set(1.1 * nu, 1.1 * nu, 1);
    sombra.visible = bot.visible && R.sombra > .01; sombra.material.opacity = R.sombra;
    sombra.position.set(bot.position.x, (960 - R.y) / K - 2.55 * R.s, -.5); sombra.scale.setScalar(R.s * (1 - fl * 1.5));
    reg.visible = G.vis > .5 && G.s > .01;
    reg.position.set((G.x - 540) / K, (960 - G.y) / K, .6); reg.scale.setScalar(Math.max(.001, G.s)); reg.rotation.set(G.rx, G.ry, 0);
    lazo.rotation.y = -G.ry; tapa.position.set(G.tapa * 1.9, .78 + G.tapa * 1.7, 0); tapa.rotation.set(-G.tapa * .6, 0, -G.tapa * 1.5);
    puntos.visible = R.piso > .01; pisoM.opacity = R.piso * .75; pisoM.color.lerpColors(cA, cB, R.pisoCol);
    if (puntos.visible) {
      let i = 0;
      for (let z = 0; z < nz; z++) for (let x = 0; x < nx; x++) {
        const X = (x - (nx - 1) / 2) * .42, Z = -.9 - ((z * .55 - t * .9 % .55 + .55));
        pos[i++] = X; pos[i++] = -3.15 + Math.sin(X * .9 + t * 1.8) * .16 + Math.cos((z - Math.floor(t * .9 / .55)) * .5 + t * 1.2) * .14 + Math.max(0, -Z - 3) * .02; pos[i++] = Z;
      }
      piso.attributes.position.needsUpdate = true;
    }
    ren.render(sc, cam);
  }
  return { R, G, draw };
}
