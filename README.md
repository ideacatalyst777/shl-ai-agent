# SHL AI Agent

AI-powered semantic search system for SHL assessments.

## Features
- SHL assessment scraping
- Semantic search using Sentence Transformers
- FAISS vector search
- FastAPI backend

## Tech Stack
- Python
- FastAPI
- Sentence Transformers
- FAISS
- BeautifulSoup

## Run Project

```bash
uvicorn app:app --reload
```

## API Endpoint

```bash
/search?query=python developer
```