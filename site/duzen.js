/* Ortak düzen davranışları: tema düğmesi, arama önerileri, izle ayar paneli. */
(function () {
  function el(t, c, m) { var e = document.createElement(t); if (c) e.className = c; if (m != null) e.textContent = m; return e; }

  /* ---- tema düğmesi: görünür bir üst bant varsa onun içinde ---- */
  var tgl = document.getElementById('ps-tgl'), bas = document.querySelector('header.phead, #ed-top');
  if (!tgl && bas) { /* düğmesi olmayan sayfalar (test, ünite, PDF) */
    var K = document.documentElement;
    tgl = el('button'); tgl.type = 'button';
    /* diğer sayfalardaki düğmeyle aynı simge */
    tgl.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor"/></svg>'; tgl.id = 'ps-tgl'; tgl.setAttribute('aria-label', 'Açık/koyu tema değiştir');
    tgl.onclick = function () {
      var koyu = K.getAttribute('data-theme') ? K.getAttribute('data-theme') === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
      var yeni = koyu ? 'light' : 'dark'; K.setAttribute('data-theme', yeni);
      try { localStorage.setItem('ps-theme', yeni); } catch (e) { }
    };
    bas.appendChild(tgl);
  }
  if (tgl && bas) {
    var yuva = document.createComment('tema');
    tgl.parentNode.insertBefore(yuva, tgl);
    var yerlestir = function () {
      var marka = bas.querySelector('.brand, .ed-brand');
      if (marka && marka.getClientRects().length) { if (tgl.parentNode !== bas) bas.appendChild(tgl); }
      else if (tgl.parentNode === bas) yuva.parentNode.insertBefore(tgl, yuva.nextSibling);
    };
    yerlestir(); addEventListener('load', yerlestir); addEventListener('resize', yerlestir);
  }

  /* ---- konu sayfasına gömülü simülasyon: tam ekran düğmesi araç çubuğuyla aynı satırda ---- */
  if (window !== window.top && document.body.classList.contains('izle')) {
    var satir = document.querySelector('#bar .group'), tam = document.getElementById('fsRow'), R2 = document.documentElement;
    if (satir && tam) {
      var iz = document.createComment('tam'); tam.parentNode.insertBefore(iz, tam);
      var koy = function () { if (R2.classList.contains('fs')) iz.parentNode.insertBefore(tam, iz.nextSibling); else satir.appendChild(tam); };
      koy(); new MutationObserver(koy).observe(R2, { attributes: true, attributeFilter: ['class'] });
    }
  }

  /* ---- arama önerileri (yazım hatasına toleranslı) ---- */
  var dizin = null, istek = null, liste = el('ul'), aktifGiris = null, secili = -1, bulunan = [];
  liste.id = 'ara-liste'; liste.hidden = true; liste.setAttribute('role', 'listbox'); document.body.appendChild(liste);
  function sade(s) { return s.toLocaleLowerCase('tr').replace(/[çğıöşüâîû]/g, function (h) { return 'cgiosuaiu'['çğıöşüâîû'.indexOf(h)]; }).replace(/[^a-z0-9]+/g, ' ').trim(); }
  function uzaklik(a, b) {
    var o = [], i, j;
    for (j = 0; j <= b.length; j++) o[j] = j;
    for (i = 1; i <= a.length; i++) {
      var once = o[0]; o[0] = i;
      for (j = 1; j <= b.length; j++) { var t = o[j]; o[j] = Math.min(o[j] + 1, o[j - 1] + 1, once + (a[i - 1] === b[j - 1] ? 0 : 1)); once = t; }
    }
    return o[b.length];
  }
  function puan(q, ad) {
    if (ad.indexOf(q) === 0) return 0;
    if ((' ' + ad).indexOf(' ' + q) >= 0) return 1; /* kelime başı eşleşmesi önce */
    if (ad.indexOf(q) > 0) return 2; /* kelime ortasında geçen sonra */
    var sozler = ad.split(' '), top = 3;
    var tumu = q.split(' ').every(function (k) {
      var pay = k.length >= 7 ? 2 : k.length >= 4 ? 1 : 0, en = 99;
      sozler.forEach(function (s) {
        if (s.indexOf(k) === 0) en = 0;
        else if (pay) [-1, 0, 1].forEach(function (f) { en = Math.min(en, uzaklik(k, s.slice(0, k.length + f))); });
      });
      top += en; return en <= pay;
    });
    return tumu ? top : -1;
  }
  function kapat() { liste.hidden = true; secili = -1; if (aktifGiris) aktifGiris.setAttribute('aria-expanded', 'false'); }
  function konumla() {
    var r = aktifGiris.getBoundingClientRect(), g = Math.min(Math.max(r.width, 280), innerWidth - 16);
    liste.style.width = g + 'px'; liste.style.left = Math.max(8, Math.min(r.left, innerWidth - g - 8)) + 'px'; liste.style.top = r.bottom + 4 + 'px';
  }
  function ciz() {
    var q = sade(aktifGiris.value);
    if (q.length < 2 || !dizin) return kapat();
    bulunan = dizin.map(function (k) { return { k: k, p: puan(q, k.s) }; }).filter(function (x) { return x.p >= 0; })
      .sort(function (a, b) { return a.p - b.p || a.k.ad.length - b.k.ad.length; }).slice(0, 7);
    liste.textContent = ''; secili = -1;
    if (!bulunan.length) return kapat();
    bulunan.forEach(function (x) {
      var li = el('li'), a = el('a'); li.setAttribute('role', 'option'); a.href = x.k.url;
      a.appendChild(el('span', null, x.k.ad)); a.appendChild(el('small', null, x.k.dal)); li.appendChild(a); liste.appendChild(li);
    });
    liste.hidden = false; aktifGiris.setAttribute('aria-expanded', 'true'); konumla();
  }
  [].forEach.call(document.querySelectorAll('.phead-q input, #q2'), function (i) {
    i.setAttribute('role', 'combobox'); i.setAttribute('aria-autocomplete', 'list'); i.setAttribute('aria-haspopup', 'listbox');
    i.setAttribute('aria-controls', 'ara-liste'); i.setAttribute('aria-expanded', 'false');
    function hazirla() {
      aktifGiris = i;
      istek = istek || fetch('/arama.json').then(function (r) { if (!r.ok) throw 0; return r.json(); })
        .then(function (d) { d.forEach(function (k) { k.s = sade(k.ad); }); dizin = d; })
        .catch(function () { istek = null; });
      istek.then(function () { if (document.activeElement === i) ciz(); });
    }
    i.addEventListener('focus', hazirla);
    i.addEventListener('input', function (e) { if (e.isTrusted) hazirla(); });
    i.addEventListener('blur', function () { setTimeout(function () { if (document.activeElement !== i && !liste.contains(document.activeElement)) kapat(); }, 200); });
    i.addEventListener('keydown', function (e) {
      if (liste.hidden) return;
      if (e.key === 'Escape') return kapat();
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        secili = (secili + (e.key === 'ArrowDown' ? 1 : secili < 0 ? 0 : -1) + bulunan.length) % bulunan.length;
        [].forEach.call(liste.children, function (li, n) { li.setAttribute('aria-selected', n === secili); });
      } else if (e.key === 'Enter') {
        /* ok tuşuyla seçilen; seçim yoksa yalnız yazım hatalı aramada ilk öneri (tam eşleşmede sayfanın kendi araması) */
        var x = bulunan[secili] || (bulunan[0].p > 1 && bulunan[0]);
        if (x) { e.preventDefault(); location.href = x.k.url; }
      }
    });
  });
  addEventListener('scroll', function () { if (!liste.hidden) konumla(); }, { passive: true });
  addEventListener('resize', kapat);

  /* ---- izle: telefonda ayar paneli ---- */
  var sahne = document.getElementById('stage');
  if (!sahne || !document.body.classList.contains('izle')) return;
  var ac = el('button', null, '⚙ Ayarlar'), panel = el('div'), satirlar = [], kutu = null;
  ac.type = 'button'; ac.id = 'ayar-ac'; panel.id = 'ayar-panel'; ac.setAttribute('aria-expanded', 'false');
  panel.setAttribute('role', 'region'); panel.setAttribute('aria-label', 'Simülasyon ayarları');
  document.body.appendChild(ac); document.body.appendChild(panel);
  function kapatPanel() { panel.classList.remove('acik'); document.body.classList.remove('ayar-acik'); ac.setAttribute('aria-expanded', 'false'); }
  function kur() {
    panel.textContent = ''; satirlar = [];
    var ust = el('div', 'bas'), k = el('button', null, 'Kapat'); k.type = 'button'; k.onclick = kapatPanel;
    ust.appendChild(el('b', null, 'Ayarlar')); ust.appendChild(k); panel.appendChild(ust);
    var B = kutu.ownerDocument, gruplar = [];
    [].forEach.call(kutu.querySelectorAll('input, select, button'), function (asil) {
      var dugme = asil.tagName === 'BUTTON';
      var etiket = asil.closest('label') || (asil.id && B.querySelector('label[for="' + asil.id + '"]'));
      var kopya = asil.cloneNode(true), satir = el(dugme ? 'div' : 'label', 'satir'), deger = el('b');
      var cikti = (asil.id && B.querySelector('output[for="' + asil.id + '"]')) || (etiket && etiket.querySelector('b, output'));
      kopya.removeAttribute('id'); kopya.removeAttribute('style');
      var ad = etiket ? [].filter.call(etiket.childNodes, function (n) { return n.nodeType === 3 || /^(SUB|SUP|I|EM|SPAN)$/.test(n.nodeName); }).map(function (n) { return n.textContent; }).join('').trim() : (asil.getAttribute('aria-label') || '');
      function ilet(tur) { var W = B.defaultView; asil.dispatchEvent(new W.Event(tur, { bubbles: true })); }
      if (dugme) {
        kopya.onclick = function () { asil.click(); setTimeout(esitle, 50); };
        /* yan yana seçenek düğmeleri (1:2, 3:2 …) tek başlık altında toplanır */
        var sec = asil.closest('.seg');
        if (sec) {
          var g = gruplar.filter(function (x) { return x.sec === sec; })[0];
          if (!g) {
            var baslik = B.getElementById(sec.getAttribute('aria-labelledby') || '');
            g = { sec: sec, kap: el('div', 'secenek') }; gruplar.push(g);
            satir.appendChild(el('span', null, baslik ? baslik.textContent : (sec.getAttribute('aria-label') || '')));
            satir.appendChild(g.kap); panel.appendChild(satir);
          }
          g.kap.appendChild(kopya);
          satirlar.push({ asil: asil, kopya: kopya, satir: kopya, etiket: null, cikti: null, deger: deger });
          return;
        }
        satir.appendChild(kopya);
      } else if (asil.type === 'checkbox' || asil.type === 'radio') { satir.appendChild(kopya); satir.appendChild(document.createTextNode(ad)); }
      else { var ust2 = el('span', 'ust'); ust2.appendChild(el('span', null, ad)); ust2.appendChild(deger); satir.appendChild(ust2); satir.appendChild(kopya); }
      if (!dugme) {
        if (asil.type !== 'checkbox' && asil.type !== 'radio') kopya.addEventListener('input', function () { asil.value = kopya.value; ilet('input'); });
        kopya.addEventListener('change', function () {
          if (asil.type === 'checkbox' || asil.type === 'radio') { if (asil.checked !== kopya.checked) asil.click(); }
          else { asil.value = kopya.value; ilet('change'); }
        });
      }
      satirlar.push({ asil: asil, kopya: kopya, satir: satir, etiket: etiket, cikti: cikti, deger: deger });
      panel.appendChild(satir);
    });
    [].forEach.call(kutu.querySelectorAll('.fn-state'), function (asil) {
      var satir = el('div', 'satir durum'); panel.appendChild(satir); satirlar.push({ asil: asil, durum: true, satir: satir });
    });
    esitle();
  }
  /* ayar düğmesi: konu sayfasına gömülüyken gerekmez (kutu sahnenin altında görünür) */
  function dugmeli() { return window === window.top; }
  function esitle() {
    satirlar.forEach(function (s) {
      var a = s.asil, W = a.ownerDocument.defaultView;
      if (s.durum) { s.satir.textContent = a.textContent; return; }
      s.satir.hidden = !W || W.getComputedStyle(s.etiket || a).display === 'none';
      if (a.tagName === 'BUTTON') {
        s.kopya.textContent = a.textContent;
        if (a.hasAttribute('aria-pressed')) s.kopya.setAttribute('aria-pressed', a.getAttribute('aria-pressed'));
      }
      else if (a.type === 'checkbox' || a.type === 'radio') s.kopya.checked = a.checked;
      else if (document.activeElement !== s.kopya) { s.kopya.min = a.min; s.kopya.max = a.max; s.kopya.step = a.step; s.kopya.value = a.value; }
      if (s.cikti) s.deger.textContent = s.cikti.textContent;
    });
  }
  function bak() {
    var d = null, yeni = null;
    try { d = sahne.contentDocument; yeni = d && d.querySelector('.fncontrols, .settings'); } catch (e) { }
    if (yeni && !yeni.querySelector('input, select, button')) yeni = null;
    if (yeni !== kutu) { kutu = yeni; kapatPanel(); ac.classList.toggle('var', !!kutu && dugmeli()); }
    else if (panel.classList.contains('acik')) esitle();
    if (genis) sahneyiUydur();
  }
  function ustBant() { /* üstte yapışık duran araç çubuğunun yüksekliği */
    var c = document.getElementById('bar'), g = c && getComputedStyle(c);
    return (g && (g.position === 'sticky' || g.position === 'fixed') && c.offsetHeight ? c.offsetHeight + (parseFloat(g.top) || 0) : 0) + 6;
  }
  /* ---- geniş ekran: sahne solda (ayarlar altında), konu seçimi sağda, oynatma altta ---- */
  var genis = false, yan = el('aside'), mq = matchMedia('(min-width:1000px)'), R = document.documentElement, geri = [];
  yan.id = 'yan'; yan.setAttribute('aria-label', 'Simülasyon paneli');
  var baslik = el('div', 'lab-baslik'), h1 = el('h1'); baslik.appendChild(h1); yan.appendChild(baslik); document.body.appendChild(yan);
  function tasi(n, hedef) { if (!n) return; var iz = document.createComment(''); n.parentNode.insertBefore(iz, n); hedef.appendChild(n); geri.push([n, iz]); }
  function kurYan() {
    var istenen = window === window.top && mq.matches && !R.classList.contains('fs'); /* gömülüyken yan panel yok */
    if (istenen === genis) return;
    genis = istenen; document.body.classList.toggle('yanli', genis); kapatPanel();
    if (genis) {
      tasi(document.querySelector('.eylem'), baslik);
      tasi(document.querySelector('#bar .tsel') || document.getElementById('topic'), yan);
      tasi(document.getElementById('sumLink'), yan);
      tasi(document.getElementById('fsRow'), document.querySelector('#bar .group'));
    } else {
      geri.reverse().forEach(function (g) { g[1].parentNode.replaceChild(g[0], g[1]); }); geri = [];
      try { [].forEach.call(sahne.contentDocument.querySelectorAll('#ps-yanli, #ps-sig'), function (x) { x.remove(); }); } catch (e) { }
    }
    bak();
  }
  /* tuval yalnızca sahneyse (yüksekliği genişliğini aşmıyorsa) ekrana sığdırılır; sahne + analiz + grafik taşıyan uzun tuvaller geniş kalır.
     Sahne daralınca başlık iki satıra çıkıp tuvali aşağı itebilir; o zaman yalnızca daha da küçültülür (ileri geri salınmaz). */
  function sigdir(d) {
    var st = d.getElementById('ps-yanli'), tuval = d.querySelector('canvas');
    if (!st || !tuval || !tuval.width || tuval.height > tuval.width) return;
    var c = tuval.getBoundingClientRect(); if (st.dataset.ust && c.top <= +st.dataset.ust + 2) return;
    var kap = tuval.closest('body>.container, body>.card');
    var bos = innerHeight - (sahne.getBoundingClientRect().top + scrollY) - c.top - 20;
    var ek = kap ? Math.max(0, kap.getBoundingClientRect().width - c.width) : 0;
    var kural = d.getElementById('ps-sig') || d.head.appendChild(d.createElement('style')); kural.id = 'ps-sig';
    kural.textContent = 'html:root body:not(.rec)>:is(.container,.card){max-width:' + Math.max(320, Math.floor(bos * tuval.width / tuval.height + ek)) + 'px!important}';
    st.dataset.ust = c.top;
  }
  /* sahne ekran yüksekliğine göre genişletilir; ayar kutusu altında kalır */
  function sahneyiUydur() {
    var s = document.getElementById('topic'), o = s && s.options[s.selectedIndex], ad = o ? o.textContent.trim() : '';
    if (h1.textContent !== ad) h1.textContent = ad;
    var cb = document.getElementById('bar'); if (cb) R.style.setProperty('--cubuk-y', cb.offsetHeight + 16 + 'px');
    var ust = document.querySelector('.phead'); yan.style.top = Math.max(8, ust ? ust.getBoundingClientRect().bottom + 8 : 8) + 'px';
    try {
      var d = sahne.contentDocument; if (!d || !d.body) return;
      if (d.getElementById('ps-yanli')) { sigdir(d); return; }
      var tuval = d.querySelector('canvas'); if (!tuval || !tuval.width) return;
      var en = Math.max(760, Math.round((innerHeight - 200) * tuval.width / tuval.height));
      var st = d.createElement('style'); st.id = 'ps-yanli';
      st.textContent = 'body>.controls:not(#controls),#panelShow,#ps-tgl{display:none!important}'
        /* izle.html simülasyona geniş ekranda iki sütunlu ızgara veriyor; ondan daha özgül olmalı */
        + 'html:root body:not(.rec){display:flex!important;flex-direction:column;padding:8px!important}'
        /* ayar kutusu sayfada çizimden önce yazılı; altta görünsün */
        + 'html:root body:not(.rec)>:is(.fncontrols,.settings){order:2;align-self:center!important;box-sizing:border-box;width:100%!important;max-width:' + en + 'px!important;margin:8px auto!important}'
        + 'html:root body:not(.rec)>:is(.container,.card){width:100%!important;max-width:' + en + 'px!important;margin-left:auto!important;margin-right:auto!important}';
      d.head.appendChild(st);
      sigdir(d);
      var W = d.defaultView; W.dispatchEvent(new W.Event('resize'));
    } catch (e) { }
  }
  ac.onclick = function () {
    if (!kutu) return;
    if (panel.classList.contains('acik')) { kapatPanel(); return; }
    kur(); panel.classList.add('acik'); document.body.classList.add('ayar-acik'); ac.setAttribute('aria-expanded', 'true');
    var tuval = sahne.contentDocument.querySelector('canvas');
    if (tuval) scrollTo({ top: sahne.getBoundingClientRect().top + scrollY + tuval.getBoundingClientRect().top - ustBant(), behavior: 'smooth' });
  };
  sahne.addEventListener('load', function () { setTimeout(bak, 50); });
  /* favori düğmeleri aşağıdaki bölümde eklenir; yerleşim ondan sonra kurulur */
  setTimeout(function () {
    kurYan(); if (mq.addEventListener) mq.addEventListener('change', kurYan);
    /* ekran boyu değişince sahne yeniden ölçülür */
    var bekle; addEventListener('resize', function () {
      clearTimeout(bekle); bekle = setTimeout(function () { try { [].forEach.call(sahne.contentDocument.querySelectorAll('#ps-yanli, #ps-sig'), function (x) { x.remove(); }); } catch (e) { } bak(); }, 200);
    });
    new MutationObserver(kurYan).observe(R, { attributes: true, attributeFilter: ['class'] });
  }, 0);
  setInterval(bak, 300);
})();

