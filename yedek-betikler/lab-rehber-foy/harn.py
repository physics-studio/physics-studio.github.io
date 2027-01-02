from playwright.sync_api import sync_playwright
import json
B='http://localhost:8891/'
def olc(lab,mod,set_,secs=(),tahmin='1',bekle=90):
    """Laboratuvarin kendi deney akisiyla sonucu oku. set_: {anahtar:deger} (d_ kaydiricilari), secs: [(oz,deger)]"""
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        g=b.new_page(viewport={'width':1220,'height':660})
        g.goto(B+lab+'-laboratuvari.html',wait_until='networkidle')
        g.click('#konular [data-m=%s]'%mod); g.wait_for_timeout(150)
        g.click('[data-p=deney]'); g.click('#deney [data-d=basla]'); g.wait_for_timeout(200)
        for oz,dg in secs:
            g.click('#deney [data-sec=%s][data-deger="%s"]'%(oz,dg)); g.wait_for_timeout(100)
        for k,v in set_.items():
            ok=g.evaluate("""([k,v])=>{const e=document.getElementById('d_'+k);if(!e)return false;e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));return +e.value}""",[k,v])
            if ok is False: raise Exception('kaydirici yok d_'+k)
            if abs(ok-v)>1e-9: raise Exception('deger uymadi %s %s->%s'%(k,v,ok))
        g.fill('#d_tahmin',tahmin)
        g.click('#deney button.ana'); 
        g.wait_for_function("()=>deney.adim==='sonuc'",timeout=bekle*1000)
        r=g.evaluate("deney.simdi.sonuc")
        b.close(); return r
if __name__=='__main__':
    print(olc('cember','yatay',{'m':0.5,'r':1,'v':4}))
    print(olc('cember','viraj',{'rv':50,'vv':15,'th':0,'mu':0.6,'g':9.8}))
    print(olc('sarkac','basit',{'L':1,'a0':20,'m':1,'g':9.8}))
