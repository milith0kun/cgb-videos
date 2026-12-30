// Todo se calcula a partir del tiempo t: el render puede saltar a cualquier fotograma.
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var fx = $("fx").getContext("2d"), atras = $("atras").getContext("2d"), cort = $("cort").getContext("2d");
  var lim = function (v, a, b) { return Math.max(a === undefined ? 0 : a, Math.min(b === undefined ? 1 : b, v)); };
  var paso = function (t, a, d) { return lim((t - a) / d); };
  var suave = function (k) { return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
  var sale = function (k) { return 1 - Math.pow(1 - k, 3); };
  var rebote = function (k) { var c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
  var mezcla = function (a, b, k) { return a + (b - a) * k; };
  function azar(s) { return function () { s |= 0; s = s + 0x6D2B79F5 | 0; var x = Math.imul(s ^ s >>> 15, 1 | s); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }

  // cámara: [t, escala, foco x, foco y, presentadora, giro°, duración del movimiento]
  var CAM = [[0, 1.3, 540, 900, 1, 0, .01], [.1, 1.02, 540, 1200, 1, 0, 1.8], [2.2, 1.0, 540, 1400, .86, 0, .5], [4.4, 1.14, 540, 1000, 1, -1.2, .35],
    [7.0, 1.3, 540, 950, 1, 0, .22], [8.4, 1.0, 540, 1400, .88, 0, .8], [9.95, 1.26, 450, 1000, 1, 1.5, .25], [11.45, 1.32, 560, 960, 1, -1.5, .2],
    [12.9, 1.0, 540, 1400, .86, 0, .6], [14.85, 1.2, 330, 950, 1, 1.2, .3], [16.4, 1.04, 540, 1400, 1, 0, .45], [18.05, 1.16, 300, 1300, 1, -1.5, .25],
    [19.6, 1.18, 760, 1000, 1, 1.5, .28], [21.3, 1.0, 540, 1400, .9, 0, .5], [23.2, 1.3, 540, 950, 1, 0, 1.4], [24.7, 1.0, 540, 1400, .86, 0, .3],
    [26.1, 1.24, 480, 1000, 1, -1.2, .2], [27.4, 1.0, 540, 1500, .9, 0, .5], [28.9, 1.0, 510, 1500, .86, 0, 1.2], [31.3, 1.0, 570, 1500, .9, 0, 1.2],
    [34.2, 1.28, 540, 950, 1, 0, .25], [36.1, 1.1, 420, 1100, 1, 1.2, .35], [38.55, 1.0, 540, 1400, .86, 0, .25], [40.3, 1.3, 540, 930, 1, -1.5, .2],
    [41.05, 1.04, 400, 1400, 1, 0, .4], [42.6, 1.18, 540, 1000, 1, 1, 1.0], [43.25, 1.05, 700, 1400, 1, 0, .3], [45.2, 1.0, 540, 1400, .86, 0, .5],
    [47.05, 1.3, 520, 950, 1, -1.5, .2], [48.25, 1.0, 540, 1400, .92, 0, .35], [48.9, 1.1, 540, 1200, .92, 0, 1.4]];
  function pose(i, t) {
    var b = CAM[i]; if (i === 0) return b.slice(1, 6);
    var a = pose(i - 1, b[0]), k = paso(t, b[0], b[6]); k = b[6] < .4 ? 1 - Math.pow(1 - k, 4) : suave(k);
    return a.map(function (v, j) { return mezcla(v, b[j + 1], k); });
  }
  function camara(t) {
    var i = 0; while (i < CAM.length - 1 && t >= CAM[i + 1][0]) i++;
    var c = pose(i, t);
    if (c[0] > 1.02) c[0] += Math.min(.05, .016 * (t - CAM[i][0]));   // deriva lenta
    return c;
  }

  // golpes (sacudida, destello y luz de borde)
  var GOLPES = [[.25, 1], [2.25, 1], [9.2, .5], [10.9, .5], [16.95, .8], [27.9, .35], [37.95, .9], [48.3, 1]];
  function energia(t, caida) { return GOLPES.reduce(function (e, g) { return t >= g[0] ? Math.max(e, g[1] * Math.exp(-(t - g[0]) / caida)) : e; }, 0); }

  function chispas(ctx, t, t0, x, y, n, vel, semilla) {
    var e = t - t0; if (e < 0 || e > 1.1) return;
    var r = azar(semilla), g = 900;
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
    for (var i = 0; i < n; i++) {
      var ang = r() * Math.PI * 2, v = vel * (.3 + .7 * r()), vida = .35 + .7 * r(), col = r();
      if (e > vida) continue;
      var f = function (s) { return [x + Math.cos(ang) * v * s * Math.exp(-s), y + Math.sin(ang) * v * s * Math.exp(-s) + g * s * s * .5]; };
      var p = f(e), q = f(Math.max(0, e - .045));
      ctx.strokeStyle = col < .33 ? "#146287" : col < .7 ? "#4dc4d3" : "#e8fbff";
      ctx.globalAlpha = 1 - e / vida; ctx.lineWidth = 2 + 4 * r() * (1 - e / vida);
      ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(p[0], p[1]); ctx.stroke();
    }
    ctx.restore();
  }
  function onda(ctx, t, t0, x, y, max, dur) {
    var k = paso(t, t0, dur); if (t < t0 || k >= 1) return;
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    [[34, .22, "#146287"], [14, .6, "#4dc4d3"], [4, 1, "#e8fbff"]].forEach(function (c) {
      ctx.lineWidth = c[0] * (1 - k) + 1; ctx.globalAlpha = c[1] * (1 - k); ctx.strokeStyle = c[2];
      ctx.beginPath(); ctx.arc(x, y, 20 + max * sale(k), 0, Math.PI * 2); ctx.stroke();
    });
    ctx.restore();
  }
  function resplandor(ctx, x, y, r, a, color) {
    if (a <= .005) return;
    var g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, "rgba(" + color + "," + a + ")"); g.addColorStop(1, "rgba(" + color + ",0)");
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); ctx.restore();
  }
  var POLVO = (function () { var r = azar(7), a = []; for (var i = 0; i < 90; i++) a.push([r() * 1080, r() * 1920, 1 + r() * 4, 18 + r() * 60, r() * 6.28, r()]); return a; })();
  function polvo(ctx, t) {
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    POLVO.forEach(function (p) {
      var y = ((p[1] - t * p[3]) % 1920 + 1920) % 1920, x = p[0] + Math.sin(t * .7 + p[4]) * 30;
      ctx.globalAlpha = .18 + .25 * p[5]; ctx.fillStyle = p[5] < .6 ? "#4dc4d3" : "#c9dbe8";
      ctx.beginPath(); ctx.arc(x, y, p[2], 0, 6.29); ctx.fill();
    });
    ctx.restore();
  }
  function sprite(el, f) { f = ((f % 48) + 48) % 48; el.style.backgroundPosition = ((f % 8) / 7 * 100) + "% " + (Math.floor(f / 8) / 5 * 100) + "%"; }
  function trazo(el, e, k) {
    el.querySelectorAll("path").forEach(function (p, n) { p.style.strokeDashoffset = (1 - sale(lim(k * 1.6 - (n >> 1) * .07))).toFixed(3); });
    el.querySelectorAll("g.g").forEach(function (g) { g.style.transform = "rotate(" + (e * 110 % 360).toFixed(1) + "deg)"; });
    el.querySelectorAll("g.l").forEach(function (g) { g.style.transform = "scale(" + (1 + .09 * Math.sin(e * 11)).toFixed(3) + ")"; });
  }
  // haz holográfico y anillos en la palma: el ícono sale de su mano
  function haz(m, x, y, w, a, e) {
    if (a <= .01) return;
    fx.save(); fx.globalCompositeOperation = "lighter";
    var g = fx.createLinearGradient(m[0], m[1], x, y); g.addColorStop(0, "rgba(77,196,211," + .55 * a + ")"); g.addColorStop(1, "rgba(77,196,211,0)");
    fx.fillStyle = g; fx.beginPath(); fx.moveTo(m[0] - 8, m[1]); fx.lineTo(x - w, y); fx.lineTo(x + w, y); fx.lineTo(m[0] + 8, m[1]); fx.fill();
    fx.strokeStyle = "#e8fbff"; fx.lineWidth = 3;
    for (var i = 0; i < 2; i++) { var k = (e * 1.4 + i * .5) % 1; fx.globalAlpha = a * (1 - k); fx.beginPath(); fx.ellipse(m[0], m[1], 14 + 70 * k, 5 + 22 * k, 0, 0, 6.29); fx.stroke(); }
    fx.restore();
  }
  // transiciones: cuchillas diagonales, iris, persianas y glitch
  function cortina(tipo, k) {
    var c = cort, v = suave(k), pico = Math.sin(k * Math.PI);
    c.save();
    if (tipo === 0) {
      [["#146287", 0], ["#4dc4d3", .11], ["#092a60", .22]].forEach(function (b) {
        var x = -900 + 2600 * lim(v * 1.25 - b[1]); c.fillStyle = b[0]; c.globalAlpha = .94;
        c.beginPath(); c.moveTo(x, 0); c.lineTo(x + 280, 0); c.lineTo(x - 140, 1920); c.lineTo(x - 420, 1920); c.fill();
      });
    } else if (tipo === 1) {
      c.strokeStyle = "#4dc4d3"; c.globalAlpha = pico; c.lineWidth = 80 * pico + 4; c.beginPath(); c.arc(540, 900, 1500 * v, 0, 6.29); c.stroke();
      c.strokeStyle = "#e8fbff"; c.lineWidth = 10; c.beginPath(); c.arc(540, 900, 1500 * v * .8, 0, 6.29); c.stroke();
    } else if (tipo === 2) {
      for (var i = 0; i < 12; i++) { var alto = 14 + 66 * pico; var w = 1080 * lim(pico * 1.5 - (i % 3) * .18); c.fillStyle = i % 2 ? "#092a60" : "#146287"; c.globalAlpha = .85; c.fillRect(i % 2 ? 1080 - w : 0, i * 160 + 80 - alto / 2, w, alto); }
    } else {
      var r = azar(Math.floor(k * 12) + 5);
      for (var j = 0; j < 26; j++) { c.fillStyle = r() < .5 ? "#4dc4d3" : r() < .5 ? "#e8fbff" : "#146287"; c.globalAlpha = pico * (.25 + .6 * r()); c.fillRect(r() * 1080 - 300, r() * 1920, 200 + r() * 900, 4 + r() * 40); }
    }
    c.restore();
  }
  function enMano(p, k) { var i = lim(Math.floor(k * 30), 0, p.length - 1); return p[i]; }

  function render(t) {
    t = lim(t, 0, D.DUR);
    fx.clearRect(0, 0, 1080, 1920); atras.clearRect(0, 0, 1080, 1920); cort.clearRect(0, 0, 1080, 1920);
    var c = camara(t), esc = c[0], ox = c[1], oy = c[2], ep = c[3];
    var sac = energia(t, .14), sx = Math.sin(t * 91) * 16 * sac, sy = Math.cos(t * 77) * 12 * sac;
    // transiciones en los cortes del fondo: barrido con desenfoque y fuga de luz ámbar
    var barr = 0, ic = -1, dc = 0;
    D.CORTES.forEach(function (x, i) { var d = t - x; if (Math.abs(d) < .24) { var k = 1 - Math.abs(d) / .24; if (k > barr) { barr = k; ic = i; dc = (d + .24) / .48; } } });
    $("mundo").style.transformOrigin = ox + "px " + oy + "px";
    var escT = esc + (sac * .02) + (Math.max(0, 1 - Math.abs(t - 24.65) / .25) + Math.max(0, 1 - Math.abs(t - 34.25) / .25)) * .05;
    $("mundo").style.transform = "translate(" + sx + "px," + sy + "px) rotate(" + (c[4] * lim((escT - 1) / .12)).toFixed(3) + "deg) scale(" + escT + ")";
    // fondo en contramovimiento: cuando la cámara se aleja, el fondo se acerca
    $("fondo-w").style.transform = "translateX(" + (-(ox - 540) * .12) + "px) scale(" + (1.1 + (1 - ep) * .9 + .16 * barr * barr + .03 * Math.sin(t * .35)) + ")";
    $("fondo-w").style.filter = barr > .02 ? "blur(" + (18 * barr * barr).toFixed(1) + "px) brightness(" + (1 + .6 * barr) + ")" : "none";
    var soft = paso(t, 27.5, .5) * (1 - paso(t, 33.9, .5));
    $("dim").style.opacity = .5 * soft;
    $("persona-s").style.transformOrigin = "540px 1920px";
    $("persona-s").style.transform = "scale(" + ep + ")";
    // luz de borde cálida durante explosiones y efectos
    var rim = lim(energia(t, .9) + (t > 9.2 && t < 12.9 ? .35 : 0) + (t > 34.3 && t < 40.5 ? .25 : 0));
    $("persona-w").style.filter = rim > .03 ? "drop-shadow(-7px -2px 9px rgba(77,196,211," + (.8 * rim).toFixed(3) + ")) drop-shadow(7px 0 12px rgba(20,98,135," + (.55 * rim).toFixed(3) + "))" : "none";

    var h = $("hook");
    if (t < 7.05) {
      var sube = suave(paso(t, 1.9, .5)), sal = paso(t, 4.15, .3);
      h.style.opacity = 1 - sal;
      h.style.transform = "translateY(" + mezcla(560, 285, sube) + "px) scale(" + mezcla(1, .58, sube) * (1 + .5 * sal) + ")";
      [["h1", .05, -1100, 0], ["h2", .3, 1100, 0], ["h3", .6, 0, 1]].forEach(function (x) {
        var k = paso(t, x[1], .4), e = $(x[0]);
        e.style.opacity = lim(k * 3);
        e.style.transform = "translateX(" + x[2] * (1 - sale(k)) + "px) scale(" + (x[3] ? 1 + 2.2 * (1 - rebote(k)) : 1) + ")";
      });
    } else h.style.opacity = 0;
    var lg = $("logo"), kl = suave(paso(t, 1.8, .55));
    lg.style.opacity = 1; lg.style.width = mezcla(480, 340, kl) + "px"; lg.style.left = mezcla(300, 370, kl) + "px"; lg.style.top = mezcla(230, 135, kl) + "px";

    D.TIT.forEach(function (x, i) {
      var el = $("t" + i), a = x[0], b = x[1];
      if (t < a || t > b) { el.style.opacity = 0; return; }
      var k = paso(t, a, .3), s = paso(t, b - .16, .16), p = el.children, modo = i % 3;
      el.style.opacity = 1 - s;
      for (var j = 0; j < p.length; j++) {
        var kj = paso(t, a + j * .12, .42), r = 1 - sale(kj), lado = j % 2 ? 1 : -1;
        p[j].style.opacity = lim(kj * 2.5);
        p[j].style.filter = r > .03 ? "blur(" + (14 * r).toFixed(1) + "px)" : "none";
        p[j].style.transform = modo === 0 ? "translateX(" + (lado * 800 * r - lado * 500 * s) + "px) skewX(" + (-18 * lado * r) + "deg)"
          : modo === 1 ? "perspective(900px) rotateX(" + (100 * (1 - rebote(kj)) - 90 * s) + "deg)"
          : "scale(" + (1 + 1.3 * r + .25 * s) + ")";
      }
      if (k < 1) resplandor(fx, 540, 320, 420, .18 * (1 - k), "77,196,211");
      chispas(fx, t, a + .08, 540, 380, 26, 1100, 100 + i);
    });

    var pant = function (p) { var px = 540 + (p[0] - 540) * ep, py = 1920 + (p[1] - 1920) * ep; return [ox + (px - ox) * escT + sx, oy + (py - oy) * escT + sy]; };
    // junto a la mano y por encima; si taparía el rostro se corre hacia fuera
    var enLaMano = function (m, lado, w, h) {
      var x = m[0], y = m[1] - h * .42, c0 = pant([370, 650]), c1 = pant([710, 950]);
      if (y + h * .4 > c0[1] && y - h * .4 < c1[1] && x + w * .4 > c0[0] && x - w * .4 < c1[0]) x = lado === "izq" ? c0[0] - w * .42 : c1[0] + w * .42;
      return [lim(x, w * .48 + 8, 1072 - w * .48), lim(y, 420 + h * .2, 1330)];
    };
    D.ICONOS.forEach(function (o, i) {
      var el = $("i" + i);
      if (t < o.a || t > o.b) { el.style.opacity = 0; return; }
      var e = t - o.a, nace = paso(t, o.a, .18), fin = o.b >= D.DUR ? 0 : paso(t, o.b - .08, .08);
      var mano = pant(enMano(o.p, e)), q = enLaMano(mano, o.lado, o.s, o.s);
      var fy = q[1] - o.s * .05 + Math.sin(e * 5) * 7;
      el.style.opacity = lim(nace * 4) * (1 - fin);
      el.style.transform = "translate(" + (q[0] - o.s / 2) + "px," + (fy - o.s / 2) + "px) scale(" + (.82 + .18 * rebote(nace)) * (1 + .35 * fin) + ")";
      trazo(el, e, paso(t, o.a, .5));
      haz(mano, q[0], fy + o.s * .36, o.s * .38, lim(nace * 2) * (1 - fin), e);
    });

    D.CAPS.forEach(function (q, i) {
      var el = $("c-" + q.id), fin = paso(t, 33.85 + i * .015, .16);
      if (t < q.a || fin >= 1) { el.style.opacity = 0; return; }
      var nace = paso(t, q.a, .24), viaja = suave(paso(t, q.b, .42)), chico = .82;
      var mano = pant(enMano(q.p, Math.min(t, q.b) - q.a)), h = enLaMano(mano, q.lado, 330 * chico, 236 * chico);
      var lado = h[1] > 760 ? (h[0] < 540 ? -60 : 1140) : (h[0] + q.x) / 2, v = viaja, u = 1 - v;
      var x = u * u * h[0] + 2 * u * v * lado + v * v * q.x, y = mezcla(h[1], q.y, viaja);
      var s = mezcla(chico * (.3 + .7 * rebote(nace)), 1, viaja);
      el.style.opacity = lim(nace * 3) * (1 - fin);
      el.style.transform = "translate(" + (x - 165) + "px," + (y - 118 - 40 * fin) + "px) perspective(900px) rotateY(" + (90 * (1 - sale(paso(t, q.a, .3)))).toFixed(1) + "deg) scale(" + s + ")";
      el.style.backfaceVisibility = "visible";
      chispas(fx, t, q.a, mano[0], mano[1], 46, 900, 500 + i);
      resplandor(fx, mano[0], mano[1], 190, .7 * (1 - paso(t, q.a, .45)) + .25 * (1 - viaja), "77,196,211");
      onda(fx, t, q.b + .42, q.x, q.y, 190, .35);
    });
    var ia = $("ia"), ki = paso(t, 32.85, .3), fi = paso(t, 33.85, .16);
    ia.style.opacity = t < 32.85 ? 0 : lim(ki * 3) * (1 - fi);
    ia.style.transform = "translate(" + (1080 - 165) + "px,690px) scale(" + rebote(ki) + ")";
    trazo(ia, t - 32.85, paso(t, 32.85, .5));
    chispas(fx, t, 32.85, 990, 760, 34, 800, 900); onda(fx, t, 32.85, 990, 760, 150, .5);

    // cierre
    var cta = $("cta"), kc = paso(t, 48.25, .45);
    cta.style.opacity = lim(kc * 3);
    cta.style.transform = "perspective(1100px) rotateX(" + (95 * (1 - rebote(kc))).toFixed(1) + "deg) scale(" + (t < 48.25 ? .6 : (.6 + .4 * rebote(kc)) * (1 + .022 * Math.sin((t - 48.7) * 7) * paso(t, 48.7, .2))) + ")";
    $("brillo").style.transform = "translateX(" + mezcla(-200, 1050, ((t - 48.6) % 1.1) / 1.1) + "px) skewX(-20deg)";

    // detonaciones
    onda(fx, t, .25, 540, 850, 700, .8); chispas(fx, t, .25, 540, 850, 150, 2100, 11);
    onda(atras, t, 2.22, 540, 420, 760, .8); chispas(fx, t, 2.22, 540, 400, 110, 1800, 12);
    onda(fx, t, 37.95, 885, 610, 520, .7); chispas(fx, t, 37.95, 885, 610, 100, 1500, 13);
    onda(atras, t, 48.3, 540, 400, 760, .8); chispas(fx, t, 48.3, 540, 400, 130, 1900, 14);
    resplandor(fx, 540, 850, 900, .75 * (t < .25 ? 0 : Math.exp(-(t - .25) / .14)), "77,196,211");
    resplandor(atras, 540, 500, 1000, .7 * energia(t, .25), "77,196,211");
    if (ic >= 0) cortina(ic % 4, dc);
    polvo(atras, t);

  }
  window.__render = render;
  var reloj = { t: 0 }, tl = gsap.timeline({ paused: true, onUpdate: function () { render(tl.time()); } });
  tl.to(reloj, { t: D.DUR, duration: D.DUR, ease: "none" }, 0);
  window.__timelines = window.__timelines || {}; window.__timelines.main = tl;
  document.fonts.ready.then(function () { render(tl.time()); });
  render(0);
})();
