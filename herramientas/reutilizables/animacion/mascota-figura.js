// El topo oficial como figura de stop motion: cada pose es una pieza; boca y párpados son piezas de reemplazo.
import * as THREE from 'three';
const U = .0044, CX = 870, { max, min, floor, sin } = Math;
// zonas que se mueven a mano: [centro x, centro y, radio, pivote x, pivote y] en píxeles de la imagen
const MANO = { saluda: [330, 560, 330, 400, 830], senala: [240, 540, 300, 330, 800], celebra: [220, 560, 330, 360, 830], baila1: [1350, 560, 300, 1330, 850], baila2: [300, 480, 300, 330, 800], taza: [440, 1000, 260, 480, 1230], cuenta: [250, 1150, 280, 480, 1230], gracias: [760, 1080, 200, 700, 1200], reloj: [740, 1010, 150, 640, 1090] };
const VS = `uniform vec3 uC;uniform vec4 uCab;uniform float uDob,uAire;uniform vec3 uM;uniform vec2 uMp;uniform float uMa,uH;varying vec2 vF;varying vec2 vUv2;
vec2 gira(vec2 p,vec2 c,float a){p-=c;float s=sin(a),k=cos(a);return c+vec2(k*p.x+s*p.y,-s*p.x+k*p.y);}
void main(){vUv2=uv;vec2 p=position.xy;vF=p;vec2 q=p;
 float wm=1.-smoothstep(uM.z*.55,uM.z,distance(p,uM.xy));float wc=1.-smoothstep(uC.z*.72,uC.z*1.35,distance(p,uC.xy));wc*=1.-wm;
 q=mix(q,gira(q,uC.xy+vec2(0.,uC.z*.8),uCab.x),wc);q+=wc*uCab.yz;q=mix(q,gira(q,uMp,uMa),wm);
 float h=clamp((uH-p.y)/1900.,0.,1.2);float pe=exp(-pow((h-.5)/.16,2.));q.x=${CX}.+(q.x-${CX}.)*(1.+uAire*pe);q.y-=uAire*260.*smoothstep(.3,.6,h);q.x+=uDob*h*h*420.;
 vec3 w=vec3((q.x-${CX}.)*${U},(uH-q.y)*${U},0.);gl_Position=projectionMatrix*modelViewMatrix*vec4(w,1.);}`;
const FS = `uniform sampler2D map,uCaraT;uniform vec4 uR;uniform vec2 uTx;uniform float uBoca,uOjos,uHay;uniform vec3 uLuz,uDes;varying vec2 vF;varying vec2 vUv2;
vec4 pieza(vec2 k,float i){k=clamp(k,.003,.997);return texture2D(uCaraT,vec2(k.x,1.-(k.y+i)/3.));}
void main(){vec4 c=texture2D(map,vUv2);if(uHay>.5){vec2 k=(vF-uR.xy)/(uR.zw-uR.xy);if(k.x>0.&&k.x<1.&&k.y>0.&&k.y<1.){vec4 e=pieza(k,0.),b=pieza(k,uBoca>1.5?1.:2.);if(uBoca>.5)c.rgb=mix(c.rgb,b.rgb,b.a);if(uOjos>.5)c.rgb=mix(c.rgb,e.rgb,e.a);}}
 if(c.a<.03)discard;
 float bd=0.,bi=0.;for(int i=1;i<5;i++){float k=float(i)*2.6;bd+=1.-texture2D(map,vUv2+vec2(k,k*.7)*uTx).a;bi+=1.-texture2D(map,vUv2+vec2(-k,k*.7)*uTx).a;}bd=c.a*pow(bd*.25,1.6);bi=c.a*pow(bi*.25,1.6);
 vec3 o=c.rgb*(uLuz+uDes*.55);o+=bd*(vec3(.16,.30,.75)*.42+uDes*.6)+bi*(vec3(.75,.28,.42)*.25+uDes*.4);
 gl_FragColor=vec4(o,c.a);}`;
