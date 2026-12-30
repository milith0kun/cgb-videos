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

  <div class="escena" id="e0"><div class="panel columna">
    <div class="rotulo">Pregúntale al agente</div>
    <div class="entrada" id="q"><span style="color:#8fa3c2">Escribe tu pregunta…</span></div>
    <div class="boton" id="run">▶ Ejecutar</div>
  </div></div>

  <div class="escena" id="e1"><div class="panel">
    <div class="rotulo">El agente consulta la base de datos</div>
    <pre style="font-size:54px"><span class="l s1"><b>SELECT</b> <b>COUNT</b>(*),</span><span class="l s1">       <b>SUM</b>(importe)</span><span class="l s1"><b>FROM</b> vw_ventas_bi</span></pre>
    <table id="tb"><tr><th>COUNT(*)</th><th>SUM(importe)</th></tr><tr><td>2802</td><td>291822.97</td></tr></table>
  </div></div>

  <div class="escena" id="e2">
    <div class="panel cifra" id="c1"><strong>2.802</strong><em>ventas registradas</em></div>
    <div class="panel cifra" id="c2" style="margin-top:40px"><strong>$291.822,97</strong><em>total en dólares</em></div>
  </div>

  <div class="escena" id="e3"><div class="panel claro">
    <div class="rotulo">¿Qué sucursal vendió más en el 3.er trimestre?</div>
    <pre style="font-size:39px"><span class="l s3"><b>SELECT TOP</b> 1 s.sucursal,</span><span class="l s3">  s.ciudad, s.pais,</span><span class="l s3">  <b>SUM</b>(v.importe) <b>AS</b> total_ventas</span><span class="l s3"><b>FROM</b> dbo.vw_ventas_bi v</span><span class="l s3"><b>JOIN</b> sucursales s</span><span class="l s3">  <b>ON</b> v.id_sucursal = s.id_sucursal</span><span class="l s3"><b>WHERE</b> v.trimestre = <u>'2026-T3'</u></span><span class="l s3"><b>GROUP BY</b> s.id_sucursal,</span><span class="l s3">  s.sucursal, s.ciudad, s.pais</span><span class="l s3"><b>ORDER BY</b> total_ventas <b>DESC</b>;</span></pre>
  </div></div>

  <div class="escena" id="e4">
    <div class="panel claro">
      <div class="rotulo">Resultado en SQL Server</div>
      <table id="res" style="margin-top:0"><tr><th>sucursal</th><th>país</th><th>total_ventas</th></tr><tr><td>Guayaquil</td><td>Ecuador</td><td>5817.73</td></tr></table>
    </div>
    <div class="sello" id="ok">✓ Igual que el agente</div>
  </div>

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

// Escenas: entran deslizando y se acercan despacio
D.escenas.forEach((ini, i) => {
  const fin = D.escenas[i + 1] ?? D.cierre;
  for (const sel of ["#e" + i, "#t" + i]) {
    tl.set(sel, { autoAlpha: 0 }, 0);
    tl.fromTo(sel, { autoAlpha: 0, x: 500 }, { autoAlpha: 1, x: 0, duration: 0.32, ease: "power4.out", immediateRender: false }, i ? ini : 1.0);
    tl.set(sel, { autoAlpha: 0 }, fin);
  }
  tl.fromTo("#e" + i, { scale: 0.97 }, { scale: 1.035, duration: fin - ini, ease: "none", immediateRender: false }, ini);
  tl.fromTo("#foco", { scale: 1.1 }, { scale: 1, duration: 0.4, ease: "power2.out", immediateRender: false }, ini);
});

// 1. La pregunta se escribe mientras la dice
const pregunta = "¿Cuántas ventas tenemos registradas y cuánto suman en dólares?";
const q = { n: 0 };
tl.to(q, { n: pregunta.length, duration: t.escrito - t.escribir, ease: "none", onUpdate: () => { $("#q").textContent = pregunta.slice(0, Math.round(q.n)) + "|"; } }, t.escribir);
tl.fromTo("#run", { scale: 1 }, { scale: 1.18, duration: 0.14, yoyo: true, repeat: 1, immediateRender: false }, t.ejecutar);

// 2. El SQL aparece línea a línea
document.querySelectorAll(".s1").forEach((l, i) => entra(l, D.escenas[1] + 0.35 + i * 0.22, { x: -60 }, 0.25));
entra("#tb", t.fila);

// 3. Cifras grandes en su palabra
entra("#c1", t.ventas);
entra("#c2", t.dolares);

// 4. La consulta se pega en SQL Server
document.querySelectorAll(".s3").forEach((l, i) => entra(l, D.escenas[3] + 0.3 + i * 0.14, { x: -60 }, 0.22));

// 5. Resultado y confirmación
entra("#res", t.sale);
entra("#ok", t.coincide, { scale: 2 });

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
