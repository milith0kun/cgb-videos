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
  background:radial-gradient(1100px 900px at 75% 30%, #0f4a78 0%, #092A60 45%, #061A3F 100%); }
.abs { position:absolute; }
.c { left:0; width:1080px; text-align:center; }
#logo { left:330px; top:44px; width:420px; z-index:5; }
.titulo { left:40px; width:1000px; top:254px; text-align:center; z-index:4; }
.titulo b { display:block; font-size:30px; font-weight:800; letter-spacing:8px; color:#4DC4D3; margin-bottom:8px; }
.titulo span { display:block; font-size:66px; line-height:1.08; font-weight:900; }
#tarjeta { left:20px; top:468px; width:1040px; height:700px; border-radius:32px; overflow:hidden; z-index:2; background:#111;
  box-shadow:0 30px 70px rgba(0,0,0,.5), 0 0 0 4px #4DC4D3; }
#camara { position:absolute; left:0; top:0; width:1080px; height:608px; transform-origin:0 0; }
#pantalla { position:absolute; left:0; top:0; width:1080px; height:608px; }
.res { position:absolute; border:2.5px solid #4DC4D3; border-radius:5px; background:rgba(77,196,211,.16); box-shadow:0 0 14px rgba(77,196,211,.9); }
.dato { position:absolute; z-index:4; left:80px; width:920px; top:956px; height:180px; border-radius:30px; background:#092A60; border:4px solid #4DC4D3;
  display:flex; flex-direction:column; align-items:center; justify-content:center; box-shadow:0 20px 50px rgba(0,0,0,.6); }
.dato strong { font-size:80px; font-weight:900; line-height:1; font-variant-numeric:tabular-nums; }
.dato em { font-style:normal; font-size:34px; font-weight:800; color:#4DC4D3; margin-top:10px; }
#foco { left:34px; top:1300px; width:356px; height:356px; border-radius:50%; overflow:hidden; border:10px solid #4DC4D3; z-index:3; box-shadow:0 20px 50px rgba(0,0,0,.55); background:#092A60; }
#cara { width:100%; height:100%; object-fit:cover; }
#nombre { left:24px; top:1676px; width:376px; text-align:center; z-index:4; font-size:33px; font-weight:900; line-height:1.25; }
#nombre i { display:block; font-style:normal; font-size:28px; font-weight:700; color:#4DC4D3; }
.globo { position:absolute; left:430px; width:620px; top:1220px; height:400px; display:flex; align-items:center; z-index:4; }
.globo div { position:relative; width:100%; background:#F9FAFB; color:#092A60; border-radius:48px; padding:38px 40px; font-size:52px; font-weight:800; line-height:1.22; box-shadow:0 24px 50px rgba(0,0,0,.45); }
.globo div::after { content:""; position:absolute; left:-44px; top:50%; margin-top:-6px; border-style:solid; border-width:6px 52px 46px 0; border-color:transparent #F9FAFB transparent transparent; }
.globo span { border-radius:12px; padding:0 5px; margin:0 -3px; }
#intro, #cierre { position:absolute; inset:0; z-index:10; background:radial-gradient(1000px 1000px at 50% 62%, #146287 0%, #092A60 50%, #061A3F 100%); }
#intro img.lg, #cierre img.lg { position:absolute; left:250px; top:90px; width:580px; }
.foto { position:absolute; left:290px; width:500px; height:500px; border-radius:50%; object-fit:cover; object-position:50% 20%; border:12px solid #4DC4D3; background:#fff; }
.k { font-size:40px; font-weight:900; letter-spacing:9px; color:#4DC4D3; }
.h { font-size:112px; font-weight:900; line-height:1.02; }
.s { font-size:50px; font-weight:800; line-height:1.25; }
#cierre .boton { position:absolute; left:140px; width:800px; top:1290px; padding:34px 0; border-radius:60px; border:5px solid #4DC4D3; font-size:52px; font-weight:900; text-align:center; }
#firma { position:absolute; left:340px; top:1660px; width:400px; }
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1080" data-height="1920">
  <img id="logo" class="abs" src="assets/ciip.png" alt="CIIP LATAM" />
  <div id="titulos"></div>
  <div id="tarjeta" class="abs"><div id="camara">
    <video id="pantalla" src="assets/pantalla.mp4" muted playsinline data-start="0" data-duration="__TOTAL__" data-track-index="0"></video>
  </div></div>
  <div id="d1" class="dato"><strong>2.802</strong><em>VENTAS REGISTRADAS</em></div>
  <div id="d2" class="dato"><strong>$291.822,97</strong><em>TOTAL EN DÓLARES</em></div>
  <div id="d3" class="dato"><strong>$5.817,73</strong><em>✓ GUAYAQUIL · 3.ER TRIMESTRE</em></div>
  <div id="foco" class="abs"><video id="cara" src="assets/cara.mp4" muted playsinline data-start="0" data-duration="__TOTAL__" data-track-index="1"></video></div>
  <div id="nombre" class="abs">Luis Alfredo Vidal<i>Docente</i></div>
  <div id="globos"></div>

  <div id="intro">
    <img class="lg" src="assets/ciip.png" alt="CIIP LATAM" />
    <div class="abs c k" style="top:370px">TALLER GRATUITO</div>
    <div class="abs c h" style="top:450px">AGENTE IA<br><span style="color:#4DC4D3">EN VIVO</span></div>
    <div class="abs c s" style="top:720px">Tu base de datos<br>responde en español</div>
    <img class="foto" style="top:900px" src="assets/docente.png" alt="Docente" />
    <div class="abs c s" style="top:1445px">Luis Alfredo Vidal</div>
    <div class="abs c" style="top:1530px;font-size:34px;font-weight:700;color:#4DC4D3;line-height:1.4">Docente · Business Intelligence<br>y automatización con IA</div>
  </div>

  <div id="cierre">
    <img class="lg" src="assets/ciip.png" alt="CIIP LATAM" />
    <div class="abs c k z" style="top:390px">ASÍ SE VIVIÓ EL TALLER</div>
    <div class="abs c z" style="top:470px;font-size:78px;font-weight:900;line-height:1.15">Pregunta en español.<br><span style="color:#4DC4D3">Verifica con SQL.</span></div>
    <img class="foto z" style="top:710px;left:310px;width:460px;height:460px" src="assets/docente.png" alt="Docente" />
    <div class="boton z">No te pierdas el próximo</div>
    <div class="abs c s z" style="top:1470px">cgbacademy.com</div>
    <img id="firma" class="z" src="assets/cgb.png" alt="CGB Academy" />
  </div>

  <audio id="mezcla" src="assets/mezcla.wav" data-start="0" data-duration="__TOTAL__" data-track-index="2" data-volume="1"></audio>
</div>
<script>
const D = __DATOS__;
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const $ = (s) => document.querySelector(s);
const nodo = (padre, clase, contenido) => { const e = document.createElement("div"); e.className = clase; e.innerHTML = contenido; padre.appendChild(e); return e; };

// Introducción y cierre
tl.from("#intro .h", { y: 40, scale: 0.94, duration: 0.5, ease: "back.out(1.6)" }, 0);
tl.from("#intro .foto", { scale: 0.82, duration: 0.6, ease: "back.out(1.8)" }, 0.05);
tl.to("#intro .foto", { scale: 1.05, duration: 1.5 }, 0.7);
tl.to("#intro", { yPercent: -101, duration: 0.35, ease: "power3.in" }, D.intro - 0.3);
tl.set("#cierre", { autoAlpha: 0 }, 0);
tl.fromTo("#cierre", { autoAlpha: 0, yPercent: 101 }, { autoAlpha: 1, yPercent: 0, duration: 0.35, ease: "power3.out", immediateRender: false }, D.cierre - 0.05);
tl.fromTo("#cierre .z", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, stagger: 0.12, ease: "back.out(1.5)", immediateRender: false }, D.cierre + 0.2);

// Títulos por paso y golpe de la tarjeta en cada corte
let previo = null;
D.seg.forEach((s, i) => {
  tl.fromTo("#tarjeta", { scale: 0.955 }, { scale: 1, duration: 0.35, ease: "back.out(2.4)", immediateRender: false }, s.t);
  if (previo && previo.titulo === s.titulo) return;
  const e = nodo($("#titulos"), "abs titulo", `<b>${s.etiqueta}</b><span>${s.titulo}</span>`);
  const fin = (D.seg.slice(i + 1).find((o) => o.titulo !== s.titulo) || { t: D.cierre }).t;
  tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 0, x: 90 }, { autoAlpha: 1, x: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, i ? s.t : D.intro - 0.3);
  tl.set(e, { autoAlpha: 0 }, fin);
  previo = s;
});

// Cámara sobre la pantalla: acercamientos a lo que se está explicando
const vista = ([, , cx, cy, w]) => {
  const s = 1040 / w, h = 700 / s;
  const x = Math.min(Math.max(cx, w / 2), 1080 - w / 2);
  const y = Math.min(Math.max(cy, 40 + h / 2), 565 - h / 2);
  return { x: 520 - x * s, y: 350 - y * s, scale: s };
};
D.camara.forEach((k, i) => {
  if (!k[1]) tl.set("#camara", vista(k), k[0]);
  else tl.to("#camara", { ...vista(k), duration: k[1], ease: "power2.inOut" }, k[0]);
});

D.resaltes.forEach(([a, b, x, y, w, h]) => {
  const r = nodo($("#camara"), "res", "");
  Object.assign(r.style, { left: x + "px", top: y + "px", width: w + "px", height: h + "px" });
  tl.set(r, { autoAlpha: 0 }, 0);
  tl.fromTo(r, { autoAlpha: 0, scale: 1.25 }, { autoAlpha: 1, scale: 1, duration: 0.3, immediateRender: false }, a);
  tl.set(r, { autoAlpha: 0 }, b);
});

D.datos.forEach(([a, b, id]) => {
  const e = "#" + id;
  tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 0, scale: 0.6, y: 50 }, { autoAlpha: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(2)", immediateRender: false }, a);
  const siguiente = D.datos.find((o) => o[0] > a && o[0] < b);
  tl.set(e, { autoAlpha: 0 }, siguiente ? siguiente[0] : b);
});

// Globo con lo que dice el docente, palabra por palabra
D.frases.forEach((f, i) => {
  const palabras = f.x.split(" ");
  const g = nodo($("#globos"), "globo", "<div>" + palabras.map((p) => `<span>${p}</span>`).join(" ") + "</div>");
  const fin = D.frases[i + 1] ? D.frases[i + 1].a : D.cierre;
  tl.set(g, { autoAlpha: 0 }, 0);
  tl.fromTo(g, { autoAlpha: 0, scale: 0.8, transformOrigin: "0% 50%" }, { autoAlpha: 1, scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false }, f.a);
  tl.set(g, { autoAlpha: 0 }, fin - 0.001);
  const total = palabras.reduce((n, p) => n + p.length + 2, 0);
  let t = f.a;
  g.querySelectorAll("span").forEach((s, j) => {
    const d = ((palabras[j].length + 2) / total) * (f.b - f.a);
    tl.set(s, { backgroundColor: "#4DC4D3" }, t);
    if (j < palabras.length - 1) tl.set(s, { backgroundColor: "rgba(77,196,211,0)" }, t + d);
    t += d;
  });
});

// El círculo del docente late al arrancar cada paso
D.seg.forEach((s) => tl.fromTo("#foco", { scale: 1.09 }, { scale: 1, duration: 0.45, ease: "power2.out", immediateRender: false }, s.t));
tl.set({}, {}, D.total);
window.__timelines["main"] = tl;
</script>
</body>
</html>
