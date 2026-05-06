# Experiment Notes

## Short Description

I explored several ways to make data queryable through natural language. The project started as separate notebook experiments, each focused on a different data format: documents, SQL, Excel, CSV, JSON, URLs, and audio.

The core question was: how does the chatbot architecture change when the source data changes?

## Problem

Chatbots are often demonstrated with plain text, but real data lives in many shapes. A useful assistant may need to answer from a webpage, a spreadsheet, a relational table, a JSON export, or an audio transcript.

The challenge was to test which retrieval or tool pattern fits each data type.

## Experiment 1: Web Document QA

**Methods**

Used a web page loader, text splitter, embeddings, vector storage, and retrieval QA.

```text
web page -> chunks -> embeddings -> vector store -> answer
```

**Result**

This worked well for prose-like content where the answer could be found in document chunks.

**Lab Note**

Document QA needs good chunking. If chunks are too broad, retrieval becomes noisy; if too small, answers lose context.

## Experiment 2: SQL Question Answering

**Methods**

Connected a SQL database through LangChain SQL utilities and let the model generate SQL queries from natural language.

```text
question -> SQL query -> database result -> answer
```

**Result**

This was more appropriate for tabular data than embeddings because the model could ask exact aggregate questions.

**Lab Note**

Structured data usually needs structured access. Vector search is not always the right tool.

## Experiment 3: Excel and CSV Chat

**Methods**

Loaded spreadsheet data into pandas and SQLite, then tested SQL chains and CSV agents.

```text
spreadsheet -> dataframe -> SQLite table -> natural-language query
```

**Result**

The spreadsheet experiments showed that a chatbot can become a lightweight analysis interface, but column names and data quality matter a lot.

**Lab Note**

The best user experience came from normalizing spreadsheet data before asking the model to reason over it.

## Experiment 4: JSON Toolkit

**Methods**

Loaded normalized hydrogen project records from JSON and tested schema-aware navigation through LangChain JSON tools.

```text
JSON records -> schema inspection -> targeted lookup
```

**Result**

The JSON approach was useful for nested records, but large JSON payloads need careful filtering before being passed to tools.

**Lab Note**

Schema awareness helps the model avoid treating structured data as one giant text blob.

## Experiment 5: URL Retrieval with FAISS

**Methods**

Loaded URLs, split the content into documents, embedded them, and stored vectors in FAISS.

```text
URLs -> documents -> embeddings -> FAISS -> semantic search
```

**Result**

This created a reusable retrieval index, but the quality depended heavily on successful page extraction and clean document text.

**Lab Note**

URL loaders are convenient, but production systems need robust crawling, deduplication, and content cleaning.

## Experiment 6: Audio Transcription

**Methods**

Transcribed an MP3 file with OpenAI speech-to-text.

```text
audio -> transcript -> searchable text
```

**Result**

This converted audio into another text source that could later be summarized or added to a retrieval pipeline.

**Lab Note**

Audio becomes much more useful once converted into clean transcript text with metadata.

## Key Technical Lesson

The most important lesson was that "chat with data" is not one architecture.

```text
documents need retrieval
tables need query generation
JSON needs schema-aware navigation
audio needs transcription first
```

The right tool depends on the structure of the source data.

## Current System

- Sanitized Python helper recipes
- Small hydrogen project sample dataset
- Notes describing each notebook experiment
- GitHub-safe ignore rules for raw notebooks and local data

## Limitations

- The original notebooks are not included in the portfolio commit because they contain old hardcoded API-key cells
- The sample dataset is intentionally small
- The code is a lab recipe collection, not a finished app
- Some original LangChain APIs may need modernization before production use

## Production Next Steps

- Rebuild the best experiments as clean notebooks without outputs or keys
- Add a simple Streamlit or FastAPI interface
- Add a data ingestion layer for CSV, Excel, JSON, URL, and audio
- Add tests for schema detection and SQL query generation
- Add better data cleaning for hydrogen project records
