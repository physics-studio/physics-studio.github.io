# -*- coding: utf-8 -*-
import json,re,html,sys,importlib,math
G=open('/home/claude/bd/a2/gen.py',encoding='utf-8').read().split('# ---------------- deney tanımları')[0]
exec(G)   # tr, E, sub, ust, CSS, src, PRE, POST, HEAD_END, SITE
LM=json.load(open('/home/claude/bd/a3/lab_meta.json',encoding='utf-8'))
EM=json.load(open('/home/claude/bd/a3/ek_meta.json',encoding='utf-8'))
def soru_listesi(lab,d):
    if d['kip']=='m': return LM[lab]['D'][d['mod']]['SORU']
    return EM[lab]['modlar'][d['n']]['deney']['sorular']
def lnk(lab): return LAB_[lab]['url']
def fmt(v,h): return tr(v,h)
def satirlar(lab,d,R):
    h=d['hane'];rows=[]
    for i,k in enumerate(d['kos']):
        sim=R[d['id']][str(i)]
        s=dict(k['set']);s['_secs']=k.get('secs',[])
        hes=d['hesap'](s) if d.get('hesap') else None
        rows.append((k,sim,hes))
    return rows
def tablo2(bas,satirlar_):
    return '<div class="tw"><table><thead><tr>'+''.join('<th scope="col">%s</th>'%b for b in bas)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td%s>%s</td>'%(' class="s"' if j>0 else '',c) for j,c in enumerate(r))+'</tr>' for r in satirlar_)+'</tbody></table></div>'