/* ===== devam et, favoriler, ilerleme, paylaşım, uzun sayfalar ===== */
(function () {
  function el(t, c, m) { var e = document.createElement(t); if (c) e.className = c; if (m != null) e.textContent = m; return e; }
  function oku(k, v) { try { var j = JSON.parse(localStorage.getItem(k)); return j == null ? v : j; } catch (e) { return v; } }
  function yaz(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } }
  function liste(k) { var l = oku(k, []); return Array.isArray(l) ? l.filter(function (x) { return x && typeof x.url === 'string' && x.url.charAt(0) === '/' && typeof x.ad === 'string'; }) : []; }
  if (window !== window.top) return; /* konu sayfasına gömülü simülasyon */
  var yol = location.pathname, izle = document.getElementById('stage') && document.body.classList.contains('izle');

  var lablar = /-laboratuvari\.html$/.test(yol);

  /* geçerli sayfanın konusu: konu/<id>.html ya da izle.html?konu=<id> */
  function konu() {
    var m = yol.match(/\/konu\/([a-z0-9]+)\.html$/);
    if (m) { var h = document.querySelector('h1'); if (!h) return null; var k = h.cloneNode(true); [].forEach.call(k.querySelectorAll('.rzs,small'), function (n) { n.remove(); }); return { ad: k.textContent.trim(), url: yol }; }
    if (izle) { var s = document.getElementById('topic'), o = s && s.options[s.selectedIndex]; if (o) return { ad: o.textContent.trim(), url: '/izle.html?konu=' + o.value }; }
    if (lablar) { var b = document.querySelector('main h1'); if (b) return { ad: b.textContent.trim(), url: yol }; }
    return null;
  }
  function kaydet() {
    var k = konu(); if (!k) return;
    yaz('ps-son', [k].concat(liste('ps-son').filter(function (x) { return x.url !== k.url && x.ad !== k.ad; })).slice(0, 6));
  }

  /* favori ve paylaşım düğmeleri */
  if (/\/konu\/[a-z0-9]+\.html$/.test(yol) || izle) {
    var bar = el('div', 'eylem'), fav = el('button', 'fav-btn'); fav.type = 'button';
    var favmi = function () { var k = konu(); return !!k && liste('ps-favori').some(function (x) { return x.url === k.url; }); };
    var goster = function () { var v = favmi(); fav.textContent = v ? '★ Favorilerde' : '☆ Favorilere ekle'; fav.setAttribute('aria-pressed', v); fav.title = v ? 'Favorilerden çıkar' : 'Favorilere ekle'; };
    fav.onclick = function () {
      var k = konu(); if (!k) return;
      var l = liste('ps-favori').filter(function (x) { return x.url !== k.url; });
      if (!favmi()) l.unshift(k);
      yaz('ps-favori', l.slice(0, 40)); goster();
    };
    bar.appendChild(fav);
    if (izle) {
      var sahne = document.getElementById('stage'), pay = el('button', 'fav-btn pay-btn', '🔗 Ayarlarla paylaş'); pay.type = 'button'; pay.title = 'Ayarlarla paylaş';
      var alanlar = function () { try { return [].slice.call(sahne.contentDocument.querySelectorAll('.fncontrols input[id], .fncontrols select[id], .settings input[id], .settings select[id]')); } catch (e) { return []; } };
      pay.onclick = function () {
        var s = document.getElementById('topic'), p = new URLSearchParams({ konu: s.value });
        var a = alanlar().map(function (i) { return i.id + ':' + (i.type === 'checkbox' ? (i.checked ? 1 : 0) : i.value); }).join(',');
        if (a) p.set('a', a);
        var url = location.origin + '/izle.html?' + p;
        var oldu = function () { pay.textContent = '✓ Bağlantı kopyalandı'; setTimeout(function () { pay.textContent = '🔗 Ayarlarla paylaş'; }, 2000); };
        if (navigator.share && matchMedia('(pointer:coarse)').matches) navigator.share({ url: url }).catch(function () { });
        else if (navigator.clipboard) navigator.clipboard.writeText(url).then(oldu, function () { prompt('Bağlantı', url); });
        else prompt('Bağlantı', url);
      };
      bar.appendChild(pay);
      /* bağlantıdaki ayarları simülasyon yüklenince bir kez uygula */
      var q = new URLSearchParams(location.search), istek = q.get('a'), ilkKonu = q.get('konu');
      if (istek) {
        var deneme = 0, t = setInterval(function () {
          var l = alanlar(), s = document.getElementById('topic');
          if (++deneme > 40) clearInterval(t);
          if (!l.length || s.value !== ilkKonu || sahne.contentDocument.readyState !== 'complete') return;
          clearInterval(t);
          istek.split(',').forEach(function (c) {
            var i = c.indexOf(':'), id = c.slice(0, i), v = c.slice(i + 1);
            var a = l.filter(function (x) { return x.id === id; })[0]; if (!a) return;
            var W = a.ownerDocument.defaultView;
            if (a.type === 'checkbox') { if (a.checked !== (v === '1')) a.click(); }
            else { a.value = v; a.dispatchEvent(new W.Event('input', { bubbles: true })); a.dispatchEvent(new W.Event('change', { bubbles: true })); }
          });
        }, 300);
      }
      sahne.addEventListener('load', function () { setTimeout(function () { goster(); kaydet(); }, 100); });
      sahne.parentNode.insertBefore(bar, sahne);
    } else {
      var h1 = document.querySelector('main h1'); if (h1) h1.parentNode.insertBefore(bar, h1.nextSibling);
      bar.style.justifyContent = 'flex-start'; bar.style.padding = '0';
    }
    goster(); addEventListener('load', function () { goster(); kaydet(); });
  }

  /* laboratuvarlar: favori ve paylaşım. Bağlantı, seçili sekmeleri ve ayarları taşır. */
  if (lablar) (function () {
    var h1 = document.querySelector('main h1'), ana = document.querySelector('main'); if (!h1 || !ana) return;
    /* yalnızca seçim durumu taşıyan sekme/seçenek düğmeleri; bağlantıyla başka düğmeye basılamaz */
    var IZINLI = ['data-g', 'data-s', 'data-n', 'data-m', 'data-tip', 'data-es', 'data-sec', 'data-deger', 'data-p', 'data-ep'];
    var gorunur = function (e) { return e.getClientRects().length > 0; };
    var alanlar = function () { return [].slice.call(ana.querySelectorAll('input[id], select[id]')).filter(function (i) { return /^(range|checkbox|radio|select-one)$/.test(i.type); }); };
    var bar = el('div', 'eylem lab-eylem'), fav = el('button', 'fav-btn'), pay = el('button', 'fav-btn'); fav.type = pay.type = 'button'; var PAY = 'Ayarlarla paylaş';
    var favmi = function () { return liste('ps-favori').some(function (x) { return x.url === yol; }); };
    function adla(b, simge, ad) { b.textContent = simge; b.title = ad; b.setAttribute('aria-label', ad); }
    var goster = function () { var v = favmi(); adla(fav, v ? '★' : '☆', v ? 'Favorilerden çıkar' : 'Favorilere ekle'); fav.setAttribute('aria-pressed', v); };
    fav.onclick = function () {
      var k = konu(), l = liste('ps-favori').filter(function (x) { return x.url !== yol; });
      if (!favmi() && k) l.unshift(k);
      yaz('ps-favori', l.slice(0, 40)); goster();
    };
    pay.onclick = function () {
      var t = [].filter.call(ana.querySelectorAll('button[aria-selected=true], button[aria-pressed=true]'), gorunur).map(function (b) {
        return IZINLI.filter(function (n) { return b.hasAttribute(n); }).map(function (n) { return [n, b.getAttribute(n)]; });
      }).filter(function (x) { return x.length; });
      var a = {}; alanlar().forEach(function (i) { if (gorunur(i)) a[i.id] = i.type === 'checkbox' || i.type === 'radio' ? (i.checked ? 1 : 0) : i.value; });
      var url = location.origin + yol + '?' + new URLSearchParams({ d: JSON.stringify({ t: t, a: a }) });
      var oldu = function () { adla(pay, '✓', 'Bağlantı kopyalandı'); setTimeout(function () { adla(pay, '🔗', PAY); }, 2000); };
      if (navigator.share && matchMedia('(pointer:coarse)').matches) navigator.share({ url: url }).catch(function () { });
      else if (navigator.clipboard) navigator.clipboard.writeText(url).then(oldu, function () { prompt('Bağlantı', url); });
      else prompt('Bağlantı', url);
    };
    adla(pay, '🔗', PAY); bar.appendChild(fav); bar.appendChild(pay);
    /* başlıkla aynı satıra: bazı laboratuvarlar ekrana sabit yükseklikte, ek satır düzeni bozuyor */
    var baslik = el('div', 'lab-baslik'); h1.parentNode.insertBefore(baslik, h1); baslik.appendChild(h1); baslik.appendChild(bar);
    function uygula() {
      var d; try { d = JSON.parse(new URLSearchParams(location.search).get('d')); } catch (e) { return; }
      if (!d || !Array.isArray(d.t) || !d.a) return;
      var i = 0;
      (function sekme() {
        if (i < d.t.length) {
          var c = d.t[i++];
          if (Array.isArray(c) && c.every(function (x) { return Array.isArray(x) && IZINLI.indexOf(x[0]) >= 0; })) {
            var sec = 'button' + c.map(function (x) { return '[' + x[0] + '="' + CSS.escape(String(x[1])) + '"]'; }).join('');
            var b = [].filter.call(ana.querySelectorAll(sec), gorunur)[0];
            if (b && (b.hasAttribute('aria-selected') || b.hasAttribute('aria-pressed')) && b.getAttribute('aria-selected') !== 'true' && b.getAttribute('aria-pressed') !== 'true') b.click();
          }
          return setTimeout(sekme, 150);
        }
        /* önce listeler (gezegen g değerini değiştirir), sonra sürgüler */
        alanlar().sort(function (x, y) { return (x.type === 'range') - (y.type === 'range'); }).forEach(function (a) {
          if (!Object.prototype.hasOwnProperty.call(d.a, a.id) || !gorunur(a)) return;
          var v = String(d.a[a.id]);
          if (a.type === 'checkbox' || a.type === 'radio') { if (a.checked !== (v === '1')) a.click(); }
          else if (a.value !== v) { a.value = v; a.dispatchEvent(new Event('input', { bubbles: true })); a.dispatchEvent(new Event('change', { bubbles: true })); }
        });
      })();
    }
    goster();
    addEventListener('load', function () { goster(); kaydet(); setTimeout(uygula, 600); });
  })();

  /* ana sayfa: kaldığın yerden devam, favoriler, test ilerlemesi */
  var lab = document.getElementById('laboratuvarlar');
  if (lab) {
    /* site betiği laboratuvarları aşağı taşıdıktan sonra duyurular onların altına alınır */
    var duyuru = function () { var h = document.getElementById('hs'); if (h) lab.parentNode.insertBefore(h, lab.nextSibling); };
    if (document.readyState === 'complete') duyuru(); else addEventListener('load', duyuru);
    [['Kaldığın yerden devam et', liste('ps-son')], ['Favorilerin', liste('ps-favori')]].forEach(function (g) {
      if (!g[1].length) return;
      var s = el('section', 'devam'), d = el('div'); s.appendChild(el('h2', null, g[0]));
      g[1].forEach(function (k) { var a = el('a', null, k.ad); a.href = k.url; d.appendChild(a); });
      s.appendChild(d); lab.parentNode.insertBefore(s, lab);
    });
    var il = oku('ps-ilerleme', {}), konular = il && il.topics || {};
    [].forEach.call(document.querySelectorAll('article.card[data-key]'), function (c) {
      var t = konular[c.getAttribute('data-key')], h = c.querySelector('h3');
      if (t && t.t > 0 && h) h.parentNode.insertBefore(el('span', 'ilerleme', '✓ %' + Math.round(100 * t.c / t.t) + ' doğru'), h.nextSibling);
    });
  }

  /* uzun ızgaralar: ilk 8 kart; arama ya da süzgeç kullanılırken hepsi */
  var gruplar = [].slice.call(document.querySelectorAll('.qgrid, .ugrid2'));
  gruplar.forEach(function (g) {
    var k = [].slice.call(g.children); if (k.length <= 10) return;
    k.forEach(function (c) { c.classList.add('kart-oge'); });
    g.classList.add('kisa');
    var b = el('button', 'daha', 'Tümünü göster (' + k.length + ')'); b.type = 'button';
    b.onclick = function () { g.classList.remove('kisa'); b.remove(); };
    g.parentNode.insertBefore(b, g.nextSibling); g._daha = b;
  });
  var pg = [].slice.call(document.querySelectorAll('.pg'));
  pg.forEach(function (s, i) {
    var h = s.querySelector('h2'); if (!h) return;
    var b = el('button'), ad = h.textContent; b.type = 'button'; h.textContent = ''; h.appendChild(b);
    function ciz() { var kp = s.classList.contains('kapali'); b.textContent = (kp ? '▸ ' : '▾ ') + ad; b.setAttribute('aria-expanded', !kp); }
    if (i > 0 || matchMedia('(max-width:720px)').matches) s.classList.add('kapali'); /* telefonda hepsi kapalı başlar */
    b.onclick = function () { s.classList.toggle('kapali'); ciz(); }; s._ciz = ciz; ciz();
  });
  function suzgec() {
    var q = document.querySelector('#qq, #pdfq'), acik = (q && q.value.trim()) || [].some.call(document.querySelectorAll('.flt .chip.on'), function (c) {
      return ['data-f', 'data-p', 'data-u'].some(function (a) { return c.hasAttribute(a) && c.getAttribute(a) !== '0'; });
    });
    if (!acik) return;
    gruplar.forEach(function (g) { g.classList.remove('kisa'); if (g._daha) g._daha.remove(); });
    pg.forEach(function (s) { s.classList.remove('kapali'); if (s._ciz) s._ciz(); });
  }
  if (gruplar.length || pg.length) {
    document.addEventListener('input', suzgec); document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.flt')) setTimeout(suzgec, 0); });
    addEventListener('load', suzgec);
  }
})();

