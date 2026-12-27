/* Lab dışı simülasyonlar, telefon (en çok 720 px): tek parça küçülmüş çizim yerine, çizimin parçaları okunur boyutta alt alta gösterilir.
   Çizimi ve fiziği değiştirmez: özgün canvas görünmez yerde çalışmayı sürdürür, buradaki parçalar ondan kopyalanır. */
(function () {
  'use strict';
  var m = location.pathname.match(/\/sim\/([^\/.]+)\.html/), KEY = m && m[1];
  /* düğme yazıları lablarla aynı: ▶ Başlat / ⏸ Durdur / ▶ Devam, ↺ Sıfırla (yalnız yazı; davranış aynı) */
  (function () {
    function y() {
      var sb = document.getElementById('startBtn') || document.getElementById('btnGo'), rb = document.getElementById('resetBtn') || document.getElementById('btnReset');
      if (!sb) return; var r;
      if (sb.id === 'btnGo') r = sb.getAttribute('aria-pressed') === 'true';
      else { try { r = !!(0, eval)('running'); } catch (e) { return; } }
      if (r) y.b = 1;
      var t = r ? '⏸ Durdur' : (y.b ? '▶ Devam' : '▶ Başlat');
      if (sb.textContent !== t) sb.textContent = t;
      if (rb && rb.textContent !== '↺ Sıfırla') rb.textContent = '↺ Sıfırla';
      if (rb && !rb._ps) { rb._ps = 1; rb.addEventListener('click', function () { y.b = 0; setTimeout(y, 30); }); }
    }
    setInterval(y, 250); document.addEventListener('DOMContentLoaded', y);
  })();
  /* sahne yazı büyütme: sığdırılmış telefon görünümünde sahne bölgesindeki (y 64-304) rich() yazıları TSF katı büyük çizilir, sahne dışına taşmaz */
  var TSF = 1;
  function redr() { if (window.SIM && typeof window.SIM.draw === 'function') { try { window.SIM.draw(); } catch (e) { } } }
  (function () {
    if (!KEY || window.SIM) return;
    function sar() { var f = window.rich; if (typeof f !== 'function' || f._ts) return;
      var g = function (str, x, y, o) {
        if (TSF !== 1 && y >= 64 && y <= 304 && typeof str === 'string') {
          o = Object.assign({}, o || {}); var sz = (o.size || 14) * TSF, al = o.align || 'left';
          o.size = sz;
          try { var c = document.getElementById('simCanvas').getContext('2d'); c.save(); c.font = (o.weight === 'bold' ? 'bold ' : '') + sz * .95 + 'px sans-serif';
            var w = c.measureText(str.replace(/[{}]/g, '')).width; c.restore();
            if (w > 528) { sz = sz * 528 / w; o.size = sz; w = 528; }
            var l = al === 'center' ? x - w / 2 : al === 'right' ? x - w : x;
            if (l < 20) x += 20 - l; else if (l + w > 560) x -= l + w - 560; } catch (e) { }
          return f.call(this, str, x, y, o);
        }
        return f.apply(this, arguments); };
      g._ts = 1; window.rich = g; }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', sar); else sar();
  })();
  /* yeni şablonlu sayfalar: sığdırılmış telefon görünümünde tuval yazı boyutları TSF katı çizilir */
  (function () {
    if (!window.SIM && !KEY) return; if (!window.SIM) return;
    var d = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, 'font'); if (!d || !d.set) return;
    Object.defineProperty(CanvasRenderingContext2D.prototype, 'font', { configurable: true, enumerable: true, get: d.get,
      set: function (v) { if (TSF !== 1 && typeof v === 'string') v = v.replace(/(\d+(?:\.\d+)?)px/, function (m, n) { return (n * TSF).toFixed(1) + 'px'; }); d.set.call(this, v); } });
    var ft = CanvasRenderingContext2D.prototype.fillText;
    CanvasRenderingContext2D.prototype.fillText = function (t, x, y, mw) {
      if (TSF !== 1 && typeof t === 'string' && this.canvas && this.canvas.id === 'cv') {
        var w = this.measureText(t).width, al = this.textAlign, W = this.canvas.width, l = al === 'center' ? x - w / 2 : (al === 'right' || al === 'end') ? x - w : x;
        if (w > W - 10) { mw = W - 10; w = mw; l = al === 'center' ? x - w / 2 : (al === 'right' || al === 'end') ? x - w : x; }
        if (l + w > W - 6) x -= l + w - (W - 6); l = al === 'center' ? x - w / 2 : (al === 'right' || al === 'end') ? x - w : x; if (l < 4) x += 4 - l;
      }
      return ft.call(this, t, x, y, mw); };
  })();
  /* karanlık sahne (açık temada): sahne alanı parlaklığı tersine çevrilir, renk tonları korunur; koyu tema seçiliyse dokunulmaz */
  (function () {
    if (!KEY || window.SIM || KEY !== 'basitmakine') return;   /* yalnız rengin anlam taşımadığı sahnede (kaldıraç): diğer koyu sahneler özgün renkleriyle kalır */
    function koyuTema() { var m = getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g); return !!m && (m[0] * .3 + m[1] * .6 + m[2] * .1) < 110; }
    function sar() {
      var f = window.clipScene; if (typeof f !== 'function' || f._ps) return;
      var g = function (fn) {
        f.apply(this, arguments);
        try {
          var c = document.getElementById('simCanvas'); if (!c || koyuTema()) return;
          var x = c.getContext('2d'), k = c.width / 580, X = Math.round(16 * k), Y = Math.round(64 * k), w = Math.round(548 * k), h = Math.round(238 * k);
          var q = x.getImageData(X + 2, Y + 2, 1, 1).data; if (q[0] * .3 + q[1] * .6 + q[2] * .1 > 110) return;
          var im = x.getImageData(X, Y, w, h), d = im.data, i, r, gg, b;
          for (i = 0; i < d.length; i += 4) {
            r = 255 - d[i]; gg = 255 - d[i + 1]; b = 255 - d[i + 2];
            d[i] = Math.max(0, Math.min(255, -.574 * r + 1.43 * gg + .144 * b));
            d[i + 1] = Math.max(0, Math.min(255, .426 * r + .43 * gg + .144 * b));
            d[i + 2] = Math.max(0, Math.min(255, .426 * r + 1.43 * gg - .856 * b));
          }
          x.putImageData(im, X, Y); window.__psInv = 1;
        } catch (e) { }
      };
      g._ps = 1; window.clipScene = g;
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', sar); else sar();
  })();
  /* parça türleri: k kenarlıklı dilim, b kenarlıksız dilim (x,y,w,h özgün çizim koordinatı; p sürükleme iletilir; dyn içerik kadar kısalır),
     a çözümleme metni (DOM), c Başlat/Sıfırla satırı (sayfanın kendi .controls'ü), cap başlık yazısı, leg açıklama satırları (DOM) */
  var G = function (x, y, w, h) { return { t: 'b', x: x, y: y, w: w, h: h }; };
  var CFG = {
    hooke: { W: 580,
      tel: [G(0, 0, 400, 58),
        { t: 'k', x: 16, y: 64, w: 316, h: 228, p: 1 }, { t: 'c' },
        { t: 'k', x: 334, y: 90, w: 212, h: 200, mw: 300, dyn: { x: 344, y: 100, w: 192, h: 182 } },
        { t: 'a' }, { t: 'k', x: 40, y: 466, w: 276, h: 168 }, { t: 'k', x: 338, y: 466, w: 240, h: 168 }],
      tab: [{ t: 'b', x: 0, y: 0, w: 580, h: 306, p: 1 }, { t: 'c' }, G(0, 308, 580, 332)] },
    kepler3d: { W: 580,
      tel: [G(0, 0, 400, 58), { t: 'cap', text: 'Dünya (mavi gezegen) · Güneş odakta' },
        { t: 'k', x: 66, y: 94, w: 400, h: 206, p: 1 }, { t: 'c' },
        { t: 'a' }, { t: 'k', x: 30, y: 466, w: 270, h: 168 }, { t: 'k', x: 318, y: 466, w: 262, h: 168 }],
      tab: [{ t: 'b', x: 0, y: 0, w: 580, h: 306, p: 1 }, { t: 'c' }, G(0, 308, 580, 332)] },
    karadelik: { W: 640, cv: 'cv',
      tel: [{ t: 'k', x: 100, y: 50, w: 440, h: 490 }, { t: 'c' },
        { t: 'leg', items: [['Olay ufku r = rs (siyah daire)', '--muted'], ['Foton küresi r = 1,5 rs (kesikli daire)', '--amber'], ['Soluk çizgiler: örnek ışınlar', '--muted'], ['Seçilen ışın', '--blue']] }],
      tab: [{ t: 'b', x: 0, y: 0, w: 640, h: 600 }, { t: 'c' }] }
  };
  /* eski şablon (580x640 simCanvas): başlık, kaydırılabilir okunur sahne, Başlat/Sıfırla, analiz (DOM), iki grafik */
  var D3 = { giris3d: 1, alan3d: 1, jiroskop3d: 1, manyetik3d: 1 };
  if (!CFG[KEY] && KEY && !window.SIM) {
    CFG[KEY] = { W: 580,
      tel: [G(0, 0, 462, 58), D3[KEY] ? { t: 'k', x: 14, y: 60, w: 552, h: 246, p: 1 } : { t: 'h', x: 14, y: 60, w: 552, h: 246, sigD: 1, ts: 1 }, { t: 'c' }, { t: 'a' },
        { t: 'g', side: 0, x: 0, y: 462, w: 290, h: 178 }, { t: 'g', side: 1, x: 290, y: 462, w: 290, h: 178 }],
      tab: [{ t: 'b', x: 0, y: 0, w: 580, h: 306 }, { t: 'c' }, G(0, 308, 580, 332)] };
  }
  /* yeni şablon (cv + window.SIM): tüm sahne varsayılan olarak sığdırılır, "Okunur boyut" ile tam ölçekte kaydırılır */
  if (!CFG[KEY] && KEY && window.SIM && document.getElementById('cv')) {
    var cE = document.getElementById('cv'), cW = cE.width, cH = cE.height;
    CFG[KEY] = { W: cW, cv: 'cv', tel: [{ t: 'h', x: 0, y: 0, w: cW, h: cH, sigD: 1, sc: 1, ts: 1 }, { t: 'c' }],
      tab: [{ t: 'b', x: 0, y: 0, w: cW, h: cH }, { t: 'c' }] };
  }
  var C = CFG[KEY]; if (!C) return;
  var R = document.documentElement;
  var vw = function () { try { return window.top.innerWidth; } catch (e) { return innerWidth; } };
  var mod = function () { var w = vw(); return w <= 720 ? 'tel' : (w <= 1180 ? 'tab' : ''); };
  var cv, box, src, parts = [], raf = 0, kip = '', metin = null, son = '', ctlN = null, ctlC = null, kare = 0;
  var STIL = '#ps-sl{display:flex;flex-direction:column;gap:8px;width:100%;margin:6px 0}#ps-sl canvas{display:block;width:100%;height:auto;box-sizing:border-box}'
    + '#ps-sl canvas.k{border:1px solid #d9d2c0;border-radius:10px;background:#fbf8f0}'
    + '#ps-an,#ps-cap,#ps-leg{box-sizing:border-box;width:100%;border:1px solid #d9d2c0;border-radius:10px;background:#fbf8f0;color:#17150f;font:15px/1.5 "Public Sans",system-ui,sans-serif;text-align:left;overflow-wrap:anywhere}'
    + '#ps-an{padding:12px 14px}#ps-cap{padding:8px 14px;font-weight:700;font-size:15px}#ps-leg{padding:10px 14px;display:grid;gap:4px;font-size:14px}'
    + '#ps-an b.h{display:block;font-size:16px;margin-bottom:4px}#ps-an ul{margin:0;padding-left:18px}#ps-an li{margin:4px 0;list-style:disc}#ps-an sub{font-size:11px}'
    + '#ps-sl .controls{margin:0!important}#ps-sl .ps-hiz{display:flex;flex:1 1 100%;align-items:center;gap:8px}#ps-sl .ps-hiz input{flex:1 1 90px;max-width:none!important;min-width:0}html body .controls.ps-keep:not(#_x){display:flex!important}'
    + '#ps-sl .ps-hs{position:relative;border:1px solid #d9d2c0;border-radius:10px;background:#fbf8f0;overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch}#ps-sl .ps-hs canvas{width:auto;max-width:none}#ps-sl .ps-hs.sig canvas{width:100%}'
    + '#ps-sl .ps-sg{align-self:flex-end;font:600 13px "Public Sans",system-ui,sans-serif;color:#a8430f;background:#fbf8f0;border:1px solid #d9d2c0;border-radius:999px;padding:5px 12px;margin:0 0 -2px;cursor:pointer}'
    + '#ps-src{position:fixed;left:-10000px;top:0;width:' + C.W + 'px;pointer-events:none}#ps-src canvas{width:' + C.W + 'px!important;max-width:none!important}';
  function dom() { cv = document.getElementById(C.cv || 'simCanvas'); return !!cv; }
  function yaz(h, s) { String(s).split(/(\{[^}]*\})/).forEach(function (p) { if (!p) return; if (p[0] === '{') { var a = document.createElement('sub'); a.textContent = p.slice(1, -1); h.appendChild(a); } else h.appendChild(document.createTextNode(p)); }); }
  function analiz(baslik, satirlar) {
    if (!metin) return;
    var imza = JSON.stringify([baslik, satirlar]); if (imza === son) return; son = imza;
    metin.textContent = '';
    var h = document.createElement('b'); h.className = 'h'; yaz(h, String(baslik).replace(/:\s*$/, '')); metin.appendChild(h);
    var ul = document.createElement('ul');
    [].forEach.call(satirlar || [], function (l) { var o = typeof l === 'string' ? { t: l } : l, li = document.createElement('li'); yaz(li, String(o.t).replace(/^•\s*/, '')); if (o.color) li.style.color = o.color; if (o.bold) li.style.fontWeight = '700'; ul.appendChild(li); });
    metin.appendChild(ul);
  }
  var kanca = false;
  function bagla() {
    if (kanca || typeof window.analysisBox !== 'function') return; kanca = true;
    var asil = window.analysisBox;
    window.analysisBox = function (b, s) { try { analiz(b, s); } catch (e) { } return asil.apply(this, arguments); };
  }
  function ilet(d, p) {
    ['pointerdown', 'pointermove', 'pointerup', 'pointercancel'].forEach(function (t) {
      d.addEventListener(t, function (e) {
        var r = d.getBoundingClientRect(), c = cv.getBoundingClientRect(), k = c.width / C.W;
        var sx = p.x + (e.clientX - r.left) * p.w / r.width, sy = p.y + (e.clientY - r.top) * p.h / r.height;
        try { cv.dispatchEvent(new PointerEvent(t, { pointerId: e.pointerId, pointerType: e.pointerType, isPrimary: true, buttons: e.buttons, bubbles: true, clientX: c.left + sx * k, clientY: c.top + sy * k })); } catch (x) { }
      });
    });
    d.style.touchAction = 'pan-y';
  }
  function boyut() {
    var w = box.clientWidth, dpr = Math.max(1, Math.min(window.devicePixelRatio || 1, 3));
    parts.forEach(function (o) {
      if (o.c) { var cw = o.sig ? w - 2 : Math.round(o.p.w * o.sc), ch = Math.round(cw * o.p.h / o.p.w), qw = Math.round(cw * dpr), qh = Math.round(ch * dpr);
        if (o.c.width !== qw || o.c.height !== qh) { o.c.width = qw; o.c.height = qh; }
        o.c.style.width = cw + 'px'; o.c.style.height = ch + 'px'; if (!o.ort) { o.ort = 1; o.wrap.scrollLeft = 0; } return; }
      if (!o.g) return; var pw = Math.round(Math.min(w, o.p.mw || w) * dpr), ph = Math.round(pw * (o.hh || o.p.h) / o.p.w);
      if (o.d.width !== pw || o.d.height !== ph) { o.d.width = pw; o.d.height = ph; }
    });
  }
  function tara(o) {   /* tablo gibi içerik kadar uzayan dilim: son yazı satırına kadar */
    var d = o.p.dyn, k = cv.width / C.W, im;
    try { im = cv.getContext('2d').getImageData(Math.round(d.x * k), Math.round(d.y * k), Math.round(d.w * k), Math.round(d.h * k)); } catch (e) { return; }
    var W = im.width, son = 0;
    for (var y = im.height - 1; y >= 0 && !son; y--) for (var x = 0; x < W; x += 2) { var i = (y * W + x) * 4; if (im.data[i] + im.data[i + 1] + im.data[i + 2] < 480) { son = y; break; } }
    var h = Math.max(70, Math.min(o.p.h, Math.round(d.y + son / k + 14 - o.p.y)));
    if (h !== o.hh) { o.hh = h; boyut(); }
  }
  function tarag() {   /* iki grafik: ortadaki boş sütundan ayrılır, her biri kendi içeriği kadar kırpılır */
    var gs = parts.filter(function (o) { return o.p.t === 'g'; }); if (gs.length !== 2) return;
    var k = cv.width / C.W, y0 = 462, y1 = 640, im;
    try { im = cv.getContext('2d').getImageData(0, Math.round(y0 * k), cv.width, Math.round((y1 - y0) * k)); } catch (e) { return; }
    var W = im.width, H = im.height, d = im.data, bg = [d[0], d[1], d[2]];
    function ink(x, y) { var i = (y * W + x) * 4; return Math.abs(d[i] - bg[0]) + Math.abs(d[i + 1] - bg[1]) + Math.abs(d[i + 2] - bg[2]) > 60; }
    var col = [], x; for (x = 0; x < W; x++) { var c = 0; for (var y = 0; y < H; y++) if (ink(x, y)) c++; col.push(c); }
    var best = -1, bl = 0, st = -1, lo = Math.round(W * .38), hi = Math.round(W * .66);
    for (x = lo; x <= hi; x++) { if (!col[x]) { if (st < 0) st = x; if (x - st + 1 > bl) { bl = x - st + 1; best = st + (x - st) / 2; } } else st = -1; }
    if (best < 0) best = W / 2;
    gs.forEach(function (o, i) {
      var xa = i ? Math.round(best) : 0, xb = i ? W : Math.round(best), x0 = xb, x1 = xa, ya = H, yb = 0, xx, yy;
      for (xx = xa; xx < xb; xx++) if (col[xx]) { if (xx < x0) x0 = xx; x1 = xx; }
      if (x1 <= x0) { x0 = xa; x1 = xb - 1; }
      for (yy = 0; yy < H; yy++) for (xx = x0; xx <= x1; xx += 2) if (ink(xx, yy)) { if (yy < ya) ya = yy; if (yy > yb) yb = yy; break; }
      if (yb <= ya) { ya = 0; yb = H - 1; }
      var X0 = Math.max(0, x0 / k - 8), X1 = Math.min(C.W, x1 / k + 10), Y0 = Math.max(y0, y0 + ya / k - 6), Y1 = Math.min(y1, y0 + yb / k + 8), q = o.p;
      if (!o.set) { q.x = X0; q.y = Y0; q.w = X1 - X0; q.h = Y1 - Y0; o.set = 1; }
      else { var nx = Math.min(q.x, X0), ny = Math.min(q.y, Y0); q.w = Math.max(q.x + q.w, X1) - nx; q.h = Math.max(q.y + q.h, Y1) - ny; q.x = nx; q.y = ny; }
    });
    boyut();
  }
  function ortala(o) {   /* okunur boyutta sahne: çizimin içeriği görünür alana gelecek şekilde kaydır (bir kez) */
    if (!o.c || o.sig || o.hz) return; var k = cv.width / C.W, p = o.p, im;
    try { im = cv.getContext('2d').getImageData(Math.round(p.x * k), Math.round(p.y * k), Math.round(p.w * k), Math.round(p.h * k)); } catch (e) { return; }
    var W = im.width, H = im.height, d = im.data, bg = [d[(4 * W * 4) + 16], d[(4 * W * 4) + 17], d[(4 * W * 4) + 18]], x0 = W, x1 = 0, x, y, i;
    for (x = 8; x < W - 8; x += 2) for (y = 8; y < H - 8; y += 3) { i = (y * W + x) * 4; if (Math.abs(d[i] - bg[0]) + Math.abs(d[i + 1] - bg[1]) + Math.abs(d[i + 2] - bg[2]) > 70) { if (x < x0) x0 = x; if (x > x1) x1 = x; break; } }
    if (x1 <= x0) return; o.hz = 1;
    var sc = o.sc / k, vw0 = o.wrap.clientWidth, a = x0 * sc, b = x1 * sc;
    o.wrap.scrollLeft = (b - a + 24 <= vw0) ? Math.max(0, (a + b) / 2 - vw0 / 2) : Math.max(0, a - 12);
  }
  function ciz() {
    raf = requestAnimationFrame(ciz);
    if (document.hidden) return;
    kare++; var k = cv.width / C.W;
    parts.forEach(function (o) {
      if (!o.g) return; var p = o.p;
      if (p.t === 'g' && !o.set) return;
      if (p.dyn && kare % 10 === 1) tara(o);
      o.g.drawImage(cv, p.x * k, p.y * k, p.w * k, (o.hh || p.h) * k, 0, 0, o.d.width, o.d.height);
    });
  }
  function ac(m) {
    if (kip === m || !dom()) return; kapat();
    kip = m; if (!m) return;
    if (!document.getElementById('ps-sl-stil')) { var st = document.createElement('style'); st.id = 'ps-sl-stil'; st.textContent = STIL; document.head.appendChild(st); }
    R.setAttribute(m === 'tel' ? 'data-ps-tel' : 'data-ps-tab', '1');
    box = document.createElement('div'); box.id = 'ps-sl'; src = document.createElement('div'); src.id = 'ps-src';
    cv.parentNode.insertBefore(box, cv); cv.parentNode.insertBefore(src, cv); src.appendChild(cv);
    parts = C[m].map(function (p) {
      var o = { p: p }, d;
      if (p.t === 'a') { d = metin = document.createElement('div'); d.id = 'ps-an'; }
      else if (p.t === 'cap') { d = document.createElement('div'); d.id = 'ps-cap'; d.textContent = p.text; }
      else if (p.t === 'leg') { d = document.createElement('div'); d.id = 'ps-leg'; var cs = getComputedStyle(R); p.items.forEach(function (it) { var q = document.createElement('div'); q.textContent = it[0]; q.style.color = cs.getPropertyValue(it[1]) || ''; d.appendChild(q); }); }
      else if (p.t === 'c') {
        ctlN = document.querySelector('.controls');
        if (ctlN) { ctlC = document.createComment('ps'); ctlN.parentNode.insertBefore(ctlC, ctlN); ctlN.classList.add('ps-keep'); d = ctlN; hizSatir(ctlN); }
      } else if (p.t === 'h') {
        var hc = document.createElement('canvas'); hc.setAttribute('aria-hidden', 'true'); o.g = hc.getContext('2d'); o.c = hc;
        d = document.createElement('div'); d.className = 'ps-hs'; d.appendChild(hc); o.sc = p.sc || 1.1; o.sig = !!p.sigD; if (o.sig) d.classList.add('sig'); if (p.ts) { TSF = o.sig ? (window.SIM ? 1.45 : 1.5) : 1; redr(); }
        var bt = document.createElement('button'); bt.type = 'button'; bt.className = 'ps-sg'; bt.textContent = o.sig ? 'Okunur boyut' : 'Tüm sahneyi göster'; bt.setAttribute('aria-pressed', o.sig ? 'true' : 'false');
        bt.addEventListener('click', function () { o.sig = !o.sig; d.classList.toggle('sig', o.sig); if (p.ts) { TSF = o.sig ? (window.SIM ? 1.45 : 1.5) : 1; redr(); } bt.textContent = o.sig ? 'Okunur boyut' : 'Tüm sahneyi göster'; bt.setAttribute('aria-pressed', o.sig ? 'true' : 'false'); boyut(); });
        o.bt = bt; o.wrap = d;
      } else { d = document.createElement('canvas'); d.className = p.t === 'k' || p.t === 'g' ? 'k' : 'b'; d.setAttribute('aria-hidden', 'true'); o.g = d.getContext('2d'); if (p.p) ilet(d, p); if (p.mw) d.style.margin = '0 auto'; }
      if (o.bt) box.appendChild(o.bt);
      if (d) { box.appendChild(d); o.d = o.c || d; }
      return o;
    });
    bagla(); son = ''; boyut(); ciz();
    if (parts.some(function (o) { return o.p.t === 'g' || o.p.t === 'h'; })) [500, 1500, 3500].forEach(function (ms) { setTimeout(function () { if (kip === m) { tarag(); parts.forEach(ortala); } }, ms); });
  }
  function hizSatir(c) {   /* "Hız:" yazısı, sürgü ve değeri aynı satırda */
    var l = c.querySelector('label[for=rSpeed]'), r = c.querySelector('#rSpeed'), o = c.querySelector('#oSpeed');
    if (!l || !r || r.parentNode.className === 'ps-hiz') return;
    var w = document.createElement('div'); w.className = 'ps-hiz'; r.parentNode.insertBefore(w, l); w.appendChild(l); w.appendChild(r); if (o) w.appendChild(o);
  }
  function kapat() {
    if (!kip) return; cancelAnimationFrame(raf); TSF = 1;
    R.removeAttribute('data-ps-tel'); R.removeAttribute('data-ps-tab');
    [].forEach.call(document.querySelectorAll('.ps-hiz'), function (w) { while (w.firstChild) w.parentNode.insertBefore(w.firstChild, w); w.remove(); });
    if (ctlN && ctlC && ctlC.parentNode) { ctlC.parentNode.insertBefore(ctlN, ctlC); ctlC.remove(); ctlN.classList.remove('ps-keep'); }
    if (src && src.parentNode) { src.parentNode.insertBefore(cv, src); src.remove(); }
    if (box) box.remove(); metin = null; parts = []; kip = '';
  }
  function dene() { ac(mod()); }
  function boyutla() { if (kip) boyut(); dene(); }
  addEventListener('resize', boyutla); try { window.top.addEventListener('resize', boyutla); } catch (e) { }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', dene); else dene();
})();