def kos_html(k): return '<br>'.join(k['et'])
def foy(lab,L,R,ids):
    D_=L['deneyler'];u=L['url'];slug=u.replace('-laboratuvari.html','')
    fu=slug+'-laboratuvari-foy.html';ru=slug+'-laboratuvari-ogretmen-rehberi.html'
    body=[]
    body.append('<p class="crumbs"><a href="./">Ana sayfa</a> › <a href="%s">%s</a> › Deney föyü</p>'%(u,E(L['ad'])))
    body.append('<h1>%s · Öğrenci deney föyü</h1>'%E(L['ad']))
    body.append('<p class="lede">Laboratuvarda tahmin et, ölç, hesapla, yorumla. Bu sayfada ekranda doldurabilir, sonra yazdırabilir ya da PDF olarak kaydedebilirsin.</p>')
    body.append('<div class="kutu noprint"><p><strong>Yazdıklarımız kimseye gönderilmez.</strong></p></div>'.replace('Yazdıklarımız','Yazdıkların'))
    body[-1]='<div class="kutu noprint"><p><strong>Yazdıkların kimseye gönderilmez.</strong> Bu sayfa doldurduğun hiçbir şeyi bir yere iletmez ve tarayıcıya da kaydetmez; sayfayı kapatırsan silinir. Saklamak için önce <strong>Yazdır / PDF kaydet</strong> düğmesini kullan.</p><p>Deneyi yapmak için <a href="%s">%s</a> sayfasını ayrı bir sekmede aç.</p></div>'%(u,E(L['ad']))
    body.append('<div class="arac noprint"><button type="button" class="dgm ana" id="yaz">Yazdır / PDF kaydet</button><button type="button" class="dgm" id="temizle">Föyü temizle</button><a class="dgm" href="%s">Laboratuvarı aç</a></div>'%u)
    body.append('<div class="secim noprint" id="secim" role="group" aria-label="Hangi deney?" hidden>'+''.join('<button type="button" data-goster="%s" aria-pressed="false">%s</button>'%(d['id'],E(d['ad'])) for d in D_)+'<button type="button" data-goster="hepsi" aria-pressed="false">Hepsi</button></div>')
    body.append('<form class="foy" id="foy" autocomplete="off" onsubmit="return false">')
    body.append('<div class="kimlik"><div><label for="k_ad">Ad soyad</label><input type="text" id="k_ad" autocomplete="off"></div><div><label for="k_sinif">Sınıf / şube</label><input type="text" id="k_sinif" autocomplete="off"></div><div><label for="k_tarih">Tarih</label><input type="text" id="k_tarih" autocomplete="off"></div></div>')
    for d in D_:
        i=d['id']
        body.append('<section class="deney" id="d-%s" aria-labelledby="b-%s">'%(i,i))
        body.append('<h2 id="b-%s">%s</h2>'%(i,E(d['ad'])))
        body.append('<p><strong>Amaç:</strong> %s</p>'%E(d['amac']))
        secli=any(k.get('secs') for k in d['kos'])
        adim=['<a href="%s">%s</a> sayfasını aç, %s'%(u,E(L['ad']),d['yol']),
              '<strong>🧪 Deney</strong> sekmesinde <strong>Deneyi başlat</strong>’a bas.']
        if secli: adim.append('Tabloda yazan türü (%s) ilgili düğmeyle seç.'%' / '.join(sorted({t for k in d['kos'] for t in k.get('secs',[])})))
        adim.append('Kaydırıcıları tablodaki satırın koşuluna getir. Önce tahminini föye yaz, sonra laboratuvardaki tahmin kutusuna da yaz ve <strong>%s</strong> düğmesine bas.'%L['at_etiket'])
        adim.append('Laboratuvarın gösterdiği sonucu tabloya yaz.'+('' if d.get('hesapsiz') else ' Formülle kendin hesapla ve ikisini karşılaştır.'))
        body.append('<h3>Laboratuvarda yap</h3><ol>'+''.join('<li>%s</li>'%a for a in adim)+'</ol>')
        if d.get('not_'): body.append('<p class="ipucu">%s</p>'%d['not_'])
        body.append('<h3>Ölçüm tablosu</h3>')
        head='<tr><th scope="col" class="kos">Koşul</th>'+''.join('<th scope="col">%s</th>'%g for g in d['girdi'])+'</tr>'
        rows=[]
        for r,k in enumerate(d['kos'],1):
            cells='<th scope="row" class="kos">%s</th>'%kos_html(k)
            for c,g in enumerate(d['girdi']):
                ad_=re.sub(r'<[^>]+>','',g)
                cells+='<td><input type="text" inputmode="decimal" id="%s_%d_%d" aria-label="%s, %d. satır: %s"></td>'%(i,r,c,E(d['ad']),r,E(ad_))
            rows.append('<tr>'+cells+'</tr>')
        body.append('<div class="tw"><table><caption class="sr-only">%s ölçüm tablosu</caption>%s%s</table></div>'%(E(d['ad']),head,''.join(rows)))
        body.append('<h3>Sonuç</h3><label class="soru" for="%s_sonuc">%s</label><textarea id="%s_sonuc" rows="3"></textarea>'%(i,'Simülasyonun sonuçları tahminlerinle uyuştu mu? Fark varsa nedenini yaz.' if d.get('hesapsiz') else 'Simülasyonun sonuçları hesaplarınla uyuştu mu? Fark varsa nedenini yaz.',i))
        body.append('<h3>Yorum</h3>')
        qs=soru_listesi(lab,d)[:3]
        for q,s in enumerate(qs,1):
            body.append('<label class="soru" for="%s_y%d">%d. %s</label><textarea id="%s_y%d" rows="3"></textarea>'%(i,q,q,E(s),i,q))
        body.append('</section>')
    body.append('</form>')
    idre='|'.join(ids)
    js='''<script>
(function(){
var sec=[].slice.call(document.querySelectorAll('.deney')),bt=[].slice.call(document.querySelectorAll('[data-goster]')),sc=document.getElementById('secim'),f=document.getElementById('foy');
var GE=/^(%s|hepsi)$/;
function boyla(t){t.style.height='auto';t.style.height=Math.max(t.scrollHeight+2,64)+'px';}
function hepsiBoyla(){[].forEach.call(f.querySelectorAll('textarea'),function(t){if(t.offsetParent!==null||window.__yaz)boyla(t);});}
function goster(id){var ilk=true;sec.forEach(function(s){var g=(id==='hepsi'||s.id==='d-'+id);s.hidden=!g;s.classList.toggle('sonraki',g&&!ilk);if(g)ilk=false;});bt.forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-goster')===id));});try{history.replaceState(null,'','#'+id);}catch(e){}hepsiBoyla();}
sc.hidden=false;
var h=(location.hash||'').slice(1);if(!GE.test(h))h='%s';
bt.forEach(function(b){b.addEventListener('click',function(){goster(b.getAttribute('data-goster'));});});
goster(h);
window.addEventListener('hashchange',function(){var k=(location.hash||'').slice(1);if(GE.test(k))goster(k);});
f.addEventListener('input',function(e){if(e.target.tagName==='TEXTAREA')boyla(e.target);});
document.getElementById('yaz').addEventListener('click',function(){window.__yaz=1;hepsiBoyla();window.print();window.__yaz=0;});
window.addEventListener('beforeprint',function(){window.__yaz=1;hepsiBoyla();});window.addEventListener('afterprint',function(){window.__yaz=0;});
document.getElementById('temizle').addEventListener('click',function(){if(window.confirm('Föydeki tüm yazdıkların silinsin mi?')){f.reset();[].forEach.call(f.querySelectorAll('textarea'),function(t){t.style.height='';});}});
})();
</script>'''%(idre,ids[0])
    body.append(js)
    return ust(L['ad']+' Deney Föyü',L['ad']+' için öğrenci deney föyü: tahmin, ölçüm tablosu, sonuç ve yorum. Ekranda doldurulur; yazdırılır ya da PDF kaydedilir. Yazdıkların hiçbir yere gönderilmez.',fu,CSS)+'</head>\n'+src[src.index('<body'):HEAD_END]+'<main class="pwrap prose" id="icerik">\n'+'\n'.join(body)+'\n</main>'+POST

