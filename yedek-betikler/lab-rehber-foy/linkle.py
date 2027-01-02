import sys,re
S='/home/claude/physics-studio.github.io/site/'
CSSR='#atisLab .sinif-baglanti{margin:10px 2px 4px;font-size:13px;color:var(--soluk)}#atisLab .sinif-baglanti a{color:var(--vurgu);text-decoration:underline;text-underline-offset:2px}\n'
def yap(slug):
    f=S+slug+'-laboratuvari.html'; h=open(f,encoding='utf-8').read()
    if 'sinif-baglanti' in h: print(slug,'zaten var'); return
    P='<p class="sinif-baglanti"><a href="%s-laboratuvari-foy.html">Öğrenci deney föyü</a> · <a href="%s-laboratuvari-ogretmen-rehberi.html">Öğretmen rehberi</a></p>'%(slug,slug)
    a='<section class="panel" id="formuller" hidden></section>\n'
    assert h.count(a)==1,slug
    h=h.replace(a,a+P+'\n')
    b='id="ek_formuller" hidden></section></div></div>'
    assert h.count(b)==1,slug+' ek'
    h=h.replace(b,'id="ek_formuller" hidden></section>'+P+'</div></div>')
    k='#atisLab #zoom{position:absolute'
    assert h.count(k)==1,slug+' css'
    h=h.replace(k,CSSR+k)
    open(f,'w',encoding='utf-8').write(h); print(slug,'bağlantı eklendi')
def sitemap(slug,tarih='2027-01-01'):
    f=S+'sitemap.xml'; m=open(f,encoding='utf-8').read()
    ana='  <url><loc>https://physicsstudio.com.tr/%s-laboratuvari.html</loc><lastmod>'%slug
    assert m.count(ana)==1,slug+' sitemap'
    m=re.sub(r'(<loc>https://physicsstudio\.com\.tr/%s-laboratuvari\.html</loc><lastmod>)[0-9-]+'%slug,r'\g<1>'+tarih,m)
    yeni=''.join('  <url><loc>https://physicsstudio.com.tr/%s-laboratuvari-%s.html</loc><lastmod>%s</lastmod></url>\n'%(slug,x,tarih) for x in ('foy','ogretmen-rehberi') if '%s-laboratuvari-%s.html'%(slug,x) not in m)
    i=m.index(ana); j=m.index('\n',i)+1
    m=m[:j]+yeni+m[j:]
    open(f,'w',encoding='utf-8').write(m)
for s in sys.argv[1:]: yap(s); sitemap(s)
