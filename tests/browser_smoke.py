"""Optional desktop Chromium UI checks (not Android WebView). Run directly; needs playwright + Chromium on test host only."""
import json,sys,tempfile,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app/src/main/python'))
import android_runtime as runtime
from playwright.sync_api import sync_playwright
with tempfile.TemporaryDirectory() as d:
    info=json.loads(runtime.start(d)); url=info['url']
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
            for h in (640,800):
                ctx=browser.new_context(viewport={'width':360,'height':h});ctx.add_cookies([{'name':'TWSession','value':info['session'],'url':url,'httpOnly':True,'sameSite':'Strict'}]);p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
                p.goto(url);p.wait_for_timeout(800);print(h,p.title(),p.locator('body').inner_text()[:400]); print('buttons',p.get_by_role('button').all_text_contents()[:25]);
                m=p.evaluate('''()=>({w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight,iw:innerWidth,ih:innerHeight})''');print(m);assert m['w']<=m['iw'] and m['h']<=m['ih']+2,m
                assert not errors,errors
                ctx.close()
            browser.close()
    finally:runtime.stop()
