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
    [27.5, 1.0, 540, 1400, .93], [28.3, 1.04, 380, 1500, .93], [29.3, 1.04, 700, 1500, .93], [30.5, 1.04, 380, 1500, .93],
    [31.5, 1.04, 700, 1500, .93], [33.8, 1.0, 540, 1400, .93], [34.6, 1.0, 540, 1400, 1], [38.0, 1.08, 620, 1200, 1],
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
      ctx.strokeStyle = col < .33 ? "#ff5500" : col < .7 ? "#ffaa00" : "#ffe38a";
      ctx.globalAlpha = 1 - e / vida; ctx.lineWidth = 2 + 4 * r() * (1 - e / vida);
      ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(p[0], p[1]); ctx.stroke();
    }
    ctx.restore();
  }
  function onda(ctx, t, t0, x, y, max, dur) {
    var k = paso(t, t0, dur); if (t < t0 || k >= 1) return;
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    [[34, .22, "#ff5500"], [14, .6, "#ffaa00"], [4, 1, "#fff0c0"]].forEach(function (c) {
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
      ctx.globalAlpha = .18 + .25 * p[5]; ctx.fillStyle = p[5] < .6 ? "#ffaa00" : "#d8b890";
      ctx.beginPath(); ctx.arc(x, y, p[2], 0, 6.29); ctx.fill();
    });
    ctx.restore();
  }
  function sprite(el, f) { f = ((f % 48) + 48) % 48; el.style.backgroundPosition = ((f % 8) / 7 * 100) + "% " + (Math.floor(f / 8) / 5 * 100) + "%"; }
  function enMano(p, k) { var i = lim(Math.floor(k * 30), 0, p.length - 1); return p[i]; }

  var subAct = -1;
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
    $("persona-w").style.filter = rim > .03 ? "drop-shadow(-7px -2px 9px rgba(255,130,0," + (.8 * rim).toFixed(3) + ")) drop-shadow(7px 0 12px rgba(255,80,0," + (.55 * rim).toFixed(3) + "))" : "none";

    // gancho
    var h = $("hook");
    if (t < 7.05) {
      var sube = suave(paso(t, 1.9, .6)), sal = paso(t, 6.75, .3);
      h.style.opacity = 1 - sal;
      h.style.transform = "translateY(" + (mezcla(560, 200, sube) - 60 * sal) + "px) scale(" + mezcla(1, .66, sube) * (1 + .18 * (1 - sale(paso(t, 0, .45)))) + ")";
    } else h.style.opacity = 0;
    var lg = $("logo");
    var lo = t < 2.2 ? 1 - paso(t, 1.85, .3) : paso(t, 47.95, .4);
    lg.style.opacity = lo;
    lg.style.width = t < 10 ? "480px" : "300px"; lg.style.left = t < 10 ? "300px" : "390px"; lg.style.top = t < 10 ? "230px" : "158px";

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
      if (k < 1) resplandor(fx, 540, 320, 420, .18 * (1 - k), "255,120,0");
      chispas(fx, t, a + .08, 540, 380, 26, 1100, 100 + i);
    });

    D.ICONOS.forEach(function (o, i) {
      var el = $("i" + i);
      if (t < o.a || t > o.b) { el.style.opacity = 0; return; }
      var e = t - o.a, nace = paso(t, o.a, .32), viaja = suave(paso(t, o.a + .25, .5)), fin = o.b >= D.DUR ? 0 : paso(t, o.b - .18, .18);
      var m = enMano(o.p, e), mx = m[0], my = m[1];
      mx = lim(ox + (mx - ox) * escT, 130, 950); my = lim(oy + (my - oy) * escT - 40, 480, 1180);
      if (mx > 300 && mx < 780 && my > 520 && my < 1100) mx = o.x < 540 ? 190 : 890;
      var x = mezcla(mx, o.x, viaja), y = mezcla(my, o.y, viaja) + Math.sin(e * 2.6 + i) * 9 * viaja;
      var s = (.25 + .75 * rebote(nace)) * (1 - .4 * fin);
      el.style.opacity = lim(nace * 3) * (1 - fin);
      el.style.transform = "translate(" + (x - o.s / 2) + "px," + (y - o.s / 2) + "px) scale(" + s + ")";
      sprite(el, Math.round(e * 22) + i * 5);
      resplandor(atras, o.x, o.y, o.s * .75, .26 * viaja * (1 - fin), "255,110,0");
      chispas(fx, t, o.a, mx, my, 30, 900, 300 + i);
      onda(fx, t, o.a + .7, o.x, o.y, o.s * .62, .45);
    });

    D.CAPS.forEach(function (q, i) {
      var el = $("c-" + q.id), fin = paso(t, 33.95 + i * .03, .25);
      if (t < q.a || fin >= 1) { el.style.opacity = 0; return; }
      var e = t - q.a, nace = paso(t, q.a, .3), viaja = suave(paso(t, q.a + .38, .55));
      var m = enMano(q.p, e), mx = ox + ((540 + (m[0] - 540) * ep) - ox) * escT, my = oy + ((1920 + (m[1] - 1920) * ep) - oy) * escT;
      var hx = lim(mx, 180, 900), hy = my - 80;
      if (hx > 290 && hx < 790 && hy > 520 && hy < 1120) hx = hx < 540 ? 170 : 910;
      var lado = hx < 540 ? -170 : 1250, v = viaja, u = 1 - v;
      var x = u * u * hx + 2 * u * v * lado + v * v * q.x, y = mezcla(hy, q.y, viaja) + Math.sin(t * 2 + i * 1.3) * 5 * viaja;
      var s = mezcla(.2 + .55 * rebote(nace), 1, viaja);
      el.style.opacity = lim(nace * 3) * (1 - fin);
      el.style.transform = "translate(" + (x - 165) + "px," + (y - 118 - 60 * fin) + "px) scale(" + s + ")";
      chispas(fx, t, q.a, mx, my, 46, 1000, 500 + i);
      resplandor(fx, mx, my, 190, .7 * (1 - paso(t, q.a, .45)), "255,190,40");
      onda(fx, t, q.a + .9, q.x, q.y, 190, .4);
    });
    var ia = $("ia"), ki = paso(t, 33.1, .35), fi = paso(t, 33.95, .25);
    ia.style.opacity = t < 33.1 ? 0 : lim(ki * 3) * (1 - fi);
    ia.style.transform = "translate(" + (1080 - 165) + "px,599px) scale(" + rebote(ki) + ")";
    sprite(ia, Math.round((t - 33.1) * 20));
    chispas(fx, t, 33.1, 990, 674, 34, 800, 900); onda(fx, t, 33.1, 990, 674, 170, .5);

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
    resplandor(fx, 540, 850, 900, .75 * (t < .25 ? 0 : Math.exp(-(t - .25) / .14)), "255,150,30");
    resplandor(atras, 540, 500, 1000, .7 * energia(t, .25), "255,110,0");
    if (luz > .02) {
      var px = ic % 2 ? mezcla(1400, -300, lim((t - D.CORTES[ic] + .3) / .6)) : mezcla(-300, 1400, lim((t - D.CORTES[ic] + .3) / .6));
      resplandor(atras, px, 620, 900, .85 * luz, "255,150,20");
      resplandor(fx, px, 250, 520, .28 * luz, "255,180,60");
      var r = azar(40 + ic); atras.save(); atras.globalCompositeOperation = "lighter"; atras.fillStyle = "#ffaa00";
      for (var i = 0; i < 70; i++) { atras.globalAlpha = luz * r(); atras.beginPath(); atras.arc(px + (r() - .5) * 500, r() * 1920, 2 + r() * 6, 0, 6.29); atras.fill(); }
      atras.restore();
    }
    polvo(atras, t);

    // subtítulos
    var n = -1; D.SUBS.forEach(function (b, i) { if (t >= b.a && t < b.b) n = i; });
    var sub = $("sub");
    if (n !== subAct) { sub.innerHTML = n < 0 ? "" : D.SUBS[n].w.map(function (w) { return '<i class="' + (w[2] ? "k" : "") + '">' + w[1] + "</i>"; }).join(""); subAct = n; }
    if (n >= 0) {
      var b = D.SUBS[n], ks = paso(t, b.a, .16);
      sub.style.transform = "translateY(" + (1 - sale(ks)) * 26 + "px) scale(" + (.92 + .08 * sale(ks)) + ")";
      for (var j = 0; j < b.w.length; j++) {
        var on = t >= b.w[j][0] && (j + 1 >= b.w.length || t < b.w[j + 1][0]);
        sub.children[j].className = (b.w[j][2] ? "k" : "") + (on ? " on" : "");
      }
    }
  }
  window.__render = render;
  var reloj = { t: 0 }, tl = gsap.timeline({ paused: true, onUpdate: function () { render(tl.time()); } });
  tl.to(reloj, { t: D.DUR, duration: D.DUR, ease: "none" }, 0);
  window.__timelines = window.__timelines || {}; window.__timelines.main = tl;
  document.fonts.ready.then(function () { render(tl.time()); });
  render(0);
})();
