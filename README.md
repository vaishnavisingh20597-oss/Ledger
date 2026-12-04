# Ledger

A free, local prototype that extracts financial KPIs from an annual report
and answers questions about it. Tested only on Apple's 2024 10-K.

## How it works
- **Questions:** PDF -> Markdown -> semantic chunks -> search -> local LLM
- **KPIs:** PDF -> Markdown -> tables -> six KPIs -> SQLite
- **Interface:** Flask serves a REST API and a dashboard

Simple KPI questions are answered from the database. Other questions use
retrieved passages and a local model (Ollama). If the model request fails,
the best passage is shown.

## Setup (Windows PowerShell)
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2:3b
```
Put the report at `data/raw_pdfs/apple_2024.pdf`, then:
```
python -c "from ledger.ingestion.pdf_to_markdown import convert_pdf; convert_pdf('data/raw_pdfs/apple_2024.pdf')"
python -m experiments.build_database
python run.py
```
Open http://127.0.0.1:5000

## API
- `GET /health`
- `GET /api/kpis`
- `POST /api/ask` with `{"question": "..."}`

## Tests
```
pytest -q
```

## Limitations
- One company and one report; "Apple" and "million USD" are fixed.
- Six KPIs from tables only. No EPS and no extraction from prose.
- If a KPI label repeats, the first value is kept.
- Only simple KPI question wordings use the database.
- Search can miss figures that are inside tables.
- LLM answers took 44 to 72 seconds on my laptop and can be wrong or imprecise.
- No login, CSRF protection or rate limiting. Local use only.
- Text in a document could try to instruct the model (prompt injection).
- No drift monitoring; logging covers only answer source and time.

