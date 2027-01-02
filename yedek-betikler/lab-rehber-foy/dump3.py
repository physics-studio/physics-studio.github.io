from playwright.sync_api import sync_playwright
import json
labs=['akiskan','cember','dalga','elektrik','enerji','manyetizma','optik','sarkac','termodinamik']
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':1220,'height':660})
    for l in labs:
        g.goto('http://localhost:8891/%s-laboratuvari.html'%l,wait_until='networkidle')
        out[l]=g.evaluate("()=>({h1:document.querySelector('h1').textContent,D:Object.fromEntries(Object.entries(DENEY).map(([k,v])=>[k,{ad:v.ad,soru:v.soru,SORU:v.SORU}])),F:(typeof FORMUL!=='undefined')?FORMUL:null, tabs:[...document.querySelectorAll('#konular [data-m]')].map(e=>e.dataset.m+'='+e.textContent.trim()),grp:[...document.querySelectorAll('#gruplar [data-g]')].map(e=>e.textContent.trim())})")
json.dump(out,open('lab_meta.json','w'),ensure_ascii=False,indent=1)
for l,v in out.items():
    print('==',l,v['h1'])
    for k,d in v['D'].items(): print(' ',k,d['SORU'])