def rehber(lab,L,R):
    D_=L['deneyler'];u=L['url'];slug=u.replace('-laboratuvari.html','')
    fu=slug+'-laboratuvari-foy.html';ru=slug+'-laboratuvari-ogretmen-rehberi.html'
    b=[]
    b.append('<p class="crumbs"><a href="./">Ana sayfa</a> › <a href="%s">%s</a> › Öğretmen rehberi</p>'%(u,E(L['ad'])))
    b.append('<h1>%s · Öğretmen rehberi</h1>'%E(L['ad']))
    b.append('<p class="lede">%s’nı sınıfta nasıl açacağınız, hangi soruları soracağınız, ne gözlemlenmesi gerektiği, nasıl değerlendireceğiniz ve yaklaşık süreler. Yazdırılabilir.</p>'%E(L['ad']))
    b.append('<div class="arac noprint"><button type="button" class="dgm ana" id="yaz">Yazdır / PDF kaydet</button><a class="dgm" href="%s">Öğrenci föyü</a><a class="dgm" href="%s">Laboratuvarı aç</a></div>'%(fu,u))
    b.append('<div class="kutu"><p><strong>Bu rehber neye dayanıyor?</strong> Adımlar ve sayılar, laboratuvar sayfasında Chrome’da, laboratuvarın kendi kaydırıcıları, tahmin kutusu ve “Tahminimi kaydet” düğmesi otomatik bir betikle kullanılarak 2 Ocak 2027’de denendi. Tablolardaki “simülasyon” sütunu, laboratuvarın ekranda gösterdiği değerdir; “hesap” sütunu formülle ayrıca hesaplanmıştır. Rehber sınıfta öğrencilerle denenmedi; süreler öneridir. Belirli bir ders kitabı ya da kazanım kodu eşleştirmesi iddia etmez.</p></div>')
    b.append('<h2 id="acilis">Sınıfta laboratuvarı açmak</h2><ol>'
      '<li>Projeksiyondan ya da öğrencilerin kendi telefon, tablet ve bilgisayarlarından <a href="%s">%s</a> sayfasını açın. Kurulum ya da hesap gerekmez.</li>'
      '<li>Konular gruplanmıştır: %s. Üstteki sekmelerden grubu, altındakilerden deneyi seçin.</li>'
      '<li>Panellerde <strong>Ayarlar</strong> (kaydırıcılar), <strong>🧪 Deney</strong> (tahmin–karşılaştır akışı), <strong>Grafikler</strong> ve <strong>Formüller</strong> bulunur.</li>'
      '<li>Hareketi başlatmak için <strong>▶ Başlat</strong>, tüm değerleri varsayılana döndürmek için <strong>↺ Sıfırla</strong> kullanılır; konu değiştirirken Sıfırla’ya basmanız iyi olur.</li>'
      '<li>Öğrencilere <a href="%s">deney föyünü</a> açtırın: tabloyu ekranda doldururlar, “Yazdır / PDF kaydet” ile çıktı alırlar. Yazdıkları hiçbir yere gönderilmez.</li></ol>'%(u,E(L['ad']),L['gruplar'],fu))
    satir=[]
    for d in D_:
        t=d['sure'];tot=sum(t)
        satir.append([E(d['ad']),'%d dk'%tot,'tahmin %d dk · ölçüm %d dk · hesap %d dk · yorum %d dk (toplam %d dk)'%(t[0],t[1],t[2],t[3],tot)])
    TOP=sum(sum(d['sure']) for d in D_)
    satir.append(['<strong>%d deney</strong>'%len(D_),'<strong>%d dk</strong>'%TOP,'yaklaşık %s ders saati'%('bir' if TOP<=50 else 'iki' if TOP<=95 else 'üç')])
    b.append('<h2 id="plan">Önerilen süre planı</h2>'+tablo2(['Deney','Önerilen süre','Bölünmesi'],satir)+'<p>Tek ders saatinde gruplara farklı deneyler verip sonuçları sınıfla paylaşmak iyi bir yoldur. Süreler sınıfta denenmedi; kendi sınıfınıza göre değiştirin.</p>')
    b.append('<h2 id="olcut">Değerlendirme ölçütü (öneri)</h2>'+tablo2(['Ölçüt','2 puan','1 puan','0 puan'],[
      ['Tahmin','Sayısal tahmin var ve gerekçesi yazılmış','Sayı var, gerekçe yok','Boş'],
      ['Ölçüm','Tablo eksiksiz, birimler doğru','Eksik satır ya da birim hatası','Boş'],
      ['Hesap ve karşılaştırma','Formülle hesaplamış ve ölçümle karşılaştırmış','Hesaplamış, karşılaştırmamış','Yok'],
      ['Yorum','Gözlemi fizik ilkesiyle açıklamış','Gözlemi yazmış, açıklamamış','Boş']])+'<p>Toplam 8 puan. Formüle dayalı deneylerde simülasyon ile hesap arasında anlamlı fark beklenmez (aşağıdaki tablolara bakın); öğrencideki fark çoğunlukla okuma ya da yuvarlama hatasıdır. Puanları kendi sınıfınıza göre uyarlayabilirsiniz.</p>')
    for d in D_:
        rows=satirlar(lab,d,R);h=d['hane'];bi=d['birim']
        b.append('<section class="deney" id="r-%s"><h2>%s</h2>'%(d['id'],E(d['ad'])))
        b.append('<p><strong>Amaç:</strong> %s <strong>Süre:</strong> %d dk.</p>'%(E(d['amac']),sum(d['sure'])))
        b.append('<h3>Hazırlık</h3><p>%s</p>'%E(d['hazir']))
        b.append('<h3>Sorulacak sorular</h3><ul>'+''.join('<li>%s</li>'%E(s) for s in soru_listesi(lab,d)[:3])+'</ul>')
        b.append('<h3>Beklenen gözlemler</h3><ul>'+''.join('<li>%s</li>'%E(s) for s in d['gozlem'])+'</ul>')
        if d.get('hesapsiz'):
            b.append('<h3>Laboratuvarın verdiği sonuçlar</h3>'+tablo2(['Koşul','Simülasyon (%s)'%bi],[[kos_html(k),(fmt(sim,h)+' '+bi) if isinstance(sim,(int,float)) and not (sim>=59.99) else '60 s içinde ayrılmadı'] for k,sim,_ in rows]))
        else:
            tr_=[]
            for k,sim,hes in rows:
                tr_.append([kos_html(k),fmt(hes,h)+' '+bi,fmt(sim,h)+' '+bi])
            b.append('<h3>Beklenen sayısal sonuçlar (hesap ve simülasyon)</h3>'+tablo2(['Koşul','Hesap','Simülasyon'],tr_))
        if d.get('formul_not'): b.append('<p class="ipucu">%s</p>'%d['formul_not'])
        if d.get('ek_not'): b.append('<p>%s</p>'%d['ek_not'])
        b.append('<h3>Sık yanılgılar</h3><ul>'+''.join('<li>%s</li>'%E(s) for s in d['yanilgi'])+'</ul>')
        b.append('<p class="bag noprint"><a href="%s#%s">Bu deneyin föyü</a></p></section>'%(fu,d['id']))
    b.append('<h2 id="sinir">Simülasyonun sınırları</h2><ul>'+''.join('<li>%s</li>'%E(s) for s in L['sinir'])+'</ul>')
    b.append('<script>(function(){var d=document.getElementById("yaz");if(d)d.addEventListener("click",function(){window.print();});})();</script>')
    return ust(L['ad']+' Öğretmen Rehberi',L['ad']+' için öğretmen rehberi: sınıfta açılış, sorulacak sorular, beklenen gözlemler ve sayısal sonuçlar, değerlendirme ölçütü ve süre planı. Yazdırılabilir.',ru,CSS)+'</head>\n'+src[src.index('<body'):HEAD_END]+'<main class="pwrap prose" id="icerik">\n'+'\n'.join(b)+'\n</main>'+POST
def build(modname,resfile,only=None):
    global LAB_
    sp=importlib.import_module(modname); LAB_=sp.LAB
    res=json.load(open(resfile,encoding='utf-8'))
    for lab,L in sp.LAB.items():
        if only and lab not in only: continue
        ids=[d['id'] for d in L['deneyler']]
        slug=L['url'].replace('-laboratuvari.html','')
        open(SITE+slug+'-laboratuvari-foy.html','w',encoding='utf-8').write(foy(lab,L,res[lab],ids))
        open(SITE+slug+'-laboratuvari-ogretmen-rehberi.html','w',encoding='utf-8').write(rehber(lab,L,res[lab]))
        print('yazıldı',slug)
if __name__=='__main__':
    build(sys.argv[1],sys.argv[2],sys.argv[3:] or None)
