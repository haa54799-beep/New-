#!/usr/bin/env python3
"""Save explicitly source-compared editable table data with source fallback."""
from pathlib import Path
import json,csv
import pymupdf as f
D=Path(__file__).resolve().parents[1]
def create(record,page,rect,headers,rows,layout=None):
    stem=record+'_table';dest=D/'assets'/(stem+'.json');assert not dest.exists()
    data={'asset_id':record+'-T01','record_id':record,'source_page':page,'type':'editable_table','headers':headers,'rows':rows,'layout':layout or {'alignment':'center','header_italic':'all','horizontal_rules':'outer_and_header','vertical_rules':'all'},'source_fallback':'assets/fallbacks/'+stem+'_source.png'}
    dest.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');src=f.open(D.parent/'25_Chemistry (1).pdf');src[page-1].get_pixmap(matrix=f.Matrix(3,3),clip=f.Rect(*rect)).save(D/data['source_fallback'])
    inv=D/'diagram_and_asset_inventory.csv';a=list(csv.DictReader(inv.open()));fields=list(a[0]);a.append(dict(zip(fields,[record+'-T01',record,str(page),'table','assets/'+stem+'.json',data['source_fallback'],'pending_visual_comparison','Editable table; all headers/rows require direct comparison to source. Source fallback retained.'])))
    with inv.open('w',newline='') as h:w=csv.DictWriter(h,fieldnames=fields);w.writeheader();w.writerows(a)
    return 'assets/'+stem+'.json','\n'.join('\t'.join(row) for row in [headers]+rows)
