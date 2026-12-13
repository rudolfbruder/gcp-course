"""Episode 08, step 5: delete the course dataset and all its tables. Run it when you are done.

Asks before deleting. Run 01_seed.py to make everything again.
"""
import os

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
client = bigquery.Client()
dataset_id = f"{client.project}.{os.environ['COURSE_BQ_DATASET']}"

answer = input(f"Delete {dataset_id} and all its tables? Type yes: ")
if answer.strip().lower() != "yes":
    print("Nothing deleted.")
    raise SystemExit(0)

client.delete_dataset(dataset_id, delete_contents=True, not_found_ok=True)
print(f"Deleted {dataset_id}")
