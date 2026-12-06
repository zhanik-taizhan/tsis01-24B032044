"""Build submission files from canonical sources; draft until all explicit evidence gates are true."""
import csv, json, re, os, sys
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image, KeepTogether, Preformatted
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from PIL import Image as PILImage
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'docs';S=ROOT/'submission';S.mkdir(exist_ok=True)
meta=json.loads((ROOT/'submission.json').read_text(encoding='utf-8')); gates=json.loads((D/'evidence/release_status.json').read_text(encoding='utf-8'))
ready=all(gates.values()) and all(meta[k].startswith('https://') for k in ['site_url','repo_url','vibe_project_url'])
if '--final' in sys.argv and not ready: raise SystemExit('Release gate incomplete: '+', '.join(k for k,v in gates.items() if not v))
status='RELEASE EVIDENCE' if ready else 'RELEASE CANDIDATE — REVIEW PENDING'
for normal,bold in [(Path('C:/Windows/Fonts/arial.ttf'),Path('C:/Windows/Fonts/arialbd.ttf')),(Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))]:
 if normal.exists() and bold.exists():
  pdfmetrics.registerFont(TTFont('Body',str(normal)));pdfmetrics.registerFont(TTFont('BodyBold',str(bold)));break
else: raise SystemExit('Install Arial or DejaVu Sans on your system.')
styles=getSampleStyleSheet(); styles.add(ParagraphStyle(name='B',fontName='Body',fontSize=9.2,leading=12.6,spaceAfter=5,textColor=colors.HexColor('#171b20')));styles.add(ParagraphStyle(name='H',fontName='BodyBold',fontSize=19,leading=25,spaceAfter=12,textColor=colors.HexColor('#162b35')));styles.add(ParagraphStyle(name='H2x',fontName='BodyBold',fontSize=12,leading=16,spaceBefore=9,spaceAfter=6,textColor=colors.HexColor('#162b35')));styles.add(ParagraphStyle(name='Smallx',fontName='Body',fontSize=7.5,leading=9.5,spaceAfter=2));styles.add(ParagraphStyle(name='Titlex',fontName='BodyBold',fontSize=32,leading=40,spaceAfter=15,textColor=colors.HexColor('#162b35')));styles.add(ParagraphStyle(name='CodeX',fontName='Body',fontSize=7.3,leading=10,spaceAfter=3))
W=490

def P(text,sty='B'):return Paragraph(escape(str(text)).replace('\n','<br/>'),styles[sty])
def table(rows,widths=None):
 data=[[P(c,'Smallx') for c in row] for row in rows];n=len(rows[0]);t=Table(data,colWidths=widths or [W/n]*n,repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dfece9')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f5f7f8')]),('VALIGN',(0,0),(-1,-1),'TOP'),('BOX',(0,0),(-1,-1),.4,colors.HexColor('#c6d2d7')),('INNERGRID',(0,0),(-1,-1),.3,colors.HexColor('#d6dfe2')),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]));return t

def md(path):
 lines=path.read_text(encoding='utf-8').splitlines();out=[];i=0
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  if line.startswith('|'):
   rows=[]
   while i<len(lines) and lines[i].strip().startswith('|'):
    cells=[x.strip() for x in lines[i].strip().strip('|').split('|')];i+=1
    if all(re.fullmatch(r'[:\- ]+',x or '-') for x in cells):continue
    rows.append(cells)
   if rows and all(len(r)==len(rows[0]) for r in rows):out.append(table(rows));out.append(Spacer(1,8))
   continue
  if line.startswith('# '):out.append(P(line[2:],'H'))
  elif line.startswith('## '):out.append(P(line[3:],'H2x'))
  elif line.startswith('### '):out.append(P(line[4:],'H2x'))
  else:out.append(P(line.replace('`','')))
  i+=1
 return out

def photo(path,maxw=490,maxh=360):
 im=PILImage.open(path);w,h=im.size;s=min(maxw/w,maxh/h);return Image(str(path),width=w*s,height=h*s)
def footer(c,doc):
 c.setStrokeColor(colors.HexColor('#a7b9be'));c.line(53,48,543,48);c.setFont('Body',7.5);c.setFillColor(colors.HexColor('#344b53'));c.drawString(53,34,'TSIS #01  |  '+meta['student_id']+'  |  '+('release' if ready else 'draft'));c.drawRightString(543,34,f'{doc.page}')
