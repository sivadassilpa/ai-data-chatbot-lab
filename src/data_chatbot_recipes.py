"""Reusable, sanitized recipes from the original notebook experiments.

The original lab explored several ways to chat with data:
- web documents through retrieval QA
- CSV/Excel data through SQL-style querying
- JSON records through structured inspection
- URLs through FAISS vector search
- audio through speech-to-text transcription

This module keeps the portfolio version free of hardcoded keys and local paths.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
from sqlalchemy import create_engine


load_dotenv()


def load_csv_to_sqlite(csv_path: str | Path, table_name: str = "projects"):
    """Load a CSV file into an in-memory SQLite database."""
    dataframe = pd.read_csv(csv_path)
    engine = create_engine("sqlite:///:memory:")
    dataframe.to_sql(table_name, engine, index=False, if_exists="replace")
    return engine


def load_excel_to_sqlite(excel_path: str | Path, table_name: str = "projects"):
    """Load an Excel file into an in-memory SQLite database."""
    dataframe = pd.read_excel(excel_path)
    engine = create_engine("sqlite:///:memory:")
    dataframe.to_sql(table_name, engine, index=False, if_exists="replace")
    return engine


def summarize_json_schema(json_path: str | Path) -> dict[str, object]:
    """Return a compact schema summary for a JSON object or list of objects."""
    with Path(json_path).open(encoding="utf-8") as file:
        payload = json.load(file)

    if isinstance(payload, list):
        first_item = payload[0] if payload else {}
        return {
            "type": "list",
            "records": len(payload),
            "fields": sorted(first_item.keys()) if isinstance(first_item, dict) else [],
        }

    if isinstance(payload, dict):
        return {"type": "object", "fields": sorted(payload.keys())}

    return {"type": type(payload).__name__, "fields": []}


def transcribe_audio(audio_path: str | Path, model: str = "whisper-1") -> str:
    """Transcribe an audio file with the OpenAI API."""
    client = OpenAI()
    with Path(audio_path).open("rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model=model,
            file=audio_file,
        )
    return transcript.text


if __name__ == "__main__":
    engine = load_csv_to_sqlite("sample_data/hydrogen_projects_sample.csv")
    with engine.connect() as connection:
        rows = connection.exec_driver_sql(
            "select name, state, project_type from projects"
        ).fetchall()
        for row in rows:
            print(row)
