#!/usr/bin/env python3
"""Reproducible editable DOCX from reviewed source records; PDF uses the same DOCX via LibreOffice.
No questions/answers are inferred. Rendering IR preserves explicit asset positions.
"""
from pathlib import Path
import json,re,hashlib,copy
from collections import defaultdict
from docx import Document
from docx.shared import Inches,Pt
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH,WD_BREAK,WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
import pymupdf
D=Path(__file__).resolve().parents[1]
OUT=D/'working';OUT.mkdir(exist_ok=True)
QS=json.loads((D/'extraction/compiled_questions.json').read_text())
assert len(QS)==264 and len({q['record_id'] for q in QS})==264
FONT='DejaVu Serif';FS=9.0
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉₊₋ₙ','0123456789+−n')
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻','0123456789+−')
SUBCH='₀₁₂₃₄₅₆₇₈₉₊₋ₙ';SUPCH='⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻'
def el(tag,text=None):
 e=OxmlElement(tag)
 if text is not None:e.text=text
 return e

def mathrun(txt):
 r=el('m:r');rp=el('m:rPr');rp.append(el('m:nor'));sty=el('m:sty');sty.set(qn('m:val'),'p');rp.append(sty);r.append(rp)
 wr=el('w:rPr');f=el('w:rFonts');f.set(qn('w:ascii'),FONT);f.set(qn('w:hAnsi'),FONT);wr.append(f);sz=el('w:sz');sz.set(qn('w:val'),str(int(FS*2)));wr.append(sz);r.append(wr)
 t=el('m:t',txt);t.set(qn('xml:space'),'preserve');r.append(t);return r

def group(s,i,opening='{',closing='}'):
 assert s[i]==opening,(s,i)
 lev=1;j=i+1
 while lev:
  if s[j]==opening:lev+=1
  if s[j]==closing:lev-=1
  j+=1
 return s[i+1:j-1],j

def nodes(s):
 """Small explicit notation grammar; no scientific inference."""
 out=[];i=0;buf=''
 def flush():
  nonlocal buf
  if buf:out.append(mathrun(buf));buf=''
 def expr(txt):
  e=el('m:e');e.extend(nodes(txt));return e
 while i<len(s):
  if s.startswith('\\frac',i):
   flush();a,j=group(s,i+5);b,i=group(s,j);f=el('m:f');n=el('m:num');n.extend(nodes(a));d=el('m:den');d.extend(nodes(b));f.extend([n,d]);out.append(f);continue
  if s.startswith('\\xrightarrow',i):
   flush();i+=12;lo=''
   if i<len(s) and s[i]=='[':lo,i=group(s,i,'[',']')
   hi,i=group(s,i);base=mathrun('⟶')
   if hi:
    u=el('m:limUpp');u.append(expr('⟶'));l=el('m:lim');l.extend(nodes(hi));u.append(l);base=u
   if lo:
    v=el('m:limLow');e=el('m:e');e.append(base);v.append(e);l=el('m:lim');l.extend(nodes(lo));v.append(l);base=v
   out.append(base);continue
  if s.startswith('\\overset',i):
   flush();hi,j=group(s,i+8);base,i=group(s,j);u=el('m:limUpp');u.append(expr(base));l=el('m:lim');l.extend(nodes(hi));u.append(l);out.append(u);continue
  c=s[i]
  if c=='√':
   flush();i+=1
   if i<len(s) and s[i]=='{':a,i=group(s,i)
   else:a=s[i];i+=1
   rad=el('m:rad');pr=el('m:radPr');hide=el('m:degHide');hide.set(qn('m:val'),'1');pr.append(hide);rad.append(pr);rad.append(el('m:deg'));rad.append(expr(a));out.append(rad);continue
  if c=='½':
   flush();f=el('m:f');n=el('m:num');n.append(mathrun('1'));d=el('m:den');d.append(mathrun('2'));f.extend([n,d]);out.append(f);i+=1;continue
  if c in '_^' or c in SUBCH+SUPCH:
   isub=c=='_' or c in SUBCH;flush()
   if c in '_^':
    i+=1
    if s[i]=='{':a,i=group(s,i)
    else:a=s[i];i+=1
   else:
    j=i
    while i<len(s) and s[i] in (SUBCH if isub else SUPCH):i+=1
    a=s[j:i].translate(SUB if isub else SUP)
   base=out.pop() if out else mathrun('')
   typ='m:sSub' if isub else 'm:sSup';z=el(typ);e=el('m:e');e.append(base);z.append(e);ss=el('m:sub' if isub else 'm:sup');ss.extend(nodes(a));z.append(ss);out.append(z);continue
  buf+=c;i+=1
 flush();return out

