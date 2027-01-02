# -*- coding: utf-8 -*-
import json, math, re, html
SITE='/home/claude/physics-studio.github.io/site/'
O=json.load(open('/home/claude/bd/a2/olcum.json',encoding='utf-8'))
def tr(n,d=1):
    s=('%.*f'%(d,0.0 if abs(n)<0.5*10**(-d) else n)).replace('.',',')
    return s.replace('-','−')
E=html.escape
def sub(t):
    return re.sub(r'\bv_([AB])\b',r'v<sub>\1</sub>',t)
def düz(t):
    return re.sub(r'\bv_([AB])\b',r'v \1',t)
BOL={'serbest':(2,5,2,3),'yatay':(2,5,2,3),'egik':(2,6,3,4),'limit':(2,8,3,5),'ivmeli':(2,5,2,3),'bagil':(2,5,2,3)}

src=open(SITE+'erisilebilirlik.html',encoding='utf-8').read()
HEAD_END=src.index('<main')
PRE=src[:HEAD_END]
POST=src[src.index('</main>')+len('</main>'):]
# ortak üst kısım: title/meta/canonical/og alanlarını sayfaya göre değiştir, sayfa stilini çıkar
def ust(baslik,aciklama,dosya,css):
    p=PRE[:PRE.index('</head>')]
    p=re.sub(r'<title>.*?</title>','<title>%s · Physics Studio Interactive</title>'%E(baslik),p,flags=re.S)
    p=re.sub(r'(<meta name="description" content=")[^"]*(")',lambda m:m.group(1)+E(aciklama)+m.group(2),p)
    p=p.replace('https://physicsstudio.com.tr/erisilebilirlik.html','https://physicsstudio.com.tr/'+dosya)
    p=re.sub(r'(<meta property="og:title" content=")[^"]*(")',lambda m:m.group(1)+E(baslik)+' · Physics Studio Interactive'+m.group(2),p)
    p=re.sub(r'(<meta property="og:description" content=")[^"]*(")',lambda m:m.group(1)+E(aciklama)+m.group(2),p)
    p=re.sub(r'<style id="sayfa-css">.*?</style>','<style id="sayfa-css">'+css+'</style>',p,flags=re.S)
    return p

CSS='''.sr-only{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.arac{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 18px}
.arac .dgm,.arac a.dgm,.secim button{font:inherit;font-size:15px;min-height:44px;padding:8px 14px;border:1.5px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
.arac .ana{background:var(--accent);color:var(--onaccent);border-color:var(--accent);font-weight:700}
.secim{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 16px}.secim button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.arac .dgm:focus-visible,.secim button:focus-visible,.foy input:focus-visible,.foy textarea:focus-visible{outline:3px solid #8fb2f0;outline-offset:2px}
.kutu{border:1px solid var(--line);border-radius:12px;padding:12px 16px;background:var(--card);margin:0 0 18px}.kutu p{margin:.4em 0}
.tw{overflow-x:auto;margin:8px 0 14px}.tw table{border-collapse:separate;border-spacing:0;width:100%;font-variant-numeric:tabular-nums;font-size:14.5px;border-top:1px solid var(--line);border-left:1px solid var(--line)}
.tw th,.tw td{border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}.tw th{background:var(--card);font-weight:700}
.tw td.s{text-align:right;white-space:nowrap}
.tw th.kos,.tw td.kos{position:sticky;left:0;z-index:2;background:var(--card);min-width:96px;white-space:nowrap;box-shadow:2px 0 0 rgba(0,0,0,.08)}.tw td.kos{font-weight:600}
.foy input[type=text],.foy textarea{font:inherit;font-size:15px;width:100%;box-sizing:border-box;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink)}
.foy textarea{min-height:64px;resize:vertical;display:block}
.foy td input{min-width:84px}.kimlik{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;margin:0 0 18px}.kimlik label{display:block;font-size:14px;color:var(--mute);margin-bottom:2px}
.deney h2{margin-top:6px}.deney .soru{margin:12px 0 4px;font-weight:600}
.ipucu{font-size:14px;color:var(--mute)}
@page{size:A4;margin:10mm 12mm}
@media print{
 html,html body,html body.ed,html body.page,html body.ed.page,main,main *{background:#fff!important;background-color:#fff!important;background-image:none!important;box-shadow:none!important;text-shadow:none!important}
 body::before,body::after,html::before,html::after{display:none!important;content:none!important}
 body>*:not(main){display:none!important}
 main,main.pwrap,main.prose{max-width:none!important;width:auto!important;padding:0!important;margin:0!important;border:0!important;color:#000!important;font-size:10.5pt!important;line-height:1.28!important}
 .arac,.secim,.crumbs,.noprint,.lede,.bag{display:none!important}
 main h1{font-size:14pt!important;margin:0 0 4pt!important;line-height:1.2!important}
 main h2{font-size:13pt!important;margin:0 0 3pt!important}main h3{font-size:11pt!important;margin:5pt 0 2pt!important}
 main p,main li,main label{font-size:10.5pt!important;margin-top:0!important;margin-bottom:2pt!important}
 main ol,main ul{margin:1pt 0 3pt!important;padding-left:15pt!important}main li{margin-bottom:1pt!important}
 main .ipucu{font-size:10pt!important;color:#000!important}
 .kimlik{display:grid!important;grid-template-columns:2fr 1fr 1fr;gap:8pt;margin:0 0 4pt!important}.kimlik label{font-size:10pt!important;color:#000!important;margin:0}
 .deney h2{margin-top:0!important}.deney .soru{margin:4pt 0 1pt!important;font-weight:600}
 .foy .deney.sonraki{break-before:page}
 main>section.deney{break-inside:avoid}
 .tw{overflow:visible!important;margin:2pt 0 4pt!important}.tw table{font-size:10pt!important;border-color:#000!important}.tw th,.tw td{border-color:#000!important;padding:2pt 4pt!important}
 .tw th.kos,.tw td.kos{position:static!important;min-width:0!important}
 .foy td input{min-width:0!important}
 .foy input[type=text],.foy textarea{font-size:10.5pt!important;border:0!important;border-bottom:1px solid #000!important;border-radius:0!important;color:#000!important;padding:1pt 2pt!important;resize:none!important;min-height:0!important;outline:0!important;-webkit-appearance:none!important;appearance:none!important;overflow:hidden!important}
 .foy td input{height:13pt}
 .foy .deney:not([hidden]){display:flex!important;flex-direction:column;min-height:250mm}
 .foy .deney:not(.sonraki):not([hidden]){min-height:222mm}
 .foy .deney>*{flex:none}
 .foy .deney textarea{flex:1 1 0!important;height:auto!important;min-height:17mm!important;border:1px solid #000!important;border-radius:2pt!important;margin-bottom:3pt!important}
 .kutu{border-color:#000;background:#fff}
 a{color:#000!important;text-decoration:none!important}
 tr,.kutu{break-inside:avoid}
}'''

