"""Find help desk articles by meaning, with BigQuery vector search.

    python scripts/search_helpdesk.py "my screen is black"

In a notebook:
    import sys; sys.path.insert(0, "../../scripts")
    from search_helpdesk import search
    search("my screen is black")

How it works: Gemini turns the question into an embedding (the same kind the seeder stored for
each article's title and steps); BigQuery VECTOR_SEARCH returns the articles whose embeddings
are nearest. Distance 0 means the same meaning; bigger means less alike.
Needs the full seed first (scripts/seed_helpdesk.py).
"""
import sys
from pathlib import Path

from dotenv import load_dotenv
from google.cloud import bigquery

from seed_helpdesk import ROOT, dataset_of, embed

load_dotenv(ROOT / ".env")


def search(question, top_k=3):
    """The top_k articles nearest to the question, as a list of dicts (id, title, file, distance)."""
    client = bigquery.Client()
    table = f"{dataset_of(client)}.course_kb_articles"
    question_vector = embed([question], "RETRIEVAL_QUERY")[0]

    sql = f"""
        SELECT base.id, base.title, base.category, base.file, distance
        FROM VECTOR_SEARCH(
          TABLE `{table}`, 'embedding',
          (SELECT @question AS embedding),
          top_k => @top_k, distance_type => 'COSINE')
        ORDER BY distance
    """
    config = bigquery.QueryJobConfig(query_parameters=[
        bigquery.ArrayQueryParameter("question", "FLOAT64", question_vector),
        bigquery.ScalarQueryParameter("top_k", "INT64", top_k),
    ])
    return [dict(row) for row in client.query(sql, job_config=config).result()]


def main(argv=None):
    words = sys.argv[1:] if argv is None else argv
    if not words:
        print('Usage: python scripts/search_helpdesk.py "your question"')
        raise SystemExit(1)
    question = " ".join(words)
    print(f"Question: {question}")
    for row in search(question):
        print(f"  {row['distance']:.3f}  {row['title']}  ({row['file']})")


if __name__ == "__main__":
    main()