def add_math(p,txt):
 m=el('m:oMath');m.extend(nodes(txt));p._p.append(m)

# Split scientific notation from prose, retaining native editable text/math.
def inline(p,s,bold=False,italic=False):
 pat=r'(\\xrightarrow(?:\[[^\]]*\])?\{[^}]*\}|\\frac\{[^}]*\}\{[^}]*\}|\\overset\{[^}]*\}\{[^}]*\}|[A-Za-zΑ-ωΔΛλ][A-Za-z0-9Α-ωΔΛλ°⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀₁₂₃₄₅₆₇₈₉]*_\{[^}]*\}(?:[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻°]*)|[A-Za-zΑ-ωΔΛλ][A-Za-z0-9Α-ωΔΛλ°⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀₁₂₃₄₅₆₇₈₉]*_[A-Za-z0-9](?:[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻°]*)|[A-Za-zΑ-ωΔΛλ][A-Za-z0-9Α-ωΔΛλ°⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀₁₂₃₄₅₆₇₈₉]*\^\{[^}]*\}|√[A-Za-z]|½)'
 for part in re.split(pat,s):
  if not part:continue
  if re.fullmatch(pat,part):add_math(p,part);continue
  # Unicode subscripts/superscripts use native Word runs, not small baseline glyphs.
  for tok in re.findall(r'['+SUBCH+r']+|['+SUPCH+r']+|[^'+SUBCH+SUPCH+r']+',part):
   sub=all(c in SUBCH for c in tok);sup=all(c in SUPCH for c in tok)
   r=p.add_run(tok.translate(SUB if sub else SUP) if sub or sup else tok)
   r.font.name=FONT;r.font.size=Pt(FS);r.bold=bold;r.italic=italic
   if sub:r.font.subscript=True
   if sup:r.font.superscript=True

# Rendering-order IR. Content blocks are authoritative when present.
def make_ir(q):
 rid=q['record_id'];out=[]
 def text(t):
  for line in t.split('\n'):
   if line.strip():out.append({'type':'text','text':line})
 def choices():
  if q.get('graphic_choice_labels'):return
  for a,t in q.get('choices',[]):
   text('('+a+') '+t)
   if a in q.get('choice_assets',{}):out.append({'type':'asset','asset':q['choice_assets'][a],'choice':a})
 if q.get('content_blocks'):
  for b in q['content_blocks']:
   if b['type'] in ['text','body_text']:text(b.get('text',q.get(b.get('field',''),'')))
   elif b['type']=='choices':choices()
   elif b['type'] in ['asset','table']:out.append(dict(b))
   else:raise ValueError(b)
 else:
  text(q['stem'])
  assets=[a for a in q.get('body_assets',[]) if a not in q.get('choice_assets',{}).values()]
  late=rid in ['P02-Q027','P02-Q031','P03-Q022']
  if not late:
   for a in assets:out.append({'type':'table' if a.endswith('.json') else 'asset','asset':a})
  if q.get('after_asset_text'):text(q['after_asset_text'])
  choices()
  if q.get('body_text'):text(q['body_text'])
  if late:
   for a in assets:out.append({'type':'asset','asset':a})
 # Ensure every source asset is emitted exactly once.
 used=[b['asset'] for b in out if b['type'] in ['asset','table']]
 assert sorted(used)==sorted(q.get('body_assets',[])),(rid,used,q.get('body_assets'))
 return out

