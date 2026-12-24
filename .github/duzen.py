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

def uyar(m):
    print('::warning::duzen.py: ' + m)

def ana_sayfa(s):
    """Duyuru kaydırıcısı laboratuvarların altına iner, yerine hızlı başlangıç gelir; laboratuvar dal adları konularla eşitlenir."""
    # kaydırıcı hemen ardındaki kurulum betiğiyle birlikte taşınır
    m = re.search(r'<section class="hs" id="hs".*?</section>\s*<script>\(function\(\)\{var r=document\.getElementById\("hs"\).*?</script>', s, re.S)
    son = re.search(r'(<section class="ed-labs" id="laboratuvarlar".*?</section>)', s, re.S)
    if m and son:
        populer = [('grafik', 'Hareket Grafikleri'), ('newton', "Newton'un İkinci Yasası"), ('serbest', 'Serbest Düşme'),
                   ('devre', 'Elektrik Devreleri'), ('doppler', 'Doppler Olayı'), ('bhh', 'Basit Harmonik Hareket')]
        hizli = ('<div class="hizli"><h2>Hemen dene</h2><a class="pbtn" href="izle.html">Simülasyona başla</a><div>'
                 + ''.join('<a href="izle.html?konu=%s">%s</a>' % (k, html.escape(a, False)) for k, a in populer) + '</div></div>')
        s = s.replace(m.group(0), hizli, 1).replace(son.group(1), son.group(1) + m.group(0), 1)
    else:
        uyar('ana sayfada kaydırıcı ya da laboratuvar bölümü bulunamadı')
    for eski, yeni in [('Dalga ve Optik', 'Dalgalar ve Optik'), ('Isı ve Akışkanlar', 'Isı ve Maddenin Halleri'),
                       ('Modern Fizik', 'Modern Fizik ve Kuantum'), ('Uzay ve Astronomi', 'Astrofizik')]:
        s = s.replace('<h3 class="lab-dal">%s</h3>' % eski, '<h3 class="lab-dal">%s</h3>' % yeni)
    return s

CDN, YEREL = 'https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js', '/mathjax/tex-chtml.js'

def sayfa(yol, s):
    s = s.replace(CDN, YEREL)
    s = s.replace('Tema seçimin, test ilerlemen ve bu çerez tercihin.',
                  'Tema seçimin, test ilerlemen, favorilerin, son baktığın sayfalar ve bu çerez tercihin.')
    if yol == 'index.html':
        s = ana_sayfa(s)
    if yol.startswith('konu/'):
        s = re.sub(r'<h1>([^<(]+?) \(([^<]+)\)(\s*)(?=<)', r'<h1>\1 <small class="alt-baslik">\2</small>\3', s, count=1)
    if yol.startswith('unite/'):
        # açıklama paragrafları kartların altına
        m = re.search(r'(</style>)((?:<p>.*?</p>\s*)+)(<div class="ugrid2">.*</article>\s*</div>)', s, re.S)
        if m:
            s = s[:m.start()] + m.group(1) + m.group(3) + m.group(2) + s[m.end():]
        elif 'class="ugrid2"' in s:
            uyar(yol + ': açıklama taşınamadı')
    return s

EKLE = '<link rel="stylesheet" href="/duzen.css"><script src="/duzen.js" defer></script>'
n = 0
for klasor, _, dosyalar in os.walk(kok):
    for f in dosyalar:
        if f.endswith('.js') and klasor == kok:
            p = os.path.join(klasor, f)
            s = oku(p)
            if CDN in s:
                open(p, 'w', encoding='utf-8').write(s.replace(CDN, YEREL))
        if not f.endswith('.html'):
            continue
        p = os.path.join(klasor, f)
        s = oku(p)
        yol = os.path.relpath(p, kok).replace(os.sep, '/')
        donusmus = sayfa(yol, s)
        yeni, k = re.subn(r'(<nav class="topnav(?: home)?"[^>]*>)(.*?)(</nav>)',
                          lambda m: m.group(1) + menu('home' in m.group(1)) + m.group(3), donusmus, flags=re.S)
        if k and '/duzen.js' not in yeni:
            yeni = yeni.replace('</head>', EKLE + '</head>', 1)
            n += 1
        if yeni == s:
            continue
        open(p, 'w', encoding='utf-8').write(yeni)
assert n, 'menülü sayfa bulunamadı'
print('düzenlenen sayfa:', n, '· arama kaydı:', len(dizin))
