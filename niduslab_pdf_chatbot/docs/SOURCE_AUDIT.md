# Reference PDF source audit

Source: `Machine_Learning_Essentials.pdf`

- PDF length: 48 pages.
- Main content: 9 chapters plus appendix.
- Figure labels detected from PDF text: 18 unique labels.
- Table labels detected from PDF text: 15 unique labels.

## Figure inventory (PDF page numbers)

| Figure | PDF page(s) containing label/caption |
|---|---:|
| Figure 1.5.1 | 8 |
| Figure 2.2.1 | 12 |
| Figure 2.3.1 | 13 |
| Figure 3.2.1 | 15–16 |
| Figure 3.3.1 | 17 |
| Figure 3.4.1 | 17–18 |
| Figure 4.1.1 | 21 |
| Figure 5.2.1 | 24–25 |
| Figure 5.3.1 | 26–27 |
| Figure 5.5.1 | 27 |
| Figure 6.1.1 | 29 |
| Figure 7.1.1 | 33 |
| Figure 7.1.2 | 33–34 |
| Figure 7.3.1 | 35–36 |
| Figure 8.1.1 | 38–39 |
| Figure 8.2.1 | 39 |
| Figure 9.1.1 | 43 |
| Figure 9.3.1 | 45 |

## Table inventory (PDF page numbers)

| Table | PDF page(s) containing label/caption |
|---|---:|
| Table 1.2.1 | 5–6 |
| Table 1.3.1 | 7 |
| Table 2.3.1 | 13 |
| Table 3.5.1 | 18 |
| Table 4.4.1 | 22 |
| Table 5.3.1 | 25 |
| Table 5.3.2 | 26 |
| Table 5.5.1 | 28 |
| Table 6.1.1 | 30 |
| Table 6.2.1 | 31 |
| Table 7.2.1 | 35 |
| Table 7.3.1 | 36 |
| Table 8.2.1 | 40 |
| Table 9.3.1 | 46 |
| Table A.1.1 | 47 |

## Extraction observations

- PyMuPDF successfully extracted text from all 48 pages in the initial local run.
- pdfplumber returned 23 table candidates. This is not the final table count: several candidates are likely boxed callouts or partial/duplicate detections. The 15 explicit table labels above are the authoritative inventory to validate against page images.
- A 48-page contact sheet was rendered for visual inspection at `docs/page_contact_sheet.jpg`.
- Figure descriptions have not yet been authored or validated. They must be created from the actual rendered pages, not inferred from captions alone.

## Important page-number rule

All source metadata must use the PDF page number (1–48), not the printed book page number. For example, the task explicitly refers to the loan decision tree as Figure 7.1.1 on PDF page 33.
