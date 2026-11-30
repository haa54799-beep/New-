#!/usr/bin/env python3
"""Preserve a source scientific figure as clipped vector, never rasterize question text.

Not a hand redraw; inventory must disclose source-vector preservation. For scanned
figures the original raster fallback remains the fidelity authority. Run only on
explicit figure rectangles; agent must inspect each preview/source before review.
"""
from pathlib import Path
import csv
import pymupdf as f
D=Path(__file__).resolve().parents[1]
def create(record,page,rect,stem,notes):
    doc=f.open(D.parent/'25_Chemistry (1).pdf');clip=f.Rect(*rect)
    out=f.open();p=out.new_page(width=clip.width,height=clip.height)
    p.show_pdf_page(p.rect,doc,page-1,clip=clip)
    dest=D/'assets'/(stem+'.svg');assert not dest.exists(),dest
    dest.write_text(p.get_svg_image())
    p.get_pixmap(matrix=f.Matrix(2.5,2.5)).save(D/'assets'/(stem+'_render.png'))
    doc[page-1].get_pixmap(matrix=f.Matrix(3,3),clip=clip).save(D/'assets/fallbacks'/(stem+'_source.png'))
    inv=D/'diagram_and_asset_inventory.csv';rows=list(csv.DictReader(inv.open()));fields=list(rows[0]);n=1+sum(r['record_id']==record for r in rows)
    rows.append(dict(zip(fields,[record+f'-F{n:02}',record,str(page),'source_vector_scientific_panel','assets/'+stem+'.svg','assets/fallbacks/'+stem+'_source.png','pending_visual_comparison',notes+' Original-vector preservation, NOT a hand redraw. Preview assets/'+stem+'_render.png.'])))
    with inv.open('w',newline='') as h:w=csv.DictWriter(h,fieldnames=fields);w.writeheader();w.writerows(rows)
    return 'assets/'+stem+'.svg'
if __name__=='__main__':
    import sys
    create(sys.argv[1],int(sys.argv[2]),list(map(float,sys.argv[3].split(','))),sys.argv[4],sys.argv[5])
