# -*- coding: utf-8 -*-
from math import sqrt,pi,atan,asin,tan,log10,exp,hypot
LAB={}
def E(id,n,ad,sure,amac,yol,hazir,girdi,kos,hesap,birim,hane,gozlem,yanilgi,**kw):
    return dict(id=id,kip='e',grup=1,n=n,ad=ad,sure=sure,amac=amac,yol=yol,hazir=hazir,girdi=girdi,kos=kos,hesap=hesap,birim=birim,hane=hane,gozlem=gozlem,yanilgi=yanilgi,**kw)
def M(id,ad,sure,amac,yol,hazir,girdi,kos,hesap,birim,hane,gozlem,yanilgi,**kw):
    return dict(id=id,kip='m',mod=id,ad=ad,sure=sure,amac=amac,yol=yol,hazir=hazir,girdi=girdi,kos=kos,hesap=hesap,birim=birim,hane=hane,gozlem=gozlem,yanilgi=yanilgi,**kw)
def G(sym,unit,formul): return ['Tahmin: %s (%s)'%(sym,unit),'Simülasyon: %s (%s)'%(sym,unit),'Hesap: %s (%s)'%(formul,unit)]
def K(set_,*et,secs=()): return dict(set=set_,et=list(et),secs=list(secs))
def yol(grup,ad): return '<strong>%s</strong> grubundan <strong>%s</strong> sekmesini seç.'%(grup,ad)
RHO={'Su':1000,'Zeytinyağı':920,'Cıva':13600}
AT='3. Tahminimi kaydet ve göster'
S1,S2='Sıvılar','Akış ve Basınç'
LAB['akiskan']=dict(ad='Akışkanlar Laboratuvarı',url='akiskan-laboratuvari.html',kisa='Akışkanlar',at_etiket=AT,
 gruplar='<strong>Sıvılar</strong> (Sıvı Basıncı, Kaldırma, Delikten Akış) ve <strong>Akış ve Basınç</strong> (Bernoulli, Manometre, Açık Hava Basıncı, Katı Basıncı, Hidrolik Sistem)',
 sinir=['Sıvılar sıkıştırılamaz ve yoğunlukları sabit alınır; g varsayılan olarak 9,8 m/s²’dir.','Bernoulli ve delikten akış modellerinde viskozite ve sürtünme yoktur.','Açık hava basıncı için P = 101,3·e^(−y/8400) kPa yaklaşık modeli kullanılır; gerçek hava basıncı sıcaklığa ve hava durumuna göre değişir.','Sınav ya da ölçme amaçlı kullanımdan önce kendi sınıfınızda bir deneme yapmanızı öneririz.'],
 deneyler=[
 M('basinc','Sıvı basıncı',(2,5,3,3),'Sıvı basıncının derinlikle ve yoğunlukla doğru orantılı olduğunu göstermek.',yol(S1,'Sıvı Basıncı'),
  'Kap biçimi Düz kalsın. Derinlik h, su yüksekliği H ile noktanın yüksekliği y arasındaki farktır (h = H − y).',G('P','kPa','P = ρgh'),
  [K(dict(Hb=1.5,yn=0.5),'Su, H = 1,5 m','y = 0,5 m','g = 9,8 m/s²',secs=['Su']),K(dict(Hb=1.5,yn=1.0),'Su, H = 1,5 m','y = 1,0 m','g = 9,8 m/s²',secs=['Su']),
   K(dict(Hb=2.0,yn=0.0),'Su, H = 2,0 m','y = 0 m','g = 9,8 m/s²',secs=['Su']),K(dict(Hb=1.5,yn=0.5),'Cıva, H = 1,5 m','y = 0,5 m','g = 9,8 m/s²',secs=['Cıva'])],
  lambda s:RHO[s['_secs'][0]]*9.8*(s['Hb']-s['yn'])/1000,'kPa',1,
  ['Derinlik yarıya inince basınç yarıya iner.','Aynı derinlikte cıvadaki basınç sudakinin 13,6 katıdır.'],['“Geniş kapta basınç daha büyüktür.” Basınç yalnız derinliğe, yoğunluğa ve g’ye bağlıdır.','“Sıvı basıncı yalnız aşağı doğru etki eder.” Her yönde etki eder.']),
 M('kaldirma','Kaldırma kuvveti',(2,6,4,4),'Kaldırma kuvvetinin batan hacme ve sıvının yoğunluğuna bağlı olduğunu; yüzen cisimde ağırlığa eşit olduğunu göstermek.',yol(S1,'Kaldırma'),
  'Küpün kenarı a, yoğunluğu ρc kaydırıcılarla; sıvı düğmelerle seçilir. Küp dengeye geldiğindeki kaldırma kuvveti sorulur.',G('F<sub>k</sub>','N','F<sub>k</sub> = ρ<sub>s</sub>V<sub>batan</sub>g'),
  [K(dict(a=10,rc=600),'Su, a = 10 cm','ρc = 600 kg/m³',secs=['Su']),K(dict(a=10,rc=2700),'Su, a = 10 cm','ρc = 2700 kg/m³',secs=['Su']),
   K(dict(a=20,rc=600),'Su, a = 20 cm','ρc = 600 kg/m³',secs=['Su']),K(dict(a=10,rc=2700),'Cıva, a = 10 cm','ρc = 2700 kg/m³',secs=['Cıva'])],
  lambda s:RHO[s['_secs'][0]]*(s['a']/100)**3*min(1,s['rc']/RHO[s['_secs'][0]])*9.8,'N',2,
  ['Yüzen küpte Fₖ ağırlığa eşittir.','2700 kg/m³ yoğunluklu küp suda batar, cıvada yüzer.','Kenar 2 katına çıkınca hacim ve kuvvet 8 katına çıkar.'],['“Derine indikçe kaldırma kuvveti artar.” Tam batmış cisimde derinlikle değişmez.','“Ağır cisim batar.” Yoğunluğu sıvınınkinden büyük olan batar.']),
 M('akis','Delikten akış',(2,5,4,3),'Fışkırma hızının delik üstündeki su derinliğine bağlı olduğunu ve menzilin orta yükseklikte en büyük olduğunu göstermek.',yol(S1,'Delikten Akış'),
  'Su yüksekliği H = 1,5 m, delik yüksekliği y kaydırıcıyla ayarlanır.',G('x','m','x = 2√(h·y), h = H − y'),
  [K(dict(Hs=1.5,y=0.25,g=9.8),'H = 1,5 m','y = 0,25 m','g = 9,8 m/s²'),K(dict(Hs=1.5,y=0.75,g=9.8),'H = 1,5 m','y = 0,75 m','g = 9,8 m/s²'),
   K(dict(Hs=1.5,y=1.25,g=9.8),'H = 1,5 m','y = 1,25 m','g = 9,8 m/s²'),K(dict(Hs=1.5,y=0.25,g=1.6),'H = 1,5 m','y = 0,25 m','g = 1,6 m/s²')],
  lambda s:2*sqrt((s['Hs']-s['y'])*s['y']),'m',2,
  ['Orta delik (y = H/2) en uzağa fışkırtır.','y = 0,25 m ve y = 1,25 m aynı menzili verir.','g değişince hız ve düşme süresi değişir, menzil değişmez.'],['“En alttaki delik en uzağa fışkırtır.” En hızlı odur; menzil ise ortadaki delikte en büyüktür.']),
 E('bernoulli',0,'Bernoulli ilkesi',(2,5,4,3),'Daralan boruda süratin artıp basıncın düştüğünü göstermek.',yol(S2,'Bernoulli İlkesi'),'Giriş sürati v₁ ve daralma oranı A₁/A₂ ayarlanır; akışkan sudur.',G('ΔP','kPa','ΔP = ½ρ(v₂² − v₁²), v₂ = v₁·A₁/A₂'),
  [K(dict(v=1.0,k=2),'v₁ = 1,0 m/s','A₁/A₂ = 2'),K(dict(v=2.0,k=2),'v₁ = 2,0 m/s','A₁/A₂ = 2'),K(dict(v=1.0,k=4),'v₁ = 1,0 m/s','A₁/A₂ = 4'),K(dict(v=2.0,k=1),'v₁ = 2,0 m/s','A₁/A₂ = 1')],
  lambda s:0.5*((s['k']*s['v'])**2-s['v']**2),'kPa',2,['Sürat 2 katına çıkınca basınç farkı 4 katına çıkar.','Boru daralmıyorsa (oran 1) basınç farkı yoktur.'],['“Dar yerde basınç artar.” Akış hızlanır, basınç düşer.']),
 E('manometre',1,'Manometre',(2,5,3,3),'Açık uçlu manometrede gaz basıncının seviye farkından bulunmasını öğretmek.',yol(S2,'Manometre'),'Manometre sıvısı düğmeyle; seviye farkı h ve açık hava basıncı P₀ kaydırıcıyla ayarlanır.',G('P<sub>gaz</sub>','kPa','P = P₀ + ρgh'),
  [K(dict(h=10,P0=101.3),'Cıva, h = +10 cm','P₀ = 101,3 kPa',secs=['Cıva']),K(dict(h=-10,P0=101.3),'Cıva, h = −10 cm','P₀ = 101,3 kPa',secs=['Cıva']),K(dict(h=10,P0=101.3),'Su, h = +10 cm','P₀ = 101,3 kPa',secs=['Su']),K(dict(h=10,P0=70),'Cıva, h = +10 cm','P₀ = 70 kPa',secs=['Cıva'])],
  lambda s:s['P0']+RHO[s['_secs'][0]]*9.8*s['h']/100/1000,'kPa',1,['h negatifse gaz basıncı açık hava basıncından küçüktür.','Aynı h için cıvadaki basınç farkı sudakinin 13,6 katıdır.'],['“Manometre doğrudan gaz basıncını gösterir.” h yalnız açık hava basıncından farkı verir.']),
 E('acikhava',2,'Açık hava basıncı',(2,5,4,3),'Torricelli borusundaki cıva yüksekliğinin açık hava basıncına bağlı, boru çapından bağımsız olduğunu göstermek.',yol(S2,'Açık Hava Basıncı'),'Yükseklik y ve boru çapı d ayarlanır.',G('h','cm','h = P/(ρg)'),
  [K(dict(y=0,d=2),'y = 0 m','d = 2 cm'),K(dict(y=2000,d=2),'y = 2000 m','d = 2 cm'),K(dict(y=8800,d=2),'y = 8800 m','d = 2 cm'),K(dict(y=0,d=4),'y = 0 m','d = 4 cm')],
  lambda s:101.3*exp(-s['y']/8400)*1000/(13600*9.8)*100,'cm',0,['Yükseldikçe cıva sütunu kısalır.','Boru çapı sütun yüksekliğini değiştirmez.'],['“Geniş boruda cıva daha alçakta durur.” Yükseklik çaptan bağımsızdır.'],
  formul_not='Bağıntı: P = 101,3·e^(−y/8400) kPa (y metre), h = P/(13600·9,8) (P paskal, h metre).'),
 E('kati',3,'Katı basıncı',(1,4,3,2),'Basıncın kuvvetle doğru, alanla ters orantılı olduğunu göstermek.',yol(S2,'Katı Basıncı'),'Ağırlık F ve taban alanı A ayarlanır.',G('P','kPa','P = F/A'),
  [K(dict(F=200,A=100),'F = 200 N','A = 100 cm²'),K(dict(F=200,A=200),'F = 200 N','A = 200 cm²'),K(dict(F=400,A=100),'F = 400 N','A = 100 cm²'),K(dict(F=200,A=400),'F = 200 N','A = 400 cm²')],
  lambda s:s['F']/(s['A']/1e4)/1000,'kPa',1,['Alan 2 katına çıkınca basınç yarıya iner.','Ağırlık 2 katına çıkınca basınç 2 katına çıkar.'],['“Basınç ile kuvvet aynı şeydir.” Aynı kuvvet küçük alanda daha büyük basınç yapar.']),
 E('hidrolik',4,'Hidrolik sistem',(2,4,3,3),'Pascal ilkesiyle kuvvetin alan oranında büyüdüğünü göstermek.',yol(S2,'Hidrolik Sistem'),'F₁, A₁ ve A₂ ayarlanır.',G('F₂','N','F₂ = F₁·A₂/A₁'),
  [K(dict(F1=50,A1=10,A2=200),'F₁ = 50 N','A₁ = 10 cm²','A₂ = 200 cm²'),K(dict(F1=50,A1=10,A2=400),'F₁ = 50 N','A₁ = 10 cm²','A₂ = 400 cm²'),K(dict(F1=100,A1=10,A2=200),'F₁ = 100 N','A₁ = 10 cm²','A₂ = 200 cm²'),K(dict(F1=50,A1=50,A2=200),'F₁ = 50 N','A₁ = 50 cm²','A₂ = 200 cm²')],
  lambda s:s['F1']*s['A2']/s['A1'],'N',0,['A₂/A₁ oranı büyüdükçe F₂ büyür.','Kuvvet kazanılır, enerji kazanılmaz: küçük piston daha uzun yol alır.'],['“Hidrolik sistem enerji üretir.” Yalnız kuvvet–yol değiş tokuşu yapar.'])])
