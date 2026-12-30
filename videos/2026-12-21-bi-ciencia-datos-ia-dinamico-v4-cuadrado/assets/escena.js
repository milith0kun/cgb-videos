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

  ver("#gancho", 0, 4.85);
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

  /* ---------- la cámara sigue a la presentadora ----------
     |x| <= 540*(escala-1) para que nunca se vea el borde del video. */
  const cam = (t, s, x = 0, d = 0.45, r = 0, ease = "power3.inOut") => tl.to("#camara", { scale: 1 + (s - 1) * 0.4, x: 0, y: 0, rotation: r, duration: d, ease }, t);
  tl.set("#camara", { scale: 1.02, x: 0 }, 0);
  cam(0, 1.09, 0, 1.3, 0, "none");
  cam(1.36, 1.1, 0);
  cam(3.55, 1.1, 50, 0.35);
  cam(4.2, 1.16, 70, 0.5);
  cam(5.5, 1.34, 0, 0.7, -1.5);   // «mira todo esto»: primer plano
  cam(7.7, 1.14, 72, 0.4, 0);
  cam(9.6, 1.1, -54, 0.4, 0);
  cam(11.45, 1.15, -78, 0.4);
  cam(15.05, 1.13, 68, 0.3);
  cam(17.2, 1.32, 0, 0.5);
  cam(18.3, 1.12, -20, 0.9, 0.7);
  cam(19.35, 1.08, 40, 0.35);
  cam(20.6, 1.13, 68, 0.4, 0);
  cam(21.66, 1.13, -68, 0.4, 0);
  cam(24.46, 1.07, 36, 0.3);
  cam(25.36, 1.1, 52, 0.3);
  cam(26.0, 1.14, 70, 0.3, 0);
  cam(26.65, 1.1, -54, 0.35, 0);
  cam(28.48, 1.14, -72, 0.35);
  cam(30.22, 1.13, 68, 0.4);
  cam(32.28, 1.08, -42, 0.35);

  /* ---------- transiciones hechas con la propia imagen ---------- */
  const set = (t, o) => tl.set("#camara", o, t);
  const borroso = (t, px, br, d) => tl.to("#camara", { filter: `blur(${px}px) brightness(${br})`, duration: d, ease: "power2.in" }, t);
  set(0, { filter: "blur(0px) brightness(1)" });
  // barrido de cámara (whip pan)
  const barrido = (t, dir) => {
    tl.to("#camara", { x: -300 * dir, scale: 1.6, filter: "blur(28px) brightness(1.15)", duration: 0.18, ease: "power3.in" }, t - 0.18);
    set(t, { x: 300 * dir });
    tl.to("#camara", { x: 0, scale: 1.05, filter: "blur(0px) brightness(1)", duration: 0.3, ease: "power3.out" }, t + 0.001);
  };
  barrido(4.95, 1); barrido(29.65, -1);
  // atravesar la imagen (zoom)
  const atraviesa = (t) => {
    tl.to("#camara", { scale: 2.3, x: 0, filter: "blur(22px) brightness(1.5)", duration: 0.22, ease: "power3.in" }, t - 0.22);
    set(t, { scale: 0.99 * 1.7 });
    tl.to("#camara", { scale: 1.04, x: 0, rotation: 0, filter: "blur(0px) brightness(1)", duration: 0.34, ease: "power3.out" }, t + 0.001);
  };
  atraviesa(6.5);
  // giro con desenfoque
  tl.to("#camara", { rotation: 16, scale: 1.75, x: 0, filter: "blur(18px) brightness(1.25)", duration: 0.2, ease: "power3.in" }, 14.15);
  set(14.351, { rotation: -16 });
  tl.to("#camara", { rotation: 0, scale: 1.04, filter: "blur(0px) brightness(1)", duration: 0.32, ease: "power3.out" }, 14.352);
  // la imagen se parte en franjas que se cruzan y vuelven a encajar
  const franjas = (t) => {
    for (let i = 0; i < 6; i++) {
      const id = "#fr" + i, dir = i % 2 ? 1 : -1;
      tl.set(id, { opacity: 1, visibility: "visible", x: 0 }, t - 0.2);
      tl.to(id, { x: dir * 1080, duration: 0.2, ease: "power3.in" }, t - 0.2 + i * 0.012);
      tl.set(id, { x: -dir * 1080 }, t + 0.08 + i * 0.012);
      tl.to(id, { x: 0, duration: 0.26, ease: "power3.out" }, t + 0.081 + i * 0.012);
      tl.set(id, { opacity: 0, visibility: "hidden" }, t + 0.43);
    }
    tl.to("#base", { opacity: 0.25, filter: "blur(20px)", duration: 0.05 }, t - 0.2);
    tl.to("#base", { opacity: 1, filter: "blur(0px)", duration: 0.05 }, t + 0.38);
  };
  franjas(16.75); franjas(24.3);
  // salida hacia el cierre
  tl.to("#camara", { scale: 1.9, filter: "blur(24px) brightness(1.3)", duration: 0.25, ease: "power3.in" }, 33.05);

  ver("#s8", 33.3, null);
  tl.fromTo("#s8", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, 33.3);
  tl.set("#logo", { opacity: 0 }, 33.3);
  tl.set("#logo-fin,#fin-1,#fin-2,#cta,#firma", { opacity: 0 }, 0);
  const sube = (s, t) => tl.fromTo(s, { y: 60, opacity: 0 }, Object.assign({ y: 0, opacity: 1, duration: 0.34, ease: "power3.out" }, F), t);
  sube("#logo-fin", 33.35); sube("#fin-1", 33.6); sube("#fin-2", 33.9);
  tl.fromTo("#cta", { scale: 0.3, opacity: 0 }, Object.assign({ scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)" }, F), 34.2);
  tl.to("#cta", { scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 34.9);
  sube("#firma", 34.55);

  tl.set({}, {}, 36.8);
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;
})();