# ---------------- deney tanımları (föy) ----------------
def kos(*a): return list(a)
D=[
 dict(id='serbest',ad='Serbest düşme',sure='12 dk',
  amac='Düşme süresinin yüksekliğe nasıl bağlı olduğunu ve hava direnci yokken çarpma hızının g·t kadar olduğunu ölçmek.',
  grup='Düşey hareket',konu='Serbest Düşme',
  adim=['Laboratuvarı aç, <strong>Düşey hareket</strong> sekmesinden <strong>Serbest Düşme</strong>’yi seç.',
        '<strong>Araçlar</strong> sekmesinde “Hava direnci” basılı olmasın. <strong>Ayarlar</strong> sekmesinde İlk düşey hız = 0 m/s ve Yer çekimi g = 10 m/s² olsun.',
        'Yüksekliği tablodaki değere getir (kaydırıcıyla ya da sahnede topu yukarı aşağı sürükleyerek). Önce tahminini yaz.',
        '<strong>▶ At</strong>’a bas. Top yere değince sahnenin sol üstündeki okumadan <em>t</em> ve <em>v</em> değerlerini oku.'],
  kosulbas=['h'],kosullar=[['20 m'],['45 m'],['80 m']],
  girdi=['Tahmin: düşme süresi (s)','Ölçülen süre t (s)','Ölçülen çarpma hızı v (m/s)','Hesap: t = √(2h/g) (s)','Hesap: v = g·t (m/s)'],
  yorum=['Yükseklik 20 m’den 80 m’ye çıkınca (4 katı) düşme süresi kaç katına çıktı? Formülle açıkla.',
         'Hava direnci yokken düşme süresi kütleye bağlı mıdır? Formülde kütle var mı? Yorumunu yaz.']),
 dict(id='yatay',ad='Yatay atış',sure='12 dk',
  amac='Yatay atışta düşme süresinin yalnız yüksekliğe, menzilin ise hem yüksekliğe hem ilk hıza bağlı olduğunu göstermek.',
  grup='Atışlar',konu='Yatay Atış',
  adim=['<strong>Atışlar</strong> sekmesinden <strong>Yatay Atış</strong>’ı seç. “Hava direnci” basılı olmasın, g = 10 m/s² olsun.',
        '<strong>Ayarlar</strong> sekmesinde Yükseklik h ve İlk hız v₀ kaydırıcılarını tablodaki değere getir. Önce tahminini yaz.',
        '<strong>▶ At</strong>’a bas. Top yere değince okumadan <em>t</em> ve <em>x</em> (menzil) değerlerini oku.',
        'İstersen <strong>Grafikler</strong> sekmesinde yatay ve düşey hız grafiklerine bak.'],
  kosulbas=['h','v₀'],kosullar=[['45 m','10 m/s'],['45 m','20 m/s'],['20 m','15 m/s'],['80 m','15 m/s']],
  girdi=['Tahmin: menzil (m)','Ölçülen süre t (s)','Ölçülen menzil x (m)','Hesap: t = √(2h/g) (s)','Hesap: x = v₀·t (m)'],
  yorum=['1. ve 2. satırı karşılaştır: h aynıyken v₀ iki katına çıkınca süre değişti mi? Menzil nasıl değişti?',
         '3. ve 4. satırı karşılaştır: v₀ aynıyken h 20 m’den 80 m’ye çıkınca süre ve menzil kaç katına çıktı?']),
 dict(id='egik',ad='Eğik atış',sure='15 dk',
  amac='Aynı ilk hızla atılan cismin menzilinin, uçuş süresinin ve en yüksek noktasının atış açısına bağlılığını incelemek.',
  grup='Atışlar',konu='Eğik Atış',
  adim=['<strong>Atışlar</strong> sekmesinden <strong>Eğik Atış</strong>’ı seç. “Hava direnci” basılı olmasın.',
        '<strong>Ayarlar</strong> sekmesinde Yükseklik h = 0 m, İlk hız v₀ = 20 m/s ve g = 10 m/s² yap. Atış açısı α’yı tablodaki değerlere sırayla getir. Her atıştan önce tahminini yaz.',
        '<strong>▶ At</strong>’a bas. Okumadan <em>t</em> ve <em>x</em> (menzil) değerlerini oku.',
        'En yüksek nokta için <strong>Atışlarım</strong> sekmesindeki tabloda “En yüksek (m)” sütununa bak (tablo son 5 atışı gösterir).'],
  kosulbas=['α'],kosullar=[['30°'],['45°'],['60°'],['75°']],
  girdi=['Tahmin: menzil (m)','Ölçülen süre t (s)','Ölçülen menzil R (m)','Ölçülen en yüksek H (m)','Hesap: R = v₀²·sin2α / g (m)','Hesap: H = (v₀·sinα)² / 2g (m)'],
  yorum=['30° ve 60° atışlarının menzillerini karşılaştır. Neden aynı çıktı? Aynı menzili veren başka bir açı çifti söyle.',
         'Hangi açıda menzil en büyük çıktı? Açı büyüdükçe uçuş süresi ve en yüksek nokta nasıl değişti?']),
 dict(id='limit',ad='Limit hız (paraşüt)',sure='18 dk',
  amac='Hava direncinin olduğu bir düşüşte hızın neden sabitlendiğini ve paraşüt alanı ile kütlenin iniş hızını nasıl değiştirdiğini ölçmek.',
  grup='Düşey hareket',konu='Limit Hız',
  adim=['<strong>Düşey hareket</strong> sekmesinden <strong>Limit Hız</strong>’ı seç.',
        '<strong>Ayarlar</strong> sekmesinde Atlama yüksekliği = 1000 m ve g = 9,8 m/s² olsun; Paraşütçünün kütlesini ve Paraşüt alanını tablodaki değere getir. Önce tahminini yaz.',
        '<strong>▶ At</strong>’a bas. Okumadaki hız yaklaşık 2–3 saniye sonra sabitlenir; o sırada okumadaki “limit hız” değerini <em>Ölçülen paraşütsüz limit hız</em> sütununa yaz, sonra <strong>Paraşütü aç</strong>’a bas.',
        'Paraşütlü iniş bitince okumadaki <em>v</em> değerini yere iniş hızı olarak yaz (iniş yarım dakikadan kısa sürer; benzetim 5 kat hızlı oynar).'],
  kosulbas=['M','A'],kosullar=[['80 kg','25 m²'],['80 kg','15 m²'],['80 kg','35 m²'],['60 kg','25 m²']],
  girdi=['Tahmin: yere iniş hızı (m/s)','Ölçülen paraşütsüz limit hız (m/s)','Ölçülen yere iniş hızı (m/s)','Hesap: v = √(2·M·g / (ρ·C·A)) (m/s)'],
  not_='Hesapta modelin değerlerini kullan: hava yoğunluğu ρ = 1,2 kg/m³, paraşütle C = 1,3 (laboratuvarın <strong>Formüller</strong> sekmesinde yazar). Bunlar yaklaşık model değerleridir.',
  yorum=['Alan 25 m²’den 15 m²’ye inince iniş hızı kaç katına çıktı? √(25/15) ≈ 1,29 ile karşılaştır.',
         'Limit hıza ulaşmış paraşütçüye etki eden mg ile hava direnci kuvvetini karşılaştır. Bileşke kuvvet ne olur? Hız neden artık değişmiyor?']),
 dict(id='ivmeli',ad='Sabit ivmeli hareket',sure='12 dk',
  amac='Sabit ivmeli harekette yer değiştirme ve hızın zamanla nasıl değiştiğini ölçmek; hız–zaman grafiğinin altındaki alanı yer değiştirmeyle karşılaştırmak.',
  grup='Doğrusal hareket',konu='Sabit İvmeli',
  adim=['<strong>Doğrusal hareket</strong> sekmesinden <strong>Sabit İvmeli</strong>’yi seç.',
        '<strong>Ayarlar</strong> sekmesinde İlk hız v₀, İvme a ve Süre t kaydırıcılarını tablodaki değerlere getir. Önce tahminini yaz.',
        '<strong>▶ Başlat</strong>’a bas. Süre bitince okumadan <em>v</em> ve <em>Δx</em> değerlerini oku.',
        '1. satırda <strong>Grafikler</strong> sekmesindeki hız–zaman grafiğine bak.'],
  kosulbas=['v₀','a','t'],kosullar=[['5 m/s','2 m/s²','6 s'],['0 m/s','3 m/s²','4 s'],['10 m/s','−2 m/s²','5 s'],['10 m/s','−2 m/s²','8 s']],
  girdi=['Tahmin: yer değiştirme Δx (m)','Ölçülen Δx (m)','Ölçülen son hız v (m/s)','Hesap: Δx = v₀·t + ½·a·t² (m)','Hesap: v = v₀ + a·t (m/s)'],
  yorum=['1. satırda hız–zaman grafiğinin altında kalan alanı (yamuk) hesapla. Δx ile karşılaştır.',
         '4. satırda son hız negatif çıktı. Araç ne yaptı? Yer değiştirme ile alınan yol neden farklıdır? Alınan yolu hesapla.']),
 dict(id='bagil',ad='Bağıl hareket',sure='12 dk',
  amac='B aracının A aracına göre hızını ve A’nın B’yi ne zaman yakalayacağını ölçmek.',
  grup='Doğrusal hareket',konu='Bağıl Hareket',
  adim=['<strong>Doğrusal hareket</strong> sekmesinden <strong>Bağıl Hareket</strong>’i seç; “Yerden bak” seçili olsun.',
        '<strong>Ayarlar</strong> sekmesinde A aracının hızı v_A, B aracının hızı v_B ve başlangıçtaki uzaklık d değerlerini tablodaki değere getir. Önce tahminini yaz.',
        'Başlat’a basmadan önce okumadaki <em>B’nin A’ya göre hızı</em> değerini tabloya yaz.',
        '<strong>▶ Başlat</strong>’a bas. Araçlar yan yana gelince hareket durur; okumadaki <em>t</em> değerini yaz. Sonra <strong>A’dan bak</strong>’ı seçip tekrar dene.'],
  kosulbas=['v_A','v_B','d'],kosullar=[['20 m/s','10 m/s','60 m'],['30 m/s','10 m/s','60 m'],['25 m/s','20 m/s','50 m'],['20 m/s','10 m/s','100 m']],
  girdi=['Tahmin: yan yana gelme süresi (s)','Ölçülen B’nin A’ya göre hızı (m/s)','Ölçülen süre t (s)','Hesap: v_B − v_A (m/s)','Hesap: t = d / (v_A − v_B) (s)'],
  yorum=['“A’dan bak”ı seçince A’daki gözlemci B’yi nasıl görüyor? A hareket ediyor mu?',
         'v_A = v_B olsaydı ne olurdu? Laboratuvarda dene ve sonucu açıkla.'])
]

