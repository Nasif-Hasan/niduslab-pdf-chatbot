"""Build a local, page-aware searchable index from the supplied textbook."""
from __future__ import annotations
import json, re
from pathlib import Path
import fitz
from .config import PDF_PATH, EXTRACT_DIR, INDEX_PATH

def section_for(text: str, fallback: str = "") -> str:
    # Match numbered section headings in extracted page text.
    for line in text.splitlines():
        s=line.strip()
        m=re.match(r'^(\d+(?:\.\d+)+)\s+(.{3,90})$',s)
        if m: return f"{m.group(1)} {m.group(2).strip()}"
    return fallback or "Reference book"

def build_index(pdf_path: Path = PDF_PATH) -> list[dict]:
    EXTRACT_DIR.mkdir(parents=True, exist_ok=True)
    doc=fitz.open(pdf_path)
    items=[]
    for i,page in enumerate(doc):
        pno=i+1; txt=page.get_text("text", sort=True)
        sec=section_for(txt)
        # Paragraph-aware chunks; avoid slicing a formula/example by character count.
        paras=[re.sub(r'\s+',' ',x).strip() for x in re.split(r'\n\s*\n',txt) if len(x.strip())>35]
        buf=[]
        for para in paras:
            if sum(len(x) for x in buf)+len(para)>1000 and buf:
                chunk=' '.join(buf)
                items.append({'text':chunk,'page':pno,'section':sec,'type':'text','label':''})
                buf=[]
            buf.append(para)
        if buf:
            items.append({'text':' '.join(buf),'page':pno,'section':sec,'type':'text','label':''})
    # Add figure descriptions (curated from captions and direct page inspection).
    fpath=EXTRACT_DIR/'figures.json'
    if fpath.exists():
        for f in json.loads(fpath.read_text(encoding='utf8')):
            items.append({'text':f["label"]+'. '+f['description'],'page':f['page'],'section':f['section'],'type':'figure','label':f['label']})
    # Add numbered table entries as atomic records. Page text contains their row/column content.
    tpath=EXTRACT_DIR/'tables.json'
    if tpath.exists():
        for t in json.loads(tpath.read_text(encoding='utf8')):
            pg=doc[t['page']-1].get_text('text',sort=True)
            # Keep page's complete text as the table evidence; include title and label.
            items.append({'text':t['title']+'\n'+pg,'page':t['page'],'section':t.get('section',section_for(pg)),'type':'table','label':t['label']})
    INDEX_PATH.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf8')
    return items

if __name__=='__main__':
    rows=build_index(); print(f'Built {len(rows)} searchable records from {PDF_PATH.name}')
