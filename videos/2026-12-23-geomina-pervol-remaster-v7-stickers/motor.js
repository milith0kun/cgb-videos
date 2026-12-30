// Todo se calcula a partir del tiempo: el render puede saltar a cualquier fotograma. n = segundo de la voz.
(function () {
  var $ = function (id) { return document.getElementById(id); }, fx = $("fx").getContext("2d"), atras = $("atras").getContext("2d");
  var lim = function (v, a, b) { return Math.max(a === undefined ? 0 : a, Math.min(b === undefined ? 1 : b, v)); };
  var paso = function (t, a, d) { return lim((t - a) / d); }, mez = function (a, b, k) { return a + (b - a) * k; };
  var suave = function (k) { return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
  var sale = function (k) { return 1 - Math.pow(1 - k, 4); };
  var reb = function (k) { var c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
  function azar(s) { return function () { s |= 0; s = s + 0x6D2B79F5 | 0; var x = Math.imul(s ^ s >>> 15, 1 | s); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }

  // cámara: [n, escala, foco x, foco y, tamaño de la presentadora, desplazamiento x, giro, duración]
  var CAM = [[-.6, 1.12, 540, 900, .86, 110, 0, .01], [-.55, 1, 540, 1200, .86, 110, 0, .7], [1.2, 1.3, 540, 930, 1, 0, -1.2, .4],
    [2.22, 1, 540, 1400, .8, 0, 0, .32], [3.15, 1.06, 540, 1300, .8, 0, 0, .2], [4.72, 1.24, 540, 980, 1, 0, 1.2, .28], [6.7, 1, 540, 1400, .86, -130, 0, .3],
    [7.8, 1, 540, 1400, .92, 150, 0, .25], [8.72, 1.16, 330, 900, .92, 150, -1.2, .3], [10.15, 1, 540, 1400, .9, 40, 0, .3], [10.7, 1.12, 540, 1050, 1, 0, 0, .3],
    [11.98, 1, 540, 1400, .86, 150, 0, .28], [12.85, 1.15, 330, 820, .86, 150, -1, .5], [14.05, 1, 540, 1400, .9, 130, 0, .25], [14.7, 1.17, 330, 1120, .9, 130, 1.2, .18],
    [15.62, 1.02, 400, 1200, .9, 130, 0, .35], [16.76, 1.14, 330, 1150, .9, 130, -1, .25], [17.38, 1, 540, 1400, .86, -140, 0, .22], [18.02, 1.13, 780, 860, .86, -140, 1.2, .3],
    [19.02, 1, 540, 1400, .9, -130, 0, .25], [19.6, 1.12, 780, 1120, .9, -130, -1, .4], [20.42, 1, 700, 1200, .9, -130, 0, .35], [22.32, 1.12, 540, 1050, 1, 0, 0, .3],
    [23.35, 1.0, 540, 1300, .9, 0, 0, .25], [23.98, 1.3, 540, 980, .98, 0, 1.3, .2], [25.28, 1, 540, 1400, .8, 0, 0, .28], [26.58, 1, 540, 1400, .9, 70, 0, .22],
    [27.0, 1.07, 200, 960, .9, 70, 0, .4], [28.2, 1, 540, 1400, .9, -93, 0, .2], [30.58, 1, 540, 1400, .74, 0, 0, .28], [32.2, 1.24, 540, 980, 1, 0, -1.3, .25],
    [33.98, 1, 540, 1400, .9, 160, 0, .28], [34.83, 1.14, 330, 930, .9, 160, 1.2, .35], [36.4, 1, 540, 1400, .86, 0, 0, .35], [37.95, 1.26, 540, 960, .98, 0, 1.2, .22],
    [39.05, 1.11, 540, 1100, 1, 0, 0, .3], [40.42, 1.3, 540, 960, .98, 0, -1.2, .22], [41.2, 1, 540, 1400, .84, 0, 0, .3], [42.1, 1.2, 540, 980, .98, 0, 1, .4],
    [43.22, 1.0, 540, 1400, .86, 0, 0, .3], [44.0, 1.07, 540, 1200, .86, 0, 0, .3], [44.95, 1.34, 540, 960, .98, 0, -1.4, .18], [46.1, 1.0, 540, 1400, .84, 0, 0, .35], [46.75, 1.2, 540, 1000, .98, 0, 0, 1.3]];
  function pose(i, n) {
    var b = CAM[i]; if (!i) return b.slice(1, 7);
    var a = pose(i - 1, b[0]), k = paso(n, b[0], b[7]); k = b[7] < .29 ? sale(k) : suave(k);
    return a.map(function (v, j) { return mez(v, b[j + 1], k); });
  }
  function camara(n) { var i = 0; while (i < CAM.length - 1 && n >= CAM[i + 1][0]) i++; var c = pose(i, n); c[0] += Math.min(.05, .018 * Math.max(0, n - CAM[i][0])) * (c[0] > 1.03 ? 1 : 0); return c; }

  var GOLPES = [[-.55, .6], [0, .9], [3.2, 1], [3.8, .8], [14.7, .9], [35.95, .6], [45.02, .9], [46.5, .5]];   // sacudidas de voladura
  function energia(n, c) { return GOLPES.reduce(function (e, g) { return n >= g[0] ? Math.max(e, g[1] * Math.exp(-(n - g[0]) / c)) : e; }, 0); }
  var FUEGO = ["#ffb21f", "#ff7a1a", "#fff1c2"], AGUA = ["#4dc4d3", "#146287", "#e8fbff"], FIESTA = ["#4dc4d3", "#ffd21f", "#ffffff"];
  function chispas(ctx, n, t0, x, y, cant, vel, sem, col) {
    var e = n - t0; if (e < 0 || e > 1.2) return; var r = azar(sem);
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
    for (var i = 0; i < cant; i++) {
      var g = r() * 6.283, v = vel * (.3 + .7 * r()), vida = .35 + .8 * r(), q = Math.floor(r() * 3), an = 2 + 5 * r(); if (e > vida) continue;
      var f = function (s) { return [x + Math.cos(g) * v * s * Math.exp(-s), y + Math.sin(g) * v * s * Math.exp(-s) + 450 * s * s]; }, p = f(e), o = f(Math.max(0, e - .04));
      ctx.strokeStyle = col[q]; ctx.globalAlpha = 1 - e / vida; ctx.lineWidth = an * (1 - e / vida) + 1; ctx.beginPath(); ctx.moveTo(o[0], o[1]); ctx.lineTo(p[0], p[1]); ctx.stroke();
    } ctx.restore();
  }
  function confeti(ctx, n, t0, x, y) {
    var e = n - t0; if (e < 0 || e > 1.6) return; var r = azar(77);
    for (var i = 0; i < 70; i++) { var g = -1.57 + (r() - .5) * 2.6, v = 700 + 900 * r(), w = 10 + 14 * r(), c = Math.floor(r() * 3), h = r() * 9;
      ctx.save(); ctx.translate(x + Math.cos(g) * v * e * Math.exp(-e), y + Math.sin(g) * v * e * Math.exp(-e) + 620 * e * e); ctx.rotate(h + e * 8); ctx.globalAlpha = 1 - paso(e, 1.1, .5); ctx.fillStyle = FIESTA[c]; ctx.fillRect(-w / 2, -w / 4, w, w / 2 * Math.abs(Math.cos(h + e * 11)) + 2); ctx.restore(); }
  }
  function onda(ctx, n, t0, x, y, max, dur, col) {
    var k = paso(n, t0, dur); if (n < t0 || k >= 1) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = col;
    [[26, .25], [6, .9]].forEach(function (c) { ctx.lineWidth = c[0] * (1 - k) + 1; ctx.globalAlpha = c[1] * (1 - k); ctx.beginPath(); ctx.arc(x, y, 20 + max * sale(k), 0, 6.29); ctx.stroke(); }); ctx.restore();
  }
  function luz(ctx, x, y, r, a, c) { if (a < .01) return; var g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, "rgba(" + c + "," + a + ")"); g.addColorStop(1, "rgba(" + c + ",0)"); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore(); }
  var POLVO = (function () { var r = azar(7), a = []; for (var i = 0; i < 60; i++) a.push([r() * 1080, r() * 1920, 1.5 + r() * 4, 20 + r() * 70, r() * 6.28, r()]); return a; })();
  var CORTES = [2.32, 3.18, 4.8, 6.75, 7.8, 10.3, 12.05, 14.1, 15.65, 16.8, 17.45, 19.05, 20.45, 22.45, 25.4, 26.65, 27.62, 28.27, 29.08, 29.88, 32.25, 34.02, 36.5, 38.85, 41.2, 43.2, 44.95, 46.0];

  function render(t) {
    t = lim(t, 0, D.DUR); var n = t - D.H;
    fx.clearRect(0, 0, 1080, 1920); atras.clearRect(0, 0, 1080, 1920);
    var c = camara(n), esc = c[0], ox = c[1], oy = c[2], ep = c[3], dx = c[4], sac = energia(n, .13), sx = Math.sin(t * 91) * 17 * sac, sy = Math.cos(t * 77) * 13 * sac;
    var barr = 0; CORTES.forEach(function (x) { barr = Math.max(barr, 1 - Math.abs(n - x) / .16); });
    esc += sac * .025;
    $("mundo").style.transformOrigin = ox + "px " + oy + "px";
    $("mundo").style.transform = "translate(" + sx + "px," + sy + "px) rotate(" + (c[5] * lim((esc - 1) / .12)).toFixed(3) + "deg) scale(" + esc + ")";
    // el fondo se mueve a contramano de la presentadora: profundidad
    $("fondo-w").style.transform = "translateX(" + (-dx * .35 - (ox - 540) * .1) + "px) scale(" + (1.16 + (1 - ep) * .7 + .12 * barr * barr + .02 * Math.sin(t * .5)) + ")";
    $("fondo-w").style.filter = barr > .03 ? "blur(" + (12 * barr).toFixed(1) + "px) saturate(1.28) brightness(" + (1.14 + .2 * barr).toFixed(2) + ")" : "saturate(1.28) brightness(1.14)";
    var en = paso(n, 0, .38);
    $("persona-s").style.transformOrigin = "540px 1920px";
    $("persona-s").style.opacity = n < 0 ? 0 : lim(en * 5);
    $("persona-s").style.transform = "translate(" + dx + "px," + (700 * (1 - sale(en))) + "px) scale(" + ep + ")";
    var pant = function (p) { var x = 540 + (p[0] - 540) * ep + dx, y = 1920 + (p[1] - 1920) * ep; return [ox + (x - ox) * esc + sx, oy + (y - oy) * esc + sy]; };
    var fin = function (p, a) { return p[lim(Math.floor((n - a) * 30), 0, p.length - 1)]; };

    D.KW.forEach(function (q, i) {
      var el = $("k" + i); if (n < q.a || n > q.b) { el.style.opacity = 0; return; }
      var s = paso(n, q.b - .16, .16), x = 0, y = q.z === "gancho" ? 205 : 235;
      if (q.p) { var m = pant(fin(q.p, q.a)); x = q.z === "mano" ? lim(m[0] - 290, 14, 300) : lim(m[0] - 190, 470, 536); y = m[1] - 175; }
      el.style.opacity = 1 - s;
      el.style.transform = "translate(" + (x + (i % 2 ? 260 : -260) * s * s) + "px," + y + "px)";
      for (var j = 0; j < q.l.length; j++) {
        var p = el.children[j], k = paso(n, q.l[j] - .04, .3), r = 1 - reb(k), modo = (i + j) % 3;
        p.style.opacity = lim(k * 4);
        p.style.transform = modo === 0 ? "translateX(" + ((j % 2 ? 1 : -1) * 500 * (1 - sale(k))) + "px) skewX(" + (-22 * (1 - sale(k))) + "deg)" : modo === 1 ? "scale(" + (1 + .9 * r) + ")" : "translateY(" + (120 * r) + "px) scale(" + (1 - .5 * r) + ")";
      }
    });

    D.ST.forEach(function (o, i) {
      var el = $("s" + i); if (n < o.a || n > o.b) { el.style.opacity = 0; return; }
      var e = n - o.a, k = paso(e, 0, .3), f = paso(n, o.b - .12, .12), m = pant(fin(o.p, Math.max(o.a, 0))), z = 1 + (esc - 1) * .45, w = o.w * z, h = o.h * z, x, y;
      if (o.modo === "lado") { var ros = pant([375, 780])[0]; x = Math.min(m[0] - 50, ros) - w * .47; y = m[1] - 20; }
      else { x = m[0] + (o.modo === "centro" ? 0 : (o.lado === "izq" ? -1 : 1) * w * .08); y = m[1] + o.dy * z - h * .5 + 14; }
      // nunca sobre el rostro
      if (o.modo === "sobre") { var cara = pant([o.lado === "izq" ? 395 : 690, 780])[0], cy = pant([540, 1000])[1]; if (y - h / 2 < cy) x = o.lado === "izq" ? Math.min(x, cara - w * .46) : Math.max(x, cara + w * .46); }
      if (i === 0) { var u = suave(paso(n, -.18, .4)); x = mez(540, x, u); y = mez(900, y, u); z *= mez(1.95, 1, u); k = Math.max(k, .8 + .2 * k); }
      x = lim(x, w / 2 + 8, 1072 - w / 2); y = Math.max(y, h / 2 + 175) + Math.sin(e * 4.2) * 6;
      if (i) { var nz = sale(paso(e, 0, .26)); x = mez(m[0], x, nz); y = mez(m[1], y, nz); }   // nace en la mano
      var giro = Math.sin(e * 3.1 + i) * 2.2 + (1 - reb(k)) * (o.lado === "izq" ? -28 : 28), s = z * (i ? .25 + .75 * reb(k) : 1) * (1 - .75 * f);
      if (o.n === "vibraciones") { x += Math.sin(n * 70) * 5 * (Math.sin(n * 9) > 0 ? 1 : .2); [0, .4, .8].forEach(function (d) { onda(fx, n, o.a + .25 + d, x, y - h * .18, 330, .6, "#4dc4d3"); }); }
      if (o.n === "cierre" || o.n === "cupos") s *= 1 + .05 * Math.pow(Math.max(0, Math.sin(e * 8)), 6);
      if (o.n === "beneficio") { y -= 34 * Math.abs(Math.sin(e * 6)) * Math.exp(-e * 1.6); s *= 1 + .14 * Math.exp(-Math.abs(n - 35.95) / .12); confeti(fx, n, 34.83, x, y - h * .3); confeti(fx, n, 35.95 - .1, x, y - h * .3); }
      if (o.n === "simulacion") { chispas(fx, n, 14.18, x, y - h * .25, 70, 1300, 21, FUEGO); chispas(fx, n, 14.7, x, y - h * .25, 90, 1500, 22, FUEGO); luz(fx, x, y - h * .25, 420, .45 * Math.exp(-Math.max(0, n - 14.7) / .15) * (n > 14.7 ? 1 : 0), "255,170,60"); }
      if (o.n === "costos") [.35, .6, .85].forEach(function (d, j) { chispas(fx, n, o.a + d, x + w * .22, y - h * .3, 14, 520, 60 + j, ["#ffd21f", "#ffb21f", "#fff1c2"]); });
      el.style.opacity = lim((i ? k : 1) * 5) * (1 - f);
      el.style.transform = "translate(" + (x - o.w / 2) + "px," + (y - o.h / 2) + "px) perspective(1100px) rotateY(" + (i ? 75 * (1 - sale(k)) * (i % 2 ? 1 : -1) : 0).toFixed(1) + "deg) rotate(" + giro.toFixed(2) + "deg) scale(" + s.toFixed(4) + ")";
      el.lastChild.style.backgroundPosition = mez(100, 0, paso(e, .3, .5)) + "% 0";
      if (i) { luz(fx, m[0], m[1], 170, .55 * Math.exp(-e / .2), "77,196,211"); chispas(fx, n, o.a, m[0], m[1], 26, 850, 300 + i, AGUA); onda(fx, n, o.a, m[0], m[1], 190, .4, "#4dc4d3"); }
    });
    // las seis herramientas juntas sobre ella, cuando dice «con inteligencia artificial»
    for (var i = 0; i < 6; i++) {
      var el = $("r" + i), a = 30.68 + i * .06, k = paso(n, a, .34), f = paso(n, 32.12 + i * .015, .16);
      if (n < a || f >= 1) { el.style.opacity = 0; continue; }
      var X = 190 + (i % 3) * 350, Y = 625 + Math.floor(i / 3) * 262 + Math.sin(n * 4 + i) * 6 + (i % 3 === 1 ? -14 : 0), m0 = pant([i % 3 ? 720 : 380, 980]);
      el.style.opacity = lim(k * 4) * (1 - f);
      el.style.transform = "translate(" + (mez(m0[0], X, sale(k)) - 159) + "px," + (mez(m0[1], Y, sale(k)) - 122 - 60 * f) + "px) rotate(" + ((1 - reb(k)) * 30) + "deg) scale(" + (.2 + .8 * reb(k)) * (1 + .1 * Math.exp(-Math.abs(n - 31.6 - i * .04) / .07)) + ")";
    }

    // voladuras: ondas y chispas detrás de la presentadora
    [[0, 540, 1000], [3.2, 540, 700], [3.8, 540, 600], [45.02, 540, 600]].forEach(function (b, j) { onda(atras, n, b[0], b[1], b[2], 900, .7, "#ffcf5a"); chispas(atras, n, b[0], b[1], b[2], 130, 2100, 40 + j, FUEGO); luz(atras, b[1], b[2], 850, n >= b[0] ? .6 * Math.exp(-(n - b[0]) / .16) : 0, "255,180,70"); });
    chispas(atras, n, 46.5, 540, 420, 90, 1700, 50, FIESTA);
    atras.save(); atras.globalCompositeOperation = "lighter";
    POLVO.forEach(function (p) { atras.globalAlpha = .15 + .3 * p[5]; atras.fillStyle = p[5] < .5 ? "#ffd88a" : "#a9e6ee"; atras.beginPath(); atras.arc(p[0] + Math.sin(t * .7 + p[4]) * 30, ((p[1] - t * p[3]) % 1920 + 1920) % 1920, p[2], 0, 6.29); atras.fill(); });
    atras.restore();
  }
  window.__render = render;
  var reloj = { t: 0 }, tl = gsap.timeline({ paused: true, onUpdate: function () { render(tl.time()); } });
  tl.to(reloj, { t: D.DUR, duration: D.DUR, ease: "none" }, 0);
  window.__timelines = window.__timelines || {}; window.__timelines.main = tl;
  document.fonts.ready.then(function () { render(tl.time()); }); render(0);
})();