for _d in D: _d['sure']='%d dk'%sum(BOL[_d['id']])
def foy_sayfa():
    body=[]
    body.append('<p class="crumbs"><a href="./">Ana sayfa</a> › <a href="atis-laboratuvari.html">Hareket Laboratuvarı</a> › Deney föyü</p>')
    body.append('<h1>Hareket Laboratuvarı · Öğrenci deney föyü</h1>')
    body.append('<p class="lede">Laboratuvarda tahmin et, ölç, hesapla, yorumla. Bu sayfada ekranda doldurabilir, sonra yazdırabilir ya da PDF olarak kaydedebilirsin.</p>')
    body.append('<div class="kutu noprint"><p><strong>Yazdıkların kimseye gönderilmez.</strong> Bu sayfa doldurduğun hiçbir şeyi bir yere iletmez ve tarayıcıya da kaydetmez; sayfayı kapatırsan silinir. Saklamak için önce <strong>Yazdır / PDF kaydet</strong> düğmesini kullan.</p><p>Deneyi yapmak için <a href="atis-laboratuvari.html" target="_blank" rel="noopener">Hareket Laboratuvarı</a>’nı yeni sekmede aç (bu föy açık kalır).</p></div>')
    body.append('<div class="arac noprint"><button type="button" class="dgm ana" id="yaz">Yazdır / PDF kaydet</button><button type="button" class="dgm" id="temizle">Föyü temizle</button><a class="dgm" href="atis-laboratuvari.html">Laboratuvarı aç</a></div>')
    body.append('<div class="secim noprint" id="secim" role="group" aria-label="Hangi deney?" hidden>'+''.join('<button type="button" data-goster="%s" aria-pressed="false">%s</button>'%(d['id'],E(d['ad'])) for d in D)+'<button type="button" data-goster="hepsi" aria-pressed="false">Hepsi</button></div>')
    body.append('<form class="foy" id="foy" autocomplete="off" onsubmit="return false">')
    body.append('<div class="kimlik"><div><label for="k_ad">Ad soyad</label><input type="text" id="k_ad" autocomplete="off"></div><div><label for="k_sinif">Sınıf / şube</label><input type="text" id="k_sinif" autocomplete="off"></div><div><label for="k_tarih">Tarih</label><input type="text" id="k_tarih" autocomplete="off"></div></div>')
    for d in D:
        i=d['id']
        body.append('<section class="deney" id="d-%s" aria-labelledby="b-%s">'%(i,i))
        body.append('<h2 id="b-%s">%s</h2>'%(i,E(d['ad'])))
        body.append('<p><strong>Amaç:</strong> %s</p>'%E(d['amac']))
        body.append('<h3>Laboratuvarda yap</h3><ol>'+''.join('<li>%s</li>'%sub(a) for a in d['adim'])+'</ol>')
        if d.get('not_'): body.append('<p class="ipucu">%s</p>'%d['not_'])
        body.append('<h3>Ölçüm tablosu</h3>')
        head='<tr><th scope="col" class="kos">Koşul</th>'+''.join('<th scope="col">%s</th>'%sub(E(h)) for h in d['girdi'])+'</tr>'
        rows=[]
        for r,ks in enumerate(d['kosullar'],1):
            cells='<th scope="row" class="kos">%s</th>'%'<br>'.join(sub(E(b))+' = '+sub(E(k)) for b,k in zip(d['kosulbas'],ks))
            for c,g in enumerate(d['girdi']):
                cells+='<td><input type="text" inputmode="decimal" id="%s_%d_%d" aria-label="%s, %d. satır: %s"></td>'%(i,r,c,E(d['ad']),r,E(düz(g)))
            rows.append('<tr>'+cells+'</tr>')
        body.append('<div class="tw"><table><caption class="sr-only">%s ölçüm tablosu</caption>%s%s</table></div>'%(E(d['ad']),head,''.join(rows)))
        body.append('<h3>Sonuç</h3><label class="soru" for="%s_sonuc">Ölçtüğün değerler hesapladıklarınla uyuştu mu? Fark varsa nedenini yaz.</label><textarea id="%s_sonuc" rows="3"></textarea>'%(i,i))
        body.append('<h3>Yorum</h3>')
        for q,s in enumerate(d['yorum'],1):
            body.append('<label class="soru" for="%s_y%d">%d. %s</label><textarea id="%s_y%d" rows="3"></textarea>'%(i,q,q,sub(E(s)),i,q))
        body.append('</section>')
    body.append('</form>')
    js='''<script>
(function(){
var sec=[].slice.call(document.querySelectorAll('.deney')),bt=[].slice.call(document.querySelectorAll('[data-goster]')),sc=document.getElementById('secim'),f=document.getElementById('foy');
function boyla(t){t.style.height='auto';t.style.height=Math.max(t.scrollHeight+2,64)+'px';}
function hepsiBoyla(){[].forEach.call(f.querySelectorAll('textarea'),function(t){if(t.offsetParent!==null||window.__yaz)boyla(t);});}
function goster(id){var ilk=true;sec.forEach(function(s){var g=(id==='hepsi'||s.id==='d-'+id);s.hidden=!g;s.classList.toggle('sonraki',g&&!ilk);if(g)ilk=false;});bt.forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-goster')===id));});try{history.replaceState(null,'','#'+id);}catch(e){}hepsiBoyla();}
sc.hidden=false;
var h=(location.hash||'').slice(1);if(!/^(serbest|yatay|egik|limit|ivmeli|bagil|hepsi)$/.test(h))h='serbest';
bt.forEach(function(b){b.addEventListener('click',function(){goster(b.getAttribute('data-goster'));});});
goster(h);
window.addEventListener('hashchange',function(){var k=(location.hash||'').slice(1);if(/^(serbest|yatay|egik|limit|ivmeli|bagil|hepsi)$/.test(k))goster(k);});
f.addEventListener('input',function(e){if(e.target.tagName==='TEXTAREA')boyla(e.target);});
document.getElementById('yaz').addEventListener('click',function(){window.__yaz=1;hepsiBoyla();window.print();window.__yaz=0;});
window.addEventListener('beforeprint',function(){window.__yaz=1;hepsiBoyla();});window.addEventListener('afterprint',function(){window.__yaz=0;});
document.getElementById('temizle').addEventListener('click',function(){if(window.confirm('Föydeki tüm yazdıkların silinsin mi?')){f.reset();[].forEach.call(f.querySelectorAll('textarea'),function(t){t.style.height='';});}});
})();
</script>'''
    body.append(js)
    return ust('Hareket Laboratuvarı Deney Föyü','Hareket Laboratuvarı için öğrenci deney föyü: tahmin, ölçüm tablosu, sonuç ve yorum. Ekranda doldurulur; yazdırılır ya da PDF kaydedilir. Yazdıkların hiçbir yere gönderilmez.','atis-laboratuvari-foy.html',CSS)+'</head>\n'+src[src.index('<body'):HEAD_END]+'<main class="pwrap prose" id="icerik">\n'+'\n'.join(body)+'\n</main>'+POST