D1,D2='Dalga Hareketi','Ses ve Dalga Olayları'
def yolfark(s):
    d=s['d'];return abs(hypot(1+d/2,2.2)-hypot(1-d/2,2.2))/s['lam']
LAB['dalga']=dict(ad='Dalga Laboratuvarı',url='dalga-laboratuvari.html',kisa='Dalga',at_etiket=AT,
 gruplar='<strong>Dalga Hareketi</strong> (İp Dalgası, Girişim, Doppler) ve <strong>Ses ve Dalga Olayları</strong> (Duran Dalga, Tek Yarıkta Kırınım, Ses Şiddeti ve Desibel)',
 sinir=['İpte enerji kaybı yoktur; dalga sürati kaydırıcıdaki sabit değerdir.','Girişimde iki kaynak noktasal kabul edilir.','Doppler modunda ses sürati 340 m/s alınır.','Ses düzeyi, kaynağın her yöne eşit yaydığı ve ortamın sesi soğurmadığı varsayımıyla hesaplanır.','Sınav ya da ölçme amaçlı kullanımdan önce kendi sınıfınızda bir deneme yapmanızı öneririz.'],
 deneyler=[
 M('ip','İp dalgası',(2,5,3,3),'λ = v/f bağıntısını göstermek.',yol(D1,'İp Dalgası'),'Frekans f, genlik A ve dalga sürati v ayarlanır.',G('λ','m','λ = v/f'),
  [K(dict(f=1,A=0.15,v=4),'f = 1 Hz','A = 0,15 m','v = 4 m/s'),K(dict(f=2,A=0.15,v=4),'f = 2 Hz','A = 0,15 m','v = 4 m/s'),K(dict(f=1,A=0.15,v=8),'f = 1 Hz','A = 0,15 m','v = 8 m/s'),K(dict(f=1,A=0.3,v=4),'f = 1 Hz','A = 0,30 m','v = 4 m/s')],
  lambda s:s['v']/s['f'],'m',2,['Frekans 2 katına çıkınca dalga boyu yarıya iner.','Genlik dalga boyunu değiştirmez.'],['“Frekans artınca dalga daha hızlı gider.” Sürat ortama bağlıdır.']),
 M('girisim','Girişim',(2,6,5,3),'Yol farkının dalga boyu cinsinden değerinin girişim türünü belirlediğini göstermek.',yol(D1,'Girişim'),'Dalga boyu λ ve kaynaklar arası uzaklık d ayarlanır; faz farkı 0° kalsın. P noktasını taşıma (x = 1,0 m, y = 2,2 m).',G('Δr/λ','λ','Δr/λ = |r₁ − r₂|/λ'),
  [K(dict(lam=0.6,d=1.5,faz=0),'λ = 0,60 m','d = 1,5 m'),K(dict(lam=0.3,d=1.5,faz=0),'λ = 0,30 m','d = 1,5 m'),K(dict(lam=1.2,d=1.5,faz=0),'λ = 1,20 m','d = 1,5 m'),K(dict(lam=0.6,d=3.0,faz=0),'λ = 0,60 m','d = 3,0 m')],
  yolfark,'λ',2,['Yol farkı tam sayıya yakınsa yapıcı, buçuklu sayıya yakınsa yıkıcı girişim olur.'],['“İki dalga üst üste gelince hep güçlenir.” Faza göre birbirini sönümleyebilir.'],
  not_='Kaynaklar (−d/2, 0) ve (+d/2, 0) noktalarındadır; r₁ ve r₂’yi Pisagor ile hesapla.'),
 M('doppler','Doppler olayı',(2,5,4,3),'Yaklaşan kaynağın sesinin daha yüksek frekansta duyulduğunu hesapla göstermek.',yol(D1,'Doppler'),'Kaynağın frekansı fk ve sürati vk ayarlanır; ses sürati 340 m/s.',G('f′','Hz','f′ = f·340/(340 − v<sub>k</sub>)'),
  [K(dict(fk=500,vk=0),'f = 500 Hz','vk = 0'),K(dict(fk=500,vk=100),'f = 500 Hz','vk = 100 m/s'),K(dict(fk=500,vk=170),'f = 500 Hz','vk = 170 m/s'),K(dict(fk=200,vk=170),'f = 200 Hz','vk = 170 m/s')],
  lambda s:s['fk']*340/(340-s['vk']),'Hz',0,['Kaynak dururken duyulan frekans kaynağınkine eşittir.','Sesin yarısı süratle yaklaşan kaynak 2 kat frekansla duyulur.'],['“Doppler olayında kaynağın frekansı değişir.” Değişen, dinleyiciye ulaşan dalgaların sıklığıdır.']),
 E('duran',0,'Duran dalga',(2,5,3,3),'İki ucu bağlı telde f = nv/2L bağıntısını göstermek.',yol(D2,'Duran Dalga'),'Harmonik sayısı n, sürat v ve tel uzunluğu L ayarlanır.',G('f','Hz','f = nv/2L'),
  [K(dict(n=1,v=40,L=1.0),'n = 1','v = 40 m/s','L = 1,0 m'),K(dict(n=3,v=40,L=1.0),'n = 3','v = 40 m/s','L = 1,0 m'),K(dict(n=1,v=80,L=1.0),'n = 1','v = 80 m/s','L = 1,0 m'),K(dict(n=1,v=40,L=2.0),'n = 1','v = 40 m/s','L = 2,0 m')],
  lambda s:s['n']*s['v']/(2*s['L']),'Hz',1,['Frekans n ve v ile doğru, L ile ters orantılıdır.'],['“Duran dalgada dalga durur, enerji yoktur.” İki zıt yönlü dalganın toplamıdır; karın noktaları titreşir.']),
 E('kirinim',1,'Tek yarıkta kırınım',(2,5,5,3),'Yarık daraldıkça orta aydınlık saçağın genişlediğini göstermek.',yol(D2,'Tek Yarıkta Kırınım'),'Dalga boyu λ, yarık genişliği a ve perde uzaklığı D ayarlanır.',G('w','cm','w = 2D·tanθ, sinθ = λ/a'),
  [K(dict(lam=550,a=10,D=1.5),'λ = 550 nm','a = 10 µm','D = 1,5 m'),K(dict(lam=550,a=5,D=1.5),'λ = 550 nm','a = 5 µm','D = 1,5 m'),K(dict(lam=400,a=10,D=1.5),'λ = 400 nm','a = 10 µm','D = 1,5 m'),K(dict(lam=700,a=10,D=1.5),'λ = 700 nm','a = 10 µm','D = 1,5 m')],
  lambda s:200*s['D']*tan(asin(s['lam']/1000/s['a'])),'cm',1,['Yarık yarıya inince orta saçak yaklaşık 2 kat genişler.','Kırmızı ışık maviden daha çok yayılır.'],['“Yarık daraldıkça desen de daralır.” Tersine, genişler.']),
 E('desibel',2,'Ses şiddeti ve desibel',(2,5,5,3),'Ses düzeyinin uzaklık ve güçle logaritmik değiştiğini göstermek.',yol(D2,'Ses Şiddeti ve Desibel'),'Kaynağın gücü P ve uzaklık r ayarlanır.',G('β','dB','β = 10·log(I/10⁻¹²), I = P/4πr²'),
  [K(dict(P=1.0,r=10),'P = 1 W','r = 10 m'),K(dict(P=1.0,r=20),'P = 1 W','r = 20 m'),K(dict(P=10.0,r=10),'P = 10 W','r = 10 m'),K(dict(P=1.0,r=1),'P = 1 W','r = 1 m')],
  lambda s:10*log10(s['P']/(4*pi*s['r']**2)/1e-12),'dB',0,['Uzaklık 2 katına çıkınca düzey yaklaşık 6 dB azalır.','Güç 10 katına çıkınca düzey 10 dB artar.'],['“Güç 2 katına çıkarsa desibel de 2 katına çıkar.” Yaklaşık 3 dB artar.'])])
