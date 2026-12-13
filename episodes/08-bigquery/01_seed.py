"""Episode 08, step 1: the seeder. Creates our own dataset and a table of fake bank transactions.

Run it first. It can be run again at any time: it replaces the table with the same fake rows.
Everything stays in your project and in COURSE_BQ_LOCATION (EU by default).
"""
import os
import random
from datetime import date, timedelta

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
client = bigquery.Client()
dataset_id = f"{client.project}.{os.environ['COURSE_BQ_DATASET']}"
table_id = f"{dataset_id}.transactions"

# 1. The dataset (a folder for tables), made only if it is missing
dataset = bigquery.Dataset(dataset_id)
dataset.location = os.environ.get("COURSE_BQ_LOCATION", "EU")
client.create_dataset(dataset, exists_ok=True)

# 2. Fake rows. The same seed gives the same rows every time.
fake = random.Random(42)
customers = ["Alice Novak", "Bob Peeters", "Carla Jansen", "David Smit", "Eva Horvat"]
countries = ["NL", "BE", "SK", "DE", "PL"]
rows = []
for number in range(1, 201):
    rows.append({
        "id": number,
        "customer": fake.choice(customers),
        "country": fake.choice(countries),
        "amount": round(fake.uniform(5, 2500), 2),
        "currency": "EUR",
        "booked_on": (date(2026, 1, 1) + timedelta(days=fake.randrange(365))).isoformat(),
    })

# 3. Load them, replacing the table if it is already there
schema = [
    bigquery.SchemaField("id", "INTEGER"),
    bigquery.SchemaField("customer", "STRING"),
    bigquery.SchemaField("country", "STRING"),
    bigquery.SchemaField("amount", "NUMERIC"),
    bigquery.SchemaField("currency", "STRING"),
    bigquery.SchemaField("booked_on", "DATE"),
]
config = bigquery.LoadJobConfig(schema=schema, write_disposition="WRITE_TRUNCATE")
client.load_table_from_json(rows, table_id, job_config=config).result()   # .result() waits for the end
print(f"Seeded {len(rows)} fake transactions into {table_id}")