# Label paths support original lower/upper/Roman nesting. Match marks to the last
# block belonging to that source part, including graphics and data/given lines.
def attach_marks(q,blocks):
 path=[];or_seen=False;or_count=0
 for b in blocks:
  if b['type']=='text':
   t=b['text'].strip()
   if t=='OR':or_seen=True;or_count+=1;b['path']=[];b['or']=or_count;continue
   # Printed continuation number is source content, not a new occurrence.
   t=re.sub(r'^\d+\.\s*','',t)
   labs=re.match(r'^((?:\([A-Za-z0-9]+\)\s*)+)',t)
   if labs:
    for lab in re.findall(r'\(([^)]+)\)',labs[1]):
     level=0 if lab in ['A','B'] else 1 if lab in list('abcdef') else 2 if lab.islower() else 3 if lab.isupper() else 4
     path=[x for x in path if x[0]<level];path.append((level,lab))
   b['or']=or_count
  b['or']=or_count
  b['path']=[x[1] for x in path]
 for m in q.get('marks_placements',[]):
  part=m['part'];cand=[]
  if part=='whole':cand=list(range(len(blocks)))
  else:
   por=part.startswith('OR ') or '-OR' in part
   p=re.sub(r'^OR\s+','',part).replace('-main','').replace('-OR','')
   labs=re.findall(r'[A-Z]+|[a-z]+|\d+',p)
   for i,b in enumerate(blocks):
    if b.get('text')=='OR':continue
    path=b.get('path',[])
    if path[:len(labs)]==labs or (labs and not any(x in ['A','B'] for x in labs) and [x for x in path if x not in ['A','B']][:len(labs)]==labs):
     if ('-main' in part and b.get('or',0)>0) or (por and b.get('or',0)==0):continue
     cand.append(i)
  if cand and part not in ['whole'] and not part.startswith('OR ') and '-OR' not in part:
   # Repeated same lower-case label on each side of OR: main marks stay on main.
   groups={blocks[i].get('or',0) for i in cand}
   if len(groups)>1:cand=[i for i in cand if blocks[i].get('or',0)==min(groups)]
  if not cand:
   # Marks inside original scientific panels retain source subpart labels there.
   assets=[i for i,b in enumerate(blocks) if b['type']=='asset']
   if assets and part.lower() in ['a','b','c']:cand=[assets[0]]
  if not cand:
   for i,b in enumerate(blocks):
    if b['type']=='asset' and b.get('path') and labs[:len(b['path'])]==b['path']:
     b.setdefault('graphic_marks',[]).append({'part':part,'value':m['value']});break
   else:raise ValueError(('unplaced source mark',q['record_id'],part,[(b.get('text','ASSET'),b.get('path')) for b in blocks]))
   continue
  blocks[cand[-1]].setdefault('marks',[]).append(m['value'])
 return blocks

SECTIONS={};SHARED=defaultdict(list)
for p in sorted((D/'extraction').glob('batch_*.json')):
 b=json.loads(p.read_text())
 if 'section_header' in b:
  h=b['section_header'];SECTIONS[b['records'][0]['record_id']]={'heading':h['printed_heading'],'descriptor':h.get('question_specific_descriptor'),'total':h.get('printed_total')}
 for h in b.get('section_headers',[]):SECTIONS[h['before_record']]=h
 for h in b.get('shared_instructions',[]):SHARED[h['before_record']].append(h)
IR=[]
for q in QS:IR.append({'record_id':q['record_id'],'blocks':attach_marks(q,make_ir(q))})
(OUT/'render_ir.json').write_text(json.dumps(IR,ensure_ascii=False,indent=2)+'\n')

doc=Document();sec=doc.sections[0]
sec.page_width=Pt(595.28);sec.page_height=Pt(841.89)
sec.top_margin=Pt(37);sec.bottom_margin=Pt(34);sec.left_margin=Pt(34);sec.right_margin=Pt(34)
sec.header_distance=Pt(14);sec.footer_distance=Pt(15)
normal=doc.styles['Normal'];normal.font.name=FONT;normal.font.size=Pt(FS)
normal.paragraph_format.line_spacing=1.12;normal.paragraph_format.space_after=Pt(2)
# Avoid default Office font dependencies in converter inspections.
for style in doc.styles:
 if hasattr(style,'font'):style.font.name=FONT
