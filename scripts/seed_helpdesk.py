"""Seed the help desk example: articles into the bucket, contacts and tickets into BigQuery.

The data lives in data/helpdesk/*.json. Change the JSON (by hand, or with Copilot: see
data/helpdesk/README.md), check it, then seed:

    python scripts/seed_helpdesk.py --check     # only check the JSON (no cloud)
    python scripts/seed_helpdesk.py --preview   # check, and write the articles as Markdown to kb-preview/
    python scripts/seed_helpdesk.py             # check, then fill the bucket and BigQuery

The full seed also makes an embedding (a list of numbers that stands for the meaning) of each
article's title and steps, with Gemini, and stores it in course_kb_articles.embedding, so
scripts/search_helpdesk.py can find articles by meaning ("my screen is black" -> broken laptop).

In a notebook: %run ../../scripts/seed_helpdesk.py --check

Running it again gives the same result: it replaces the course_ tables and the articles under
COURSE_KB_PREFIX. It never touches other tables or other files in the bucket.
"""
import argparse
import json
import os
from datetime import date
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "helpdesk"

Category = Literal["IT", "HR", "Facilities"]
EMBEDDING_SIZE = 768                                    # numbers per embedding


class Link(BaseModel):
    title: str
    url: str


class Article(BaseModel):
    id: str = Field(pattern=r"^[a-z0-9-]+$", description="Also the file name: <id>.md")
    title: str
    category: Category
    tags: list[str]
    summary: str
    steps: list[str] = Field(min_length=1)
    contact_topic: str = Field(description="The topic of a contact in contacts.json")
    links: list[Link] = []
    updated_on: date


class Contact(BaseModel):
    topic: str = Field(pattern=r"^[a-z0-9-]+$")
    name: str
    category: Category
    location: str
    hours: str
    phone: str
    email: str
    url: str


class Ticket(BaseModel):
    ticket_id: int
    employee: str
    category: Category
    summary: str
    urgency: Literal["low", "medium", "high"]
    status: Literal["open", "done"]
    created_on: date


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def load():
    """Read and check the three JSON files. Stops with a clear message at the first problem."""
    articles = [Article.model_validate(row) for row in read("articles.json")]
    contacts = [Contact.model_validate(row) for row in read("contacts.json")]
    tickets = [Ticket.model_validate(row) for row in read("tickets.json")]

    for label, keys in [("article id", [a.id for a in articles]), ("contact topic", [c.topic for c in contacts]),
                        ("ticket id", [t.ticket_id for t in tickets])]:
        doubles = sorted({key for key in keys if keys.count(key) > 1})
        if doubles:
            raise SystemExit(f"Each {label} must be unique; used more than once: {doubles}")

    topics = {c.topic for c in contacts}
    unknown = [f"{a.id} -> {a.contact_topic}" for a in articles if a.contact_topic not in topics]
    if unknown:
        raise SystemExit(f"These articles point to a contact topic that is not in contacts.json: {unknown}")
    return articles, contacts, tickets


def embedding_text(article):
    """What we embed for one article: the title and the resolution (the steps)."""
    return article.title + "\n" + "\n".join(article.steps)


def embed(texts, task_type):
    """One embedding per text, with Gemini on Vertex AI.

    task_type is RETRIEVAL_DOCUMENT for articles and RETRIEVAL_QUERY for a question: the model
    makes slightly different vectors for each, which gives better matches.
    """
    from google import genai
    from google.genai import types

    client = genai.Client(vertexai=True, project=os.environ["GOOGLE_CLOUD_PROJECT"],
                          location=os.environ.get("GOOGLE_CLOUD_LOCATION", "europe-west4"))
    model = os.environ.get("COURSE_EMBEDDING_MODEL", "gemini-embedding-001")
    config = types.EmbedContentConfig(task_type=task_type, output_dimensionality=EMBEDDING_SIZE)
    vectors = []
    for text in texts:                                  # one text per call: works with every embedding model
        response = client.models.embed_content(model=model, contents=text, config=config)
        vectors.append(list(response.embeddings[0].values))
    return vectors


def dataset_of(client):
    """COURSE_BQ_DATASET as "project.dataset" (it may be given as just "dataset")."""
    dataset_id = os.environ["COURSE_BQ_DATASET"]
    if "." not in dataset_id:
        dataset_id = f"{client.project}.{dataset_id}"
    return dataset_id


