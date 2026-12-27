/* Physics Studio: simülasyon sayfalarında hareket yokken çizim döngüsünü uyutur.
   Döngü = kendini yeniden isteyen requestAnimationFrame işlevi. Tuval çıktısı ~0,4 sn boyunca değişmediyse ve kullanıcı etkileşimi yoksa
   döngü beklemeye alınır; tıklama, sürükleme, ayar, boyut, tema, klavye vb. olayda ya da en geç saniyede bir yeniden uyanır.
   Fizik, değerler ve çizim değişmez; kendiliğinden hareket eden sahne her karede değiştiği için hiç uyutulmaz. */
(function () {
  if (window.__psBos) return; window.__psBos = 1;
  var raf = window.requestAnimationFrame.bind(window), caf = window.cancelAnimationFrame.bind(window);
  var cur = null, uyku = [], bekle = {}, idcb = {}, tuvaller = [], son = performance.now(), sonH = null, ayni = 0, sonKontrol = 0, uyur = false, BAS = performance.now();

  var gc = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function (t) {
    var c = gc.apply(this, arguments);
    if (t === '2d' && c && tuvaller.indexOf(this) < 0) { tuvaller.push(this); if (tuvaller.length > 40) tuvaller.shift(); }
    return c;
  };
  function ozet() {
    var h = 17, n = 0;
    for (var i = tuvaller.length - 1; i >= 0; i--) {
      var c = tuvaller[i]; if (!c.isConnected) { tuvaller.splice(i, 1); continue; }
      if (c.width * c.height > 3000000 || c.width < 2) continue;
      try {
        var d = gc.call(c, '2d').getImageData(0, 0, c.width, c.height).data, w = new Uint32Array(d.buffer);
        for (var j = 0; j < w.length; j++) h = (Math.imul(h, 31) + w[j]) | 0;
        n++;
      } catch (e) { return null; }
    }
    return n ? h : null;
  }
  function etkin() { son = performance.now(); ayni = 0; sonH = null; uyan(); }
  function uyan() {
    uyur = false;
    var l = uyku; uyku = [];
    for (var i = 0; i < l.length; i++) if (!bekle[l[i].__id]) planla(l[i]);
  }
  var sayac = 0;
  function planla(cb) {
    if (!cb.__id) cb.__id = ++sayac;
    bekle[cb.__id] = (bekle[cb.__id] || 0) + 1;
    var id = raf(function (t) {
      bekle[cb.__id]--; delete idcb[id];
      var o = cur; cur = cb; try { cb(t); } finally { cur = o; }
    });
    idcb[id] = cb; return id;
  }
  function uyutmali() {
    var n = performance.now();
    if (document.hidden || n - BAS < 5000 || n - son < 700) return false;
    try { if (document.body && document.body.classList.contains('rec')) return false; } catch (e) { }
    try { if (typeof running !== 'undefined' && running) return false; } catch (e) { }
    try { if (typeof oynuyor !== 'undefined' && oynuyor) return false; } catch (e) { }
    if (uyur) return true;
    if (ayni < 2 && n - sonKontrol < 120) return false;
    sonKontrol = n;
    var h = ozet(); if (h === null) return false;
    if (h === sonH) { ayni++; } else { ayni = 0; sonH = h; }
    if (ayni >= 3) { uyur = true; return true; }
    return false;
  }
  window.__psBosD = function () { return { ayni: ayni, uyur: uyur, h: sonH, uyku: uyku.length, c: tuvaller.length, ids: tuvaller.map(function (c) { return c.id + ':' + c.width + 'x' + c.height; }) }; };
  window.requestAnimationFrame = function (cb) {
    if (typeof cb !== 'function') return raf(cb);
    if (cb === cur && uyutmali()) { if (uyku.indexOf(cb) < 0) uyku.push(cb); return 0; }
    return planla(cb);
  };
  window.cancelAnimationFrame = function (id) { var cb = idcb[id]; if (cb) { bekle[cb.__id]--; delete idcb[id]; } return caf(id); };

  ['pointerdown', 'pointerup', 'pointermove', 'mousedown', 'mouseup', 'mousemove', 'touchstart', 'touchmove', 'touchend', 'click', 'input', 'change', 'keydown', 'keyup', 'wheel', 'contextmenu', 'dblclick'].forEach(function (e) {
    document.addEventListener(e, etkin, { capture: true, passive: true });
  });
  ['resize', 'orientationchange', 'visibilitychange', 'message', 'storage', 'load', 'hashchange'].forEach(function (e) { window.addEventListener(e, etkin, true); });
  try { if (document.fonts) { document.fonts.addEventListener('loadingdone', etkin); } } catch (e) { }
  try { matchMedia('(prefers-color-scheme: dark)').addEventListener('change', etkin); } catch (e) { }
  function izle() {
    var ks = {}; function degisti(l) { var d = 0; for (var i = 0; i < l.length; i++) { var t = l[i].target, k = t.nodeName + l[i].attributeName, v = t.getAttribute(l[i].attributeName); if (ks[k] !== v) { ks[k] = v; d = 1; } } if (d) etkin(); }
    try { var m = new MutationObserver(degisti); m.observe(document.documentElement, { attributes: true, attributeFilter: ['class', 'style', 'data-theme', 'data-tema'] }); if (document.body) m.observe(document.body, { attributes: true, attributeFilter: ['class', 'style'] }); } catch (e) { }
  }
  if (document.body) izle(); else document.addEventListener('DOMContentLoaded', izle);
  /* güvenlik: uyuyan döngü saniyede bir kare çizer; sahne değişmişse (ya da hareket başladıysa) döngü kendiliğinden sürer */
  setInterval(function () { if (uyku.length) { uyur = false; ayni = 2; sonKontrol = 0; var l = uyku; uyku = []; for (var i = 0; i < l.length; i++) if (!bekle[l[i].__id]) planla(l[i]); } }, 1000);
})();
