from playwright.sync_api import sync_playwright
import sys
lab,mod=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':1220,'height':660})
    g.goto('http://localhost:8891/%s-laboratuvari.html'%lab,wait_until='networkidle')
    print(g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>(b.id||'')+'|'+(b.dataset.m||b.dataset.ek||b.dataset.em||b.dataset.g||'')+'|'+b.textContent.trim().slice(0,22)).join('  ;  ')"))
    g.evaluate("EK.modSec&&0")
    try:
        g.evaluate("EK.git('%s')"%mod)
    except Exception as e: print('git hata',str(e)[:100])
    g.wait_for_timeout(300)
    print(g.evaluate("[...document.querySelectorAll('#ek_yan button,#ek_paneller button,#ek_modlar button')].map(b=>(b.id||'')+'|'+Object.entries(b.dataset).map(e=>e.join('=')).join(',')+'|'+b.textContent.trim().slice(0,30)).join('  ;  ')"))
    print(g.evaluate("[...document.querySelectorAll('#ek_yan input')].map(e=>e.id+':'+e.type+'['+e.min+','+e.max+','+e.step+']='+e.value).join(' ')"))
    print(g.evaluate("document.getElementById('ek_yan').innerText.slice(0,500)"))
