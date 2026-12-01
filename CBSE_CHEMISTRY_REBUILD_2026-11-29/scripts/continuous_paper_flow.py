#!/usr/bin/env python3
"""Layout-only patch of the approved DOCX; all other ZIP parts retained byte-for-byte."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
import shutil,hashlib,json
D=Path(__file__).resolve().parents[1]
B=D/'backups/before_continuous_paper_flow'
W=D/'working';W.mkdir(exist_ok=True)
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def tag(n):return '{'+ns['w']+'}'+n
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if not B.exists():
 B.mkdir()
 for f in ['final_question_collection.docx','final_question_collection.pdf','progress_manifest.json','source_to_question_mapping.csv','question_ledger.csv','question_ledger.json','README.md','quality_audit_report.md','uncertainty_report.md']:
  shutil.copyfile(D/f,B/f)
 for name in ['final_export_structural_audit.json','final_native_content_audit.json','final_page_visual_audit.json']:
  shutil.copyfile(D/'logs'/name,B/name)
 (B/'recovery_manifest.json').write_text(json.dumps({p.name:sha(p) for p in B.iterdir() if p.is_file()},indent=2)+'\n')
for f in ['final_question_collection.docx','final_question_collection.pdf']:
 assert sha(B/f)==json.loads((B/'recovery_manifest.json').read_text())[f]
with ZipFile(B/'final_question_collection.docx') as z:parts={n:z.read(n) for n in z.namelist()}
root=E.fromstring(parts['word/document.xml']);body=root.find('w:body',ns);changes=[]
for i,x in enumerate(body):
 text=''.join(x.xpath('.//w:t/text()',namespaces=ns))
 if text.startswith('PAPER ') and not text.startswith('PAPER 01'):
  # Heading block is a one-column section terminated immediately before Q1.
  j=next(j for j in range(i+1,len(body)) if body[j].find('.//w:sectPr',ns) is not None)
  sp=body[j].find('.//w:sectPr',ns);typ=sp.find('w:type',ns)
  assert typ is None # Omitted section start type means nextPage in the approved file.
  typ=E.Element(tag('type'));typ.set(tag('val'),'continuous');sp.insert(0,typ)
  # Close the existing heading keep-next chain across its empty section marker.
  pp=body[j].find('w:pPr',ns);assert pp is not None
  assert pp.find('w:keepNext',ns) is None
  keep=E.Element(tag('keepNext'));pp.insert(0,keep)
  changes.append({'heading':text,'heading_paragraph':i,'section_marker':j,'section_start':'nextPage (implicit) -> continuous','heading_marker_keep_next':True})
assert len(changes)==7
parts['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
out=W/'continuous_flow_candidate.docx'
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for n,data in parts.items():z.writestr(n,data)
# Reverse exactly the permitted edits, then prove document.xml is otherwise identical.
old=E.fromstring(ZipFile(B/'final_question_collection.docx').read('word/document.xml'))
check=E.fromstring(parts['word/document.xml']);cb=check.find('w:body',ns)
for c in changes:
 pp=cb[c['section_marker']].find('w:pPr',ns);pp.remove(pp.find('w:keepNext',ns));sp=pp.find('w:sectPr',ns);sp.remove(sp.find('w:type',ns))
assert E.tostring(old,method='c14n')==E.tostring(check,method='c14n')
with ZipFile(out) as z, ZipFile(B/'final_question_collection.docx') as z0:
 assert z.testzip() is None and z.namelist()==z0.namelist()
 assert all(z.read(n)==z0.read(n) for n in z.namelist() if n!='word/document.xml')
report={'baseline_docx_sha256':sha(B/'final_question_collection.docx'),'baseline_pdf_sha256':sha(B/'final_question_collection.pdf'),'candidate_docx_sha256':sha(out),'changes':changes,'reverse_patch_canonical_document_xml_identical':True,'all_other_zip_parts_byte_identical':True,'fonts_styles_margins_spacing_images_tables_math_bookmarks_unchanged':True,'backup_directory':str(B.relative_to(D))}
(D/'logs/continuous_flow_patch_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
