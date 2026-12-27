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
  function ciz() {
    raf = requestAnimationFrame(ciz);
    if (document.hidden) return;
    kare++; var k = cv.width / C.W;
    parts.forEach(function (o) {
      if (!o.g) return; var p = o.p;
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
      } else { d = document.createElement('canvas'); d.className = p.t === 'k' ? 'k' : 'b'; d.setAttribute('aria-hidden', 'true'); o.g = d.getContext('2d'); if (p.p) ilet(d, p); if (p.mw) d.style.margin = '0 auto'; }
      if (d) { box.appendChild(d); o.d = d; }
      return o;
    });
    bagla(); son = ''; boyut(); ciz();
  }
  function hizSatir(c) {   /* "Hız:" yazısı, sürgü ve değeri aynı satırda */
    var l = c.querySelector('label[for=rSpeed]'), r = c.querySelector('#rSpeed'), o = c.querySelector('#oSpeed');
    if (!l || !r || r.parentNode.className === 'ps-hiz') return;
    var w = document.createElement('div'); w.className = 'ps-hiz'; r.parentNode.insertBefore(w, l); w.appendChild(l); w.appendChild(r); if (o) w.appendChild(o);
  }
  function kapat() {
    if (!kip) return; cancelAnimationFrame(raf);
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