/* ===== içeriğe atla, duyurularda sayfalama, telefonda içindekiler ===== */
(function () {
  function el(t, c, m) { var e = document.createElement(t); if (c) e.className = c; if (m != null) e.textContent = m; return e; }
  var cerceve = window !== window.top;

  /* klavye ve ekran okuyucu: başlığı atlayıp doğrudan içeriğe */
  var icerik = document.querySelector('main') || document.getElementById('stage') || document.getElementById('laboratuvarlar');
  if (!cerceve && icerik) {
    if (!icerik.id) icerik.id = 'icerik';
    var atla = el('a', 'atla', 'İçeriğe atla'); atla.href = '#' + icerik.id;
    atla.onclick = function (e) { e.preventDefault(); if (!icerik.hasAttribute('tabindex')) icerik.setAttribute('tabindex', '-1'); icerik.focus(); icerik.scrollIntoView(); };
    document.body.insertBefore(atla, document.body.firstChild);
  }

  /* duyurular: ilk 10, sonra düğmeyle onar onar */
  var liste = document.querySelector('.hd-full');
  if (liste) {
    var sinir = 10, daha = el('button', 'daha'); daha.type = 'button';
    var tur = /[?&]tur=hata\b/.test(location.search) ? 'hata' : '', say = el('span', 'hd-say'), bt = {};
    var uyar = function (o) { var t = o.querySelector('.hd-tur'); return tur !== 'hata' || (t && /^(Hata|İçerik) düzeltmesi$/.test(t.textContent.trim())); };
    var uygula = function () {
      var k = [].filter.call(liste.querySelectorAll(':scope > .hd-item'), function (o) { var u = uyar(o); if (!u) o.hidden = true; return u; });
      [].forEach.call(k, function (o, i) { o.hidden = i >= sinir; o.style.borderTop = i === 0 ? '0' : ''; });
      var kalan = k.length - sinir;
      daha.hidden = kalan <= 0; daha.textContent = 'Daha fazla göster (' + Math.max(0, kalan) + ')';
      if (bt.t) { bt.t.setAttribute('aria-pressed', tur === ''); bt.h.setAttribute('aria-pressed', tur === 'hata'); }
      say.textContent = tur === 'hata' ? k.length + ' düzeltme kaydı' : '';
    };
    /* tür süzgeci: Tümü / Hata düzeltmeleri (adres: duyurular.html?tur=hata) */
    var fl = el('div', 'hd-filtre'); fl.setAttribute('role', 'group'); fl.setAttribute('aria-label', 'Duyuruları süz');
    bt.t = el('button', null, 'Tümü'); bt.h = el('button', null, 'Hata düzeltmeleri'); bt.t.type = bt.h.type = 'button';
    say.setAttribute('role', 'status');
    bt.t.onclick = function () { tur = ''; sinir = 10; uygula(); try { history.replaceState(null, '', location.pathname); } catch (e) {} };
    bt.h.onclick = function () { tur = 'hata'; sinir = 10; uygula(); try { history.replaceState(null, '', '?tur=hata'); } catch (e) {} };
    fl.appendChild(bt.t); fl.appendChild(bt.h); fl.appendChild(say); liste.parentNode.insertBefore(fl, liste);
    daha.onclick = function () {
      var ilk = liste.querySelectorAll(':scope > .hd-item')[sinir];
      sinir += 10; uygula();
      var a = ilk && ilk.querySelector('a'); if (a) a.focus({ preventScroll: true });
    };
    liste.parentNode.insertBefore(daha, liste.nextSibling);
    new MutationObserver(uygula).observe(liste, { childList: true }); uygula();
  }

  /* konu sayfası, telefon ve dar ekran: içindekiler her yerden açılır */
  var toc = document.querySelector('nav.toc');
  if (!cerceve && toc && /\/konu\//.test(location.pathname)) {
    var asil = [].slice.call(toc.querySelectorAll('a[href^="#"]'));
    if (!asil.length) return;
    var ac = el('button', null, '☰ İçindekiler'), pano = el('nav'); ac.type = 'button'; ac.id = 'ic-ac'; pano.id = 'ic-pano';
    pano.setAttribute('aria-label', 'Sayfa içi menü'); pano.hidden = true; ac.setAttribute('aria-expanded', 'false'); ac.setAttribute('aria-controls', 'ic-pano');
    function kapat() { pano.hidden = true; ac.setAttribute('aria-expanded', 'false'); }
    asil.forEach(function (a) {
      var k = el('a', null, a.textContent); k.href = a.getAttribute('href');
      k.onclick = function (e) { e.preventDefault(); kapat(); a.click(); }; /* sayfanın kendi bölüm açma davranışı korunur */
      pano.appendChild(k);
    });
    ac.onclick = function () { pano.hidden = !pano.hidden; ac.setAttribute('aria-expanded', !pano.hidden); if (!pano.hidden) pano.firstChild.focus(); };
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pano.hidden) { kapat(); ac.focus(); } });
    document.addEventListener('click', function (e) { if (!pano.hidden && !pano.contains(e.target) && e.target !== ac) kapat(); });
    document.body.appendChild(ac); document.body.appendChild(pano);
    var bak = function () { var gorun = toc.getBoundingClientRect().bottom < 0 || scrollY > 500; ac.classList.toggle('var', gorun); if (!gorun) kapat(); };
    addEventListener('scroll', bak, { passive: true }); bak();
  }
})();

