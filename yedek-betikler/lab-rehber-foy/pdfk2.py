from playwright.sync_api import sync_playwright
from pypdf import PdfReader
import sys,os
B='http://localhost:8891/'
os.makedirs('/tmp/a3s',exist_ok=True)
slugs=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':1280,'height':800});err=[]
    g.on('pageerror',lambda e:err.append(str(e)))
    for sl in slugs:
        for nm,url in (('foy',sl+'-laboratuvari-foy.html#hepsi'),('reh',sl+'-laboratuvari-ogretmen-rehberi.html')):
            r=g.goto(B+url,wait_until='networkidle'); g.wait_for_timeout(300)
            st=r.status
            n=g.evaluate("document.querySelectorAll('section.deney').length")
            g.emulate_media(media='print')
            g.evaluate("window.__yaz=1;window.dispatchEvent(new Event('beforeprint'))")
            mn=g.evaluate("""()=>{let m=99,w=null;document.querySelectorAll('main *').forEach(e=>{if(e.closest('.noprint,.arac,.secim,.crumbs,.lede,.bag'))return;if(!/^(P|LI|TH|TD|LABEL|H1|H2|H3|INPUT|TEXTAREA|A|STRONG|EM|CAPTION)$/.test(e.tagName))return;const cs=getComputedStyle(e);if(cs.display==='none')return;const t=(e.tagName==='INPUT'||e.tagName==='TEXTAREA')||[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!t)return;const f=parseFloat(cs.fontSize)*0.75;if(f<m){m=f;w=e.tagName+':'+(e.textContent||'').slice(0,25)}});return [Math.round(m*100)/100,w]}""")
            pdf='/tmp/a3s/%s-%s.pdf'%(sl,nm)
            g.pdf(path=pdf,prefer_css_page_size=True,print_background=True)
            rd=PdfReader(pdf); tx=[len((pg.extract_text() or '').strip()) for pg in rd.pages]
            print(sl,nm,'http',st,'deney',n,'sayfa',len(rd.pages),'min pt',mn,'boş sayfa' if any(t<50 for t in tx) else 'boş yok')
            g.emulate_media(media='screen')
    print('JS hata',err)