settings=doc.settings.element;mp=el('m:mathPr');mf=el('m:mathFont');mf.set(qn('m:val'),FONT);mp.append(mf);settings.append(mp)
header=sec.header.paragraphs[0];header.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=header.add_run('CBSE CLASS 12 • CHEMISTRY  |  QUESTION COLLECTION');r.font.name=FONT;r.font.size=Pt(7)
footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
f=el('w:fldSimple');f.set(qn('w:instr'),'PAGE');footer._p.append(f)

def columns(s,n):
 cols=s._sectPr.find(qn('w:cols'));cols.set(qn('w:num'),str(n));cols.set(qn('w:space'),'300');cols.set(qn('w:equalWidth'),'1')
columns(sec,1)

def section(n,start=WD_SECTION.CONTINUOUS):
 s=doc.add_section(start);columns(s,n)
 # Section marker empty paragraph is tiny, not a large apparent blank line.
 p=doc.paragraphs[-1];p.paragraph_format.space_after=Pt(0);p.paragraph_format.space_before=Pt(0);p.paragraph_format.line_spacing=Pt(1)
 for r in p.runs:r.font.size=Pt(1)
 return s

def para(txt='',bold=False,italic=False,align=None,indent=0,keep=False,size=None):
 p=doc.add_paragraph();p.paragraph_format.left_indent=Pt(indent);p.paragraph_format.keep_with_next=keep
 if align is not None:p.alignment=align
 inline(p,txt,bold,italic)
 if size:
  for r in p.runs:r.font.size=Pt(size)
 return p

def add_marks(p,values):
 # Right tab on an extra line inside the existing source-part paragraph prevents
 # detached marks after continuous-section column balancing.
 indent=(p.paragraph_format.left_indent.pt if p.paragraph_format.left_indent else 0)
 p.paragraph_format.tab_stops.add_tab_stop(Pt(255.1-indent),WD_TAB_ALIGNMENT.RIGHT)
 p.add_run().add_break();p.add_run('\t');inline(p,'   '.join(values),italic=True)
 return p

def source_asset(a):
 # Original-vector panels and reviewed redraws use high resolution image fallback
 # in DOCX to work in all Word readers; scientific text remains native elsewhere.
 src=D/a;dest=OUT/(src.stem+'_export.png')
 if not dest.exists():
  svg=pymupdf.open(src);page=svg.convert_to_pdf();pd=pymupdf.open('pdf',page);pd[0].get_pixmap(matrix=pymupdf.Matrix(3,3),alpha=False).save(dest)
 return dest

