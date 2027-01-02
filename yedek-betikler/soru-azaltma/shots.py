from playwright.sync_api import sync_playwright
import sys
B='http://localhost:8893/'
pages=[('ac','sorular/ac.html'),('kureselisinma','sorular/kureselisinma.html'),('duran','sorular/duran.html'),('kaos_yok','sorular/kaos.html'),('sorular','sorular.html'),('konu_kaos','konu/kaos.html#sorular'),('konu_ac','konu/ac.html#sorular')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for tag,kw in (('pc',dict(viewport={'width':1280,'height':800})),('tel',dict(viewport={'width':390,'height':800},is_mobile=True,has_touch=True))):
        c=b.new_context(**kw);pg=c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        for n,u in pages:
            pg.goto(B+u);pg.wait_for_timeout(2500)
            if n in('ac','kureselisinma','duran'):
                print(n,tag,'cards',pg.locator('.qcard').count(),pg.locator('.qscore').inner_text().replace('\n',' '),pg.locator('.qno').all_inner_texts())
            pg.screenshot(path='/tmp/sq_%s_%s.png'%(n,tag),full_page=(n in('kaos_yok','ac')))
        print(tag,'errs',errs)
    b.close()
