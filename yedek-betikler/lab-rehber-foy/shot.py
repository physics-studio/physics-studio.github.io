import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
B='http://localhost:8891/'; O='/home/claude/onizleme/'
V=[('PC',1366,768),('Tablet 1220x660',1220,660),('Telefon',390,844)]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
def sheet(rows,out):
    ims=[]
    for title,paths in rows:
        tiles=[Image.open(p).convert('RGB') for p in paths]
        H=660; tiles=[t.resize((int(t.width*H/t.height),H)) for t in tiles]
        W=sum(t.width for t in tiles)+20*(len(tiles)+1)
        c=Image.new('RGB',(W,H+70),'#6b6258'); d=ImageDraw.Draw(c); d.text((20,18),title,font=F,fill='white')
        x=20
        for t in tiles: c.paste(t,(x,60)); x+=t.width+20
        ims.append(c)
    W=max(i.width for i in ims); c=Image.new('RGB',(W,sum(i.height for i in ims)),'#6b6258'); y=0
    for i in ims: c.paste(i,(0,y)); y+=i.height
    c.save(out,quality=85)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for sl,ad in [a.split('=') for a in sys.argv[1:]]:
        rows={'Öğrenci föyü':[], 'Öğretmen rehberi':[], 'Laboratuvar sayfasındaki bağlantı':[]}
        for i,(vn,w,h) in enumerate(V):
            g=b.new_page(viewport={'width':w,'height':h},is_mobile=(w<500),has_touch=(w<500)); err=[]
            g.on('pageerror',lambda e:err.append(str(e)))
            for key,url in (('Öğrenci föyü','foy.html'),('Öğretmen rehberi','ogretmen-rehberi.html'),('Laboratuvar sayfasındaki bağlantı',None)):
                g.goto(B+sl+'-laboratuvari'+('-'+url if url else '.html'),wait_until='load'); g.wait_for_timeout(700)
                if url:
                    sel='#d-basit table, section.deney table' if url=='foy.html' else 'section.deney .tw:last-of-type, section.deney table'
                    pth0='/tmp/a3s/t-%s-%d-%d.png'%(sl,i,len(key))
                    g.screenshot(path=pth0); rows[key].append(pth0)
                    g.evaluate("(()=>{const s=[...document.querySelectorAll('section.deney')].find(x=>x.offsetParent);const t=s&&s.querySelector('table');if(t){t.scrollIntoView({block:'start'});scrollBy(0,-150)}})()"); g.wait_for_timeout(300)
                else:
                    g.evaluate("(()=>{const e=[...document.querySelectorAll('.sinif-baglanti')].find(x=>x.offsetParent);if(e)e.scrollIntoView({block:'center'})})()"); g.wait_for_timeout(300)
                ov=g.evaluate("document.documentElement.scrollWidth-innerWidth")
                if ov>1: print('YATAY TAŞMA',sl,key,vn,ov)
                pth='/tmp/a3s/s-%s-%d-%s.png'%(sl,i,len(key)); g.screenshot(path=pth); rows[key].append(pth)
            print(sl,vn,'JS hata',err); g.close()
        R=[]
        for k,v in rows.items():
            if len(v)==6: R+=[(ad+' · '+k+' · üst (PC · Tablet · Telefon)',v[0::2]),(ad+' · '+k+' · tablo (PC · Tablet · Telefon)',v[1::2])]
            else: R.append((ad+' · '+k+' (PC · Tablet · Telefon)',v))
        sheet(R,O+'%s-lab.jpg'%sl)
