"""Episode 08, step 1: the seeder. Fills a table of fake bank transactions in our dataset.

The dataset already exists (we may not create datasets); the seeder only makes the table
course_transactions in it. Run it first. It can be run again at any time: it replaces only
that table, with the same fake rows. The table is in the dataset's location.
"""
import os
import random
from datetime import date, timedelta

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
client = bigquery.Client()
dataset_id = os.environ["COURSE_BQ_DATASET"]          # "dataset" or "project.dataset"
if "." not in dataset_id:
    dataset_id = f"{client.project}.{dataset_id}"
table_id = f"{dataset_id}.course_transactions"   # course_ prefix: never touch other tables

# 1. The dataset must exist; we only check it and show where it is
dataset = client.get_dataset(dataset_id)            # fails with NotFound if the name is wrong
print(f"Using dataset {dataset_id} in {dataset.location}")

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

# 3. Load them, replacing our table if it is already there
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
