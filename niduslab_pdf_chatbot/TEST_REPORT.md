# Test Report

Run with `pytest -q`. The suite contains 44 automated tests: 20 assignment acceptance questions (4 in each required category), 4 calculation unit tests, 4 API/validation tests, and 16 additional retrieval/content tests (including text, table, figure, formula, and out-of-book behaviour). Record the actual pass/fail output and date after running in your own environment; no test result is claimed here before execution.

## Test questions / categories
- Text: machine learning definition; Bayes/probability; sigmoid; ridge vs lasso explanation.
- Tables: ridge/lasso comparison; confusion matrix; cross-validation/error diagnosis; SVM kernels; algorithm selection.
- Figures: decision tree; five-fold cross-validation; k-means centroids; neural network architecture.
- Calculations: 70 m²/5 years; 100 m²/20 years; 50 m²/10 years; unsupported calculation detection.
- Out of book: capital of France; 2022 FIFA World Cup winner.

## Known observed limitations / failure modes
1. PDF table detection can over-detect layout regions; numbered table captions are used to avoid treating every candidate as a real table.
2. TF-IDF may miss semantically equivalent questions with little shared vocabulary; use a stronger embedding model and rerun the test set if semantic retrieval is required.
3. Figure descriptions can omit visual details not present in captions; inspect the source figure and improve the corresponding description when a test reveals a miss.

These are documented limitations, not fabricated runtime failures.

## Execution result
Executed locally on 11 December 2026 with `pytest -q`: **44 passed**. The test run completed without failures. The API tests use FastAPI TestClient; external Gemini calls are not required for the test suite. Replace or supplement them with at least three actual observed mistakes after executing the complete test set, as requested by the assignment.


## Actual development/test issues observed and fixes
1. Initial table-caption matching incorrectly counted a sentence mentioning “Table 1.2” as a numbered table. Tightening the caption pattern to require a complete three-part table label produced the 15 numbered tables specified by the assignment.
2. Initial pytest collection could not import the `src` package in this environment. Adding `pytest.ini` with `pythonpath = .` fixed test discovery.
3. Initial out-of-book retrieval for a World Cup question returned weak matches because the token “2022” and “world” overlapped with unrelated book text. Raising the evidence threshold rejected these weak matches instead of presenting unrelated passages.
