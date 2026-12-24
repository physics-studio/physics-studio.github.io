#!/usr/bin/env python3
"""Yayın klasöründeki sayfaları tek düzene getirir: ortak menü, duzen.css/js ve arama dizini."""
import html, json, os, re, sys

kok = sys.argv[1] if len(sys.argv) > 1 else '_site'
oku = lambda p: open(p, encoding='utf-8').read()

# arama dizini: ana sayfadaki konu kartlarından
dizin = []
for kart in re.findall(r'<article class="card[^"]*" data-key=.*?</article>', oku(os.path.join(kok, 'index.html')), re.S):
    ad, yol = re.search(r'<h3>(.*?)</h3>', kart, re.S), re.search(r'class="thumb" href="([^"]+)"', kart)
    if not (ad and yol):
        continue
    dal = re.search(r'<span class="kk">(.*?)</span>', kart, re.S)
    temiz = lambda m: html.unescape(re.sub(r'<[^>]+>', '', m)).strip()
    dizin.append({'ad': temiz(ad.group(1)), 'dal': temiz(dal.group(1)) if dal else '', 'url': '/' + yol.group(1).lstrip('./')})
assert dizin, 'arama dizini boş: ana sayfa kart yapısı değişmiş'
json.dump(dizin, open(os.path.join(kok, 'arama.json'), 'w', encoding='utf-8'), ensure_ascii=False)

def menu(ana):
    ogeler = [('Simülasyonlar', '/izle.html', ''),
              ('Laboratuvarlar', '#laboratuvarlar' if ana else '/#laboratuvarlar', ''),
              ('Konular', '#unite-liste' if ana else '/#konular', ' id="nav-konular"' if ana else ''),
              ('Sorular', '/sorular.html', ''), ("PDF'ler", '/pdf.html', '')]
    return ''.join('<a href="%s"%s>%s</a>' % (u, ek, ad) for ad, u, ek in ogeler)

EKLE = '<link rel="stylesheet" href="/duzen.css"><script src="/duzen.js" defer></script>'
n = 0
for klasor, _, dosyalar in os.walk(kok):
    for f in dosyalar:
        if not f.endswith('.html'):
            continue
        p = os.path.join(klasor, f)
        s = oku(p)
        yeni, k = re.subn(r'(<nav class="topnav(?: home)?"[^>]*>)(.*?)(</nav>)',
                          lambda m: m.group(1) + menu('home' in m.group(1)) + m.group(3), s, flags=re.S)
        if not k or '/duzen.js' in yeni:
            continue
        yeni = yeni.replace('</head>', EKLE + '</head>', 1)
        open(p, 'w', encoding='utf-8').write(yeni)
        n += 1
assert n, 'menülü sayfa bulunamadı'
print('düzenlenen sayfa:', n, '· arama kaydı:', len(dizin))
