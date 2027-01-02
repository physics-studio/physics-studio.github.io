from playwright.sync_api import sync_playwright
B='http://localhost:8893/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':1280,'height':800}).new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'test.html');pg.wait_for_timeout(2500)
    print(pg.locator('main').inner_text()[:600].replace('\n',' | '))
    pg.goto(B);pg.wait_for_timeout(3000);print('gun:',pg.locator('#gunun').inner_text()[:200].replace('\n',' | '), pg.locator('#gunun a.gun-l').first.get_attribute('href'))
    pg.goto(B+'sorular.html');pg.wait_for_timeout(1500);print(pg.locator('#qn').inner_text(), pg.locator('.qlink').count(), pg.locator('.qunit').count())
    print(errs);b.close()
