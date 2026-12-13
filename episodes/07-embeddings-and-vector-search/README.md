# 7. Embeddings and vector search

Search by meaning instead of by words: "my screen is black" finds "My laptop is broken".

## Goal
Viewers understand what an embedding is, how similarity is measured, and how to search the help
desk articles by meaning, first in Python, then in BigQuery with `VECTOR_SEARCH`.

## What to show
- An embedding: a text becomes 768 numbers (`gemini-embedding-001`); only distances matter.
- `task_type`: `RETRIEVAL_DOCUMENT` for articles, `RETRIEVAL_QUERY` for questions.
- Cosine similarity in plain Python: "I can't print" is close to "paper jam", far from "annual leave".
- Embed the title and steps of each help desk article, search in Python.
- Store embeddings in BigQuery as `ARRAY<FLOAT64>`, search with `VECTOR_SEARCH`, distance 0 = same meaning.
- Questions without the article's words still find the right article.
- Tips: same model for both sides, embed again after changes, chunks for long texts, vector index
  only for big tables.
- The seeder (`scripts/seed_helpdesk.py`) does the same for `course_kb_articles`; the help desk
  agent uses the search as a tool.

## Check before recording
- Is the embedding model available in your region (`COURSE_EMBEDDING_MODEL`, `GOOGLE_CLOUD_LOCATION`)?

## Examples

Read in this order:

1. [`01_embeddings_and_vector_search.ipynb`](01_embeddings_and_vector_search.ipynb): embeddings, similarity, search in Python, then in BigQuery.
