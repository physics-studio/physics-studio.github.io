#!/usr/bin/env python3
"""Kapsam tablosu: yayın klasöründeki gerçek dosya ve bağlantılardan üretilir (elle yazılmaz).
kapsam.html içindeki <!--KAPSAM_OZET--> ve <!--KAPSAM_TABLO--> işaretleri doldurulur."""
import html, os, re

def oku(p):
    return open(p, encoding='utf-8').read()

def temiz(m):
    return html.unescape(re.sub(r'<[^>]+>', '', m)).strip()

def uret(kok):
    yol = os.path.join(kok, 'kapsam.html')
    if not os.path.exists(yol):
        return
    ana = oku(os.path.join(kok, 'index.html'))
    pdfsayfa = oku(os.path.join(kok, 'pdf.html')) if os.path.exists(os.path.join(kok, 'pdf.html')) else ''
    var = lambda *p: os.path.exists(os.path.join(kok, *p))
    dallar = re.findall(r'<section class="unit" data-u="(\w+)" data-name="([^"]+)">(.*?)</section>', ana, re.S)
    assert dallar, 'kapsam: ana sayfada dal bulunamadı'
    satirlar, toplam = [], dict(konu=0, sim=0, yalniz_lab=0, sorular=0, pdf=0, cevap=0, cevap_pdf_yok=0)
    bolumler = []
    for dal, ad, ic in dallar:
        ad = html.unescape(ad)
        kartlar = re.findall(r'<article class="card[^"]*" data-key="(\w+)">(.*?)</article>', ic, re.S)
        sat, ds = [], dict(konu=len(kartlar), sim=0, lab=0, sor=0, pdf=0, cev=0)
        for k, kart in kartlar:
            konuad = temiz(re.search(r'<h3>(.*?)</h3>', kart, re.S).group(1))
            konu_dosya = 'konu/%s.html' % k
            assert var(konu_dosya), 'kapsam: konu sayfası yok: ' + k
            kt = oku(os.path.join(kok, konu_dosya))
            sim = ('izle.html?konu=%s' % k) in kart and var('sim', k + '.html')
            lab = re.search(r'href="(?:\.\./)?([a-z0-9-]+-laboratuvari\.html(?:#[\w-]+)?)"', kt)
            soru = var('sorular', k + '.html') and 'data-soru-yok' not in oku(os.path.join(kok, 'sorular', k + '.html'))  # "bu konuda şu an soru yok" sayfası soru sayfası sayılmaz
            pdf = var('konupdf', k + '.pdf') and ('konupdf/%s.pdf' % k) in (pdfsayfa + kt)
            cevap = var('konupdf', k + '-cevap.pdf') and ('konupdf/%s-cevap.pdf' % k) in (pdfsayfa + kt)
            if cevap and not pdf:
                toplam['cevap_pdf_yok'] += 1
            hucre = []
            def ok(etiket, metin, href):
                return '<td data-label="%s"><a class="kt-var" href="%s"><span class="kt-i" aria-hidden="true">✓</span>%s</a></td>' % (etiket, href, metin)
            def yok(etiket):
                return '<td data-label="%s"><span class="kt-yok"><span class="kt-i" aria-hidden="true">–</span>Yok</span></td>' % etiket
            hucre.append(ok('Konu özeti', 'Var', konu_dosya))
            if sim or lab:
                parca = []
                if sim:
                    parca.append('<a class="kt-var" href="izle.html?konu=%s">Simülasyon</a>' % k)
                if lab:
                    parca.append('<a class="kt-var" href="%s">Laboratuvar</a>' % lab.group(1))
                hucre.append('<td data-label="Simülasyon / laboratuvar"><span class="kt-d"><span class="kt-i" aria-hidden="true">✓</span>%s</span></td>' % ' · '.join(parca))
            else:
                hucre.append(yok('Simülasyon / laboratuvar'))
            hucre.append(ok('Soru sayfası', 'Var', 'sorular/%s.html' % k) if soru else yok('Soru sayfası'))
            hucre.append(ok('Konu PDF\'i', 'Var', 'konupdf/%s.pdf' % k) if pdf else yok('Konu PDF\'i'))
            hucre.append(ok('Cevap anahtarı', 'Var', 'konupdf/%s-cevap.pdf' % k) if cevap else yok('Cevap anahtarı'))
            sat.append('<tr><th scope="row"><a href="%s">%s</a></th>%s</tr>' % (konu_dosya, html.escape(konuad), ''.join(hucre)))
            ds['sim'] += bool(sim); ds['lab'] += bool(lab and not sim); ds['sor'] += soru; ds['pdf'] += pdf; ds['cev'] += cevap
        for a, b in (('konu', 'konu'), ('sim', 'sim'), ('yalniz_lab', 'lab'), ('sorular', 'sor'), ('pdf', 'pdf'), ('cevap', 'cev')):
            toplam[a] += ds[b]
        bolumler.append((dal, ad, ds, sat))
    n = toplam['konu']
    simli = toplam['sim'] + toplam['yalniz_lab']
    # ana sayfa ve sorular sayfasıyla karşılaştırma (sayılar tutmuyorsa nedeni sayfada yazılır)
    notlar = []
    st = re.search(r'id="stats">(\d+) konu · (\d+) simülasyon', ana)
    if st:
        hk, hs = int(st.group(1)), int(st.group(2))
        notlar.append('Ana sayfada %d konu yazıyor; bu tabloda da %d konu var%s.' % (hk, n, '' if hk == n else ' (fark: %d)' % (hk - n)))
        ek = hs - toplam['sim']
        notlar.append('Ana sayfada %d simülasyon yazıyor. Bunun %d tanesi simülasyon bağlantısı olan konu kartıdır%s. Bu tablo konu başına sayar ve laboratuvar bağlantısı olup ayrı simülasyon bağlantısı olmayan %d konuyu da "simülasyon / laboratuvar var" diye işaretler; bu yüzden iki sayı aynı şeyi saymaz.'
                     % (hs, toplam['sim'], (', kalan %d tanesi kartı olmayan alt simülasyondur' % ek) if ek > 0 else '', toplam['yalniz_lab']))
    sq = re.search(r'qintro">(\d+) konuda toplam (?:<b>)?(\d+) soru', oku(os.path.join(kok, 'sorular.html')))
    if sq:
        qk = int(sq.group(1))
        notlar.append('Sorular sayfasında %d konuda %s soru yazıyor; tabloda soru sayfası olan konu sayısı %d%s'
                      % (qk, sq.group(2), toplam['sorular'], '; kalan %d konunun soru sayfası yok.' % (n - toplam['sorular']) if toplam['sorular'] != n else '.'))
    ozet = ('<ul class="kt-sayi"><li><b>%d</b> konu</li><li><b>%d</b> konuda simülasyon ya da laboratuvar (%d simülasyon, %d yalnız laboratuvar)</li>'
            '<li><b>%d</b> konuda soru sayfası</li><li><b>%d</b> konuda PDF</li><li><b>%d</b> konuda cevap anahtarı</li></ul>'
            % (n, simli, toplam['sim'], toplam['yalniz_lab'], toplam['sorular'], toplam['pdf'], toplam['cevap']))
    ozet += '<ul class="kt-not">%s</ul>' % ''.join('<li>%s</li>' % html.escape(x) for x in notlar)
    ozet += '<nav class="kt-dal" aria-label="Fizik dalları"><ul>%s</ul></nav>' % ''.join(
        '<li><a href="#dal-%s">%s <span>(%d)</span></a></li>' % (d, html.escape(a), s['konu']) for d, a, s, _ in bolumler)
    tablo = ''
    for d, a, s, sat in bolumler:
        tablo += ('<section class="kt-bolum" aria-labelledby="dal-%s"><h2 id="dal-%s">%s <span>%d konu</span></h2>'
                  '<p class="kt-alt">Simülasyon veya laboratuvar: %d · Soru sayfası: %d · PDF: %d · Cevap anahtarı: %d</p>'
                  '<div class="kt-kap"><table class="kt"><caption class="sr-only">%s: konu başına içerik var mı, yok mu</caption>'
                  '<thead><tr><th scope="col">Konu</th><th scope="col">Konu özeti</th><th scope="col">Simülasyon / laboratuvar</th><th scope="col">Soru sayfası</th>'
                  '<th scope="col">Konu PDF\'i</th><th scope="col">Cevap anahtarı</th></tr></thead><tbody>%s</tbody></table></div></section>'
                  % (d, d, html.escape(a), s['konu'], s['sim'] + s['lab'], s['sor'], s['pdf'], s['cev'], html.escape(a), ''.join(sat)))
    s = oku(yol)
    assert '<!--KAPSAM_OZET-->' in s and '<!--KAPSAM_TABLO-->' in s, 'kapsam: işaretler yok'
    s = s.replace('<!--KAPSAM_OZET-->', ozet).replace('<!--KAPSAM_TABLO-->', tablo)
    open(yol, 'w', encoding='utf-8').write(s)
    print('kapsam tablosu:', n, 'konu,', simli, 'sim/lab,', toplam['sorular'], 'soru,', toplam['pdf'], 'pdf,', toplam['cevap'], 'cevap')
    if toplam['cevap_pdf_yok']:
        print('::warning::kapsam: PDF bağlantısı olmayıp cevap anahtarı olan konu:', toplam['cevap_pdf_yok'])