/* ===== telefon: simülasyona hızlı ulaşım ===== */
(function () {
  function el(t, c, m) { var e = document.createElement(t); if (c) e.className = c; if (m != null) e.textContent = m; return e; }
  var R = document.documentElement;

  var bar = document.getElementById('bar'), grup = bar && bar.querySelector('.group'), sahne = document.getElementById('stage');
  if (window !== window.top || !document.body.classList.contains('izle') || !grup || !sahne) return;
  var mq = matchMedia('(max-width:720px)'), bas = document.querySelector('header.phead'), ara = bas && bas.querySelector('.phead-q');
  var tam = document.getElementById('fsRow'), eylem = document.querySelector('.eylem'), konuBag = document.getElementById('sumLink');
  var tasinan = false, iz = [];
  if (tam) { var fs = tam.querySelector('#fsBtn'); if (fs) { fs.setAttribute('aria-label', 'Tam ekran'); fs.title = 'Tam ekran'; } }
  if (eylem) [].forEach.call(eylem.querySelectorAll('button'), function (b) {
    var bak = function () { b.classList.toggle('bildirim', b.textContent.charAt(0) === '✓'); };
    new MutationObserver(bak).observe(b, { childList: true });
  });
  if (ara) {
    var ac = el('button', null); ac.type = 'button'; ac.id = 'ara-ac'; ac.setAttribute('aria-label', 'Aramayı aç'); ac.setAttribute('aria-expanded', 'false');
    ac.innerHTML = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>';
    ac.onclick = function () {
      var acik = bas.classList.toggle('ara-acik'); ac.setAttribute('aria-expanded', acik);
      if (acik) { var g = ara.matches('input') ? ara : ara.querySelector('input'); if (g) g.focus(); }
    };
    bas.appendChild(ac);
  }
  function tasi(n, hedef, once) { if (!n || !hedef) return; var c = document.createComment('tel'); n.parentNode.insertBefore(c, n); hedef.insertBefore(n, once || null); iz.push([n, c]); }
  function uygula() {
    var istenen = mq.matches && !R.classList.contains('fs');
    if (istenen === tasinan) return;
    tasinan = istenen; document.body.classList.toggle('tel', istenen);
    if (istenen) {
      tasi(tam, grup);
      if (eylem && konuBag) tasi(eylem, konuBag.parentNode, konuBag.nextSibling);
    } else {
      iz.reverse().forEach(function (c) { c[1].parentNode.insertBefore(c[0], c[1]); c[1].remove(); }); iz = [];
    }
  }
  /* sıra önemli: genişlerken geniş ekran panelinden ÖNCE geri al (resize), daralırken panel toplandıktan SONRA taşı (medya sorgusu) */
  uygula(); addEventListener('resize', function () { if (!mq.matches) uygula(); }); mq.addEventListener('change', uygula);
  new MutationObserver(uygula).observe(R, { attributes: true, attributeFilter: ['class'] });
})();

