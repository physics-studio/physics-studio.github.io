from playwright.sync_api import sync_playwright
labs=['akiskan','cember','dalga','elektrik','enerji','manyetizma','optik','sarkac','termodinamik']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':1220,'height':660})
    for l in labs:
        g.goto('http://localhost:8891/%s-laboratuvari.html'%l,wait_until='networkidle')
        for m in g.evaluate("[...document.querySelectorAll('#konular [data-m]')].map(e=>e.dataset.m)"):
            g.click('#konular [data-m=%s]'%m);g.wait_for_timeout(100)
            g.click('[data-p=deney]');
            if g.query_selector('#deney [data-d=basla]'): g.click('#deney [data-d=basla]')
            g.wait_for_timeout(200)
            r=g.evaluate("()=>({rng:[...document.querySelectorAll('#deney input[type=range]')].map(e=>e.id+'['+e.min+'..'+e.max+'/'+e.step+']='+e.value).join(' '),sec:[...document.querySelectorAll('#deney [data-sec]')].map(b=>b.dataset.sec+'='+b.dataset.deger+':'+b.textContent.trim()).join(' '),btn:[...document.querySelectorAll('#deney button')].map(b=>(b.dataset.d||'')+':'+b.textContent.trim().slice(0,30)).join(' | '),oth:[...document.querySelectorAll('#deney select,#deney input:not([type=range])')].map(e=>e.id+':'+e.type).join(',')})")
            print(l,m,r)
