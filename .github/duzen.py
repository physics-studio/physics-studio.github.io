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
# ana sayfada kartı olmayan alt simülasyonlar da aranabilsin ve sayıya katılsın
ek = 0
for ad, dal, kimlik in [('Lorenz Sistemi', 'Kaos, Olasılık ve Matematik', 'lorenz'), ('Sarkaç Dalgası', 'Dalgalar ve Optik', 'sdalga')]:
    if os.path.exists(os.path.join(kok, 'sim', kimlik + '.html')):
        dizin.append({'ad': ad, 'dal': dal, 'url': '/izle.html?konu=' + kimlik})
        ek += 1
app = os.path.join(kok, 'app.js')
js = open(app, encoding='utf-8').read()
js, k = re.subn(r'var sim = 0, vid = 0;', 'var sim = %d, vid = 0;' % ek, js)
assert k == 1, 'simülasyon sayacı bulunamadı: app.js değişmiş'
open(app, 'w', encoding='utf-8').write(js)
ana = os.path.join(kok, 'index.html')
s = open(ana, encoding='utf-8').read()
s = re.sub(r'(<p class="stats" id="stats">[^<]*?)(\d+)( simülasyon)', lambda m: m.group(1) + str(int(m.group(2)) + ek) + m.group(3), s, count=1)
open(ana, 'w', encoding='utf-8').write(s)
json.dump(dizin, open(os.path.join(kok, 'arama.json'), 'w', encoding='utf-8'), ensure_ascii=False)

# testteki gruplama: eski 9 ünite yerine ana sayfadaki 7 fizik dalı (kayıtlı ilerleme konu bazlıdır, etkilenmez)
dallar = re.findall(r'<section class="unit" data-u="(\w+)" data-name="([^"]+)">(.*?)</section>', oku(os.path.join(kok, 'index.html')), re.S)
dallar = [(k, html.unescape(ad), re.findall(r'data-key="(\w+)"', ic)) for k, ad, ic in dallar]
banka = os.path.join(kok, 'sb', 'hepsi.json')
veri = json.loads(oku(banka))
sorulu = {q['k'] for q in veri['q']}
gruplar = [{'k': k, 'n': ad, 't': [x for x in konular if x in sorulu]} for k, ad, konular in dallar]
gruplar = [g for g in gruplar if g['t']]
eksik = sorulu - {x for g in gruplar for x in g['t']}
if eksik:  # ana sayfada kartı olmayan konu varsa eski gruplama korunur
    print('::warning::duzen.py: dala eşlenemeyen soru konusu, test gruplaması değiştirilmedi: ' + ', '.join(sorted(eksik)))