# ---------------- öğretmen rehberi ----------------
def f(x,d=1): return tr(x,d)
def tablo(bas,satirlar,yok=False):
    return '<div class="tw"><table><thead><tr>'+''.join('<th scope="col">%s</th>'%sub(E(b)) for b in bas)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td%s>%s</td>'%(' class="s"' if j>0 and re.match(r'^[−\d]',c) else '',sub(c)) for j,c in enumerate(r))+'</tr>' for r in satirlar)+'</tbody></table></div>'

maxfark=0
def fark(a,b):
    global maxfark; maxfark=max(maxfark,abs(a-b)); return a,b

def beklenen():
    B={}
    r=O['serbest']; rows=[]
    for x in r:
        fark(x['t'],x['te']);fark(x['v'],x['ve'])
        rows.append(['h = %d m'%x['h'],f(x['te'],2)+' s',f(x['t'],2)+' s',f(x['ve'],1)+' m/s',f(x['v'],1)+' m/s'])
    B['serbest']=tablo(['Koşul','Hesap t','Simülasyon t','Hesap v','Simülasyon v'],rows)
    r=O['yatay']; rows=[]
    for x in r:
        fark(x['t'],x['te']);fark(x['x'],x['xe'])
        rows.append(['h = %d m, v₀ = %d m/s'%(x['h'],x['v0']),f(x['te'],2)+' s',f(x['t'],2)+' s',f(x['xe'],1)+' m',f(x['x'],1)+' m'])
    B['yatay']=tablo(['Koşul','Hesap t','Simülasyon t','Hesap x','Simülasyon x'],rows)
    r=O['egik']; rows=[]
    for x in r:
        fark(x['t'],x['te']);fark(x['x'],x['xe']);fark(x['hm'],x['hme'])
        rows.append(['α = %d°'%x['a'],f(x['te'],2)+' s',f(x['t'],2)+' s',f(x['xe'],1)+' m',f(x['x'],1)+' m',f(x['hme'],1)+' m',f(x['hm'],1)+' m'])
    B['egik']=tablo(['Koşul (h = 0, v₀ = 20 m/s)','Hesap t','Simülasyon t','Hesap R','Simülasyon R','Hesap H','Simülasyon H'],rows)
    r=O['limit']; rows=[]
    for x in r[:4]:
        fark(x['v_yer'],x['ve_parasut'])
        rows.append(['M = %d kg, A = %d m²'%(x['M'],x['P']),f(x['ve_serbest'],1)+' m/s',f(x['ve_parasut'],1)+' m/s',f(x['v_yer'],1)+' m/s'])
    B['limit']=tablo(['Koşul (H = 1000 m, g = 9,8)','Paraşütsüz limit hız (hesap)','Paraşütlü iniş (hesap)','Paraşütlü iniş (simülasyon)'],rows)
    r=O['ivmeli']; rows=[]
    for x in r:
        fark(x['x'],x['xe']);fark(x['v'],x['ve'])
        rows.append(['v₀ = %d m/s, a = %s m/s², t = %d s'%(x['u0'],tr(x['a'],0),x['ts']),f(x['xe'],1)+' m',f(x['x'],1)+' m',f(x['ve'],1)+' m/s',f(x['v'],1)+' m/s'])
    B['ivmeli']=tablo(['Koşul','Hesap Δx','Simülasyon Δx','Hesap v','Simülasyon v'],rows)
    r=O['bagil']; rows=[]
    for x in r:
        fark(x['t'],x['te'])
        rows.append(['v_A = %d, v_B = %d m/s, d = %d m'%(x['vA'],x['vB'],x['ara']),tr(x['vB']-x['vA'],0)+' m/s',f(x['te'],2)+' s',f(x['t'],2)+' s'])
    B['bagil']=tablo(['Koşul','B’nin A’ya göre hızı','Hesap t','Simülasyon t'],rows)
    return B

