from playwright.sync_api import sync_playwright
import sys
lab=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':1220,'height':660})
    g.goto('http://localhost:8891/%s-laboratuvari.html'%lab,wait_until='networkidle')
    g.evaluate("[...document.querySelectorAll('button')].find(b=>/Yay ve|Ses ve|Akış ve|Momentum|Işık Ol|İletim|Dönme ve|Alternatif/.test(b.textContent)).click()")
    g.wait_for_timeout(300)
    print(g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>(b.id||'')+'|'+Object.entries(b.dataset).map(e=>e.join('=')).join(',')+'|'+b.textContent.trim().slice(0,22)).join('  ;  ')"))
    g.evaluate("[...document.querySelectorAll('[data-ep=deney]')].forEach(b=>b.click())")
    g.wait_for_timeout(200)
    print(g.evaluate("document.getElementById('ek_yan').innerText.slice(0,600)"))
    print(g.evaluate("[...document.querySelectorAll('#ek_yan button, #ek_yan input')].map(e=>e.tagName+'#'+e.id+'|'+Object.entries(e.dataset).map(x=>x.join('=')).join(',')+'|'+(e.textContent||'').trim().slice(0,30)).join('  ;  ')"))
    g.click('#ek_yan [data-e=basla]');g.wait_for_timeout(200)
    print(g.evaluate("[...document.querySelectorAll('#ek_yan button, #ek_yan input')].map(e=>e.tagName+'#'+e.id+'|'+e.type+'|'+Object.entries(e.dataset).map(x=>x.join('=')).join(',')+'|'+(e.textContent||'').trim().slice(0,30)).join('  ;  ')"))
    g.fill('#ek_yan input[type=number]','1')
    g.click('#ek_yan button.ana');g.wait_for_timeout(500)
    print(g.evaluate("document.getElementById('ek_yan').innerText.slice(0,500)"))
    print(g.evaluate("JSON.stringify(EK.durum&&EK.durum())").__str__()[:400])
