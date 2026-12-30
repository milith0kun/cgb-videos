// Todo se calcula a partir del tiempo t: el render puede saltar a cualquier fotograma.
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var fx = $("fx").getContext("2d"), atras = $("atras").getContext("2d");
  var lim = function (v, a, b) { return Math.max(a === undefined ? 0 : a, Math.min(b === undefined ? 1 : b, v)); };
  var paso = function (t, a, d) { return lim((t - a) / d); };
  var suave = function (k) { return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
  var sale = function (k) { return 1 - Math.pow(1 - k, 3); };
  var rebote = function (k) { var c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
  var mezcla = function (a, b, k) { return a + (b - a) * k; };
  function azar(s) { return function () { s |= 0; s = s + 0x6D2B79F5 | 0; var x = Math.imul(s ^ s >>> 15, 1 | s); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }

  // cámara: [t, escala, foco x, foco y, escala de la presentadora]
  var CAM = [[0, 1.12, 540, 960, 1], [2.2, 1.0, 540, 1400, 1], [6.9, 1.07, 540, 1300, 1], [7.4, 1.0, 540, 1400, 1],
    [10.9, 1.08, 640, 1200, 1], [12.9, 1.0, 540, 1400, 1], [15.2, 1.07, 380, 1150, 1], [16.9, 1.05, 700, 1150, 1],
    [18.1, 1.07, 380, 1150, 1], [19.3, 1.07, 700, 1150, 1], [21.8, 1.05, 660, 1200, 1], [25.0, 1.0, 540, 1400, 1],
    [27.5, 1.0, 540, 1500, .9], [28.3, 1.03, 420, 1500, .9], [29.3, 1.02, 420, 1500, .9], [30.5, 1.03, 420, 1500, .9],
    [31.5, 1.03, 660, 1500, .9], [34.0, 1.0, 540, 1500, .9], [34.6, 1.0, 540, 1400, 1], [38.0, 1.08, 620, 1200, 1],
    [40.6, 1.0, 540, 1400, 1], [45.6, 1.06, 440, 1200, 1], [47.9, 1.0, 540, 1400, 1], [D.DUR, 1.06, 540, 1200, 1]];
  function camara(t) {
    var i = 0; while (i < CAM.length - 2 && t > CAM[i + 1][0]) i++;
    var a = CAM[i], b = CAM[i + 1], ini = Math.max(a[0], b[0] - .9), k = suave(paso(t, ini, b[0] - ini));
    return [1, 2, 3, 4].map(function (j) { return mezcla(a[j], b[j], k); });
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
  function enMano(p, k) { var i = lim(Math.floor(k * 30), 0, p.length - 1); return p[i]; }

  function render(t) {
    t = lim(t, 0, D.DUR);
    fx.clearRect(0, 0, 1080, 1920); atras.clearRect(0, 0, 1080, 1920);
    var c = camara(t), esc = c[0], ox = c[1], oy = c[2], ep = c[3];
    var sac = energia(t, .14), sx = Math.sin(t * 91) * 16 * sac, sy = Math.cos(t * 77) * 12 * sac;
    // transiciones en los cortes del fondo: barrido con desenfoque y fuga de luz ámbar
    var barr = 0, dir = 1, luz = 0, ic = -1;
    D.CORTES.forEach(function (x, i) {
      var d = t - x; if (Math.abs(d) < .3) { var k = 1 - Math.abs(d) / .3; if (k > barr) { barr = k; dir = (d < 0 ? -1 : 1) * (i % 2 ? -1 : 1); luz = k; ic = i; } }
    });
    var whip = ic >= 0 && ic % 2 === 0;
    $("mundo").style.transformOrigin = ox + "px " + oy + "px";
    var escT = esc + (sac * .02) + (Math.max(0, 1 - Math.abs(t - 24.65) / .25) + Math.max(0, 1 - Math.abs(t - 34.25) / .25)) * .05;
    $("mundo").style.transform = "translate(" + sx + "px," + sy + "px) scale(" + escT + ")";
    $("fondo-w").style.transform = "translateX(" + (whip ? dir * 110 * barr * barr : 0) + "px) scale(" + (1.12 + (whip ? 0 : .14 * barr * barr) + .03 * Math.sin(t * .35)) + ")";
    $("fondo-w").style.filter = barr > .02 ? "blur(" + (26 * barr * barr).toFixed(1) + "px) brightness(" + (1 + .5 * barr * barr) + ")" : "none";
    var soft = paso(t, 27.5, .5) * (1 - paso(t, 33.9, .5));
    $("dim").style.opacity = .5 * soft;
    $("persona-s").style.transformOrigin = "540px 1920px";
    $("persona-s").style.transform = "scale(" + ep + ")";
    // luz de borde cálida durante explosiones y efectos
    var rim = lim(energia(t, .9) + (t > 9.2 && t < 12.9 ? .35 : 0) + (t > 34.3 && t < 40.5 ? .25 : 0));
    $("persona-w").style.filter = rim > .03 ? "drop-shadow(-7px -2px 9px rgba(77,196,211," + (.8 * rim).toFixed(3) + ")) drop-shadow(7px 0 12px rgba(20,98,135," + (.55 * rim).toFixed(3) + "))" : "none";

    // gancho
    var h = $("hook");
    if (t < 7.05) {
      var sube = suave(paso(t, 1.9, .6)), sal = paso(t, 6.75, .3);
      h.style.opacity = 1 - sal;
      h.style.transform = "translateY(" + (mezcla(560, 285, sube) - 60 * sal) + "px) scale(" + mezcla(1, .58, sube) * (1 + .18 * (1 - sale(paso(t, 0, .45)))) + ")";
    } else h.style.opacity = 0;
    var lg = $("logo"), kl = suave(paso(t, 1.8, .55));
    lg.style.opacity = 1; lg.style.width = mezcla(480, 340, kl) + "px"; lg.style.left = mezcla(300, 370, kl) + "px"; lg.style.top = mezcla(230, 135, kl) + "px";

    D.TIT.forEach(function (x, i) {
      var el = $("t" + i), a = x[0], b = x[1];
      if (t < a || t > b) { el.style.opacity = 0; return; }
      var k = paso(t, a, .3), s = paso(t, b - .16, .16), p = el.children;
      el.style.opacity = 1 - s;
      for (var j = 0; j < p.length; j++) {
        var kj = paso(t, a + j * .09, .34);
        p[j].style.opacity = lim(kj * 3);
        p[j].style.transform = "translateY(" + ((1 - sale(kj)) * 60 - s * 30) + "px) scale(" + (1 + .28 * (1 - rebote(kj))) + ")";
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
      var s = (.3 + .7 * rebote(nace)) * (1 - .4 * fin);
      el.style.opacity = lim(nace * 3) * (1 - fin);
      el.style.transform = "translate(" + (q[0] - o.s / 2) + "px," + (q[1] - o.s / 2) + "px) scale(" + s + ")";
      sprite(el, Math.round(e * 22) + i * 5);
      resplandor(fx, mano[0], mano[1], 120, .35 * (1 - fin), "77,196,211");
      chispas(fx, t, o.a, mano[0], mano[1], 30, 800, 300 + i);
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
      el.style.transform = "translate(" + (x - 165) + "px," + (y - 118 - 40 * fin) + "px) scale(" + s + ")";
      chispas(fx, t, q.a, mano[0], mano[1], 46, 900, 500 + i);
      resplandor(fx, mano[0], mano[1], 190, .7 * (1 - paso(t, q.a, .45)) + .25 * (1 - viaja), "77,196,211");
      onda(fx, t, q.b + .42, q.x, q.y, 190, .35);
    });
    var ia = $("ia"), ki = paso(t, 32.85, .3), fi = paso(t, 33.85, .16);
    ia.style.opacity = t < 32.85 ? 0 : lim(ki * 3) * (1 - fi);
    ia.style.transform = "translate(" + (1080 - 165) + "px,690px) scale(" + rebote(ki) + ")";
    sprite(ia, Math.round((t - 32.85) * 20));
    chispas(fx, t, 32.85, 990, 760, 34, 800, 900); onda(fx, t, 32.85, 990, 760, 150, .5);

    // cierre
    var cta = $("cta"), kc = paso(t, 48.25, .45);
    cta.style.opacity = lim(kc * 3);
    cta.style.transform = "scale(" + (t < 48.25 ? .6 : (.6 + .4 * rebote(kc)) * (1 + .022 * Math.sin((t - 48.7) * 7) * paso(t, 48.7, .2))) + ")";
    $("brillo").style.transform = "translateX(" + mezcla(-200, 1050, ((t - 48.6) % 1.1) / 1.1) + "px) skewX(-20deg)";

    // detonaciones
    onda(fx, t, .25, 540, 850, 700, .8); chispas(fx, t, .25, 540, 850, 150, 2100, 11);
    onda(atras, t, 2.22, 540, 420, 760, .8); chispas(fx, t, 2.22, 540, 400, 110, 1800, 12);
    onda(fx, t, 37.95, 885, 610, 520, .7); chispas(fx, t, 37.95, 885, 610, 100, 1500, 13);
    onda(atras, t, 48.3, 540, 400, 760, .8); chispas(fx, t, 48.3, 540, 400, 130, 1900, 14);
    resplandor(fx, 540, 850, 900, .75 * (t < .25 ? 0 : Math.exp(-(t - .25) / .14)), "77,196,211");
    resplandor(atras, 540, 500, 1000, .7 * energia(t, .25), "77,196,211");
    if (luz > .02) {
      var px = ic % 2 ? mezcla(1400, -300, lim((t - D.CORTES[ic] + .3) / .6)) : mezcla(-300, 1400, lim((t - D.CORTES[ic] + .3) / .6));
      resplandor(atras, px, 620, 900, .85 * luz, "77,196,211");
      resplandor(fx, px, 250, 520, .28 * luz, "180,235,245");
      var r = azar(40 + ic); atras.save(); atras.globalCompositeOperation = "lighter"; atras.fillStyle = "#4dc4d3";
      for (var i = 0; i < 70; i++) { atras.globalAlpha = luz * r(); atras.beginPath(); atras.arc(px + (r() - .5) * 500, r() * 1920, 2 + r() * 6, 0, 6.29); atras.fill(); }
      atras.restore();
    }
    polvo(atras, t);

  }
  window.__render = render;
  var reloj = { t: 0 }, tl = gsap.timeline({ paused: true, onUpdate: function () { render(tl.time()); } });
  tl.to(reloj, { t: D.DUR, duration: D.DUR, ease: "none" }, 0);
  window.__timelines = window.__timelines || {}; window.__timelines.main = tl;
  document.fonts.ready.then(function () { render(tl.time()); });
  render(0);
})();