REH={
 'serbest':dict(
  hazir='Düşey hareket → Serbest Düşme. Araçlar’da “Hava direnci” kapalı, İlk düşey hız 0, g = 10 m/s² (varsayılan). Yükseklik kaydırıcısı 1 m adımlarla ayarlanır.',
  sorular=['Yüksekten bırakılan bir cisim mi, alçaktan bırakılan mı yere daha geç gelir? Süre yükseklikle nasıl değişir? (tahmin)','Ağır cisim daha mı çabuk düşer? (yanılgıyı tartışmak için; hava direnci kapalıyken laboratuvarda kütle ayarı yoktur, çünkü süre kütleye bağlı değildir)','Hız düşerken neden artıyor? İvme ne kadar?'],
  gozlem=['Süre √h ile orantılıdır: yükseklik 4 katına çıkınca süre 2 katına çıkar (20 m → 2 s, 80 m → 4 s).','Çarpma hızı v = g·t kadardır ve t ile doğru orantılı artar.','Grafikler sekmesinde düşey hız doğrusal artar; enerji grafiğinde potansiyel enerji kinetiğe dönüşür, toplam sabit kalır.'],
  ek='<strong>İsteğe bağlı karşılaştırma (havalı ortam):</strong> Araçlar → “Hava direnci”ni aç, Ayarlar’dan cismi değiştir. Yükseklik 45 m, g = 10 m/s² iken simülasyon (yaklaşık model) şu süreleri verdi: gülle 3,03 s, top 3,20 s, tenis topu 3,49 s, golf topu 3,09 s. Golf topu tenis topundan daha hafif olduğu halde daha çabuk düşer; çünkü direnç kuvveti kesit alanına da bağlıdır. Sonuç: havalı ortamda süre yalnız kütleye bağlı değildir.',
  yanilgi=['“Ağır cisim daha hızlı düşer.” Hava direnci yokken düşme süresi kütleye bağlı değildir (laboratuvarın Formüller sekmesindeki “sık yapılan hatalar” bölümünde de vardır).']),
 'yatay':dict(
  hazir='Atışlar → Yatay Atış. Hava direnci kapalı, g = 10 m/s². Yükseklik ve ilk hız kaydırıcıyla (ya da sahnede sürükleyerek) ayarlanır.',
  sorular=['Bir top masadan yatay atılıyor, aynı anda bir top serbest bırakılıyor: hangisi önce yere düşer? (tahmin)','Topu daha hızlı atarsak yere daha geç mi düşer? Neden?','Yatay doğrultuda cisme kuvvet etki ediyor mu? Yatay hız nasıl değişir?'],
  gozlem=['Düşme süresi yalnız yüksekliğe bağlıdır: h = 45 m için v₀ = 10, 15 ve 20 m/s’de süre hep 3,00 s’dir.','Menzil x = v₀·t: v₀ iki katına çıkınca menzil iki katına çıkar (30 m → 60 m).','Grafikler sekmesinde yatay hız (vx) sabit, düşey hız (vy) doğrusal artar.'],
  ek='',
  yanilgi=['“Hızlı atılan cisim daha geç düşer.” Aynı yükseklikten düşme süresi ilk hıza bağlı değildir.','“Yatay hız zamanla azalır.” Hava direnci yokken yatayda kuvvet yoktur, yatay hız sabit kalır.']),
 'egik':dict(
  hazir='Atışlar → Eğik Atış. Yükseklik 0 m, ilk hız 20 m/s, g = 10 m/s², hava direnci kapalı. Açı kaydırıcısı 1° adımlıdır.',
  sorular=['Aynı hızla 30°, 45° ve 60° ile atarsak hangisi en uzağa gider? (tahmin)','30° ve 60° için menzil nasıl karşılaştırılır?','Tepe noktasında hız sıfır mıdır? İvme ne kadardır?'],
  gozlem=['30° ve 60° aynı menzili verir (34,6 m); 45° en büyük menzili verir (40,0 m). Tamamlayıcı açıların menzilleri eşittir: 75° ile 15° de aynıdır (20,0 m).','Açı büyüdükçe uçuş süresi ve en yüksek nokta artar (30°: 2,00 s, 5,0 m; 60°: 3,46 s, 15,0 m).','Tepe noktasında yalnız düşey hız sıfırdır; yatay hız sürer, ivme yine g’dir.'],
  ek='',
  yanilgi=['“Açı büyüdükçe menzil hep artar.” Havasız ortamda ve h = 0 iken en büyük menzil 45°’dedir.','“Tepe noktasında hız sıfırdır.” Yalnız düşey bileşen sıfırdır; yatay hız sürer.','“En üst noktada ivme sıfırdır.” Yalnız düşey hız sıfırdır, ivme yine g’dir ve aşağı yönlüdür.']),
 'limit':dict(
  hazir='Düşey hareket → Limit Hız. Atlama yüksekliği 1000 m, g = 9,8 m/s² (varsayılan). Kütle ve paraşüt alanı kaydırıcıyla değişir. Benzetim 5 kat hızlı oynar; bir iniş yaklaşık yarım dakika sürer (ekranda ölçülen süreler: hız sabitlenene kadar yaklaşık 2 s, paraşütle iniş yaklaşık 24 s).',
  sorular=['Paraşütsüz düşen bir cismin hızı sonsuza kadar artar mı? (tahmin)','Paraşüt açılınca hız neden azalıyor, sonra neden sabitleniyor?','Paraşüt alanı ya da kütle değişirse iniş hızı nasıl değişir?'],
  gozlem=['Paraşütsüz limit hız (modelde C = 1,0, A = 0,7 m²) 80 kg için 43,2 m/s’dir; hız bu değere yaklaşıp sabitlenir.','Paraşüt açılınca hız, paraşütlü limit hıza (80 kg, 25 m² için 6,3 m/s) düşer ve orada sabitlenir.','Alan küçülünce iniş hızı artar (15 m²: 8,2 m/s); kütle azalınca iniş hızı azalır (60 kg: 5,5 m/s). v ∝ √(m/A).'],
  ek='<strong>Modelin sınırı:</strong> ρ = 1,2 kg/m³ sabit alınmıştır (yükseklikle değişmez), C ve A sabittir, paraşüt yaklaşık 2,5 saniyede açılır. Değerler gerçek paraşüt verisi değil, öğretim amaçlı yaklaşık modeldir.',
  yanilgi=['“Limit hızda cisme kuvvet etki etmez.” Kuvvetler vardır (mg ve direnç), bileşkeleri sıfırdır.','“Paraşüt açılınca paraşütçü yukarı çıkar.” Yukarı çıkmaz; yalnız aşağı yönlü hızı azalır.']),
 'ivmeli':dict(
  hazir='Doğrusal hareket → Sabit İvmeli. Kaydırıcılar: İlk hız v₀ (−20…20 m/s), İvme a (−5…5 m/s²), Süre t (1…10 s). Sahnedeki noktalar her saniyedeki konumu gösterir.',
  sorular=['Hızı artan bir aracın ilk 6 saniyedeki yer değiştirmesi, ilk hız × süreye eşit midir? (tahmin)','İvme ile ilk hız zıt işaretliyse araç ne yapar?','Hız–zaman grafiğinin altında kalan alan neyi verir?'],
  gozlem=['Δx = v₀·t + ½·a·t² ve v = v₀ + a·t hesapları ile simülasyon okumaları aynıdır.','1. satırda hız–zaman grafiği (5 m/s’den 17 m/s’ye doğru) altındaki yamuk alanı (5+17)/2 · 6 = 66 m’dir; Δx ile aynıdır.','v₀ = 10 m/s, a = −2 m/s², t = 5 s için araç durur (v = 0, Δx = 25 m). t = 8 s için son hız −6 m/s’dir: araç 25 m gidip geri döner, Δx = 16 m, alınan yol 25 + 9 = 34 m’dir.'],
  ek='<strong>Not:</strong> Bu laboratuvarda sabit ivmeli hareket kapalı formülle çizilir (sayısal integrasyon yoktur); bu yüzden hesap ile simülasyon arasındaki uyum formülün doğru girildiğini gösterir, yeni bir fiziksel doğrulama değildir.',
  yanilgi=['“İvme negatifse araç hep yavaşlar.” Hız da negatifse araç hızlanır; hız ile ivme zıt işaretliyse yavaşlar.','“Yer değiştirme her zaman alınan yola eşittir.” Araç geri dönerse alınan yol yer değiştirmenin büyüklüğünden fazladır.']),
 'bagil':dict(
  hazir='Doğrusal hareket → Bağıl Hareket. B aracı önde başlar. Ayarlar’daki “Yerden bak / A’dan bak” düğmeleriyle gözlemci değişir.',
  sorular=['A aracı B’den hızlıysa ne zaman yakalar? (tahmin)','A’nın içindeki yolcu B’yi nasıl görür?','İki araç aynı hızla giderse ne olur?'],
  gozlem=['Yakalama süresi t = d / (v_A − v_B): 60 m, 20 ve 10 m/s için 6,00 s; v_A 30 m/s olursa 3,00 s.','“B’nin A’ya göre hızı” okuması v_B − v_A’dır (20 ve 10 m/s için −10 m/s): A’dan bakan kişi B’yi 10 m/s hızla kendine doğru yaklaşıyor görür; A’yı duruyor sayar.','v_A ≤ v_B ise okumada “yetişemez” yazar.'],
  ek='<strong>Not:</strong> Bu laboratuvarda da hareket kapalı formülle çizilir; hesap ile simülasyon uyumu formülün doğru girildiğini gösterir.',
  yanilgi=['“Bir cismin hızı her gözlemciye göre aynıdır.” Ölçülen hız gözlemcinin hareketine bağlıdır.','“Zıt yönlü hızları çıkarırken işaret önemsizdir.” İşaret korunur: v_B − v_A.'])
}

