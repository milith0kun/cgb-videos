/* v2: fondo original; cada ficha entra del lado que señala la presentadora. */
(function () {
  const tl = gsap.timeline({ paused: true });
  const F = { immediateRender: false };
  const ver = (id, ini, fin) => { tl.set(id, { opacity: 1, visibility: "visible" }, ini); if (fin != null) tl.set(id, { opacity: 0, visibility: "hidden" }, fin); };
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

  ver("#gancho", 0, 4.95);
  tl.fromTo("#gancho em", { scale: 1 }, { scale: 1.12, duration: 0.2, yoyo: true, repeat: 1 }, 3.2);
  window.FICHAS.forEach(([id, der, a, b]) => {
    const s = "#" + id, dir = der ? 1 : -1;
    tl.set(s, { opacity: 1 }, a);
    tl.fromTo(s, { x: dir * 420, scale: 0.4, rotation: dir * 22 }, Object.assign({ x: 0, scale: 1, rotation: dir * 3, duration: 0.42, ease: "back.out(1.6)" }, F), a);
    tl.fromTo(s + " .arte", { scale: 0.5 }, Object.assign({ scale: 1, duration: 0.5, ease: "back.out(2.4)" }, F), a + 0.1);
    if (b - a > 1.1) tl.to(s, { y: -18, duration: (b - a - 0.7) / 2, ease: "sine.inOut", yoyo: true, repeat: 1 }, a + 0.45);
    tl.to(s, { x: dir * 420, rotation: dir * 18, duration: 0.14, ease: "power2.in" }, b - 0.15);
    tl.set(s, { opacity: 0 }, b);
  });

  ver("#s8", 33.3, null);
  tl.set("#logo", { opacity: 0 }, 33.3);
  tl.set("#logo-fin,#fin-1,#fin-2,#cta,#firma", { opacity: 0 }, 0);
  const sube = (s, t) => tl.fromTo(s, { y: 60, opacity: 0 }, Object.assign({ y: 0, opacity: 1, duration: 0.34, ease: "power3.out" }, F), t);
  sube("#logo-fin", 33.35); sube("#fin-1", 33.6); sube("#fin-2", 33.9);
  tl.fromTo("#cta", { scale: 0.3, opacity: 0 }, Object.assign({ scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)" }, F), 34.2);
  tl.to("#cta", { scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 34.9);
  sube("#firma", 34.55);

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
  [14.35, 33.3].forEach(circulo);
  // empuje de cámara en cada idea nueva
  [3.7, 6.55, 7.7, 9.68, 11.44, 19.39, 21.63, 27.52, 30.24].forEach((t) => tl.fromTo("#camara", { scale: 1.07 }, Object.assign({ scale: 1, duration: 0.45, ease: "power2.out" }, F), t));
  tl.set("#flash", { opacity: 0.8 }, 15.3); tl.to("#flash", { opacity: 0, duration: 0.45 }, 15.31);

  tl.set({}, {}, 36.8);
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;
})();