def picture(a,choice=False,graphic_marks=None):
 img=source_asset(a);im=Image.open(img);w,h=im.size
 if graphic_marks:
  # Cut only across largest fully white inter-scheme bands. The source image is
  # conserved pixel-for-pixel; marks remain separate editable, right-aligned runs.
  import numpy as np
  ink=np.asarray(im.convert('L')).min(axis=1)<245
  gaps=[];start=None
  for y,v in enumerate(ink):
   if not v and start is None:start=y
   if v and start is not None:
    if start>0:gaps.append((y-start,(start+y)//2))
    start=None
  cuts=sorted(x[1] for x in sorted(gaps,reverse=True)[:len(graphic_marks)-1])
  assert len(cuts)==len(graphic_marks)-1
  for k,(top,bottom) in enumerate(zip([0]+cuts,cuts+[h])):
   band=im.crop((0,top,w,bottom));bandpath=OUT/(Path(a).stem+f'_band{k}.png');band.save(bandpath)
   p=doc.add_paragraph();p.paragraph_format.left_indent=Pt(8);p.add_run().add_picture(str(bandpath),width=Pt(min(242,w/3)))
   add_marks(p,[graphic_marks[k]['value']])
  return p
 # Native source size is in PDF pt, raster is3x; enlarge only to column bound.
 maxw=227 if choice else 242;wp=min(maxw,w/3)
 if h/3>350:wp=min(wp,350*w/h)
 p=doc.add_paragraph();p.paragraph_format.left_indent=Pt(16 if choice else 8);p.paragraph_format.space_after=Pt(3)
 p.add_run().add_picture(str(img),width=Pt(wp));return p

def table(a):
 t=json.loads((D/a).read_text());headers=t['headers'];rows=t['rows'];n=len(headers)
 # Column widths are source-proportional, keeping notation from breaking mid-formula.
 ratios=[1]*n
 if 'Q029' in a:ratios=[1.55,1.1,1.25,1.05]
 if 'Q027' in a and 'P07' in a:ratios=[.9,1,1,1.7]
 if 'Q018' in a:ratios=[1.15,1.05,1.35]
 widths=[250*x/sum(ratios) for x in ratios]
 tb=doc.add_table(rows=1,cols=n);tb.autofit=False;tb.alignment=1
 props=tb._tbl.tblPr
 margins=el('w:tblCellMar')
 for side in ['top','left','bottom','right']:
  mm=el('w:'+side);mm.set(qn('w:w'),'35');mm.set(qn('w:type'),'dxa');margins.append(mm)
 props.append(margins)
 borders=el('w:tblBorders')
 for side in ['top','left','bottom','right','insideH','insideV']:
  bd=el('w:'+side);bd.set(qn('w:val'),'nil' if side=='insideH' and t.get('layout',{}).get('horizontal_rules')=='outer_and_header' else 'single');bd.set(qn('w:sz'),'4');borders.append(bd)
 props.append(borders)
 for rowidx,vals in enumerate([headers]+rows):
  row=tb.rows[0] if rowidx==0 else tb.add_row()
  # Keep complete rows, but allow table to continue between rows if required.
  row._tr.get_or_add_trPr().append(el('w:cantSplit'))
  if rowidx==0:row._tr.get_or_add_trPr().append(el('w:tblHeader'))
  for j,val in enumerate(vals):
   cell=row.cells[j];cell.width=Pt(widths[j]);p=cell.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER
   p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2);p.paragraph_format.line_spacing=1.05
   lay=t.get('layout',{})
   hi=lay.get('header_italic',[])
   inline(p,str(val),italic=rowidx==0 and (hi=='all' or j in hi))
   if j==0 and lay.get('first_column_alignment')=='left':p.alignment=WD_ALIGN_PARAGRAPH.LEFT
   if rowidx==0 and lay.get('horizontal_rules')=='outer_and_header':
    cb=el('w:tcBorders');bottom=el('w:bottom');bottom.set(qn('w:val'),'single');bottom.set(qn('w:sz'),'4');cb.append(bottom);cell._tc.get_or_add_tcPr().append(cb)
   for r in p.runs:r.font.size=Pt(7.0 if n>=4 else 7.5)
 for j,c in enumerate(tb.columns):c.width=Pt(widths[j])
 return tb

CODES=['56/1/1','56/2/1','56/4/1','56/5/1','56/6/1','56/7/1','56/S/1','56(B) • SET 5']
for qi,(q,ir) in enumerate(zip(QS,IR)):
 rid=q['record_id'];num=int(rid[-3:]);paper=int(rid[1:3])
 if num==1:
  if qi:section(1,WD_SECTION.CONTINUOUS)
  para('PAPER '+f'{paper:02}'+'  •  '+CODES[paper-1],bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,size=12,keep=True)
 if rid in SECTIONS:
  h=SECTIONS[rid]
  if num!=1:section(1,WD_SECTION.NEW_PAGE if rid=='P03-Q022' else WD_SECTION.CONTINUOUS)
  para(h.get('heading',h.get('printed_heading','')),bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,size=10.5,keep=True)
  if h.get('descriptor'):para(h['descriptor'],italic=True,keep=True)
  if h.get('total'):para(h['total'],italic=True,align=WD_ALIGN_PARAGRAPH.RIGHT,keep=True)
  section(2)
  if num==1 and qi:doc.paragraphs[-1].paragraph_format.keep_with_next=True
 for s in SHARED[rid]:
  para(s['text'],bold='bold' in s.get('style',''),italic='italic' in s.get('style',''),keep=True)
  for a,t in s.get('codes',s.get('choices',[])):para('('+a+') '+t,indent=8,keep=True)
 question_start=len(doc.paragraphs)
 first=True
 for bi,b in enumerate(ir['blocks']):
  if b['type']=='text':
   t=b['text'];is_or=t.strip()=='OR'
   path=b.get('path',[]);indent=0 if first else (8 if num<=16 else min(25,8+max(0,len(path)-1)*6))
   if first:t=str(num)+'.  '+t;first=False
   p=para(t,bold=is_or,align=WD_ALIGN_PARAGRAPH.CENTER if is_or else None,indent=0 if is_or else indent,keep=is_or)
   if bi==0:p.paragraph_format.space_before=Pt(5)
   if bi==0 or t.rstrip().endswith(':'):p.paragraph_format.keep_with_next=True
   # Preserve explicit source negative emphasis, not guessed emphasis.
   # Whole runs are split below to match marked text, leaving math untouched.
   for span in q.get('emphasis_spans',[]):
    for r in list(p.runs):
     target=span.get('text','')
     if target and re.search(r'(?<!\w)'+re.escape(target)+r'(?!\w)',r.text):
      parts=re.split('('+re.escape(target)+')',r.text);r.text=''
      cursor=r._r
      for part in parts:
       nr=copy.deepcopy(r._r);tt=nr.find(qn('w:t'))
       if tt is None:tt=el('w:t');nr.append(tt)
       tt.text=part;tt.set(qn('xml:space'),'preserve');cursor.addnext(nr);cursor=nr
       if part==target:
        pr=nr.find(qn('w:rPr'))
        if pr is None:pr=el('w:rPr');nr.insert(0,pr)
        if 'bold' in span.get('style',''):pr.append(el('w:b'))
        if 'italic' in span.get('style',''):pr.append(el('w:i'))
  else:
   if first:para(str(num)+'.',bold=True,keep=True);first=False
   if b['type']=='table':table(b['asset'])
   else:picture(b['asset'],bool(b.get('choice')),b.get('graphic_marks'))
  if b.get('marks'):
   add_marks(doc.paragraphs[-1],b['marks'])
 # Keep complete MCQs together, and avoid splitting a source label from its figure.
 # Long questions may break normally with widow/orphan protection.
 if num<=16:
  for pp in doc.paragraphs[question_start:]:pp.paragraph_format.keep_with_next=True
  doc.paragraphs[-1].paragraph_format.keep_with_next=False
 # Native OOXML bookmarks delimit every parent occurrence, including tables.
 start=el('w:bookmarkStart');start.set(qn('w:id'),str(qi+1));start.set(qn('w:name'),rid.replace('-','_'))
 pp=doc.paragraphs[question_start]._p;pp.insert(1 if pp.find(qn('w:pPr')) is not None else 0,start)
 end=el('w:bookmarkEnd');end.set(qn('w:id'),str(qi+1));doc.paragraphs[-1]._p.append(end)
 spacer=doc.add_paragraph();spacer.paragraph_format.space_after=Pt(1);spacer.paragraph_format.space_before=Pt(0);spacer.paragraph_format.line_spacing=Pt(2)
 spacer.add_run().font.size=Pt(1)

# Suppress widow/orphan splitting without locking entire long questions.
for p in doc.paragraphs:p.paragraph_format.widow_control=True
path=OUT/'question_collection_candidate.docx';doc.save(path)
# Remove an unused template Courier declaration, keeping only installed font names.
from zipfile import ZipFile,ZIP_DEFLATED
with ZipFile(path) as z:parts={n:z.read(n) for n in z.namelist()}
for n in ['word/fontTable.xml','word/stylesWithEffects.xml']:
 parts[n]=parts[n].replace(b'Courier',b'DejaVu Sans Mono')
with ZipFile(path,'w',ZIP_DEFLATED) as z:
 for n,data in parts.items():z.writestr(n,data)
print(path, 'paragraphs',len(doc.paragraphs),'tables',len(doc.tables),'sections',len(doc.sections))
print('IR assets',sum(b['type']=='asset' for r in IR for b in r['blocks']),'tables',sum(b['type']=='table' for r in IR for b in r['blocks']))
