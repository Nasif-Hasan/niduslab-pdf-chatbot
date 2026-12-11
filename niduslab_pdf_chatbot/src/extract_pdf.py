"""Extract page-aware text and tables from the NidusLab reference PDF."""
from __future__ import annotations
import json
from pathlib import Path
import fitz
import pdfplumber

ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "data" / "Machine_Learning_Essentials.pdf"
OUT_DIR = ROOT / "data" / "extracted"


def extract_pdf(pdf_path: Path = PDF_PATH) -> dict:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf_path)
    pages = []
    for page_index, page in enumerate(doc):
        page_no = page_index + 1
        text = page.get_text("text", sort=True)
        pages.append({"page": page_no, "text": text, "tables": []})

    # pdfplumber preserves table rows/cells better than flattening page text.
    with pdfplumber.open(pdf_path) as pdf:
        for page_index, page in enumerate(pdf.pages):
            try:
                tables = page.extract_tables() or []
            except Exception:
                tables = []
            for table_index, table in enumerate(tables, start=1):
                cleaned = [[(cell or "").strip() for cell in row] for row in table]
                cleaned = [row for row in cleaned if any(row)]
                if cleaned:
                    pages[page_index]["tables"].append({
                        "label": "", "table_index_on_page": table_index,
                        "rows": cleaned
                    })

    payload = {
        "source_file": pdf_path.name,
        "page_count": len(pages),
        "pages": pages,
        "figures": [],
        "notes": [
            "Figure descriptions must be verified against rendered PDF pages.",
            "Table labels and section metadata require a validation pass."
        ]
    }
    (OUT_DIR / "extraction.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "extracted_text.txt").write_text(
        "\n".join(f"\n===== PDF PAGE {p['page']} =====\n{p['text']}" for p in pages), encoding="utf-8")
    return payload


if __name__ == "__main__":
    result = extract_pdf()
    print(f"Extracted {result['page_count']} pages to {OUT_DIR}")
    print(f"Detected {sum(len(p['tables']) for p in result['pages'])} table candidates")