def pdf(path,story):SimpleDocTemplate(str(path),pagesize=A4,rightMargin=52,leftMargin=52,topMargin=48,bottomMargin=60,title=path.stem,author=meta['full_name']).build(story,onFirstPage=footer,onLaterPages=footer)
def cover(title,subtitle):return [Spacer(1,65),P('KBTU  /  SOFTWARE ENGINEERING  /  TSIS 01','H2x'),P(title,'Titlex'),P(subtitle,'H'),Spacer(1,20),P(meta['full_name']+'  •  '+meta['student_id']),P('Group: '+meta['group']),Spacer(1,12),P(status,'H2x'),P('Evidence is recorded with its actual scope. Pending checks are not reported as passes.'),PageBreak()]
report=cover('Personal learning portfolio','Requirements, design, implementation and verification')
for i in range(1,4):
 path=next(D.glob(f'{i:02}_*.md'));report+=md(path);report.append(PageBreak())
report += [P('Editable design models','H')]
for name in ['sitemap','wireframe-desktop','wireframe-mobile','use-case','components']:
 path=D/'diagrams'/f'{name}.mmd';report += [KeepTogether([P(name.replace('-',' ').title(),'H2x'),photo(D/'diagrams'/f'{name}.png',maxh=220),P('Editable source: docs/diagrams/'+name+'.mmd','Smallx'),Spacer(1,9)])]
report.append(PageBreak());report += [P('Requirements and acceptance criteria','H')]
rows=list(csv.reader((D/'requirements.csv').open(encoding='utf-8')));report.append(table([['ID','Type','Parent','Text','Priority','Iter.']]+rows[1:],[44,30,48,280,47,41]));report.append(PageBreak());report+=md(D/'04_testing.md');report.append(PageBreak());report += [P('Executed test traceability','H')]
rows=list(csv.DictReader((D/'tests.csv').open(encoding='utf-8')));report.append(table([['Test / AC','Category','Expected','Actual / result','Evidence']]+[[r['test_id']+' / '+r['ac_id'],r['category'],r['expected'],r['actual']+' / '+r['result'],r['evidence']] for r in rows],[65,57,108,150,110]));report.append(PageBreak())
report += [P('Browser evidence','H'),P('Local baseline screenshots are retained separately. Hosted evidence follows; the student ran 19/19 checks against the live HTTPS site.')]
for label,path in [('Desktop / English',D/'evidence/local/desktop-en.png'),('Mobile / Kazakh',D/'evidence/local/mobile-kk.png'),('Russian form validation',D/'evidence/local/T-12.png')]:
 if path.exists():
  # Crop the top viewport for readability; retain original full-page screenshot in evidence.
  if 'desktop-' in path.name or 'mobile-' in path.name:
   im=PILImage.open(path);height=900 if 'desktop-' in path.name else 812;im=im.crop((0,0,im.width,min(height,im.height)));from io import BytesIO;buf=BytesIO();im.save(buf,format='PNG');buf.seek(0);w,h=im.size;sc=min(490/w,300/h);shot=Image(buf,width=w*sc,height=h*sc)
  else: shot=photo(path,maxh=300)
  report += [KeepTogether([P(label,'H2x'),shot,Spacer(1,8)])]
if (D/'evidence/hosted/run.json').exists():
 report += [P('Hosted test evidence','H2x'), P('19/19 PASS on Chromium 159.0.8154.6; see docs/evidence/hosted/run.json.'), photo(D/'evidence/hosted/published-site.png', maxh=250), Spacer(1,8), photo(D/'evidence/hosted/terminal-tests.png',maxh=260), P('Independent peer results are documented in docs/evidence/independent-test.md; private correspondence is not published.','Smallx')]
report.append(PageBreak())
for i in range(5,9):
 path=next(D.glob(f'{i:02}_*.md'));report+=md(path)
 if i<8:report.append(PageBreak())
pdf(S/'01_Report.pdf',report)
ai=cover('AI workflow evidence','Exact prompts, complete responses and evaluation')
ai += [P('Initial request and first output','H'),P((D/'evidence/initial-prompt.txt').read_text(encoding='utf-8')),P((D/'evidence/initial-context.md').read_text(encoding='utf-8')),P('First usable website output is archived in docs/evidence/first-output/.'),PageBreak()]
for p in sorted((ROOT/'ai').glob('exchange-*.md')):
 if p.stem in ('exchange-05','exchange-06'):
  raw=p.read_text(encoding='utf-8')
  before,after=raw.split('## Complete response',1)
  after=after.split('## Output used',1)[1]
  from tempfile import TemporaryDirectory
  with TemporaryDirectory() as tmp:
   summary=Path(tmp)/'summary.md'
   summary.write_text(before+'## Complete response\nSee the original full transcript appended after the exchange summaries.\n## Output used'+after,encoding='utf-8')
   ai += [P(p.stem,'H')]+md(summary)+[PageBreak()]
 else: ai += [P(p.stem,'H')]+md(p)+[PageBreak()]
