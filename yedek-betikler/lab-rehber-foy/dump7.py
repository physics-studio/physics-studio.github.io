from playwright.sync_api import sync_playwright
import json
labs=['akiskan','cember','dalga','elektrik','enerji','manyetizma','optik','sarkac','termodinamik','kuvvet','modern-fizik','uzay-astronomi']
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':1220,'height':660})
    for l in labs:
        g.goto('http://localhost:8891/%s-laboratuvari.html'%l,wait_until='networkidle')
        r=g.evaluate("()=>{try{return {ad:EKCFG.ad,anaGrup:EKCFG.anaGrup,ekGrup:EKCFG.ekGrup,modlar:EKCFG.modlar.map(m=>({id:m.id,ad:m.ad,ipucu:m.ipucu,ayar:m.ayar,sec:m.sec&&Object.keys(m.sec),deney:m.deney?{baslik:m.deney.baslik,soru:m.deney.soru,birim:m.deney.birim,hane:m.deney.hane,sorular:m.deney.sorular}:null}))}}catch(e){return {err:String(e)}}}")
        out[l]=r
        print('==',l,r.get('err') or (r['ad'],r['ekGrup'],len(r['modlar'])))
        for m in r.get('modlar',[]): print('   ',m['id'],'|',m['ad'],'|',[a[0]+':'+str(a[7] if len(a)>7 else '') for a in m['ayar']],'|',(m['deney'] or {}).get('soru'))
json.dump(out,open('ek_meta.json','w'),ensure_ascii=False,indent=1)
