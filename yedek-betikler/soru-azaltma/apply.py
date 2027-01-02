import json,re,os,sys
R='/home/claude/wt2/'; S=R+'site/'
sec=json.load(open('/home/claude/bd/sq/secim.json'))
kept={k:v for k,v in sec.items() if v['tur']=='kalan'}
ileri={k:v for k,v in sec.items() if v['tur']=='ileri'}
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
NOTE_DESC=lambda ad: '%s konusunda şu an soru bulunmuyor. Konu anlatımı ve simülasyon bağlantıları bu sayfada.'%ad
# 1) soru sayfaları
for k,v in sec.items():
    p=S+'sorular/%s.html'%k; s=rd(p); ad=v['ad']
    if v['tur']=='kalan':
        arts=re.findall(r'<article class="qcard".*?</article>',s,re.S)
        n=len(v['kalan']); out=[]
        for a in arts:
            i=int(re.search(r'id="s(\d+)"',a).group(1))
            if i in v['kalan']: out.append(a)
        assert len(out)==n,(k,len(out),n)
        for x,a in enumerate(out,1):
            na=re.sub(r'Soru \d+ / \d+','Soru %d / %d'%(x,n),a)
            s=s.replace(a,'@@A%d@@'%x,1) if False else s
            out[x-1]=(a,na)
        # remove all, then insert kept in order
        first=s.index(arts[0]); last=s.index(arts[-1])+len(arts[-1])
        s=s[:first]+'\n'.join(na for a,na in out)+s[last:]
        s=s.replace('data-total="%d"'%len(arts),'data-total="%d"'%n,1)
        s=re.sub(r'(<b class="qc">0</b>) / \d+',r'\1 / %d'%n,s,1)
        s=re.sub(r'<p class="qintro">\d+ soruluk test\.','<p class="qintro">%d soruluk test.'%n,s,1)
        s=re.sub(r'konusunda \d+ adet 5 şıklı soru','konusunda %d adet 5 şıklı soru'%n,s)
    else:
        i0=s.index('<div class="quiz"'); sc=s.index("<script>(function(){var q=document.querySelector('.quiz')")
        se=s.index('</script>',sc)+len('</script>')
        s=s[:i0]+'<p class="qintro" data-soru-yok>Bu konuda şu an soru yok. Konunun anlatımını okuyabilir, simülasyonla deneyebilirsin.</p>'+s[se:]
        s=re.sub(r'<p class="qintro">.*?</p>','',s,1)  # eski giriş metni
        s=re.sub(r'(<meta name="description" content=")[^"]*"',r'\g<1>%s"'%NOTE_DESC(ad),s,1)
        s=re.sub(r'(<meta property="og:description" content=")[^"]*"',r'\g<1>%s"'%NOTE_DESC(ad),s,1)
        s=s.replace('<meta charset="UTF-8">','<meta charset="UTF-8">\n<meta name="robots" content="noindex,follow">',1)
    wr(p,s)
# 2) konu sayfaları
for k,v in sec.items():
    p=S+'konu/%s.html'%k; s=rd(p)
    i=s.index('<details class="sec" id="sorular">'); j=s.index('</details>',i)+len('</details>')
    blok=s[i:j]
    if v['tur']=='kalan':
        n=len(v['kalan']); nb=blok.replace('5 soru','%d soru'%n).replace('data-nq="5"','data-nq="%d"'%n)
        assert nb!=blok
    else:
        nb=('<details class="sec" id="sorular"><summary><h2>Sorular</h2><span class="secbadge">Soru yok</span></summary>'
            '<div class="secbody"><p>Bu konuda şu an soru yok.</p><span hidden data-nq="0"></span></div></details>')
    wr(p,s[:i]+nb+s[j:])
# 3) hepsi.json, gunluk.json
h=json.load(open(S+'sb/hepsi.json'))
h['q']=[q for q in h['q'] if q['k'] in kept and q['i'] in kept[q['k']]['kalan']]
h['u']=[dict(x,t=[t for t in x['t'] if t in kept]) for x in h['u']]
h['u']=[x for x in h['u'] if x['t']]
h['l']={k:v for k,v in h['l'].items() if k in kept}
print('hepsi u/l tipi',type(h['u']),type(h['l']))
json.dump(h,open(S+'sb/hepsi.json','w'),ensure_ascii=False,separators=(',',':'))
g=json.load(open(S+'sb/gunluk.json'))
g2=[x for x in g if x[0] in kept and x[1] in kept[x[0]]['kalan']]
json.dump(g2,open(S+'sb/gunluk.json','w'),ensure_ascii=False,separators=(',',':'))
print('gunluk',len(g),'->',len(g2),'hepsi',len(h['q']))

