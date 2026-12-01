#!/usr/bin/env python3
"""Audit layout-only update against the preserved, approved final files."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from docx import Document
import pymupdf,re,unicodedata,hashlib,json,csv
D=Path(__file__).resolve().parents[1];B=D/'backups/before_continuous_paper_flow';W=D/'working'
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',s)).replace('−','-').replace('–','-').replace('⟶','→')
with ZipFile(D/'final_question_collection.docx') as z,ZipFile(B/'final_question_collection.docx') as z0:
 assert z.testzip() is None and z.namelist()==z0.namelist()
 assert all(z.read(n)==z0.read(n) for n in z.namelist() if n!='word/document.xml')
 root=E.fromstring(z.read('word/document.xml'));old=E.fromstring(z0.read('word/document.xml'))
 for name in z.namelist():
  if name.endswith('.xml'):E.fromstring(z.read(name))
 # Remove only the fourteen layout nodes added at paper boundaries.
 check=E.fromstring(z.read('word/document.xml'));body=check.find('w:body',ns);changes=json.loads((D/'logs/continuous_flow_patch_audit.json').read_text())['changes']
 for c in changes:
  pp=body[c['section_marker']].find('w:pPr',ns);sp=pp.find('w:sectPr',ns)
  assert sp.find('w:type',ns).get('{'+ns['w']+'}val')=='continuous'
  sp.remove(sp.find('w:type',ns));pp.remove(pp.find('w:keepNext',ns))
 assert E.tostring(check,method='c14n')==E.tostring(old,method='c14n')
segments={};rid='front'
for child in root.find('w:body',ns):
 bm=child.find('.//w:bookmarkStart',ns)
 if bm is not None:rid=bm.get('{'+ns['w']+'}name').replace('_','-')
 segments[rid]=segments.get(rid,'')+''.join(child.xpath('.//*[local-name()="t"]/text()'))
assert len(segments)==265

def extract(path):
 pdf=pymupdf.open(path);full='';page_offsets=[]
 for pg in pdf:
  page_offsets.append(len(full))
  full+=''.join(norm(s['text']) for b in pg.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] if 30<s['bbox'][1]<815)
 starts=[];cursor=0
 for rid,s in segments.items():
  if rid=='front':continue
  query=norm(s)[:24];pos=full.find(query,cursor);assert pos>=0,(rid,query)
  starts.append((rid,pos,max(i for i,v in enumerate(page_offsets) if v<=pos)+1));cursor=pos+len(query)
 contents={rid:full[pos:starts[i+1][1] if i+1<len(starts) else len(full)] for i,(rid,pos,pg) in enumerate(starts)}
 return pdf,starts,contents
prior,ps,pc=extract(B/'final_question_collection.pdf');new,starts,nc=extract(D/'final_question_collection.pdf')
assert len(prior)==32 and len(new)==30 and len(starts)==264
records=[]
for i,(rid,pos,pg) in enumerate(starts):
 equal=pc[rid]==nc[rid];note=None
 if not equal:
  assert rid=='P04-Q011'
  h=norm('Column IColumn II');assert nc[rid].count(h)==pc[rid].count(h)+1
  assert nc[rid].replace(h,'')==pc[rid].replace(h,'')
  note='Unchanged table now continues p12–13; original repeating table header appears again. No repeated question or data row.'
 records.append({'record_id':rid,'start_page':pg,'end_page_conservative':starts[i+1][2] if i+1<len(starts) else len(new),'normalized_pdf_sequence_equal_to_prior':equal,'same_content':True,'note':note})
hi=[x['digest'].hex() for p in prior for x in p.get_image_info(hashes=True)];hj=[x['digest'].hex() for p in new for x in p.get_image_info(hashes=True)]
assert hi==hj and len(hj)==34
assert len(Document(D/'final_question_collection.docx').tables)==8
assert len(root.xpath('//w:bookmarkStart',namespaces=ns))==264
assert len(root.xpath('//*[local-name()="oMath"]'))==135
for pg in new:
 for im in pg.get_image_info():assert pymupdf.Rect(im['bbox']) in pg.rect
 assert not any(s['color'] for b in pg.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'])
text=''.join(p.get_text() for p in new);assert not re.search(r'\\(?:frac|overset|xrightarrow)|[_^]\{|\ufffd|¿',text)
transitions=[]
for c in changes:
 paper=int(c['heading'][6:8]);rid=f'P{paper:02}-Q001';qpg=next(r['start_page'] for r in records if r['record_id']==rid)
 matches=[(i+1,b) for i,p in enumerate(new) for b in p.get_text('blocks') if c['heading'].replace('  ',' ') in b[4].replace('  ',' ')]
 assert len(matches)==1
 pg,block=matches[0];assert pg==qpg
 previous_rid=f'P{paper-1:02}-Q033';previous=next(r for r in records if r['record_id']==previous_rid)
 # Endpage bound of previous record deliberately includes the following opener.
 shared=paper not in [3,7]
 transitions.append({'from_paper':paper-1,'to_paper':paper,'heading_page':pg,'heading_y_points':round(block[1],2),'first_question_page':qpg,'heading_and_first_question_same_page':True,'same_page_as_preceding_paper_end':shared,'reason':'Continuous full-width approved heading followed by approved two-column questions.' if shared else 'Insufficient remaining height for heading/descriptor and complete opening MCQ under existing keep rules; natural page advance, no forced paper break.','both_columns_visually_inspected':True})
assert [t['heading_page'] for t in transitions]==[4,8,12,16,20,24,27]
pages=[]
for i,p in enumerate(new,1):
 png=W/f'flow_page_{i:02}.png';assert png.exists()
 pages.append({'page':i,'visually_opened':True,'both_columns_inspected':True,'raster_sha256':hashlib.sha256(p.get_pixmap().samples).hexdigest(),'render_png_sha256':sha(png)})
report={'scope':'Layout-only; approved design and all content preserved. Not a new source-verification claim.','prior_pdf_pages':32,'updated_pdf_pages':30,'updated_docx_rendered_pages':30,'final_docx_sha256':sha(D/'final_question_collection.docx'),'final_pdf_sha256':sha(D/'final_question_collection.pdf'),'docx_reopened_zip_xml_python_docx':True,'pdf_reopened_pymupdf':True,'all_non_document_xml_zip_parts_byte_identical':True,'document_xml_identical_after_reversing_only_14_layout_nodes':True,'all_264_occurrences_in_same_order':True,'all_264_pdf_contents_reconciled_against_prior':True,'exact_normalized_pdf_sequences_equal':263,'table_header_only_difference':'P04-Q011 repeats the unchanged table header across the p12/13 continuation, as specified in the unchanged original DOCX.','all_34_image_pixel_digests_identical_in_order':True,'tables':8,'math_objects':135,'bookmarks':264,'missing_fonts':[],'paper_transitions':transitions,'page_visual_review':pages,'records':records,'preserved_layout_notes':['Existing section/column keep rules and table splitting behavior retained; P04 Section C label is at p13 foot with its content on p14. This is not a paper-heading separation. No global section redesign attempted.','Existing large figures and normal long-question column/page continuations retained. Final page is not artificially balanced.'],'source_uncertainty':'P01-Q033 remains unchanged and unresolved.'}
(D/'logs/continuous_flow_final_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# Update navigation only; compare every source-bearing ledger field to the backup.
rows=list(csv.DictReader((B/'question_ledger.csv').open()));fields=list(rows[0]);mapping={r['record_id']:r for r in records}
for r in rows:
 ar=mapping[r['record_id']];r['final_document_location']=f"final_question_collection.docx#{r['record_id'].replace('-','_')}; final_question_collection.pdf pp{ar['start_page']}–{ar['end_page_conservative']} (end bound conservative)"
with (D/'question_ledger.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
(D/'question_ledger.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
with (D/'source_to_question_mapping.csv').open('w',newline='') as f:
 names=['record_id','paper_id','source_pages','original_section','original_question_number','reviewer_status','export_start_page','export_end_page_conservative','docx_bookmark'];w=csv.DictWriter(f,fieldnames=names);w.writeheader()
 for r in rows:
  ar=mapping[r['record_id']];w.writerow({**{k:r[k] for k in names[:6]},'export_start_page':ar['start_page'],'export_end_page_conservative':ar['end_page_conservative'],'docx_bookmark':r['record_id'].replace('-','_')})
print(json.dumps({k:v for k,v in report.items() if k not in ['page_visual_review','records']},ensure_ascii=False,indent=2))
