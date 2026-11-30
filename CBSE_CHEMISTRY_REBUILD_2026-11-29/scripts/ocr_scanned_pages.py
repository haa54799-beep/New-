#!/usr/bin/env python3
"""Sequential page OCR cache, not verified question records. Safe to resume."""
import json,time,sys,hashlib
from pathlib import Path
import pymupdf as fitz
import numpy as np
from rapidocr_onnxruntime import RapidOCR
D=Path(__file__).resolve().parents[1]
engine=RapidOCR(intra_op_num_threads=2,inter_op_num_threads=1)
pdf=fitz.open(D.parent/'25_Chemistry (1).pdf')
pages=[int(p) for p in sys.argv[1:]] or list(range(1,49))
for number in pages:
 out=D/'extraction'/f'page_{number:03d}_ocr.json'
 if out.exists():
  json.loads(out.read_text());print(f'page {number}: existing result reopened',flush=True);continue
 page=pdf[number-1];pix=page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False)
 t=time.time();result,timing=engine(np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,pix.n))
 rows=[{'box':box,'text':txt,'confidence':float(conf)} for box,txt,conf in (result or [])]
 record={'source_page':number,'render_scale':2,'render_sha256':hashlib.sha256(pix.samples).hexdigest(),'engine':'RapidOCR_onnxruntime; package-bundled detector/classifier/recognizer','seconds':time.time()-t,'status':'unverified_raw_ocr','lines':rows}
 with out.open('x') as f:json.dump(record,f,ensure_ascii=False,indent=2)
 (D/'extraction'/f'page_{number:03d}_ocr.txt').write_text('\n'.join(r['text'] for r in rows)+'\n')
 print(f'page {number}: {len(rows)} OCR boxes, {record["seconds"]:.1f}s',flush=True)
