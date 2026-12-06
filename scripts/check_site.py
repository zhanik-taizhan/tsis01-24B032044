"""Run actual browser checks. Local results are canonical; hosted runs are separate.
Usage: python scripts/check_site.py [https://your-site/] [--baseline]
Requires playwright; install Chromium or set CHROMIUM_PATH.
"""
import csv, json, os, sys, threading, functools, subprocess, contextlib
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from datetime import date
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
BASELINE='--baseline' in sys.argv
url=next((s for s in sys.argv[1:] if s.startswith('https://')),None)
mode='baseline' if BASELINE else ('hosted' if url else 'local')
INLINE=bool(os.environ.get('TSIS_INLINE_TEST')) and not url
E=ROOT/'docs'/'evidence'/mode;E.mkdir(parents=True,exist_ok=True)
server=None
if not url:
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self,*a): pass
    server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT/'src')))
    threading.Thread(target=server.serve_forever,daemon=True).start();url=(ROOT/"src"/"index.html").as_uri() if os.environ.get("TSIS_FILE_TEST") else f'http://127.0.0.1:{server.server_port}/'
rows=[]; errors=[]
sections=['intro','education','subjects','activities','projects','plans','contact','privacy']
with sync_playwright() as p:
    exe=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None)
    browser=p.chromium.launch(executable_path=exe,headless=True,args=['--no-sandbox'] if os.name!='nt' else [])
    ctx=browser.new_context(viewport={'width':1366,'height':900},device_scale_factor=1)
    page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
    def load(q,storage='normal',saved=None):
        if not INLINE:
            response=q.goto(url,wait_until='networkidle');assert response and response.ok;return
        # Test actual local markup and scripts in a browser document without URL navigation.
        # Storage is an explicit in-memory test double because about:blank has no normal site origin.
        root=ROOT/'src';html=(root/'index.html').read_text(encoding='utf-8')
        html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'style.css').read_text(encoding='utf-8')+'</style>')
        shim="Object.defineProperty(window,'localStorage',{configurable:true,get(){throw Error('disabled')}});" if storage=='blocked' else "let _store="+json.dumps(saved or {})+"; Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>_store[k]??null,setItem:(k,v)=>_store[k]=String(v)}});"
        html=html.replace('<script src="content.js" defer></script><script src="app.js" defer></script>','<script>'+shim+'</script>')
        html=html.replace('</body>','<script>'+ (root/'content.js').read_text(encoding='utf-8')+'</script><script>'+ (root/'app.js').read_text(encoding='utf-8')+'</script></body>')
        q.set_content(html,wait_until='load')
    load(page)
    def language(l): page.get_by_test_id('lang-'+l).click();assert page.locator('html').get_attribute('lang')==l
    def record(i,ac,cat,steps,expected,fn,shot=True):
        name=f'T-{i:02}';result='PASS';actual='';fix=''
        try: actual=fn() or 'Expected behavior observed.'
        except Exception as exc: result='FAIL';actual=str(exc)[:700];fix='Investigate and retest.'
        path=E/(name+'.png')
        if shot:
            try: page.screenshot(path=str(path),animations='disabled',timeout=10000)
            except Exception: shot=False
        rows.append([name,ac,cat,steps,expected,actual,result,str(date.today()),str(path.relative_to(ROOT)).replace('\\','/') if shot else f'docs/evidence/{mode}/run.json',fix]);print(name,result,actual)
    def marker():
        assert page.locator('[data-section]').count()==8
        for s in sections: assert page.locator(f'[data-section="{s}"]').count()==1
        assert page.locator('h1').count()==1
        return 'All eight unique sections and one H1 present.'
    record(1,'AC-05','navigation','Open homepage; inspect section markers','Eight sections and semantic heading',marker)
    def langtest(l,word):
        language(l);assert word in page.locator('#education h2').inner_text();assert word in page.title() or (l=='en' and 'Learning portfolio' in page.title()) or (l=='ru' and 'Учебное портфолио' in page.title()) or (l=='kk' and 'Оқу портфолиосы' in page.title()), 'Localized title not updated'
        assert page.locator('meta[name=description]').get_attribute('content')==page.evaluate('CONTENT[document.documentElement.lang].description')
        assert page.evaluate("Array.from(document.querySelectorAll('[data-i]')).every(e=>e.textContent===CONTENT[document.documentElement.lang][e.dataset.i] && e.textContent.trim())")
        return f'{l}: labels, title, description, html lang and all bound text match dictionary.'
    record(2,'AC-01','language','Select Kazakh','Kazakh content and metadata',lambda:langtest('kk','Білім'))
    record(3,'AC-01','language','Select Russian','Russian content and metadata',lambda:langtest('ru','Образование'))
    record(4,'AC-01','language','Select English','English content and metadata',lambda:langtest('en','Education'))
    def ed():
        language('en');t=page.locator('#education').inner_text();assert 'Kazakh-British' in t and 'Major' in t and 'Previous high school' in t
        return 'KBTU and two labeled education fields present; factual confirmation is a separate manual gate.'
    record(5,'AC-02','content','Inspect Education','KBTU, major and school fields',ed)
    def content():
        for s in ('subjects','activities','projects'): assert len(page.locator('#'+s).inner_text())>80
        assert page.locator('#projects article').count()==3
        return 'Three project cards and populated subjects / activities.'
    record(6,'AC-03','content','Inspect subjects, activities, projects','Three populated sections',content)
    def plan(): assert len(page.locator('#plans p').last.inner_text())>30;return 'Future plans visible.'
    record(7,'AC-04','content','Open Plans','Plans text visible',plan)
    def mobile():
        page.set_viewport_size({'width':375,'height':812})
        for l in ('kk','ru','en'):
            language(l);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'Horizontal overflow {l}'
            for s in sections: assert page.locator('#'+s).is_visible()
        return '375 px; all three languages fit, no horizontal overflow.'
    record(8,'AC-05','responsive','375 px viewport, select all three languages','No horizontal overflow',mobile)
    def links():
        for h in page.locator('a[href^="#"]').evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))'):assert page.locator(h).count()==1,h
        page.locator('nav a[href="#projects"]').click();assert page.evaluate('location.hash')=='#projects' or INLINE and page.locator('#projects').is_visible()
        return 'Every internal anchor resolves; Projects navigation works.'
    record(9,'AC-05','navigation','Inspect and click section links','Valid internal targets',links)
    def privacy():
        assert page.locator('#contact a[href^="https://github.com/"]').count()==1;assert 'locally' in page.locator('#privacy').inner_text();assert page.locator('input[type=password]').count()==0
        assert all(u.startswith(('https://','#')) for u in page.locator('a').evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))'))
        return 'HTTPS GitHub contact URL, local-only notice, no password inputs; external reachability pending.'
    record(10,'AC-06','privacy','Inspect contact and privacy','Safe professional link and disclosure',privacy)
    def draft():
        page.set_viewport_size({'width':1366,'height':900});page.locator('#topic').select_option('study');page.locator('#message').fill('Question about a study project.');page.locator('button[type=submit]').click();assert page.locator('#draft').is_visible();assert 'Question about' in page.locator('#draft').inner_text();assert 'No message was sent' in page.locator('#formStatus').inner_text()
        return 'Local preview displayed with explicit not-sent feedback.'
    record(11,'AC-07','form','Choose Study, enter valid message and prepare','Local draft displayed',draft)
    def invalid():
        page.locator('#clear').click();language('ru');page.locator('button[type=submit]').click();assert page.locator('#formStatus').inner_text()==page.evaluate('CONTENT.ru.errTopic');assert page.locator('#topic').get_attribute('aria-invalid')=='true';page.locator('#topic').select_option('study');page.locator('#message').fill('abc');page.locator('button[type=submit]').click();assert page.locator('#formStatus').inner_text()==page.evaluate('CONTENT.ru.errMessage');assert page.locator('#message').get_attribute('aria-invalid')=='true';assert page.locator('#draft').is_hidden()
        return 'RU validation and aria-invalid correctly mark both errors.'
    record(12,'AC-08','validation','Empty topic then 3-character message in RU','Localized accessible validation',invalid)
    def clear():
        language('en');page.locator('#message').fill('Valid message');page.locator('#topic').select_option('project');page.locator('button[type=submit]').click();page.locator('#clear').click();assert page.locator('#draft').is_hidden() and page.locator('#message').input_value()=='' and page.locator('#topic').input_value()==''
        return 'Clear resets fields and preview.'
    record(13,'AC-08','form','Prepare then Clear','Fields and draft reset',clear)
    def escape():
        req=[];page.on('request',lambda r:req.append(r.url));page.locator('#topic').select_option('other');page.locator('#message').fill('<img src=x onerror=alert(1)>');page.locator('button[type=submit]').click();assert '<img' in page.locator('#draft').inner_text();assert page.locator('#draft img').count()==0;assert not req,req
        return 'Untrusted HTML rendered as text; no network requests during draft.'
    record(14,'AC-07','security','Enter markup-like message and prepare','Text-only preview, no request',escape)
    def keyboard():
        q=ctx.new_page();load(q);q.keyboard.press('Tab');assert q.locator('.skip').evaluate('(e)=>e===document.activeElement'),'Skip link not first focus';q.keyboard.press('Enter');assert q.locator('#main').evaluate('(e)=>e===document.activeElement'),'Skip link did not focus main';q.close();assert page.locator('label[for=topic]').count()==1 and page.locator('label[for=message]').count()==1;assert page.locator('img:not([alt])').count()==0
        return 'Keyboard skip link, focus target and form labels; no missing image alt.'
    record(15,'','accessibility','Tab to skip link and Enter; inspect labels','Keyboard skip and labels work',keyboard)
    def persist():
        language('kk');
        if INLINE:
            assert page.evaluate("localStorage.getItem('portfolio-language')")== 'kk','Language preference not saved';q=ctx.new_page();load(q,saved={'portfolio-language':'kk'});assert q.locator('html').get_attribute('lang')=='kk';q.close();return 'KK preference write/read verified using explicit storage test double.'
        page.reload(wait_until='networkidle');assert page.locator('html').get_attribute('lang')=='kk','Language preference not restored';return 'KK preference restored on reload.'
    record(16,'AC-01','language','Select KK and reload','Language preference restored',persist)
    def blocked():
        c=browser.new_context();c.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('disabled')}})");q=c.new_page();load(q,storage='blocked');q.get_by_test_id('lang-ru').click();assert q.locator('html').get_attribute('lang')=='ru';c.close();return 'Language switching works with storage disabled.'
    record(17,'AC-01','error-handling','Simulate blocked storage','Language controls still work',blocked,False)
    def stale():
        language('en');page.locator('#topic').select_option('study');page.locator('#message').fill('Valid content');page.locator('button[type=submit]').click();page.locator('#message').fill('');assert page.locator('#draft').is_hidden(),'Stale draft remains after editing';return 'Editing invalidates previous preview.'
    record(18,'AC-08','form','Prepare draft then edit input','Old draft and status removed',stale)
    def assets():
        assert not errors,errors;assert page.locator('meta[charset]').get_attribute('charset').lower()=='utf-8';assert page.locator('meta[name=viewport]').count()==1;assert not page.locator('[src^="http:"],link[href^="http:"]').count();return 'No browser JS errors or insecure assets; UTF-8 and viewport present.'
    record(19,'','quality','Inspect page errors, meta and asset URLs','No errors, UTF-8, viewport and no HTTP assets',assets,False)
    for l in ['kk','ru','en']:
        language(l);page.locator('#clear').click();language(l);page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(E/f'desktop-{l}.png'),full_page=True,animations='disabled');page.set_viewport_size({'width':375,'height':812});page.screenshot(path=str(E/f'mobile-{l}.png'),full_page=True,animations='disabled');page.set_viewport_size({'width':1366,'height':900})
    version=browser.version;browser.close()
header=['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']
with open(E/'tests.csv','w',encoding='utf-8',newline='') as f: w=csv.writer(f);w.writerow(header);w.writerows(rows)
if mode=='local': (ROOT/'docs'/'tests.csv').write_bytes((E/'tests.csv').read_bytes())
summary={'mode':mode,'url':('inline local browser document; no hosted navigation' if INLINE else url),'browser':'Chromium '+version,'date':str(date.today()),'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'passed':sum(r[6]=='PASS' for r in rows),'total':len(rows),'results':[{k:v for k,v in zip(header,r)} for r in rows]}
(E/'run.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8');print(summary['passed'],'/',summary['total'],'PASS')
if server:server.shutdown()
sys.exit(0 if summary['passed']==summary['total'] else 1)
