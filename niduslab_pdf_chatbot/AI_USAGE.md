# AI Usage Disclosure

This project was prepared with assistance from ChatGPT. AI assistance was used to plan the architecture, draft Python modules, create initial figure-description text from textbook captions, prepare tests, and draft documentation. The source PDF was inspected programmatically and selected figure pages were visually checked; the Figure 7.1.1 loan decision tree was directly inspected to verify its branches.

The developer must review the generated code, run it locally, verify the book content, and update this file to accurately describe any edits and additional AI tools used. Do not claim unperformed manual work.

An AI-generated design choice that was not used: requiring a hosted vector database and a large embedding model. The implementation instead uses local TF-IDF retrieval to keep setup light and reproducible.

Potential AI limitation discovered during preparation: automatic PDF table detection can produce more candidate regions than the 15 numbered tables in the textbook. The project therefore records numbered table captions separately and treats the page as the evidence unit.