else:
    veri['u'] = gruplar
    json.dump(veri, open(banka, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

TEST_METIN = [('Ünitelere göre', 'Dallara göre'), ('En az bir ünite seç.', 'En az bir dal seç.'),
              ('Ünite ya da soru türünü', 'Dal ya da soru türünü'), ('Üniteler', 'Fizik dalları'),
              ('ünite seçerek', 'fizik dalı seçerek'), ('istediğin ünitelerle', 'istediğin fizik dallarıyla')]
BULUNAMADI = '<h2>Fizik dalları</h2><div class="chips4">%s</div>' % ''.join(
    '<a href="unite/%s.html">%s</a>' % (dosya, ad) for dosya, ad in [
        ('fizik-bilimi', 'Fizik Bilimi ve Ölçme'), ('mekanik', 'Mekanik'), ('elektrik-manyetizma', 'Elektrik ve Manyetizma'), ('dalga-optik', 'Dalgalar ve Optik'),
        ('isi-madde', 'Isı ve Maddenin Halleri'), ('modern-kuantum', 'Modern Fizik ve Kuantum'),
        ('astrofizik', 'Astrofizik'), ('kaos-matematik', 'Kaos, Olasılık ve Matematik')])

def test_metni(s):
    for eski, yeni in TEST_METIN:
        s = s.replace(eski, yeni)
    return s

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

# MathJax tembel yükleme: formül metni önce gizlenir, MathJax açılışta değil; formül görünür olunca ya da sahne çizildikten sonra boşta yüklenir
MJ_ETIKET = re.compile(r'<script id="MathJax-script"[^>]*src="/mathjax/tex-chtml\.js"[^>]*></script>')
MJ_YUKLE = ("<script>(function(){var Y=0,T=0,IO=null,RE=/\\$[^$\\n]+\\$|\\\\\\([\\s\\S]+?\\\\\\)|\\\\\\[[\\s\\S]+?\\\\\\]/,"
 "ST=document.createElement('style');ST.textContent='.ps-mj-b{visibility:hidden}html.ps-mj-h .ps-mj-b:not(.ps-mj-d){visibility:visible}';document.head.appendChild(ST);"
 "function hazir(){document.documentElement.classList.add('ps-mj-h')}"
 "function bos(f,t){if(window.requestIdleCallback)requestIdleCallback(f,{timeout:t||2500});else setTimeout(f,300)}"
 "function yukle(){if(Y)return;Y=1;var s=document.createElement('script');s.id='MathJax-script';s.async=true;s.src='/mathjax/tex-chtml.js';"
 "s.onload=function(){var M=window.MathJax;(M&&M.startup&&M.startup.promise?M.startup.promise:Promise.resolve()).then(hazir,hazir)};"
 "s.onerror=hazir;document.head.appendChild(s);setTimeout(hazir,12000)}"
 "function iste(){if(!Y&&!T){T=setTimeout(function(){bos(yukle)},1500)}}"
 "function sar(k,d){var w=document.createTreeWalker(k||document.body,NodeFilter.SHOW_TEXT,{acceptNode:function(n){var p=n.parentNode;return !p||/^(SCRIPT|STYLE|TEXTAREA|PRE|NOSCRIPT)$/.test(p.nodeName)||!RE.test(n.nodeValue)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}}),a=[],n;"
 "while(n=w.nextNode())a.push(n);a.forEach(function(t){var s=t.nodeValue,re=new RegExp(RE.source,'g'),f=document.createDocumentFragment(),i=0,m;"
 "while(m=re.exec(s)){if(m.index>i)f.appendChild(document.createTextNode(s.slice(i,m.index)));var sp=document.createElement('span');sp.className='ps-mj-b'+(d?' ps-mj-d':'');sp.textContent=m[0];f.appendChild(sp);if(IO)IO.observe(sp);i=m.index+m[0].length}"
 "if(i<s.length)f.appendChild(document.createTextNode(s.slice(i)));t.parentNode.replaceChild(f,t)});return a.length}"
 "function ac(k){(k||document).querySelectorAll('.ps-mj-d').forEach(function(x){x.classList.remove('ps-mj-d')})}"
 "if(window.IntersectionObserver)IO=new IntersectionObserver(function(e){for(var i=0;i<e.length;i++)if(e[i].isIntersecting){yukle();IO.disconnect();break}});"
 "window.__psMJ={sar:sar,iste:iste,yukle:yukle,ac:ac};"
 "function basla(){if(sar(document.body)){iste()}}"
 "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',basla);else basla()})();</script>")

# marka: başlıktaki, ana sayfadaki ve alt bilgideki eski logo/ad yayında değiştirilir (meta, JSON-LD'ye dokunulmaz; sekme başlığı sekme_basligi ile)
AD = 'Physics Studio Interactive'
YAZI = ('<span class="psm-y" aria-hidden="true"><span class="psm-a"><b>P</b>hysics <b>S</b>tudio</span>'
        ' <span class="psm-i"><i>I</i>NTERACTIVE</span></span>')

def marka(yol, s):
    on = '/img/isaret.svg'
    s = re.sub(r'<a class="(brand|ed-brand)" href="([^"]*)"><img [^>]*><span>Physics(?:\.| )Studio(?: Interactive)?</span></a>',
               lambda m: '<a class="%s psm" href="%s" aria-label="%s"><img src="%s" alt="" width="34" height="34">%s</a>'
               % (m.group(1), m.group(2), AD, on, YAZI), s)
    alt = '<div class="psm psm-alt" role="img" aria-label="%s"><img src="%s" alt="">%s</div>' % (AD, on, YAZI)
    s = re.sub(r'(<footer\b[^>]*>\s*<div class="p?wrap">)', lambda m: m.group(1) + alt, s)
    # alt menü: Kapsam ve Erişilebilirlik bağlantıları (mevcut bağlantıların göreli önekiyle)
    s = re.sub(r'(<nav class="flinks"[^>]*>.*?<a href="((?:\.\./)*)gizlilik\.html">[^<]*</a>)(?!<a href="[^"]*kapsam\.html)',
               lambda m: m.group(1) + '<a href="%skapsam.html">Kapsam</a><a href="%serisilebilirlik.html">Erişilebilirlik</a>' % (m.group(2), m.group(2)), s, flags=re.S)
    s = re.sub(r'(<p class="fline">© )Physics\.Studio', lambda m: m.group(1) + AD, s)
    if yol == 'index.html':
        s, k = re.subn(r'<h1><img class="logo"[^>]*></h1>',
                       '<h1><span class="psm psm-kahraman" role="img" aria-label="%s"><img src="%s" alt="" width="132" height="132">%s</span></h1>'
                       % (AD, on, YAZI), s)
        if not k:
            uyar('ana sayfa logosu bulunamadı')
    if yol == 'hakkinda.html':
        s = re.sub(r'<main\b.*?</main>', lambda m: m.group(0).replace('Physics.Studio', AD), s, flags=re.S)
    return s

def sekme_basligi(s):
    """Yalnız sekme başlığı: <title> ve izle.html'in kurduğu document.title (meta, og, canonical, JSON-LD değişmez)."""
    s = re.sub(r'<title>[^<]*</title>', lambda m: m.group(0).replace('Physics.Studio', AD), s, count=1)
    return re.sub(r"(document\.title=[^;\n]*?)Physics\.Studio", lambda m: m.group(1) + AD, s)

def sayfa(yol, s):
    s = sekme_basligi(s.replace(CDN, YEREL))
    s = MJ_ETIKET.sub(lambda m: MJ_YUKLE, s, count=1)
    if yol == 'index.html':
        s = ana_sayfa(s)
    if yol == 'test.html':
        s = test_metni(s)
    if yol == '404.html':
        s = re.sub(r'<h2>Üniteler</h2><div class="chips4">.*?</div>', lambda m: BULUNAMADI, s, count=1, flags=re.S)
    # koyu tema: kendi koyu görünümü olan simülasyonlar (HTML analiz bölümlü olanlar) dışındakiler
    if (yol.startswith('sim/') and 'class="analysis"' not in s) or yol.endswith('-laboratuvari.html'):
        s = s.replace('</head>', '<script src="/koyu-sim.js"></script></head>', 1)
    if yol.startswith('sim/'):
        s = re.sub(r'(<head[^>]*>)', lambda m: m.group(1) + '<script src="/sim-bosta.js"></script>', s, count=1)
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kapsam
kapsam.uret(kok)  # kapsam.html tablosu gerçek dosyalardan üretilir
import songuncelleme
SON = songuncelleme.hesapla(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # konu metni son değişiklik tarihleri (git geçmişinden)
if SON is None:
    print('UYARI: git geçmişi tam değil; "son güncelleme" satırı eklenmedi')
AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']


def son_guncelleme(yol, s):
    """Konu sayfasının sonuna, gerçek değişiklik tarihini yazar (elle girilmez, her yayında hesaplanır)."""
    m = re.match(r'konu/([^/]+)\.html$', yol)
    if not (SON and m and m.group(1) in SON) or 'class="son-gun"' in s:
        return s
    y, a, g = SON[m.group(1)].split('-')
    yazi = '%d %s %s' % (int(g), AYLAR[int(a) - 1], y)
    return s.replace('</main>', '<p class="son-gun">Konu metni son güncellendi: <time datetime="%s">%s</time></p></main>' % (SON[m.group(1)], yazi), 1)

EKLE = '<link rel="stylesheet" href="/duzen.css"><script src="/duzen.js" defer></script>'
n = 0
for klasor, _, dosyalar in os.walk(kok):
    for f in dosyalar:
        if f.endswith('.js') and klasor == kok:
            p = os.path.join(klasor, f)
            s = oku(p)
            d = s.replace(CDN, YEREL)
            if f == 'test.js':
                d = test_metni(d)
            if d != s:
                open(p, 'w', encoding='utf-8').write(d)
        if not f.endswith('.html'):
            continue
        p = os.path.join(klasor, f)
        s = oku(p)
        yol = os.path.relpath(p, kok).replace(os.sep, '/')
        donusmus = son_guncelleme(yol, marka(yol, sayfa(yol, s)))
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