# 4) sorular.html
p=S+'sorular.html'; s=rd(p); nk=len(kept); nq=sum(len(v['kalan']) for v in kept.values())
for k in ileri:
    s,c=re.subn(r'<a class="qlink"[^>]*href="sorular/%s\.html">.*?</a>'%k,'',s,count=1,flags=re.S); assert c==1,k
s,c=re.subn(r'<section class="qunit"><h2>[^<]*</h2><div class="qgrid"></div></section>','',s); print('bos unite',c)
for k,v in kept.items():
    s,c=re.subn(r'(href="sorular/%s\.html">.*?<span>)\d+ soru(</span></a>)'%k,r'\g<1>%d soru\2'%len(v['kalan']),s,count=1,flags=re.S); assert c==1,k
s=s.replace('142 konuda toplam <b>707 soru</b>','%d konuda toplam <b>%d soru</b>'%(nk,nq))
s=s.replace('142 fizik konusunda 5 şıklı','%d fizik konusunda 5 şıklı'%nk)
wr(p,s); print('sorular.html',nk,nq,s.count('class="qlink"'))
# 5) test.html
p=S+'test.html'; s=rd(p); s=s.replace('707 fizik sorusundan','%d fizik sorusundan'%nq).replace('707 sorudan','%d sorudan'%nq); wr(p,s)
# 6) sitemap
p=S+'sitemap.xml'; s=rd(p)
for k in ileri:
    s,c=re.subn(r'\s*<url><loc>https://physicsstudio\.com\.tr/sorular/%s\.html</loc>[^\n]*</url>'%k,'',s); assert c==1,k
T='2027-01-01'
for k in kept:
    s,c=re.subn(r'(<loc>https://physicsstudio\.com\.tr/sorular/%s\.html</loc><lastmod>)[0-9-]+'%k,r'\g<1>'+T,s); assert c==1,k
for k in sec:
    s,c=re.subn(r'(<loc>https://physicsstudio\.com\.tr/konu/%s\.html</loc><lastmod>)[0-9-]+'%k,r'\g<1>'+T,s); assert c==1,k
for pg in ('sorular','test'):
    s,c=re.subn(r'(<loc>https://physicsstudio\.com\.tr/%s\.html</loc><lastmod>)[0-9-]+'%pg,r'\g<1>'+T,s); assert c==1,pg
wr(p,s)
# 7) önceki/sonraki test zinciri: kaldırılan konular atlanır
import subprocess
def orig(k): return subprocess.run(['git','-C',R,'show','HEAD:site/sorular/%s.html'%k],capture_output=True,text=True,encoding='utf-8').stdout
nx={};pv={};ad={}
for k in sec:
    s=orig(k); m=re.search(r'<a class="pn-n" href="([a-z0-9]+)\.html"',s)
    if m: nx[k]=m.group(1)
    m=re.search(r'<a class="pn-p" href="([a-z0-9]+)\.html"',s)
    if m: pv[k]=m.group(1)
for k,p_ in pv.items(): nx.setdefault(p_,k)   # bazı sayfalarda 'sonraki' bağlantısı eksik; karşı taraftan tamamla
first=[k for k in sec if not re.search(r'class="pn-p"',orig(k))]; assert len(first)==1,first
zincir=[first[0]]
while zincir[-1] in nx: zincir.append(nx[zincir[-1]])
assert set(zincir)==set(sec),(len(zincir),len(sec))
yeni=[k for k in zincir if k in kept]
for x,k in enumerate(yeni):
    p=S+'sorular/%s.html'%k; s=rd(p)
    a=('<a class="pn-p" href="%s.html" rel="prev"><small>← Önceki test</small>%s</a>'%(yeni[x-1],sec[yeni[x-1]]['ad'])) if x else '<span></span>'
    b=('<a class="pn-n" href="%s.html" rel="next"><small>Sonraki test →</small>%s</a>'%(yeni[x+1],sec[yeni[x+1]]['ad'])) if x<len(yeni)-1 else '<span></span>'
    s,c=re.subn(r'(<nav class="pn" aria-label="Önceki ve sonraki test">).*?(</nav>)',lambda m:m.group(1)+a+b+m.group(2),s,count=1,flags=re.S); assert c==1,k
    wr(p,s)
for k in ileri:
    p=S+'sorular/%s.html'%k; s=rd(p)
    s,c=re.subn(r'<nav class="pn" aria-label="Önceki ve sonraki test">.*?</nav>','',s,count=1,flags=re.S); assert c==1,k
    wr(p,s)
print('zincir',len(zincir),'->',len(yeni))
# 8) kapsam.py
p=R+'.github/kapsam.py'; s=rd(p)
a="soru = var('sorular', k + '.html')"
b="soru = var('sorular', k + '.html') and 'data-soru-yok' not in oku(os.path.join(kok, 'sorular', k + '.html'))  # \"bu konuda şu an soru yok\" sayfası soru sayfası sayılmaz"
assert a in s; wr(p,s.replace(a,b))