def rehber_sayfa():
    B=beklenen()
    b=[]
    b.append('<p class="crumbs"><a href="./">Ana sayfa</a> › <a href="atis-laboratuvari.html">Hareket Laboratuvarı</a> › Öğretmen rehberi</p>')
    b.append('<h1>Hareket Laboratuvarı · Öğretmen rehberi</h1>')
    b.append('<p class="lede">Hareket Laboratuvarı’nı sınıfta nasıl açacağınız, hangi soruları soracağınız, ne gözlemlenmesi gerektiği, nasıl değerlendireceğiniz ve yaklaşık süreler. Yazdırılabilir.</p>')
    b.append('<div class="arac noprint"><button type="button" class="dgm ana" id="yaz">Yazdır / PDF kaydet</button><a class="dgm" href="atis-laboratuvari-foy.html">Öğrenci föyü</a><a class="dgm" href="atis-laboratuvari.html">Laboratuvarı aç</a></div>')
    b.append('<div class="kutu"><p><strong>Bu rehber neye dayanıyor?</strong> Adımlar ve sayılar, laboratuvar sayfasında Chrome’da, laboratuvarın kendi kaydırıcı ve düğmeleri otomatik bir betikle kullanılarak 1 Ocak 2027’de denendi. Rehber sınıfta öğrencilerle denenmedi; süreler öneridir. Belirli bir ders kitabı ya da kazanım kodu eşleştirmesi iddia etmez.</p></div>')
    b.append('<h2 id="acilis">Sınıfta laboratuvarı açmak</h2><ol>'
      '<li>Projeksiyondan ya da öğrencilerin kendi telefon, tablet ve bilgisayarlarından <a href="atis-laboratuvari.html">Hareket Laboratuvarı</a> sayfasını açın. Kurulum ya da hesap gerekmez.</li>'
      '<li>Üstteki üç sekme konuları gruplar: <strong>Düşey hareket</strong> (Serbest Düşme, Limit Hız), <strong>Atışlar</strong> (Yatay Atış, Eğik Atış), <strong>Doğrusal hareket</strong> (Sabit İvmeli, Bağıl Hareket). Altındaki sekmeden konuyu seçin.</li>'
      '<li>Sağdaki ya da altındaki paneller: <strong>Ayarlar</strong> (kaydırıcılar), <strong>🧪 Deney</strong> (tahmin–at–karşılaştır akışı), <strong>Araçlar</strong> (hava direnci, veri ölçer, mezura), <strong>Grafikler</strong>, <strong>Atışlarım</strong> (son 5 atışın tablosu) ve <strong>Formüller</strong>.</li>'
      '<li>Her deneme için <strong>▶ At</strong> (doğrusal hareketlerde <strong>▶ Başlat</strong>) düğmesine basılır. <strong>↺ Sıfırla</strong> tüm değerleri varsayılana döndürür; derse başlarken ve konu değiştirirken kullanın.</li>'
      '<li>Yerçekimi varsayılanı Serbest Düşme, Yatay ve Eğik Atışta 10 m/s², Limit Hız’da 9,8 m/s²’dir. Hava direnci varsayılan olarak kapalıdır (Araçlar sekmesi).</li>'
      '<li>Öğrencilere <a href="atis-laboratuvari-foy.html">deney föyünü</a> açtırın: tabloyu ekranda doldururlar, “Yazdır / PDF kaydet” ile çıktı alırlar. Yazdıkları hiçbir yere gönderilmez.</li></ol>')
    b.append('<h2 id="plan">Önerilen süre planı</h2>')
    b.append(tablo(['Deney','Önerilen süre','Bölünmesi'],[[E(d['ad']),d['sure'],'tahmin %d dk · ölçüm %d dk · hesap %d dk · yorum %d dk (toplam %d dk)'%(BOL[d['id']]+(sum(BOL[d['id']]),))] for d in D]+[['<strong>Altı deney</strong>','<strong>%d dk</strong>'%sum(sum(v) for v in BOL.values()),'yaklaşık iki ders saati']])+'<p>Altı deneyin toplamı %d dakikadır (yaklaşık iki ders saati). Tek ders saatinde gruplara farklı deneyler verip sonuçları sınıfla paylaşmak iyi bir yoldur. Süreler sınıfta denenmedi; kendi sınıfınıza göre değiştirin.</p>'%sum(sum(v) for v in BOL.values()))
    b.append('<h2 id="olcut">Değerlendirme ölçütü (öneri)</h2>')
    b.append(tablo(['Ölçüt','2 puan','1 puan','0 puan'],[
      ['Tahmin','Sayısal tahmin var ve gerekçesi yazılmış','Sayı var, gerekçe yok','Boş'],
      ['Ölçüm','Tablo eksiksiz, birimler doğru','Eksik satır ya da birim hatası','Boş'],
      ['Hesap ve karşılaştırma','Formülle hesaplamış ve ölçümle karşılaştırmış','Hesaplamış, karşılaştırmamış','Yok'],
      ['Yorum','Gözlemi fizik ilkesiyle açıklamış','Gözlemi yazmış, açıklamamış','Boş']])+'<p>Toplam 8 puan. Hava direnci kapalıyken ölçüm ile hesap arasında anlamlı fark beklenmez (aşağıdaki tablolara bakın); öğrencideki fark çoğunlukla okuma ya da yuvarlama hatasıdır. Puanları kendi sınıfınıza göre uyarlayabilirsiniz.</p>')
    for d in D:
        r=REH[d['id']]
        b.append('<section class="deney" id="r-%s"><h2>%s</h2>'%(d['id'],E(d['ad'])))
        b.append('<p><strong>Amaç:</strong> %s <strong>Süre:</strong> %s.</p>'%(E(d['amac']),d['sure']))
        b.append('<h3>Hazırlık</h3><p>%s</p>'%E(r['hazir']))
        b.append('<h3>Sorulacak sorular</h3><ul>'+''.join('<li>%s</li>'%sub(E(s)) for s in r['sorular'])+'</ul>')
        b.append('<h3>Beklenen gözlemler</h3><ul>'+''.join('<li>%s</li>'%sub(E(s)) for s in r['gozlem'])+'</ul>')
        b.append('<h3>Beklenen sayısal sonuçlar (hesap ve simülasyon)</h3>'+B[d['id']])
        if d['id']=='limit': b.append('<p class="ipucu">Hesap: v = √(2·M·g / (ρ·C·A)); ρ = 1,2 kg/m³, paraşütsüz C = 1,0 ve A = 0,7 m², paraşütle C = 1,3. Paraşütlü değerler hız sabitlendikten sonra yere inerkenki okumadır.</p>')
        if r['ek']: b.append('<p>%s</p>'%sub(r['ek']))
        b.append('<h3>Sık yanılgılar</h3><ul>'+''.join('<li>%s</li>'%sub(E(s)) for s in r['yanilgi'])+'</ul>')
        b.append('<p class="bag noprint"><a href="atis-laboratuvari-foy.html#%s">Bu deneyin föyü</a></p></section>'%d['id'])
    b.append('<h2 id="sinir">Simülasyonun sınırları</h2><ul><li>Varsayılan durumda hava direnci yoktur; cisim bir noktadır ve g sabittir. Gerçek ölçümlerle bire bir eşleşme beklenmez.</li><li>Havalı ve paraşütlü durumlar yaklaşık bir modelle hesaplanır (ρ sabit, C ve A sabit). Sonuçlar nitel karşılaştırma içindir.</li><li>Sabit ivmeli ve bağıl hareket kapalı formülle çizilir.</li><li>Sınav ya da ölçme amaçlı kullanımdan önce kendi sınıfınızda bir deneme yapmanızı öneririz.</li></ul>')
    b.append('<script>(function(){var d=document.getElementById("yaz");if(d)d.addEventListener("click",function(){window.print();});})();</script>')
    return ust('Hareket Laboratuvarı Öğretmen Rehberi','Hareket Laboratuvarı için öğretmen rehberi: sınıfta açılış, sorulacak sorular, beklenen gözlemler ve sayısal sonuçlar, değerlendirme ölçütü ve süre planı. Yazdırılabilir.','atis-laboratuvari-ogretmen-rehberi.html',CSS)+'</head>\n'+src[src.index('<body'):HEAD_END]+'<main class="pwrap prose" id="icerik">\n'+'\n'.join(b)+'\n</main>'+POST

open(SITE+'atis-laboratuvari-foy.html','w',encoding='utf-8').write(foy_sayfa())
open(SITE+'atis-laboratuvari-ogretmen-rehberi.html','w',encoding='utf-8').write(rehber_sayfa())
print('en büyük |hesap−simülasyon| (limit dahil):',maxfark)
