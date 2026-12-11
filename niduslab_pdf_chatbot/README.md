# NidusLab PDF Chatbot

A FastAPI question-answering service grounded in the supplied 48-page `Machine_Learning_Essentials.pdf`. It indexes page-aware text, adds searchable descriptions for the book figures, keeps numbered tables as page-level evidence, and handles the textbook's worked house-price model with Python arithmetic.

## Requirements
Python 3.10+ (recommended 3.11 or 3.12), pip, and the included reference PDF. An internet connection is needed only to install packages or use the optional Gemini API.

## Windows setup (PowerShell)
1. Extract the ZIP file. Open the extracted `niduslab_pdf_chatbot` folder in VS Code.
2. Open Terminal > New Terminal.
3. Create a virtual environment: `py -m venv .venv`
4. Activate it: `.venv\Scripts\Activate.ps1` (if blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again).
5. Install dependencies: `python -m pip install --upgrade pip` then `pip install -r requirements.txt`.
6. Build the searchable index: `python run_index.py`.
7. Optional Gemini: copy `.env.example` to `.env`, add your own `GEMINI_API_KEY`. The application works without a key using a conservative local evidence-only response. Never upload `.env`.
8. Start the API: `uvicorn src.main:app --reload`.
9. Open `http://127.0.0.1:8000/docs` and try `POST /ask`. Health check: `http://127.0.0.1:8000/health`.

## macOS/Linux
Create environment: `python3 -m venv .venv`; activate with `source .venv/bin/activate`; install `pip install -r requirements.txt`; build index `python run_index.py`; start `uvicorn src.main:app --reload`.

## Example request
`POST /ask` JSON: `{"question":"Does ridge regression set weights to exactly zero?"}`. Response contains `answer` and `sources` (section, PDF page, type, label).

## Design choices
- Chunking is paragraph-aware (about 1,000 characters maximum per ordinary text chunk); figure descriptions and numbered tables are atomic records. This avoids splitting a figure description or table record.
- Retrieval uses a local TF-IDF vector-space index with unigram/bigram features. This is intentionally lightweight and does not require downloading a large embedding model. It is an alternative vector-space retrieval implementation; it is not a neural embedding model.
- Table evidence includes the complete page text and the numbered table label. The book's table rows are therefore kept with their headings and surrounding context rather than separated into unrelated fragments.
- Figures are indexed through `data/extracted/figures.json`. Descriptions are based on captions and visual inspection; Figure 7.1.1's branch outcomes were checked against the rendered page.
- The house-price worked example is calculated in Python using the book's stated model: 40 + 2.1 × area − 1.5 × age (price in thousands of dollars).
- Gemini is optional. If configured, it receives only retrieved evidence and is instructed not to use outside knowledge. If not configured or unavailable, a local evidence-only fallback returns the retrieved passages.

## Run tests
`pytest -q` (44 automated tests; includes the required 20-question category set)

## Limitations
- TF-IDF is a sparse vector representation, not a neural semantic embedding model; paraphrases with little word overlap may be missed. This keeps installation light, but a sentence-transformer embedding model would be a useful next upgrade.
- Table extraction is indexed at page level, not yet a fully normalized cell-by-cell database.
- Figure descriptions are curated searchable text, not live visual reasoning. Review `data/extracted/figures.json`.
- The deterministic calculator currently implements the textbook's worked house-price model. Other calculations are answered from retrieved evidence or require a future explicitly validated handler.
- Gemini output depends on API availability and model behaviour; always inspect citations and test results.
