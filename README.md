# AI Data Chatbot Lab

A collection of experiments for building chat interfaces over different data sources: web pages, SQL tables, Excel files, CSV files, JSON records, URLs, vector stores, and audio transcripts.

The original work was a notebook lab. This portfolio version keeps the useful ideas while excluding raw notebooks, local outputs, and old API keys from Git.

## What It Demonstrates

- Retrieval-style question answering over web documents
- Natural-language querying over SQL, Excel, and CSV data
- JSON data exploration with LangChain tools
- URL ingestion and FAISS vector indexing
- Audio transcription with OpenAI speech-to-text
- Safe project hygiene for old notebook experiments

## Experiment Map

```text
docs QA          web page -> chunks -> embeddings -> retrieval QA
SQL QA           database schema -> generated SQL -> answer
Excel/CSV QA     spreadsheet -> dataframe/SQLite -> natural-language query
JSON QA          JSON records -> schema-aware inspection
URL retrieval    URLs -> documents -> FAISS index -> semantic search
audio            MP3 -> transcript -> text analysis
```

See [EXPERIMENTS.md](EXPERIMENTS.md) for the lab notes.

## Clean Project Structure

```text
src/
  data_chatbot_recipes.py       Sanitized helper recipes from the notebooks
sample_data/
  hydrogen_projects_sample.csv  Small safe sample dataset
```

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create a local environment file:

```powershell
Copy-Item .env.example .env
```

Add your API key locally:

```text
OPENAI_API_KEY=
```

Run the sample recipe:

```powershell
python .\src\data_chatbot_recipes.py
```

## Security

The original notebook files are intentionally ignored because they contained old local outputs and hardcoded experimental API-key cells. Do not commit raw notebooks unless they have been cleaned and re-scanned.

This repository keeps only sanitized code, documentation, and a tiny sample dataset.
