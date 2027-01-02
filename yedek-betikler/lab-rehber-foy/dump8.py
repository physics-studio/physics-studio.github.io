from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':1220,'height':660})
    for lab in sys.argv[1:]:
        g.goto('http://localhost:8891/%s-laboratuvari.html'%lab,wait_until='networkidle')
        print('==',lab)
        print(g.evaluate("()=>EKCFG.modlar.map(m=>m.id+' sec='+JSON.stringify(m.sec||null)+' ayar='+JSON.stringify(m.ayar.map(a=>[a[0],a[2],a[3],a[4],a[7]]))+'\\n   sonuc='+(m.deney?m.deney.sonuc.toString():'')+'\\n   hane='+(m.deney&&m.deney.hane)+'  ipucu='+m.ipucu).join('\\n')"))