export async function cargarFigura() {
  const J = await (await fetch('assets/topo/poses.json')).json(), tx = new THREE.TextureLoader();
  const im = f => tx.loadAsync(f).then(t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; });
  await Promise.all(Object.entries(J).map(async ([n, d]) => { d.map = await im(`assets/topo/${n}.png`); if (d.cara) d.tc = await im(`assets/topo/${n}-cara.png`); })); return J;
}
export function crearFigura(J, sombra) {
  const raiz = new THREE.Group(), P = {}, des = new THREE.Vector3(), luz = new THREE.Vector3(1.0, .96, .93);
  for (const [n, d] of Object.entries(J)) {
    const [x0, y0, x1, y1] = d.caja, pie = n.startsWith('caja') ? J.tnt.caja[3] - 10 : y1 - 10, g = new THREE.PlaneGeometry(x1 - x0, y1 - y0, 56, 76), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setXY(i, p.getX(i) + (x0 + x1) / 2, (y0 + y1) / 2 - p.getY(i));
    const nz = d.nariz ?? [700, 750], m = MANO[n] ?? [0, 0, 1, 0, 0], T = d.map.image;
    const u = { map: { value: d.map }, uCaraT: { value: d.tc ?? d.map }, uHay: { value: d.tc ? 1 : 0 }, uR: { value: new THREE.Vector4(...(d.cara ?? [0, 0, 1, 1])) }, uTx: { value: new THREE.Vector2(1 / T.width, 1 / T.height) }, uBoca: { value: 0 }, uOjos: { value: 0 }, uLuz: { value: luz }, uDes: { value: des }, uC: { value: new THREE.Vector3(nz[0], nz[1], n.startsWith('caja') ? 1 : 440) }, uCab: { value: new THREE.Vector4() }, uDob: { value: 0 }, uAire: { value: 0 }, uM: { value: new THREE.Vector3(m[0], m[1], m[2]) }, uMp: { value: new THREE.Vector2(m[3], m[4]) }, uMa: { value: 0 }, uH: { value: pie } };
    const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: u, vertexShader: VS, fragmentShader: FS, transparent: true, depthWrite: true, side: THREE.DoubleSide })); o.frustumCulled = false; o.visible = false; o.renderOrder = n.startsWith('caja') ? 4 : 5;
    // sombra: mismo recorte, sin deformar
    const gs = new THREE.PlaneGeometry((x1 - x0) * U, (y1 - y0) * U); gs.translate(((x0 + x1) / 2 - CX) * U, (pie - (y0 + y1) / 2) * U, 0); const s = new THREE.Mesh(gs, new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false })); s.castShadow = true; s.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: d.map, alphaTest: .5, side: THREE.DoubleSide }); s.visible = false;
    raiz.add(o, s); P[n] = { o, u, s };
  }
  const base = { x: .7, y: 0, z: 0, lado: 0, sent: 0, cab: 0, cx: 0, cy: 0, dob: 0, mano: 0 }, poses = [], risas = [], cajaG = new THREE.Group(); let boca = 0;
  for (const k of ['caja', 'caja2']) cajaG.add(P[k].o, P[k].s); cajaG.position.set(-.5, 0, .02); raiz.add(cajaG); const yo = new THREE.Group(); for (const [k, q] of Object.entries(P)) if (!k.startsWith('caja')) yo.add(q.o, q.s); raiz.add(yo);
  const parp = []; for (let t = 1.55, i = 0; t < 70; i++) { parp.push(t); t += 1.7 + ((i * 7.31) % 1) * 2.3; }
  function pinta(R, t, b, X, L) {
    const n = floor(t * 12 + 1e-4); let i = 0; while (i + 1 < poses.length && poses[i + 1][0] <= t + 1e-4) i++; const [t0, k] = poses[i], q = P[k], a = n - floor(t0 * 12 + 1e-4);
    des.set(0, 0, 0); for (const [g, , c] of L) des.addScaledVector(new THREE.Vector3(c.r, c.g, c.b), max(0, g - .06) * .34);
    for (const [m, w] of Object.entries(P)) if (!m.startsWith('caja')) w.o.visible = w.s.visible = m === k;
    const conCaja = k === 'tnt' || k === 'aprieta', baja = X.tnt > .5; P.caja.o.visible = P.caja.s.visible = !conCaja && !baja; P.caja2.o.visible = P.caja2.s.visible = !conCaja && baja; P.caja.u.uAire.value = 0;
    // golpe de cambio de pieza: se aplasta, se estira y se asienta
    const pop = i && a < 4 ? [.075, -.035, .018, 0][a] : 0, sq = R.sent * .3 + pop; yo.position.set(R.x + (n % 5 === 2 ? .012 : 0), R.y, R.z); yo.scale.set(1 + sq * .55, 1 - sq, 1); yo.rotation.z = R.lado * .55;
    const hab = b > .14, un = q.u, he = (((n >> 1) * 37) % 11 / 11 - .5) * .006;
    un.uCab.value.set(R.cab + (hab ? sin(t * 7.3) * .022 + b * .012 : sin(t * 2.1) * .012) + he, R.cx * 60, R.cy * 60 - (hab ? b * 9 : 0), 0); un.uDob.value = R.dob + sin(t * 1.9) * .025; un.uAire.value = sin(t * 2.6) * .006; un.uMa.value = R.mano + (hab ? sin(t * 6.1) * .05 : sin(t * 2.3) * .02);
    const risa = risas.some(([p, z]) => t >= p && t < z); boca = b > .5 ? 2 : b > .17 ? 1 : 0; if (risa && boca < 1) boca = 2; un.uBoca.value = boca; const pa = parp.some(p => { const e = n - floor(p * 12); return e >= 0 && e < 2; }); un.uOjos.value = risa || (pa && !hab) || (pa && a > 3) ? 1 : 0;
  }
  return { raiz, base, poses, risas, pinta, cajaG, yo };
}