A1,A2='Devre ve Alan','Alternatif Akım ve Devreler'
def akim(s):
    t=s['_secs'][0];a,b,c=s['R1'],s['R2'],s['R3']
    es=a+b+c if t=='Seri' else 1/(1/a+1/b+1/c) if t=='Paralel' else a+b*c/(b+c)
    return s['V']/es
LAB['elektrik']=dict(ad='Elektrik Laboratuvarı',url='elektrik-laboratuvari.html',kisa='Elektrik',at_etiket=AT,
 gruplar='<strong>Devre ve Alan</strong> (Devre, Elektrik Alan, Sığaç) ve <strong>Alternatif Akım ve Devreler</strong> (Alternatif Akım, RLC Rezonansı, Transformatör, RC Devresi, Kirchhoff)',
 sinir=['Üreteç, tel ve ölçü aletleri idealdir; iç direnç yoktur.','Yükler noktasal alınır ve k = 9·10⁹ N·m²/C² kullanılır.','Kondansatörde kenar etkileri ihmal edilir; transformatör kayıpsızdır.','Bu benzetim gerçek devre kurma ve elektrik güvenliği eğitiminin yerine geçmez.'],
 deneyler=[
 M('devre','Direnç devreleri',(2,6,5,3),'Seri, paralel ve karışık bağlamada ana kol akımını Ohm yasasıyla bulmak.','<strong>Devre ve Alan</strong> grubundan <strong>Devre</strong> sekmesini seç.','Bağlanma türünü devre ayarlarındaki düğmelerle seç; V, R₁, R₂, R₃ kaydırıcılarla ayarlanır. Anahtar kapalı olsun.',G('I','A','I = V/R<sub>eş</sub>'),
  [K(dict(V=12,R1=2,R2=4,R3=6),'Seri, V = 12 V','R = 2, 4, 6 Ω',secs=['Seri']),K(dict(V=12,R1=2,R2=4,R3=6),'Paralel, V = 12 V','R = 2, 4, 6 Ω',secs=['Paralel']),K(dict(V=12,R1=2,R2=4,R3=6),'Karışık, V = 12 V','R = 2, 4, 6 Ω',secs=['Karışık']),K(dict(V=24,R1=2,R2=4,R3=6),'Seri, V = 24 V','R = 2, 4, 6 Ω',secs=['Seri'])],
  akim,'A',2,['Paralelde eşdeğer direnç en küçük, ana kol akımı en büyüktür.','Gerilim 2 katına çıkınca akım 2 katına çıkar.'],['“Akım dirençlerden geçtikçe tükenir.” Seri devrede her yerde aynıdır.']),
 M('alan','Elektrik alanı ve Coulomb kuvveti',(2,5,4,3),'Yükler arası kuvvetin yüklerle doğru, uzaklığın karesiyle ters orantılı olduğunu göstermek.','<strong>Devre ve Alan</strong> grubundan <strong>Elektrik Alan</strong> sekmesini seç.','q₁, q₂ (µC) ve r (cm) ayarlanır. Kuvvetin büyüklüğü sorulur.',G('F','N','F = k|q₁q₂|/r²'),
  [K(dict(q1=4,q2=-4,r=40),'q₁ = 4, q₂ = −4 µC','r = 40 cm'),K(dict(q1=4,q2=-4,r=20),'q₁ = 4, q₂ = −4 µC','r = 20 cm'),K(dict(q1=8,q2=-4,r=40),'q₁ = 8, q₂ = −4 µC','r = 40 cm'),K(dict(q1=4,q2=4,r=40),'q₁ = 4, q₂ = 4 µC','r = 40 cm')],
  lambda s:90*abs(s['q1']*s['q2'])/s['r']**2,'N',2,['Uzaklık yarıya inince kuvvet 4 katına çıkar.','İşaret değişince büyüklük değişmez, yön değişir.'],['“Büyük yük küçük yüke daha büyük kuvvet uygular.” Kuvvetler eşit büyüklüktedir.']),
 M('siga','Kondansatör',(2,5,4,3),'Sığanın plaka alanı, aralık ve dielektrik katsayısına bağlılığını göstermek.','<strong>Devre ve Alan</strong> grubundan <strong>Sığaç</strong> sekmesini seç.','A (cm²), d (mm), κ ve U ayarlanır. Üreteç bağlı kalsın.',G('C','pF','C = ε₀κA/d'),
  [K(dict(A=200,d=2,k=1,U=12),'A = 200 cm²','d = 2 mm','κ = 1'),K(dict(A=200,d=1,k=1,U=12),'A = 200 cm²','d = 1 mm','κ = 1'),K(dict(A=400,d=2,k=1,U=12),'A = 400 cm²','d = 2 mm','κ = 1'),K(dict(A=200,d=2,k=4,U=12),'A = 200 cm²','d = 2 mm','κ = 4')],
  lambda s:0.8854*s['k']*s['A']/s['d'],'pF',1,['Aralık yarıya inince ya da alan 2 katına çıkınca sığa 2 katına çıkar.','κ = 4 olunca sığa 4 katına çıkar.'],['“Gerilim artınca sığa artar.” Sığa geometriye ve dielektriğe bağlıdır.']),
 E('ac',0,'Alternatif akım',(1,4,3,3),'Etkin gerilimin en büyük gerilimin 1/√2 katı olduğunu göstermek.',yol(A2,'Alternatif Akım'),'En büyük gerilim, direnç ve frekans ayarlanır.',G('V<sub>etkin</sub>','V','V = V<sub>m</sub>/√2'),
  [K(dict(Vm=100,R=50,f=50),'Vm = 100 V','f = 50 Hz'),K(dict(Vm=200,R=50,f=50),'Vm = 200 V','f = 50 Hz'),K(dict(Vm=100,R=50,f=100),'Vm = 100 V','f = 100 Hz'),K(dict(Vm=325,R=50,f=50),'Vm = 325 V','f = 50 Hz')],
  lambda s:s['Vm']/sqrt(2),'V',1,['Frekans etkin değeri değiştirmez.','325 V tepe değeri yaklaşık 230 V etkin değere karşılık gelir.'],['“Alternatif gerilimin ortalaması sıfırsa güç de sıfırdır.” Güç her yarım periyotta aktarılır.']),
 E('rlc',1,'RLC rezonansı',(2,5,5,3),'Rezonans frekansının L ve C ile belirlendiğini göstermek.',yol(A2,'RLC Rezonansı'),'f, L, C ve R ayarlanır.',G('f₀','Hz','f₀ = 1/(2π√(LC))'),
  [K(dict(f=60,L=100,C=50,R=20),'L = 100 mH','C = 50 µF','R = 20 Ω'),K(dict(f=60,L=100,C=200,R=20),'L = 100 mH','C = 200 µF','R = 20 Ω'),K(dict(f=60,L=200,C=50,R=20),'L = 200 mH','C = 50 µF','R = 20 Ω'),K(dict(f=60,L=100,C=50,R=100),'L = 100 mH','C = 50 µF','R = 100 Ω')],
  lambda s:1/(2*pi*sqrt(s['L']/1000*s['C']*1e-6)),'Hz',0,['C 4 katına çıkınca f₀ yarıya iner.','R rezonans frekansını değiştirmez.'],['“Direnç büyürse rezonans frekansı düşer.” R yalnız tepenin yüksekliğini ve genişliğini etkiler.']),
 E('trafo',2,'Transformatör',(1,4,3,3),'Gerilim oranının sarım oranına eşit olduğunu göstermek.',yol(A2,'Transformatör'),'V₁, N₁ ve N₂ ayarlanır.',G('V₂','V','V₂ = V₁·N₂/N₁'),
  [K(dict(V1=120,N1=1000,N2=500),'V₁ = 120 V','N₁ = 1000','N₂ = 500'),K(dict(V1=120,N1=1000,N2=2000),'V₁ = 120 V','N₁ = 1000','N₂ = 2000'),K(dict(V1=230,N1=2000,N2=100),'V₁ = 230 V','N₁ = 2000','N₂ = 100'),K(dict(V1=10,N1=100,N2=2000),'V₁ = 10 V','N₁ = 100','N₂ = 2000')],
  lambda s:s['V1']*s['N2']/s['N1'],'V',1,['N₂ > N₁ ise gerilim yükselir, N₂ < N₁ ise düşer.'],['“Yükseltici transformatör gücü de artırır.” İdeal transformatörde güç korunur.']),
 E('rc',3,'RC devresi',(2,5,3,3),'Zaman sabitinin τ = RC olduğunu ve üreteç geriliminden bağımsız olduğunu göstermek.',yol(A2,'RC Devresi'),'V, R (kΩ) ve C (µF) ayarlanır.',G('τ','s','τ = R·C'),
  [K(dict(V=9,R=20,C=200),'V = 9 V','R = 20 kΩ','C = 200 µF'),K(dict(V=9,R=40,C=200),'V = 9 V','R = 40 kΩ','C = 200 µF'),K(dict(V=9,R=20,C=500),'V = 9 V','R = 20 kΩ','C = 500 µF'),K(dict(V=12,R=20,C=200),'V = 12 V','R = 20 kΩ','C = 200 µF')],
  lambda s:s['R']*s['C']/1000,'s',2,['R ya da C büyüyünce dolma yavaşlar.','Üreteç gerilimi τ’yu değiştirmez.'],['“Kondansatör bir τ sonunda tam dolar.” Yaklaşık yüzde 63’üne ulaşır.']),
 E('kirchhoff',4,'Kirchhoff kuralları',(2,6,7,3),'İki üreteçli devrede düğüm ve ilmek kurallarını uygulamak.',yol(A2,'Kirchhoff Kuralları'),'ε₁, ε₂, R₁, R₂, R₃ ayarlanır.',G('I₃','A','Düğüm ve ilmek kurallarıyla I₃'),
  [K(dict(E1=12,E2=6,R1=2,R2=2,R3=2),'ε₁ = 12 V, ε₂ = 6 V','R₁ = R₂ = R₃ = 2 Ω'),K(dict(E1=12,E2=0,R1=2,R2=2,R3=2),'ε₁ = 12 V, ε₂ = 0','R₁ = R₂ = R₃ = 2 Ω'),K(dict(E1=6,E2=6,R1=4,R2=4,R3=2),'ε₁ = ε₂ = 6 V','R₁ = R₂ = 4 Ω, R₃ = 2 Ω'),K(dict(E1=12,E2=12,R1=3,R2=6,R3=6),'ε₁ = ε₂ = 12 V','R₁ = 3, R₂ = 6, R₃ = 6 Ω')],
  lambda s:(s['E1']/s['R1']+s['E2']/s['R2'])/(1/s['R1']+1/s['R2']+1/s['R3'])/s['R3'],'A',2,['Düğüme giren akımların toplamı çıkanların toplamına eşittir.'],['“Her üreteç kendi akımını ötekinden bağımsız belirler.” Akımlar ortak koldaki gerilime bağlıdır.'])])
