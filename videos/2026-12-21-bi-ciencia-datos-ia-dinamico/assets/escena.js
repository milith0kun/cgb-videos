/* Escenario, íconos y movimiento anclados a la voz (tiempos de assets/transcript.json). */
(function () {
  const $ = (id) => document.getElementById(id);
  const NS = "http://www.w3.org/2000/svg";
  const tl = gsap.timeline({ paused: true });
  const F = { immediateRender: false };

  /* ---------- íconos propios (ficha degradada + trazo blanco) ---------- */
  const G = {
    brain: '<path d="M38 22c-8-6-20-1-19 9-8 2-10 13-4 18-5 7 0 18 9 18 1 9 13 13 20 6V27c-1-3-3-5-6-5zM62 22c8-6 20-1 19 9 8 2 10 13 4 18 5 7 0 18-9 18-1 9-13 13-20 6V27c1-3 3-5 6-5z"/><path d="M27 45h12v12M73 45H61v12M50 30v46"/>',
    db: '<ellipse cx="50" cy="24" rx="27" ry="10"/><path d="M23 24v52c0 6 12 10 27 10s27-4 27-10V24M23 50c0 6 12 10 27 10s27-4 27-10"/>',
    bars: '<path d="M18 82h66M28 72V52M44 72V36M60 72V46M76 72V22"/><path d="M24 34l18-16 16 10 18-16"/>',
    cert: '<circle cx="50" cy="38" r="23"/><path d="M37 57l-8 29 21-11 21 11-8-29M40 38l8 8 13-15"/>',
    chat: '<path d="M18 24h64v42H46L28 80V66H18z"/><path d="M34 45h1M50 45h1M66 45h1"/>',
    bolt: '<path d="M56 10L24 56h24l-6 34 34-50H50z"/>',
    spark: '<path d="M50 12c4 24 12 32 36 38-24 6-32 14-36 38-4-24-12-32-36-38 24-6 32-14 36-38z"/>',
    rocket: '<path d="M50 12c18 12 22 34 14 56H36c-8-22-4-44 14-56zM36 52L22 68v14l16-10M64 52l14 16v14L62 72M44 78l6 12 6-12"/><circle cx="50" cy="40" r="8"/>'
  };
  let nIcono = 0;
  const icono = (g, size, c1, c2) => {
    const id = "g" + (++nIcono);
    return `<svg width="${size}" height="${size}" viewBox="0 0 120 120"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs>
      <rect x="6" y="12" width="108" height="104" rx="30" fill="#092a60" opacity=".22"/>
      <rect x="6" y="4" width="108" height="104" rx="30" fill="url(#${id})"/>
      <path d="M14 34C18 18 30 10 44 10h40" stroke="#fff" stroke-width="3" fill="none" opacity=".45" stroke-linecap="round"/>
      <g transform="translate(17 13) scale(.86)" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">${G[g]}</g></svg>`;
  };
  document.querySelectorAll("[data-icono]").forEach((e) => {
    const [g, s, a, b] = e.dataset.icono.split(",");
    e.innerHTML = icono(g, +s, a || "#4dc4d3", b || "#146287");
  });

  /* ---------- partículas de fondo ---------- */
  document.querySelectorAll(".particulas").forEach((c, n) => {
    for (let i = 0; i < 34; i++) {
      const d = document.createElement("i");
      const x = (i * 317 + n * 131) % 1080, y = (i * 523 + n * 89) % 1920, r = 6 + ((i * 7) % 16);
      d.style.cssText = `left:${x}px;top:${y}px;width:${r}px;height:${r}px`;
      c.appendChild(d);
    }
    tl.fromTo(c, { y: 0 }, { y: -170, duration: 37, ease: "none" }, 0);
  });
  tl.fromTo(".rejilla", { y: 0 }, { y: 180, duration: 37, ease: "none" }, 0);

  const ver = (id, ini, fin) => {
    tl.set(id, { opacity: 1, visibility: "visible" }, ini);
    if (fin != null) tl.set(id, { opacity: 0, visibility: "hidden" }, fin);
  };
  const pop = (sel, t, extra) => tl.fromTo(sel, { scale: 0, rotation: -18, opacity: 0 },
    Object.assign({ scale: 1, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(2)" }, F, extra), t);
  const sube = (sel, t, dy = 70) => tl.fromTo(sel, { y: dy, opacity: 0 }, Object.assign({ y: 0, opacity: 1, duration: 0.34, ease: "power3.out" }, F), t);
  const flota = (sel, t, fin, dy = 16) => tl.to(sel, { y: "+=" + dy, duration: (fin - t) / 2, ease: "sine.inOut", yoyo: true, repeat: 1 }, t);

  /* ---------- presentadora ---------- */
  const P = "#persona";
  const mover = (t, x, s, d = 0.45, ease = "power3.inOut") => tl.to(P, { x, scale: s, duration: d, ease }, t - d / 2);
  tl.set(P, { x: 0, scale: 0.76, transformOrigin: "50% 100%" }, 0);
  tl.fromTo(P, { scale: 0.76 }, { scale: 0.79, duration: 4.5, ease: "none" }, 0);
  mover(5.0, 0, 0.9, 0.35, "back.out(1.6)");
  mover(6.55, 215, 0.72);
  mover(7.68, -215, 0.72);
  mover(9.68, 215, 0.72);
  mover(11.44, -215, 0.72);
  mover(14.4, 0, 0.82);
  tl.fromTo(P, { scale: 0.82 }, Object.assign({ scale: 0.87, duration: 2.0, ease: "none" }, F), 14.65);
  mover(16.75, 0, 0.62);
  mover(29.6, 0, 0.64);

  /* ---------- logo ---------- */
  tl.set("#logo-color", { opacity: 1 }, 0);
  tl.set("#logo-color", { opacity: 0 }, 4.95); tl.set("#logo-blanco", { opacity: 1 }, 4.95);
  tl.set("#logo-blanco", { opacity: 0 }, 6.55); tl.set("#logo-color", { opacity: 1 }, 6.55);
  tl.set("#logo-color", { opacity: 0 }, 14.35); tl.set("#logo-blanco", { opacity: 1 }, 14.35);
  tl.set("#logo-blanco", { opacity: 0 }, 16.75); tl.set("#logo-color", { opacity: 1 }, 16.75);
  tl.set("#logo-color", { opacity: 0 }, 29.6); tl.set("#logo-blanco", { opacity: 1 }, 29.6);
  tl.set("#logo-blanco", { opacity: 0 }, 33.6);

  /* ---------- fondos ---------- */
  ver("#f-claro", 0, 4.95); ver("#f-noche", 4.95, 6.55); ver("#f-claro", 6.55, 14.35);
  ver("#f-noche", 14.35, 16.75); ver("#f-claro", 16.75, 29.6); ver("#f-noche", 29.6, null);

  /* ---------- 1. gancho ---------- */
  ver("#s1", 0, 4.95);
  // el titular se lee completo desde el primer fotograma; cada línea late en su palabra
  tl.fromTo("#t1b", { scale: 1 }, { scale: 1.18, duration: 0.18, yoyo: true, repeat: 1 }, 2.96);
  tl.fromTo("#t1c", { scale: 1 }, { scale: 1.16, duration: 0.2, yoyo: true, repeat: 1 }, 3.2);
  pop("#b1", 0.35); pop("#b2", 1.15); pop("#b3", 1.95);
  pop("#gpt", 3.7, { duration: 0.5 });
  tl.set("#anillo", { opacity: 0.9 }, 3.85); tl.fromTo("#anillo", { scale: 0.6 }, Object.assign({ scale: 1.7, duration: 0.8, ease: "power2.out" }, F), 3.85); tl.set("#anillo", { opacity: 0 }, 4.65);
  flota("#b1", 0.8, 4.9); flota("#b2", 1.6, 4.9, -18);
  tl.fromTo(".punto", { y: 0 }, { y: -12, duration: 0.25, stagger: { each: 0.1, yoyo: true, repeat: 7 }, ease: "sine.inOut" }, 0.6);

  /* ---------- 2. «mira todo esto» ---------- */
  ver("#s2", 4.95, 6.55);
  tl.fromTo("#t2", { scale: 2.2, opacity: 0 }, Object.assign({ scale: 1, opacity: 1, duration: 0.35, ease: "power4.out" }, F), 5.1);
  document.querySelectorAll("#s2 .orb").forEach((o, i) => {
    const a = (i / 8) * Math.PI * 2 - Math.PI / 2;
    tl.fromTo(o, { x: 0, y: 0, scale: 0 }, Object.assign({ x: Math.cos(a) * 420, y: Math.sin(a) * 330, scale: 1, rotation: 360, duration: 0.75, ease: "back.out(1.3)" }, F), 5.1 + i * 0.05);
  });

  /* ---------- 3. cuatro soluciones (látigo entre una y otra) ---------- */
  const casos = [["#c1", 6.55, 7.68, -1], ["#c2", 7.68, 9.68, 1], ["#c3", 9.68, 11.44, -1], ["#c4", 11.44, 14.35, 1]];
  casos.forEach(([id, a, b, lado], i) => {
    ver(id, a, b);
    tl.fromTo(id + " .tit", { x: -lado * 900, skewX: lado * 22, opacity: 0 }, Object.assign({ x: 0, skewX: 0, opacity: 1, duration: 0.3, ease: "power3.out" }, F), a);
    tl.fromTo(id + " .arte", { x: lado * 700, scale: 0.5, rotation: lado * 25, opacity: 0 }, Object.assign({ x: 0, scale: 1, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(1.5)" }, F), a + 0.05);
    if (i < 3) {
      tl.to(id + " .tit", { x: lado * 900, opacity: 0, duration: 0.16, ease: "power2.in" }, b - 0.16);
      tl.to(id + " .arte", { x: -lado * 500, opacity: 0, duration: 0.16, ease: "power2.in" }, b - 0.16);
    }
    flota(id + " .flot", a + 0.5, b - 0.2, -20);
  });
  // ventas: barras y proyección
  tl.fromTo("#c1 .barra", { scaleY: 0 }, Object.assign({ scaleY: 1, transformOrigin: "50% 100%", duration: 0.35, stagger: 0.07, ease: "back.out(1.6)" }, F), 6.7);
  tl.fromTo("#c1 .linea", { strokeDashoffset: 700 }, Object.assign({ strokeDashoffset: 0, duration: 0.6, ease: "power1.inOut" }, F), 6.95);
  // consumo: red que se enciende
  tl.fromTo("#c2 .nodo", { scale: 0, transformOrigin: "50% 50%" }, Object.assign({ scale: 1, duration: 0.25, stagger: 0.09, ease: "back.out(3)" }, F), 7.95);
  tl.fromTo("#c2 .linea", { strokeDashoffset: 1400 }, Object.assign({ strokeDashoffset: 0, duration: 1.1, ease: "power1.inOut" }, F), 8.2);
  // informes: renglones, engranaje y check
  tl.fromTo("#c3 .renglon", { scaleX: 0 }, Object.assign({ scaleX: 1, transformOrigin: "0% 50%", duration: 0.25, stagger: 0.12 }, F), 9.9);
  tl.fromTo("#c3 .engrane", { rotation: 0 }, { rotation: 270, svgOrigin: "340 320", duration: 1.7, ease: "power1.inOut" }, 9.75);
  pop("#c3 .ok", 10.45);
  // asistentes: burbujas de conversación
  pop("#c4 .msj", 12.1, { stagger: 0.55 });
  tl.fromTo("#c4 .ojo", { scaleY: 1 }, { scaleY: 0.1, transformOrigin: "50% 50%", duration: 0.09, yoyo: true, repeat: 1, ease: "none" }, 13.0);

  /* ---------- 4. «eso sí es IA» ---------- */
  ver("#s4", 14.35, 16.75);
  tl.fromTo("#t4a", { y: -80, opacity: 0 }, Object.assign({ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }, F), 14.43);
  tl.fromTo("#t4b", { scale: 2.4, opacity: 0 }, Object.assign({ scale: 1, opacity: 1, duration: 0.35, ease: "power4.in" }, F), 15.3);
  tl.set("#flash", { opacity: 0.85 }, 15.65); tl.to("#flash", { opacity: 0, duration: 0.45, ease: "power2.out" }, 15.66);
  tl.fromTo("#halo circle", { scale: 0.2, opacity: 0, transformOrigin: "50% 50%" }, Object.assign({ scale: 1, opacity: 1, duration: 0.7, stagger: 0.14, ease: "power3.out" }, F), 14.45);
  tl.fromTo("#halo", { rotation: 0 }, { rotation: 50, duration: 2.3, ease: "none" }, 14.45);
  pop("#s4 .sat", 15.6, { stagger: 0.12 });

  /* ---------- 5. tres pilares ---------- */
  ver("#s5", 16.75, 24.35);
  sube("#t5a", 16.8); sube("#t5b", 17.25);
  pop("#cohete", 17.3);
  tl.to("#cohete", { y: -34, duration: 0.6, yoyo: true, repeat: 1, ease: "sine.inOut" }, 17.8);
  [["#p1", 19.39], ["#p2", 20.59], ["#p3", 21.63]].forEach(([id, t]) => {
    pop(id + " .ico", t, { duration: 0.55 });
    sube(id + " b", t + 0.15, 40);
    flota(id + " .ico", t + 0.7, 24.0, -16);
  });

  /* ---------- 6. herramientas ---------- */
  ver("#s6", 24.35, 29.6);
  sube("#t6", 24.35, 50);
  const hs = [24.48, 25.36, 26.0, 27.52, 28.48], finH = [25.36, 26.0, 27.52, 28.48, 29.6];
  hs.forEach((t, i) => {
    const h = `#h${i}`;
    ver(h, t, finH[i]);
    tl.fromTo(h + " .logo", { scale: 0.2, rotationY: -110, opacity: 0 }, Object.assign({ scale: 1, rotationY: 0, opacity: 1, duration: 0.42, ease: "back.out(1.7)" }, F), t);
    sube(h + " b", t + 0.08, 40);
    tl.set(h + " .onda", { opacity: 0.9 }, t + 0.05); tl.fromTo(h + " .onda", { scale: 0.5 }, Object.assign({ scale: 1.1, duration: 0.6, ease: "power2.out" }, F), t + 0.05); tl.set(h + " .onda", { opacity: 0 }, t + 0.65);
    pop(`#r${i}`, Math.min(t + 0.35, 29.2), { duration: 0.35 });
  });

  /* ---------- 7. horas y certificados ---------- */
  ver("#s7", 29.6, 33.6);
  tl.fromTo("#t7a", { x: -900, opacity: 0 }, Object.assign({ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }, F), 29.65);
  tl.fromTo("#n550", { scale: 2.6, opacity: 0 }, Object.assign({ scale: 1, opacity: 1, duration: 0.32, ease: "power4.in" }, F), 29.95);
  sube("#t7b", 30.96);
  pop("#s7 .diploma", 32.0, { stagger: 0.12 });
  sube("#t7c", 32.35);

  /* ---------- 8. cierre ---------- */
  ver("#s8", 33.6, null);
  pop("#logo-fin", 33.65, { rotation: 0, duration: 0.6 });
  sube("#fin-1", 33.95); sube("#fin-2", 34.25);
  tl.fromTo("#cta", { scale: 0.3, opacity: 0 }, Object.assign({ scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)" }, F), 34.55);
  tl.to("#cta", { scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 35.2);
  sube("#firma", 34.9, 30);
  tl.set(P, { opacity: 0 }, 33.6);

  /* ---------- transiciones ---------- */
  // cintas diagonales de marca
  const cintas = (t) => {
    ver("#cintas", t - 0.32, t + 0.34);
    tl.fromTo("#cintas i", { x: -1900 }, Object.assign({ x: 1900, duration: 0.6, stagger: 0.04, ease: "power2.inOut" }, F), t - 0.32);
  };
  [4.95, 16.75, 29.6].forEach(cintas);
  // persianas
  const persianas = (t) => {
    ver("#persianas", t - 0.26, t + 0.4);
    tl.fromTo("#persianas i", { scaleY: 0, transformOrigin: "50% 0%" }, Object.assign({ scaleY: 1, duration: 0.2, stagger: 0.015, ease: "power2.in" }, F), t - 0.26);
    tl.fromTo("#persianas i", { scaleY: 1, transformOrigin: "50% 100%" }, Object.assign({ scaleY: 0, duration: 0.2, stagger: 0.015, ease: "power2.out" }, F), t + 0.07);
  };
  [6.55, 24.35].forEach(persianas);
  // círculo que abre y cierra
  const circulo = (t) => {
    ver("#circulo", t - 0.3, t + 0.34);
    tl.fromTo("#circulo", { scale: 0 }, Object.assign({ scale: 1, duration: 0.3, ease: "power2.in" }, F), t - 0.3);
    tl.to("#circulo", { opacity: 0, duration: 0.3, ease: "power1.out" }, t + 0.02);
  };
  [14.35, 33.6].forEach(circulo);
  // golpe de zoom en cada látigo
  [7.68, 9.68, 11.44].forEach((t) => tl.fromTo("#camara", { scale: 1.06 }, Object.assign({ scale: 1, duration: 0.35, ease: "power2.out" }, F), t));

  // nada se ve antes de su palabra
  tl.set("#b1,#b2,#b3,#gpt,#t2,#t4a,#t4b,#s4 .sat,#t5a,#t5b,#cohete,#p1 .ico,#p2 .ico,#p3 .ico,#p1 b,#p2 b,#p3 b,#c3 .ok,#c4 .msj,#t6,.mini,#h0 .logo,#h1 .logo,#h2 .logo,#h3 .logo,#h4 .logo,#h0 b,#h1 b,#h2 b,#h3 b,#h4 b,#t7a,#n550,#t7b,#t7c,.diploma,#logo-fin,#fin-1,#fin-2,#cta,#firma", { opacity: 0 }, 0);
  tl.set({}, {}, 37);
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;
})();
