/* Alt sayfalar: yönetici panelindeki iletişim e-postası, "Hakkında" yazısı ve hesap bağlantıları */
(function () {
  var BASE = (document.currentScript && document.currentScript.src || '').replace(/sayfa\.js.*$/, '');
  function getJson(u) { return fetch(BASE + u + '?v=' + Date.now()).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); }
  function all(sel) { return [].slice.call(document.querySelectorAll(sel)); }
  getJson('icerik/ayarlar.json').then(function (S) {
    S = S || {};
    var email = (S.contact && S.contact.email || '').trim();
    all('[data-fill="email"]').forEach(function (a) { if (email) { a.textContent = email; a.href = 'mailto:' + email; } a.hidden = !email; });
    all('[data-only="email"]').forEach(function (e) { e.hidden = !email; });
    all('[data-only="noemail"]').forEach(function (e) { e.hidden = !!email; });
    var about = (S.about || '').trim(), ab = document.querySelector('[data-fill="about"]');
    if (about && ab) { ab.textContent = ''; about.split(/\n{2,}/).forEach(function (p) { var el = document.createElement('p'); el.textContent = p.replace(/\n/g, ' '); ab.appendChild(el); }); }
    all('[data-social]').forEach(function (a) { var v = S.social && S.social[a.getAttribute('data-social')]; if (v) a.href = v; if (S.social && S.social[a.getAttribute('data-social')] === '') a.hidden = true; });
    var form = document.getElementById('cform');
    if (form && email) form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(form), subj = '[Physics.Studio] ' + (f.get('konu') || 'Mesaj'), body = (f.get('mesaj') || '') + '\n\n— ' + (f.get('ad') || '');
      window.location.href = 'mailto:' + email + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
    });
    var fl = S.footer; if (fl != null) { var el = document.querySelector('.pfooter .fline'); if (el && fl) el.textContent = fl; }
  });
  // paylaşım bağlantısı: kaynak ?utm_source=paylasim ile işaretlenir (GoatCounter kaynak olarak okur; çerez kullanılmaz)
  function paylasUrl() { try { var u = new URL(location.href); u.hash = ''; u.searchParams.set('utm_source', 'paylasim'); return u.toString(); } catch (e) { return location.href.split('#')[0]; } }
  var sh0 = document.querySelector('.share');
  if (sh0 && /\/konu\//.test(location.pathname) && !document.getElementById('ps-sl')) {
    var wrap = document.createElement('div'); wrap.className = 'sharelink'; wrap.style.cssText = 'margin:10px 0 18px';
    var lb = document.createElement('label'); lb.htmlFor = 'ps-sl'; lb.textContent = 'Bu konuyu paylaş (bağlantıyı kopyala)'; lb.style.cssText = 'display:block;font-weight:600;margin-bottom:6px';
    var row = document.createElement('div'); row.style.cssText = 'display:flex;gap:8px;flex-wrap:wrap';
    var inp = document.createElement('input'); inp.id = 'ps-sl'; inp.type = 'text'; inp.readOnly = true; inp.value = paylasUrl(); inp.setAttribute('aria-label', 'Paylaşım bağlantısı');
    inp.style.cssText = 'flex:1;min-width:200px;padding:9px 11px;border:1.5px solid var(--line,#d8d2c0);border-radius:10px;background:transparent;color:inherit;font:inherit;font-size:.9em';
    inp.addEventListener('focus', function () { inp.select(); });
    var cb = document.createElement('button'); cb.type = 'button'; cb.setAttribute('data-share', 'copy'); cb.textContent = 'Kopyala'; cb.className = 'pbtn alt';
    row.appendChild(inp); row.appendChild(cb); wrap.appendChild(lb); wrap.appendChild(row); sh0.insertAdjacentElement('afterend', wrap);
  }
  // paylaş düğmeleri (konu sayfaları)
  all('[data-share]').forEach(function (b) {
    var type = b.getAttribute('data-share');
    if (type === 'native' && !navigator.share) { b.hidden = true; return; }
    b.addEventListener('click', function () {
      var url = paylasUrl(), title = document.title;
      if (type === 'wa') window.open('https://wa.me/?text=' + encodeURIComponent(title + ' ' + url), '_blank', 'noopener');
      else if (type === 'x') window.open('https://twitter.com/intent/tweet?text=' + encodeURIComponent(title) + '&url=' + encodeURIComponent(url), '_blank', 'noopener');
      else if (type === 'native') { navigator.share({ title: title, url: url }).catch(function () {}); }
      else if (type === 'copy') {
        var done = function () { var o = b.textContent; b.textContent = 'Kopyalandı ✓'; setTimeout(function () { b.textContent = o; }, 1800); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () { window.prompt('Bağlantıyı kopyala:', url); });
        else window.prompt('Bağlantıyı kopyala:', url);
      }
    });
  });
})();
/* hata-bildir:bas */
(function () {
  var BASE = (document.currentScript && document.currentScript.src || '').replace(/sayfa\.js.*$/, '');
  function baslik() { var e = document.querySelector('main h1'); var t = e ? e.cloneNode(true) : null; if (t) [].forEach.call(t.querySelectorAll('.rzs'), function (x) { x.remove(); }); return t ? t.textContent.trim() : document.title.split('·')[0].trim(); }
  function ekle(card) {
    var hd = card.querySelector('.qhead'); if (!hd || hd.querySelector('.qrep')) return;
    var yer, adres;
    if (card.dataset.k) { yer = ((card.querySelector('.qno') || {}).textContent || card.dataset.k).trim() + ' · Soru ' + card.dataset.i; adres = 'sorular/' + card.dataset.k + '.html#s' + card.dataset.i; }
    else { yer = baslik() + ' · ' + ((card.querySelector('.qno') || {}).textContent || '').trim(); adres = location.pathname.replace(/^\//, '') + (card.id ? '#' + card.id : ''); }
    var a = document.createElement('a'); a.className = 'qrep'; a.textContent = 'Hata bildir'; a.title = 'Bu soruda hata gördüysen bildir';
    a.href = BASE + 'iletisim.html?hata=' + encodeURIComponent(yer) + '&adres=' + encodeURIComponent(adres);
    var w = document.createElement('span'); w.className = 'qhead-r'; var hb = hd.querySelector('.qhint-btn'); w.appendChild(a); if (hb) w.appendChild(hb); hd.appendChild(w);
  }
  function tara() { [].forEach.call(document.querySelectorAll('.qcard'), ekle); }
  tara(); if (document.getElementById('tst') || document.querySelector('.tst-q, [data-test]') || /test\.html/.test(location.pathname)) new MutationObserver(tara).observe(document.body, { childList: true, subtree: true });
  [].forEach.call(document.querySelectorAll('a[data-hata]'), function (a) { a.href = BASE + 'iletisim.html?hata=' + encodeURIComponent(baslik()) + '&adres=' + encodeURIComponent(location.pathname.replace(/^\//, '')); });
  [].forEach.call(document.querySelectorAll('a[data-hata]'), function (a) {
    var p = a.parentNode; if (!p || p.querySelector('.hata-liste')) return;
    var s = document.createElement('span'); s.className = 'hata-liste'; s.appendChild(document.createTextNode(' Düzeltilen hatalar: '));
    var l = document.createElement('a'); l.href = BASE + 'duyurular.html?tur=hata'; l.textContent = 'Hata düzeltmeleri listesi'; s.appendChild(l); s.appendChild(document.createTextNode('.')); p.appendChild(s);
  });
  var f = document.getElementById('cform'), q = new URLSearchParams(location.search);
  if (f && q.get('hata')) {
    var s = f.querySelector('#konu'); if (s) s.value = 'Hata bildirimi';
    var m = f.querySelector('#mesaj'); if (m && !m.value) m.value = 'Yer: ' + q.get('hata') + '\nAdres: ' + location.origin + '/' + (q.get('adres') || '') + '\n\nHata ne? (yanlış cevap, yazım hatası, çizim hatası...):\n';
    var bx = document.createElement('p'); bx.className = 'hata-not'; bx.textContent = 'Hata bildirimi formu hazır: hangi soruda olduğunu ekledik, sen sadece hatayı kısaca yaz.'; f.insertBefore(bx, f.firstChild);
    if (m) m.style.minHeight = '200px';
    setTimeout(function () { if (m) { m.focus({ preventScroll: true }); m.setSelectionRange(m.value.length, m.value.length); m.scrollTop = 0; } window.scrollTo({ top: bx.getBoundingClientRect().top + scrollY - 90, behavior: 'smooth' }); }, 150);
  }
})();
/* hata-bildir:son */
