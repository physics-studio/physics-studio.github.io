/* Koyu tema: simülasyon çizimlerinin renkleri çizilirken koyuya çevrilir (çizim kodu değişmez).
   Yayında .github/duzen.py, kendi koyu görünümü olmayan simülasyonlara ve laboratuvarlara bu dosyayı ekler.
   Sahnesi zaten karanlık olan çizimler (gece, uzay…) olduğu gibi kalır.
   Rengi fiziksel anlam taşıyan çizimi koyuKoru(true) … koyuKoru(false) arasına alın. */
(function () {
  var R = document.documentElement, P = CanvasRenderingContext2D.prototype;
  var mq = window.matchMedia('(prefers-color-scheme: dark)');
  var koyu = false, koruma = 0, gece = false;
  window.koyuKoru = function (ac) { koruma = Math.max(0, koruma + (ac ? 1 : -1)); };
  function bak() {
    var t = R.getAttribute('data-theme');
    if (!t) try { t = localStorage.getItem('ps-theme'); } catch (e) { }
    koyu = t === 'dark' || (t !== 'light' && mq.matches);
    if (document.body && document.body.classList.contains('rec')) koyu = false; /* video kaydı açık temada kalır */
    R.classList.toggle('ps-koyu', koyu);
  }
  var coz = document.createElement('canvas').getContext('2d'), bellek = new Map();
  var dolguT = Object.getOwnPropertyDescriptor(P, 'fillStyle'), cizgiT = Object.getOwnPropertyDescriptor(P, 'strokeStyle');
  function rgba(c) {
    dolguT.set.call(coz, '#000'); dolguT.set.call(coz, c); var v = dolguT.get.call(coz);
    if (v[0] === '#') return [1, 3, 5].map(function (i) { return parseInt(v.substr(i, 2), 16); }).concat(1);
    return v.match(/[\d.]+/g).map(Number);
  }
  function lin(v) { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
  function gam(v) { return Math.round(255 * Math.max(0, Math.min(1, v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055))); }
  /* OKLab parlaklığı: renksizler ters çevrilir, canlı renkler (kırmızı, mavi…) korunup gerekirse açılır */
  function cevir(c, dolgu) {
    var an = (dolgu ? 'f' : 's') + c, s = bellek.get(an); if (s) return s;
    var d = rgba(c), r = lin(d[0]), g = lin(d[1]), b = lin(d[2]), al = d[3];
    var l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b);
    var m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b);
    var q = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    var L = 0.2104542553 * l + 0.793617785 * m - 0.0040720468 * q;
    var A = 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * q, B = 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * q;
    if (dolgu && al < 0.35 && L < 0.3) s = c; /* gölgeler siyah kalır */
    else {
      L = Math.hypot(A, B) > 0.1 ? Math.max(L, 0.66) : Math.min(0.95, 1.02 - 0.8 * L);
      var x = Math.pow(L + 0.3963377774 * A + 0.2158037573 * B, 3), y = Math.pow(L - 0.1055613458 * A - 0.0638541728 * B, 3), z = Math.pow(L - 0.0894841775 * A - 1.291485548 * B, 3);
      s = 'rgba(' + gam(4.0767416621 * x - 3.3077115913 * y + 0.2309699292 * z) + ',' + gam(-1.2684380046 * x + 2.6097574011 * y - 0.3413193965 * z) + ',' + gam(-0.0041960863 * x - 0.7034186147 * y + 1.707614701 * z) + ',' + al + ')';
    }
    if (bellek.size > 5000) bellek.clear();
    bellek.set(an, s); return s;
  }
  var karanlik = new WeakSet(); /* laboratuvar: zemini zaten karanlık olan tuvaller */
  function acik(cx) { return koyu && !koruma && !gece && !(cx && karanlik.has(cx)); }
  var asil = new WeakMap(); /* okunan renk, yazılan asıl renk olsun (iki kez çevrilmesin) */
  [['fillStyle', dolguT, true], ['strokeStyle', cizgiT, false]].forEach(function (t) {
    var ad = t[0], d = t[1];
    Object.defineProperty(P, ad, {
      configurable: true, enumerable: true,
      get: function () { var v = d.get.call(this), o = asil.get(this); return (o && typeof v === 'string' && o[ad + v]) || v; },
      set: function (v) {
        if (typeof v !== 'string') { d.set.call(this, v); return; }
        var o = asil.get(this);
        if (!acik(this)) { d.set.call(this, v); if (o) delete o[ad + d.get.call(this)]; return; }
        d.set.call(this, cevir(v, t[2])); if (!o) asil.set(this, o = {}); o[ad + d.get.call(this)] = v;
      }
    });
  });
  /* geçişler: doğrusal olanlar ve geniş daireseller (masa lambası) çevrilir; küçük küre parlamaları kalır */
  function sar(ad, sart) {
    var yap = P[ad];
    P[ad] = function () {
      var g = yap.apply(this, arguments);
      if (sart(arguments)) { var ekle = g.addColorStop.bind(g); g.addColorStop = function (o, c) { ekle(o, acik() ? cevir(c, true) : c); }; }
      return g;
    };
  }
  /* ortak sahne alanına (16,64,548,238) koyu bir zemin boyanıyorsa bu bir gece sahnesidir: analiz kutusuna kadar renklere dokunulmaz */
  var doldur = P.fillRect;
  P.fillRect = function (x, y, w, h) {
    var cv = this.canvas;
    if (koyu && cv.closest && cv.closest('#atisLab')) { /* tuvalin tümü boyanıyorsa: karanlık sahne mi? */
      var t = this.getTransform();
      if (x <= 0 && y <= 0 && w * t.a >= cv.width * 0.95 && h * t.d >= cv.height * 0.95) {
        var z = this.fillStyle;
        karanlik.delete(this);
        if (typeof z === 'string') { var k = rgba(z); if (k[3] > 0.9 && k[0] * 0.3 + k[1] * 0.59 + k[2] * 0.11 < 80) { karanlik.add(this); dolguT.set.call(this, z); } }
      }
    }
    if (x === 0 && y === 0 && w >= 500) gece = false;
    if (koyu && x === 16 && y === 64 && w === 548 && h === 238) {
      var renk = this.fillStyle;
      if (typeof renk === 'string') {
        var d = rgba(renk);
        if (d[3] > 0.9 && d[0] * 0.3 + d[1] * 0.59 + d[2] * 0.11 < 80) { gece = true; dolguT.set.call(this, renk); }
      }
    }
    return doldur.apply(this, arguments);
  };
  sar('createLinearGradient', function () { return true; });
  sar('createRadialGradient', function (a) { return a[5] > 80; });

  var stil = document.createElement('style');
  stil.textContent = 'html.ps-koyu,html.ps-koyu body{background:#14171c!important;color:#e8e6df!important}'
    + 'html.ps-koyu :is(.fncontrols,.settings,.card,.container,.panel,fieldset){background:#1c2027!important;color:#e8e6df!important;border-color:#3a4150!important}'
    + 'html.ps-koyu :is(h1,h2,h3,h4,label,legend,.fncontrols b,.settings b){color:#e8e6df!important}'
    + 'html.ps-koyu #ps-metin{background:#1c2027!important;color:#e8e6df!important;border-color:#3a4150!important}'
    + 'html.ps-koyu :is(input,select){color-scheme:dark}';
  /* laboratuvarlar: renk değişkenleri ve elle yazılmış açık zeminler */
  var L = 'html.ps-koyu #atisLab ';
  stil.textContent += 'html.ps-koyu #atisLab{--bg:#14171c;--kart:#1c2027;--cizgi:#3a4150;--yazi:#f1eee4;--soluk:#a9a395;--vurgu:#c2531a;--x:#58c97a;--y:#7fa8ff;--g:#ff7b72}'
    + L + 'button[aria-pressed=true],' + L + 'button[aria-selected=true]{color:#14171c!important}'
    + L + ':is(#ek_gruplar button[aria-selected=true],.komut .ana,#ek_gorunum .ek-ana,#ek_siniflar button[aria-selected=true],#deney button.ana){color:#fff!important}'
    + L + ':is(#sahneKutu,#grafikler canvas,#ek_grafikler canvas){background:#14171c!important}'
    + L + ':is(#okuma span,#ek_okuma span,#zoom button){background:rgba(28,32,39,.92)!important;color:#f1eee4!important}'
    + L + ':is(select,textarea,input[type=number],#deney button:not(.ana),#ek_sema,#ek_siniflar button:not([aria-selected=true]),#ek_gorunus button:not([aria-pressed=true])){background:#232833!important;color:#f1eee4!important;border-color:#3a4150!important}'
    + L + ':is(input,select){color-scheme:dark}';
  R.appendChild(stil);
  bak();
  function degisti() { /* laboratuvar tuvalleri yalnız gerekince çizilir: temayla yeniden çizdir */
    var once = koyu; bak();
    var lab = document.getElementById('atisLab'); if (once === koyu || !lab) return;
    window.dispatchEvent(new Event('resize'));
    lab.style.paddingRight = '13px'; /* laboratuvarlar boyut değişimini izler: 1 px oynatmak yeniden çizdirir */
    setTimeout(function () { lab.style.paddingRight = ''; }, 120);
  }
  new MutationObserver(degisti).observe(R, { attributes: true, attributeFilter: ['data-theme'] });
  if (mq.addEventListener) mq.addEventListener('change', degisti);
  document.addEventListener('DOMContentLoaded', function () {
    bak();
    new MutationObserver(bak).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    ['analysisBox', 'drawAnalysis'].forEach(function (f) { /* sahne bitti */
      var eski = window[f]; if (typeof eski !== 'function') return;
      window[f] = function () { gece = false; return eski.apply(this, arguments); };
    });
  });
})();