/* ===== telefon: simülasyonu büyütme düğmesi ve analiz metni ===== */
(function () {
  var sahne = document.getElementById('stage'), grup = document.querySelector('#bar .group');
  if (!sahne || sahne.tagName !== 'IFRAME' || !grup || !document.body.classList.contains('izle')) return;
  /* gömülüyken çerçevenin değil cihazın genişliğine bakılır */
  var ust = window; try { if (window.top.document) ust = window.top; } catch (e) { }
  var mq = ust.matchMedia('(max-width:720px)'), R = document.documentElement;
  var btn = document.createElement('button'); btn.type = 'button'; btn.id = 'ps-buyut'; btn.hidden = true;
  var buyuk = false;
  function etiket() { btn.textContent = buyuk ? '⊖' : '⊕'; btn.setAttribute('aria-label', buyuk ? 'Çizimi küçült' : 'Çizimi büyüt'); btn.title = btn.getAttribute('aria-label'); btn.setAttribute('aria-pressed', buyuk); }
  function yerlestir() {
    var e = document.querySelector('#bar .eylem'); var h = e || grup; if (btn.parentNode !== h) h.appendChild(btn);
    /* telefonda ayar düğmesi çizimin üstünde yüzmez, araç çubuğunda durur (tam ekranda çubuk gizlenebilir) */
    var a = document.getElementById('ayar-ac'); if (!a) return;
    var yer = mq.matches && !R.classList.contains('fs') && window === window.top ? h : document.body;
    if (a.parentNode !== yer) yer.appendChild(a);
  }
  function belge() { try { return sahne.contentDocument; } catch (e) { return null; } }
  function uygula() {
    var d = belge(); if (!d || !d.documentElement) return;
    var acik = mq.matches && !R.classList.contains('fs');
    d.documentElement.classList.toggle('ps-tel', acik);
    var kay = d.getElementById('ps-kaydir');
    if (!acik) buyuk = false;
    if (kay) { kay.classList.toggle('buyuk', buyuk); if (!buyuk) kay.scrollTo(0, 0); }
    btn.hidden = !kay || !acik; etiket();
  }
  var STIL = '#ps-kaydir{width:100%}html.ps-tel #ps-kaydir.buyuk{overflow:auto;max-height:70vh;-webkit-overflow-scrolling:touch}'
    + 'html.ps-tel #ps-kaydir.buyuk canvas{width:220%!important;max-width:none!important;max-height:none!important;height:auto!important;touch-action:pan-x pan-y!important}'
    + '#ps-metin{display:none;box-sizing:border-box;width:100%;margin:8px 0;padding:12px 14px;border:1px solid #cfc8b6;border-radius:10px;background:#fff;color:#16140f;font:14px/1.5 system-ui,sans-serif;text-align:left;overflow-wrap:anywhere}'
    + 'html.ps-tel #ps-metin:not(:empty){display:block}#ps-metin summary::after{content:"▾"}#ps-metin[open] summary::after{content:"▴"}#ps-metin summary{display:flex;gap:8px;align-items:center;justify-content:space-between;min-height:32px;cursor:pointer}#ps-metin summary b{font-size:15px}#ps-metin summary span{font-size:13px;text-decoration:underline;white-space:nowrap}#ps-metin[open] summary span{visibility:hidden}#ps-metin ul{margin-top:6px}#ps-metin ul{margin:0;padding-left:18px}#ps-metin li{margin:3px 0;list-style:disc}#ps-metin sub{font-size:11px}';
  function kur() {
    var d = belge(); if (!d || !d.body || !mq.matches) { uygula(); return; }
    if (d.documentElement.hasAttribute('data-ps-tel')) { uygula(); return; } /* parçalı telefon düzeni (sim-duzen-tel.js) kendi okunur çizimini kurar */
    var W = sahne.contentWindow, cv = d.getElementById('simCanvas') || d.querySelector('canvas');
    if (!cv || d.getElementById('ps-kaydir')) { uygula(); return; }
    var st = d.createElement('style'); st.textContent = STIL; d.head.appendChild(st);
    var kay = d.createElement('div'); kay.id = 'ps-kaydir'; cv.parentNode.insertBefore(kay, cv); kay.appendChild(cv);
    var ortak = typeof W.analysisBox === 'function', ayri = !ortak && typeof W.drawAnalysis === 'function' && typeof W.rich === 'function';
    if (ortak || ayri) {
      var metin = d.createElement('details'); metin.id = 'ps-metin'; /* kapalı durur: aynı metin çizimde de var, isteyen büyük yazıyla açar */ kay.parentNode.insertBefore(metin, kay.nextSibling);
      var yaz = function (hedef, s) { String(s).split(/(\{[^}]*\})/).forEach(function (p) { if (!p) return; if (p[0] === '{') { var a = d.createElement('sub'); a.textContent = p.slice(1, -1); hedef.appendChild(a); } else hedef.appendChild(d.createTextNode(p)); }); };
      var son = '', bekleyen = null, zaman = 0;
      var ciz = function () {
        zaman = 0; if (!bekleyen) return;
        var imza = JSON.stringify(bekleyen); if (imza === son) return; son = imza;
        var h = metin.querySelector('summary b'), ul = metin.querySelector('ul');
        if (!h) {
          var oz = d.createElement('summary'); h = d.createElement('b'); var ip = d.createElement('span'); ip.textContent = 'Büyük yazıyla oku';
          oz.appendChild(h); oz.appendChild(ip); ul = d.createElement('ul'); metin.appendChild(oz); metin.appendChild(ul);
        }
        h.textContent = ''; yaz(h, String(bekleyen[0]).replace(/:\s*$/, '')); ul.textContent = '';
        [].forEach.call(bekleyen[1] || [], function (l) { var o = typeof l === 'string' ? { t: l } : l, li = d.createElement('li'); yaz(li, o.t); if (o.color) li.style.color = o.color; if (o.bold) li.style.fontWeight = '700'; ul.appendChild(li); });
      };
      /* çizimden sonra, saniyede en çok dört kez yazılır */
      var al = function (baslik, satirlar) { bekleyen = [baslik, satirlar]; if (!zaman) zaman = setTimeout(ciz, son ? 250 : 0); };
      if (ortak) {
        var asil = W.analysisBox;
        W.analysisBox = function (baslik, satirlar) { al(baslik, satirlar); return asil.apply(this, arguments); };
      } else { /* kutusunu kendisi çizen simülasyonlar (ayna, Doppler): çizilen satırlar toplanır */
        var cizen = W.drawAnalysis;
        W.drawAnalysis = function () {
          var yazi = W.rich, toplanan = [];
          W.rich = function (str, x, y, o) { toplanan.push({ t: String(str).replace(/^•\s*/, ''), color: o && o.color, bold: o && o.weight === 'bold' }); return yazi.apply(this, arguments); };
          try { return cizen.apply(this, arguments); }
          finally { W.rich = yazi; if (toplanan.length) al(toplanan[0].t, toplanan.slice(1)); }
        };
      }
    }
    uygula();
  }
  btn.onclick = function () { buyuk = !buyuk; uygula(); };
  sahne.addEventListener('load', function () { buyuk = false; kur(); });
  var d0 = belge(); if (d0 && d0.readyState === 'complete' && d0.body && d0.body.firstChild) kur();
  mq.addEventListener('change', function () { kur(); yerlestir(); });
  new MutationObserver(function () { yerlestir(); uygula(); }).observe(R, { attributes: true, attributeFilter: ['class'] });
  yerlestir(); etiket();
})();

