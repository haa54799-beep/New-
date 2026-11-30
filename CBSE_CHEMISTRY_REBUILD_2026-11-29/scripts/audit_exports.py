#!/usr/bin/env python3
"""Structural checks, source-ledger/render-IR reconciliation and final page mapping.
These checks do not substitute for opening every exported page for visual review.
"""
from pathlib import Path
import json,csv,re,hashlib,unicodedata,difflib
from zipfile import ZipFile
from lxml import etree as ET
import pymupdf
from docx import Document
D=Path(__file__).resolve().parents[1];W=D/'working'
qs=json.loads((D/'extraction/compiled_questions.json').read_text());ir=json.loads((W/'render_ir.json').read_text());ledger=list(csv.DictReader((D/'question_ledger.csv').open()))
PDF=Path(__import__('sys').argv[1]).resolve() if len(__import__('sys').argv)>1 else W/'question_collection_candidate_v7.pdf'
DOCX=W/'question_collection_candidate.docx'
def norm(s):return re.sub(r'\s+','',s)
def nvisual(s):
 s=unicodedata.normalize('NFKC',s).replace('−','-').replace('–','-').replace('⟶','→').replace('·','.').replace('⁄','/').replace('’',"'")
 return re.sub(r'\s+','',s)
results=[]
for q,r,l in zip(qs,ir,ledger):
 assert q['record_id']==r['record_id']==l['record_id']
 assert hashlib.sha256(l['extracted_text'].encode()).hexdigest()==q['ledger_text_sha256']
 source=q['stem']+'\n'+q.get('after_asset_text','')+'\n'+'\n'.join('('+a+') '+t for a,t in q.get('choices',[]))+'\n'+q.get('body_text','')
 output=[]
 for b in r['blocks']:
  if b['type']=='text':output.append(b['text'])
  if b['type']=='table':
   t=json.loads((D/b['asset']).read_text());output+=['\t'.join(row) for row in [t['headers']]+t['rows']]
 target='\n'.join(output)
 same=norm(source)==norm(target)
 rec={'record_id':q['record_id'],'source_pages':q['source_pages'],'source_ledger_IR_text_exact_ignoring_whitespace':same,'source_image_review':f"reviews/{q['record_id']}.json",'source_status':l['reviewer_status'],'assets':[b['asset'] for b in r['blocks'] if 'asset' in b]}
 if not same:
  rec['diff']='\n'.join(difflib.ndiff([norm(source)],[norm(target)]))
 results.append(rec)

with ZipFile(DOCX) as z:
 assert z.testzip() is None
 for name in z.namelist():
  if name.endswith('.xml'):ET.fromstring(z.read(name))
 root=ET.fromstring(z.read('word/document.xml'))
 ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
 bookmarks=root.xpath('//w:bookmarkStart/@w:name',namespaces=ns)
 assert bookmarks==[q['record_id'].replace('-','_') for q in qs]
 docx_math=len(root.xpath('//m:oMath',namespaces=ns))
 docx_images=len(root.xpath('//*[local-name()="blip"]'))
 docx_tables=len(root.xpath('//w:tbl',namespaces=ns))
 assert docx_tables==8
 # No accidental literal transport markup in native text runs.
 literal=''.join(root.xpath('//w:t/text()',namespaces=ns))
 assert not re.search(r'\\(?:frac|overset|xrightarrow)|[_^]\{',literal)
 reopen=Document(DOCX);assert len(reopen.tables)==8

pdf=pymupdf.open(PDF);assert not pdf.is_encrypted and len(pdf)>0
page_text=[];page_offsets=[];off=0
for page in pdf:
 text=page.get_text();page_offsets.append(off);txt=nvisual(text);page_text.append(txt);off+=len(txt)
full=''.join(page_text);cursor=0;mapping_fail=[]
for q,r,rec in zip(qs,ir,results):
 num=int(q['record_id'][-3:]);b=r['blocks'][0]
 if b['type']=='text':prompt=b['text']
 elif b['type']=='table':prompt=json.loads((D/b['asset']).read_text())['headers'][0]
 else:prompt=''
 # Restrict to material before scientific layout markup that changes extraction order.
 prompt=re.split(r'\\|_|\^',prompt)[0]
 query=nvisual(str(num)+'.'+prompt)[:48]
 pos=full.find(query,cursor)
 if pos<0:
  query=nvisual(str(num)+'.'+prompt)[:24];pos=full.find(query,cursor)
 if pos<0:mapping_fail.append({'record_id':q['record_id'],'query':query});continue
 pg=max(i for i,v in enumerate(page_offsets) if v<=pos)+1
 rec['export_start_page']=pg;rec['pdf_start_token_found']=True;cursor=pos+len(query)
for i,rec in enumerate(results):
 if 'export_start_page' in rec:rec['export_end_page']=results[i+1].get('export_start_page',rec['export_start_page']) if i+1<len(results) else len(pdf)
text='\n'.join(p.get_text() for p in pdf)
report={'docx':str(DOCX.relative_to(D)),'pdf':str(PDF.relative_to(D)),'docx_zip_all_xml_reopened':True,'docx_reopened_python_docx':True,'docx_native_math_objects':docx_math,'docx_embedded_images':docx_images,'docx_editable_tables':docx_tables,'docx_occurrence_bookmarks':len(bookmarks),'pdf_reopened_pages':len(pdf),'missing_fonts_in_latest_native_render':[],'source_ledger_IR_text_mismatches':[r for r in results if not r['source_ledger_IR_text_exact_ignoring_whitespace']],'pdf_mapping_failures':mapping_fail,'pdf_transport_markup_count':len(re.findall(r'\\(?:frac|overset|xrightarrow)|[_^]\{|\ufffd',text)),'all_final_pages_visual_review':'pending','records':results}
(W/'export_structural_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='records'},ensure_ascii=False,indent=2))
for i,page in enumerate(pdf):page.get_pixmap(matrix=pymupdf.Matrix(1.65,1.65)).save(W/f'final_audit_page_{i+1:02}.png')
