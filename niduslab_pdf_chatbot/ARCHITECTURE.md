# Architecture

```text
Machine_Learning_Essentials.pdf
        |
        v
PyMuPDF page extraction ----> paragraph-aware text chunks
        |
        +-- curated searchable figure descriptions (figures.json)
        +-- numbered table/page evidence (tables.json)
        |
        v
      index.json
        |
        v
TF-IDF vectorizer / cosine similarity retrieval
        ^
        |
User question -> FastAPI POST /ask -> retrieve evidence
                                  |
                     +------------+-------------+
                     |                          |
               Python formula              Optional Gemini
                calculation              (evidence only)
                     |                          |
                     +------------+-------------+
                                  v
                      answer + source metadata
```

The index records each passage's PDF page, section, content type, and table/figure label. Retrieval returns the top matching records. The calculation handler takes precedence for the documented house-price model and computes the arithmetic in Python.