def to_markdown(article, contact):
    """One article as a Markdown file, with the contact written out, so the file stands on its own."""
    lines = [f"# {article.title}", "",
             f"Category: {article.category} · Updated: {article.updated_on.isoformat()}", "",
             article.summary, "", "## Steps", ""]
    lines += [f"{number}. {step}" for number, step in enumerate(article.steps, start=1)]
    lines += ["", "## Who can help", "",
              f"**{contact.name}**, {contact.location}, {contact.hours}",
              f"Phone {contact.phone} · {contact.email} · {contact.url}"]
    if article.links:
        lines += ["", "## Links", ""] + [f"- [{link.title}]({link.url})" for link in article.links]
    return "\n".join(lines) + "\n"


def markdown_files(articles, contacts):
    by_topic = {c.topic: c for c in contacts}
    return {f"{a.id}.md": to_markdown(a, by_topic[a.contact_topic]) for a in articles}


def seed_bucket(files, prefix):
    from google.cloud import storage

    client = storage.Client()
    bucket = client.bucket(os.environ["COURSE_BUCKET"])
    for name, text in files.items():
        bucket.blob(prefix + name).upload_from_string(text, content_type="text/markdown; charset=utf-8")
    for blob in client.list_blobs(bucket, prefix=prefix):           # remove articles that left the JSON
        if blob.name[len(prefix):] not in files:
            blob.delete()
    print(f"Bucket: {len(files)} articles in gs://{bucket.name}/{prefix}")


def seed_bigquery(articles, contacts, tickets, prefix):
    from google.cloud import bigquery

    client = bigquery.Client()
    dataset_id = dataset_of(client)
    vectors = embed([embedding_text(a) for a in articles], "RETRIEVAL_DOCUMENT")
    print(f"Gemini: {len(vectors)} embeddings of {EMBEDDING_SIZE} numbers")

    def field(name, kind, mode="NULLABLE"):
        return bigquery.SchemaField(name, kind, mode=mode)

    tables = {
        "course_kb_articles": (
            [field("id", "STRING"), field("title", "STRING"), field("category", "STRING"),
             field("tags", "STRING", "REPEATED"), field("summary", "STRING"), field("contact_topic", "STRING"),
             field("file", "STRING"), field("updated_on", "DATE"), field("embedding", "FLOAT64", "REPEATED")],
            [{"id": a.id, "title": a.title, "category": a.category, "tags": a.tags, "summary": a.summary,
              "contact_topic": a.contact_topic, "file": f"{prefix}{a.id}.md", "updated_on": a.updated_on.isoformat(),
              "embedding": vector}
             for a, vector in zip(articles, vectors)]),
        "course_contacts": (
            [field(name, "STRING") for name in Contact.model_fields],
            [c.model_dump(mode="json") for c in contacts]),
        "course_tickets": (
            [field("ticket_id", "INTEGER"), field("employee", "STRING"), field("category", "STRING"),
             field("summary", "STRING"), field("urgency", "STRING"), field("status", "STRING"),
             field("created_on", "DATE")],
            [t.model_dump(mode="json") for t in tickets]),
    }
    for table, (schema, rows) in tables.items():
        config = bigquery.LoadJobConfig(schema=schema, write_disposition="WRITE_TRUNCATE")
        client.load_table_from_json(rows, f"{dataset_id}.{table}", job_config=config).result()
        print(f"BigQuery: {len(rows)} rows in {dataset_id}.{table}")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Seed the help desk example from data/helpdesk/*.json")
    parser.add_argument("--check", action="store_true", help="only check the JSON, no cloud")
    parser.add_argument("--preview", action="store_true", help="write the articles as Markdown to kb-preview/, no cloud")
    args = parser.parse_args(argv)

    articles, contacts, tickets = load()
    print(f"JSON is fine: {len(articles)} articles, {len(contacts)} contacts, {len(tickets)} tickets")
    if args.check:
        return

    files = markdown_files(articles, contacts)
    if args.preview:
        folder = ROOT / "kb-preview"
        folder.mkdir(exist_ok=True)
        for name, text in files.items():
            (folder / name).write_text(text, encoding="utf-8")
        print(f"Wrote {len(files)} Markdown files to {folder}")
        return

    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")
    prefix = os.environ.get("COURSE_KB_PREFIX", "course/kb/")
    seed_bucket(files, prefix)
    seed_bigquery(articles, contacts, tickets, prefix)


if __name__ == "__main__":
    main()
