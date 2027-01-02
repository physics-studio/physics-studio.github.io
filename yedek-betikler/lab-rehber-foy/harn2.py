from playwright.sync_api import sync_playwright
import re
B='http://localhost:8891/'
def _set(g,pref,set_):
    for k,v in set_.items():
        ok=g.evaluate("""([id,v])=>{const e=document.getElementById(id);if(!e)return null;e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));return +e.value}""",[pref+k,v])
        if ok is None: raise Exception('kaydirici yok '+pref+k)
        if abs(ok-v)>1e-9: raise Exception('deger uymadi %s %s->%s'%(k,v,ok))
def _sec(g,root,secs):
    for t in secs:
        g.click('%s button:text-is("%s"):visible'%(root,t)); g.wait_for_timeout(120)
def ol_main(lab,mod,set_,secs=(),tahmin='1',bekle=120):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        g=b.new_page(viewport={'width':1220,'height':660})
        g.goto(B+lab+'-laboratuvari.html',wait_until='networkidle')
        g.click('#konular [data-m=%s]'%mod); g.wait_for_timeout(150)
        g.click('[data-p=deney]'); g.click('#deney [data-d=basla]'); g.wait_for_timeout(200)
        tip={'Seri':'seri','Paralel':'paralel','Karışık':'karma'}
        if mod=='devre':
            for t in secs: g.evaluate("t=>{const b=document.querySelector('[data-tip='+t+']');b.click()}",tip[t])
        else: _sec(g,'#deney',secs)
        _set(g,'d_',set_)
        g.fill('#d_tahmin',tahmin); g.click('#deney [data-d=at]')
        g.wait_for_function("()=>deney.adim==='sonuc'",timeout=bekle*1000)
        r=g.evaluate("deney.simdi.sonuc"); b.close(); return r
def ol_ek(lab,grp,n,set_,secs=(),tahmin='1',bekle=120):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        g=b.new_page(viewport={'width':1220,'height':660})
        g.goto(B+lab+'-laboratuvari.html',wait_until='networkidle')
        g.click('[data-g="%d"]'%grp); g.wait_for_timeout(200); g.click('[data-n="%d"]'%n); g.wait_for_timeout(200)
        g.click('[data-ep=deney]'); g.click('#ek_yan [data-e=basla]'); g.wait_for_timeout(200)
        _sec(g,'#ek_yan',secs); _set(g,'ek_d_',set_)
        g.fill('#ek_tahmin',tahmin); g.click('#ek_yan [data-e=at]')
        g.wait_for_function("()=>/Sonuç/.test(document.getElementById('ek_yan').innerText)",timeout=bekle*1000)
        t=g.evaluate("document.getElementById('ek_yan').innerText"); b.close()
        m=re.search(r'Sonuç:\s*([−\-]?[\d\.,]+)',t)
        return float(m.group(1).replace('−','-').replace(',','.')) if m else t
if __name__=='__main__':
    print(ol_ek('sarkac',1,0,{'m':1,'k':40,'A':15}))
    print(ol_ek('enerji',0,0,{'m1':2,'v1':4,'m2':1,'v2':0},secs=['Yapışarak']) if False else '')