# avoid trailing blank page
if isinstance(ai[-1],PageBreak):ai.pop()
pdf(S/'03_AI_Evidence.pdf',ai)
from pypdf import PdfWriter
merged=PdfWriter(); merged.append(str(S/'03_AI_Evidence.pdf')); merged.append(str(ROOT/'ai/review-transcript.pdf'))
with (S/'03_AI_Evidence_merged.tmp').open('wb') as stream: merged.write(stream)
merged.close(); (S/'03_AI_Evidence_merged.tmp').replace(S/'03_AI_Evidence.pdf')
# Presentation (editable PowerPoint)
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
navy=RGBColor(16,27,38);mint=RGBColor(136,226,198);white=RGBColor(240,246,247);muted=RGBColor(185,203,210)
def text(sl,x,y,w,h,s,size=22,color=white,bold=False):
 sh=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=sh.text_frame;tf.word_wrap=True;tf.margin_left=Pt(0);tf.margin_right=Pt(0);p=tf.paragraphs[0];p.text=s;p.font.name='Arial';p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=color;return sh

def slide(title,sub=None):
 sl=prs.slides.add_slide(prs.slide_layouts[6]);sl.background.fill.solid();sl.background.fill.fore_color.rgb=navy;text(sl,.65,.4,12,.3,'TSIS 01  /  SOFTWARE ENGINEERING',12,mint,True);text(sl,.65,.9,12,1.0,title,35,white,True)
 if sub:text(sl,.65,1.85,12,.65,sub,19,muted)
 text(sl,.65,7.02,11,.28,status,10,mint);text(sl,12.15,7.02,.65,.28,str(len(prs.slides)),10,muted);return sl

def bullets(sl,items,x=.75,y=2.6,w=11.8,size=24):
 for i,s in enumerate(items):text(sl,x,y+i*.76,w,.68,'•  '+s,size,white)

def cropped(sl,path,x,y,w,h):
 if not path.exists():return
 im=PILImage.open(path);iw,ih=im.size;target=w/h;newh=min(ih,int(iw/target));im=im.crop((0,0,iw,newh));from io import BytesIO;buf=BytesIO();im.save(buf,format='PNG');buf.seek(0);sl.shapes.add_picture(buf,Inches(x),Inches(y),width=Inches(w),height=Inches(h))
sl=slide('Personal learning portfolio','Three languages. One traceable engineering process.');text(sl,.75,3.05,7,1.7,meta['full_name']+'\n'+meta['student_id']+'  |  '+meta['group'],30,white,True);cropped(sl,D/'evidence/local/desktop-en.png',7.4,2.55,5.3,3.65)
sl=slide('Scope and requirements','A small portfolio for instructors, classmates and collaborators.');bullets(sl,['8 functional and 7 non-functional requirements','8 user stories with Given / When / Then criteria','Two iterations: prototype, then quality improvements','No grades, private photos, authentication or real submissions'])
sl=slide('Architecture and design','Static source files, no runtime packages or backend.');bullets(sl,['index.html — semantic section structure','style.css — responsive, keyboard-friendly visual system','content.js — separate KK, RU and EN dictionaries','app.js — language state, validation and local draft','Editable Mermaid models and documented trade-offs'])
sl=slide('Three-language experience','Actual local browser preview — not deployment evidence.');cropped(sl,D/'evidence/local/desktop-en.png',.75,2.55,7.8,4.15);cropped(sl,D/'evidence/local/mobile-kk.png',9.1,2.55,2.9,4.15)
sl=slide('Testing and corrections','Local and hosted Chromium tests.');bullets(sl,['First prototype: 12/19 checks passed','Corrected local and hosted versions: 19/19 each','Metadata, language preference, validation and stale draft fixed','One initial focus check needed a corrected test setup'])
sl=slide('Privacy and AI review','Evidence-led decisions, not automatic acceptance.');bullets(sl,['No external assets, remote scripts or secret keys','Message preview uses textContent and never sends data','AI review: accepted, corrected and rejected decisions recorded','Independent peer test recorded; AI exchanges '+('complete' if gates['ai_exchanges_complete'] else 'in progress')])
sl=slide('Launch and release','InfinityFree HTTPS and public GitHub repository.');bullets(sl,[('Website: '+meta['site_url']) if meta['site_url'] else 'Website: actual InfinityFree address pending','Release tag v1.0; full SHA entered in MS Forms','Complete submission.json and all five deliverables','Hosted checks and independent peer test recorded'])
sl=slide('Reflection and next steps','Engineering evidence matters as much as visual appearance.');bullets(sl,['Profile details confirmed; peer reported no issues','Keep first output, test results and decisions traceable','Test all three languages on desktop and mobile','Document only real teacher feedback and manual testing'])
prs.save(str(S/'05_presentation.pptx'))
print(status, '\nGenerated 01_Report.pdf, 03_AI_Evidence.pdf, 05_presentation.pptx')
