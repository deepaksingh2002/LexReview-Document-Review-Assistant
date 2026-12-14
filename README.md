# LexReview — Document Review Assistant
Educational portfolio prototype for document operations and introductory e-discovery workflows. Not legal advice or a production legal review system.

## Run locally
Python 3.10+ recommended.
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m streamlit run app.py
```
Upload the fictional files in `samples/`, process them, search for a keyword, verify suggested categories, save reviewer notes, and export an Excel report. Upload the same file twice to check duplicate detection. Try your own synthetic DOCX and text-based PDF.

## Features
- PDF/DOCX/TXT text extraction, SHA-256 exact-file duplicate detection
- Rule-based category suggestions, literal keyword search and contact-pattern counts
- Human review status and notes, dashboard and Excel metadata export

## Tests
`python -m unittest discover -s tests -v`

## Limitations
No OCR, semantic search, authentication, persistent database, legal privilege determination or production security controls. Contact patterns may produce false positives. Exact-file hashes do not detect near duplicates. Do not upload confidential documents to public deployments. Data lives in the current Streamlit session. Use synthetic or authorized documents only.

## Portfolio disclosure
AI-assisted starter implementation. Run, inspect, test and customize it before presenting it as your own work. Document your actual changes and test results.