/* ===== laboratuvarlar: "İlk 60 saniyede ne yap?" yönlendirmesi + az kullanılan düğmeler ===== */
(function () {
  var ana = document.querySelector('main#atisLab');
  if (!ana || window !== window.top) return;
  function el(t, c, m) { var e = document.createElement(t); if (c) e.className = c; if (m != null) e.textContent = m; return e; }
  function gor(e) { return e.offsetParent !== null; }
  function kur() {
    if (ana.querySelector('.ilk60')) return;
    var h1 = ana.querySelector('h1'); if (!h1) return;
    var sek = [].slice.call(ana.querySelectorAll('[role=tab]')).filter(gor);
    var panelTab = function (re) { return sek.filter(function (t) { return re.test(t.textContent); })[0]; };
    var deney = panelTab(/Deney/), graf = panelTab(/^Grafik/), ayar = panelTab(/^Ayarlar/);
    var konu = sek.filter(function (t) { var l = t.parentNode; return !/paneller$/.test(l.id) && !/gruplar$/.test(l.id) && !/siniflar$/.test(l.id); });
    var ad = konu.slice(0, 3).map(function (t) { return t.textContent.trim(); });
    var basla = [].slice.call(ana.querySelectorAll('button')).filter(function (b) { return gor(b) && b.getAttribute('role') !== 'tab' && /^▶/.test(b.textContent.trim()); })[0];
    if (!deney || !basla || !ad.length) return;
    var adim = [
      'Üstteki sekmelerden bir deney seç (ör. ' + ad.join(', ') + ').',
      (ayar ? 'Ayarlar sekmesinden' : 'Kaydırıcılardan') + ' bir değeri değiştir, sonra “' + basla.textContent.trim() + '” düğmesine bas.',
      '“' + deney.textContent.trim() + '” sekmesinde önce tahminini yap, ' + (graf ? '“' + graf.textContent.trim() + '” sekmesinde sonucu karşılaştır.' : 'sonra sonucu karşılaştır.')
    ];
    var d = el('details', 'ilk60'), s = el('summary', null, 'İlk 60 saniyede ne yap?'), ol = el('ol');
    adim.forEach(function (a) { ol.appendChild(el('li', null, a)); });
    d.appendChild(s); d.appendChild(ol);
    var kayit = null; try { kayit = localStorage.getItem('ps-ilk60'); } catch (e) {}
    var telefon = window.matchMedia && matchMedia('(pointer:coarse), (max-width:700px)').matches;
    d.open = kayit === '1' || (kayit === null && !telefon);
    function olc() { var cs = getComputedStyle(d); document.documentElement.style.setProperty('--ilk60h', Math.round(d.getBoundingClientRect().height + parseFloat(cs.marginTop) + parseFloat(cs.marginBottom)) + 'px'); }
    d.addEventListener('toggle', function () { try { localStorage.setItem('ps-ilk60', d.open ? '1' : '0'); } catch (e) {} olc(); });
    ana.parentNode.insertBefore(d, ana);
    olc(); addEventListener('resize', olc); if (window.ResizeObserver) new ResizeObserver(olc).observe(d);
  }
  /* az kullanılan düğmeler isteğe bağlı açılır; düğmeler aynı kalır (kimlik ve işlev değişmez) */
  function daha() {
    var kimlik = ['adimla', 'yavas', 'temizle', 'basa'], bul = kimlik.map(function (i) { return document.getElementById(i); }).filter(Boolean);
    if (bul.length < 2 || ana.querySelector('.lab-daha-dugme')) return;
    var satir = bul[0].parentNode, dg = el('button', 'lab-daha-dugme', 'Daha fazla araç');
    dg.type = 'button'; dg.setAttribute('aria-expanded', 'false');
    bul.forEach(function (b) { b.hidden = true; b.setAttribute('data-daha', ''); satir.appendChild(b); });
    satir.appendChild(dg);
    dg.addEventListener('click', function () {
      var ac = dg.getAttribute('aria-expanded') !== 'true';
      dg.setAttribute('aria-expanded', ac ? 'true' : 'false');
      bul.forEach(function (b) { b.hidden = !ac; });
    });
  }
  function basla() { kur(); daha(); }
  if (document.readyState === 'complete') basla(); else addEventListener('load', basla);
})();
