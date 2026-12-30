<!doctype html>
<html lang="es" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face { font-family:"Montserrat"; src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype"); font-weight:100 900; }
* { margin:0; padding:0; box-sizing:border-box; }
html,body { width:1080px; height:1920px; overflow:hidden; background:#061A3F; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat",sans-serif; color:#FFF;
  background:radial-gradient(1100px 1000px at 50% 40%, #12507c 0%, #092A60 48%, #061A3F 100%); }
.abs { position:absolute; }
.c { left:0; width:1080px; text-align:center; }
#logo { left:330px; top:56px; width:420px; z-index:5; }
.titulo { position:absolute; left:0; width:1080px; top:296px; text-align:center; font-size:72px; font-weight:900; z-index:3; }
.titulo i { font-style:normal; color:#4DC4D3; }
.escena { position:absolute; left:50px; width:980px; top:440px; height:720px; display:flex; flex-direction:column; justify-content:center; z-index:2; }
.panel { background:#0E1726; border-radius:36px; padding:48px 46px; box-shadow:0 30px 70px rgba(0,0,0,.45); }
.panel.claro { background:#F9FAFB; color:#092A60; }
.rotulo { font-size:36px; font-weight:800; color:#4DC4D3; margin-bottom:28px; }
.claro .rotulo { color:#146287; }
.entrada { min-height:230px; border:4px solid #4DC4D3; border-radius:24px; padding:34px; font-size:58px; font-weight:700; line-height:1.28; }
.boton { align-self:flex-end; margin-top:34px; background:#4DC4D3; color:#061A3F; font-size:42px; font-weight:900; padding:24px 52px; border-radius:60px; }
.columna { display:flex; flex-direction:column; }
pre { font-family:Consolas,"Courier New",monospace; white-space:pre; line-height:1.55; }
pre .l { display:block; }
pre b { color:#4DC4D3; font-weight:700; }
.claro pre b { color:#1d4ed8; }
pre u { text-decoration:none; color:#ff9a9a; }
.claro pre u { color:#b42318; }
table { width:100%; border-collapse:collapse; margin-top:40px; font-variant-numeric:tabular-nums; }
th { font-size:32px; color:#4DC4D3; font-weight:800; text-align:left; padding:14px 18px; }
.claro th { color:#146287; }
td { font-size:56px; font-weight:800; padding:22px 18px; background:#1b2a42; }
.claro td { background:#dff3f6; font-size:42px; }
.cifra { text-align:center; }
.cifra strong { display:block; font-size:150px; font-weight:900; line-height:1.05; font-variant-numeric:tabular-nums; }
.cifra em { display:block; font-style:normal; font-size:46px; font-weight:800; color:#4DC4D3; }
#c2 strong { font-size:112px; }
.sello { align-self:center; margin-top:40px; background:#4DC4D3; color:#061A3F; font-size:52px; font-weight:900; padding:24px 56px; border-radius:60px; }
#foco { left:40px; top:1270px; width:360px; height:360px; border-radius:50%; overflow:hidden; border:10px solid #4DC4D3; z-index:3; box-shadow:0 20px 50px rgba(0,0,0,.55); }
#cara { width:100%; height:100%; object-fit:cover; }
#nombre { left:20px; top:1654px; width:400px; text-align:center; z-index:4; font-size:34px; font-weight:900; }
.globo { position:absolute; left:440px; width:610px; top:1240px; height:420px; display:flex; align-items:center; z-index:4; }
.globo div { position:relative; width:100%; background:#F9FAFB; color:#092A60; border-radius:50px; padding:40px 38px; font-size:60px; font-weight:900; line-height:1.2; box-shadow:0 24px 50px rgba(0,0,0,.45); }
.globo div::after { content:""; position:absolute; left:-44px; top:50%; margin-top:-6px; border-style:solid; border-width:6px 52px 46px 0; border-color:transparent #F9FAFB transparent transparent; }
#intro, #cierre { position:absolute; inset:0; z-index:10; background:radial-gradient(1000px 1000px at 50% 60%, #146287 0%, #092A60 50%, #061A3F 100%); }
#intro img.lg, #cierre img.lg { position:absolute; left:270px; top:100px; width:540px; }
.foto { position:absolute; left:300px; width:480px; height:480px; border-radius:50%; object-fit:cover; object-position:50% 20%; border:12px solid #4DC4D3; background:#fff; }
#firma { position:absolute; left:340px; top:1600px; width:400px; }
.escena { display:none; }
#tarjeta { position:absolute; left:20px; top:430px; width:1040px; height:700px; border-radius:32px; overflow:hidden; z-index:2; background:#111; box-shadow:0 30px 70px rgba(0,0,0,.5), 0 0 0 4px #4DC4D3; }
.camara { position:absolute; left:0; top:0; width:1080px; height:608px; transform-origin:0 0; }
.camara img { position:absolute; left:0; top:0; width:1080px; height:608px; }
.res { position:absolute; border:2px solid #4DC4D3; border-radius:5px; background:rgba(77,196,211,.14); box-shadow:0 0 12px rgba(77,196,211,.9); }
.dato { position:absolute; left:80px; width:920px; top:925px; height:180px; z-index:4; border-radius:30px; background:#092A60; border:4px solid #4DC4D3; display:flex; flex-direction:column; align-items:center; justify-content:center; box-shadow:0 20px 50px rgba(0,0,0,.6); }
.dato strong { font-size:84px; font-weight:900; line-height:1; }
.dato em { font-style:normal; font-size:34px; font-weight:800; color:#4DC4D3; margin-top:10px; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1080" data-height="1920">
  <img id="logo" class="abs" src="assets/ciip.png" alt="CIIP LATAM" />

  <div class="titulo" id="t0">Pregunta <i>en español</i></div>
  <div class="titulo" id="t1">El agente <i>consulta</i></div>
  <div class="titulo" id="t2">Responde <i>con cifras</i></div>
  <div class="titulo" id="t3">Ahora, <i>compruébalo</i></div>
  <div class="titulo" id="t4">¡<i>Coincide</i>!</div>

  <div id="tarjeta">
    <div class="camara" id="k0"><img id="img0" src="assets/pregunta.png" alt="" /></div>
    <div class="camara" id="k1"><img id="img1" src="assets/respuesta.png" alt="" /></div>
    <div class="camara" id="k2"><img id="img2" src="assets/consulta.png" alt="" /></div>
    <div class="camara" id="k3"><img id="img3" src="assets/editor.png" alt="" /></div>
    <div class="camara" id="k4"><img id="img4" src="assets/resultado.png" alt="" /></div>
  </div>
  <div class="dato" id="d1"><strong>2.802</strong><em>VENTAS REGISTRADAS</em></div>
  <div class="dato" id="d2"><strong>$291.822,97</strong><em>TOTAL EN DÓLARES</em></div>
  <div class="dato" id="d3"><strong>✓ Coincide</strong><em>GUAYAQUIL · $5.817,73</em></div>

  <div id="foco" class="abs"><video id="cara" src="assets/cara.mp4" muted playsinline data-start="0" data-duration="__TOTAL__" data-track-index="0"></video></div>
  <div id="nombre" class="abs">Luis Alfredo Vidal</div>
  <div id="globos"></div>

  <div id="intro">
    <img class="lg" src="assets/ciip.png" alt="CIIP LATAM" />
    <div class="abs c" style="top:440px;font-size:124px;font-weight:900;line-height:1.05">AGENTE IA<br><span style="color:#4DC4D3">EN VIVO</span></div>
    <img class="foto" style="top:820px" src="assets/docente.png" alt="Docente" />
    <div class="abs c" style="top:1370px;font-size:54px;font-weight:900">Luis Alfredo Vidal</div>
    <div class="abs c" style="top:1455px;font-size:38px;font-weight:700;color:#4DC4D3">Taller gratuito</div>
  </div>

  <div id="cierre">
    <img class="lg" src="assets/ciip.png" alt="CIIP LATAM" />
    <div class="abs c z" style="top:560px;font-size:96px;font-weight:900;line-height:1.18">No te pierdas<br>el <span style="color:#4DC4D3">próximo taller</span></div>
    <div class="abs c z" style="top:1020px;font-size:60px;font-weight:800">cgbacademy.com</div>
    <img id="firma" class="z" src="assets/cgb.png" alt="CGB Academy" />
  </div>

  <audio id="mezcla" src="assets/mezcla.wav" data-start="0" data-duration="__TOTAL__" data-track-index="1" data-volume="1"></audio>
</div>
<script>
const D = __DATOS__;
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const $ = (s) => document.querySelector(s);
const t = D.t;
const entra = (sel, at, desde = { scale: 0.7, y: 40 }, dur = 0.35) => {
  tl.set(sel, { autoAlpha: 0 }, 0);
  tl.fromTo(sel, { autoAlpha: 0, ...desde }, { autoAlpha: 1, scale: 1, x: 0, y: 0, duration: dur, ease: "back.out(1.7)", immediateRender: false }, at);
};

// Intro breve: el docente ya está hablando debajo
tl.to("#intro", { yPercent: -101, duration: 0.3, ease: "power3.in" }, 1.25);
tl.from("#intro .foto", { scale: 0.85, duration: 0.5, ease: "back.out(2)" }, 0);

// Capturas originales: acercamiento a lo que se explica
const E = D.escenas;
D.escenas.forEach((i0, i) => {
  const i1 = E[i + 1] ?? D.cierre;
  tl.set("#t" + i, { autoAlpha: 0 }, 0);
  tl.fromTo("#t" + i, { autoAlpha: 0, x: 500 }, { autoAlpha: 1, x: 0, duration: 0.32, ease: "power4.out", immediateRender: false }, i ? i0 : 1.0);
  tl.set("#t" + i, { autoAlpha: 0 }, i1);
  tl.fromTo("#foco", { scale: 1.1 }, { scale: 1, duration: 0.4, ease: "power2.out", immediateRender: false }, i0);
  if (i) tl.fromTo("#tarjeta", { x: 1100 }, { x: 0, duration: 0.32, ease: "power4.out", immediateRender: false }, i0);
});
// pantalla: [desde, hasta]
[[0, E[1]], [E[1], E[3]], [E[3], t.pegar], [t.pegar, E[4]], [E[4], D.total]].forEach(([a, b], i) => {
  tl.set("#k" + i, { autoAlpha: 0 }, 0);
  tl.set("#k" + i, { autoAlpha: 1 }, a);
  tl.set("#k" + i, { autoAlpha: 0 }, b);
});
const vista = (cx, cy, w) => {
  const s = 1040 / w, alto = 700 / s;
  const x = Math.min(Math.max(cx, w / 2), 1080 - w / 2);
  const y = Math.min(Math.max(cy, 40 + alto / 2), 565 - alto / 2);
  return { x: 520 - x * s, y: 350 - y * s, scale: s };
};
const mueve = (i, at, dur, ...v) => dur ? tl.to("#k" + i, { ...vista(...v), duration: dur, ease: "power2.inOut" }, at) : tl.set("#k" + i, vista(...v), at);
mueve(0, 0, 0, 380, 270, 640); mueve(0, t.escribir, 1.6, 330, 230, 470);
mueve(1, 0, 0, 290, 320, 500); mueve(1, E[1] + 0.3, 2.6, 280, 320, 400);
mueve(1, E[2], 0.5, 390, 362, 580); mueve(1, t.ventas, 0.5, 330, 362, 450); mueve(1, t.dolares, 0.7, 470, 362, 450);
mueve(2, 0, 0, 380, 390, 620); mueve(2, E[3] + 0.3, 1.2, 320, 405, 440);
mueve(3, 0, 0, 560, 230, 700); mueve(3, t.pegar + 0.2, 1.2, 540, 160, 580);
mueve(4, 0, 0, 470, 270, 660); mueve(4, t.coincide, 0.9, 380, 300, 390);
[[0, t.escribir, E[1], 123, 198, 318, 23], [1, t.sql, E[2], 114, 280, 268, 62],
 [1, t.ventas, t.dolares, 210, 367, 190, 19], [1, t.dolares, E[3], 340, 367, 250, 19],
 [2, E[3] + 0.8, t.pegar, 114, 368, 412, 80], [3, t.pegar + 0.6, E[4], 263, 46, 552, 112],
 [4, t.sale, D.total, 262, 309, 165, 24]].forEach(([k, a, b, x, y, w, alto]) => {
  const r = document.createElement("div");
  r.className = "res";
  Object.assign(r.style, { left: x + "px", top: y + "px", width: w + "px", height: alto + "px" });
  $("#k" + k).appendChild(r);
  tl.set(r, { autoAlpha: 0 }, 0);
  tl.fromTo(r, { autoAlpha: 0, scale: 1.25 }, { autoAlpha: 1, scale: 1, duration: 0.3, immediateRender: false }, a);
  tl.set(r, { autoAlpha: 0 }, b);
});
[["#d1", t.ventas, t.dolares], ["#d2", t.dolares, E[3]], ["#d3", t.coincide, D.cierre]].forEach(([e, a, b]) => {
  entra(e, a);
  tl.set(e, { autoAlpha: 0 }, b);
});

// Globo: golpes cortos de lo que dice el docente
D.frases.forEach((f, i) => {
  const g = document.createElement("div");
  g.className = "globo";
  g.innerHTML = "<div>" + f.x + "</div>";
  $("#globos").appendChild(g);
  const fin = D.frases[i + 1] ? D.frases[i + 1].a : D.cierre;
  tl.set(g, { autoAlpha: 0 }, 0);
  const at = Math.max(f.a, 1.45);
  if (at < fin - 0.2) tl.fromTo(g, { autoAlpha: 0, scale: 0.75, transformOrigin: "0% 50%" }, { autoAlpha: 1, scale: 1, duration: 0.18, ease: "back.out(2.2)", immediateRender: false }, at);
  tl.set(g, { autoAlpha: 0 }, fin - 0.001);
});
tl.set("#nombre", { autoAlpha: 0 }, 6);

// Cierre
tl.set("#cierre", { autoAlpha: 0 }, 0);
tl.fromTo("#cierre", { autoAlpha: 0, yPercent: 101 }, { autoAlpha: 1, yPercent: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, D.cierre - 0.05);
tl.fromTo("#cierre .z", { y: 70, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, stagger: 0.12, ease: "back.out(1.6)", immediateRender: false }, D.cierre + 0.2);
tl.set({}, {}, D.total);
window.__timelines["main"] = tl;
</script>
</body>
</html>
