
from playwright.sync_api import sync_playwright
import time,json
o={};errs=[]
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context();pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    o['sw']=pg.evaluate("navigator.serviceWorker.ready.then(r=>!!r.active)")
    pg.evaluate("A.acct()");pg.fill('.sheet input[type=text]','Everyday');pg.fill('.sheet input[type=number]','900');pg.click('.sheet .btn:has-text("Save")');pg.wait_for_timeout(400)
    pg.reload();pg.wait_for_timeout(800)
    c.set_offline(True);pg.reload();pg.wait_for_timeout(800)
    o['offline_title']=pg.title();o['offline_data']=pg.evaluate("S.accounts.length");o['manifest']=pg.evaluate("document.querySelector('link[rel=manifest]').href")
    b.close()
print(json.dumps(o),errs)
