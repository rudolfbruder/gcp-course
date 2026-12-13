"""Episode 08, step 5: delete the course tables when you are done.

Deletes only the tables this episode made (course_transactions, course_monthly_summary).
The dataset itself stays: it is shared and we may not create it again. Asks before deleting.
Run 01_seed.py to make the tables again.
"""
import os

from dotenv import load_dotenv
from google.cloud import bigquery

COURSE_TABLES = ["course_transactions", "course_monthly_summary"]

load_dotenv()
client = bigquery.Client()
dataset_id = os.environ["COURSE_BQ_DATASET"]          # "dataset" or "project.dataset"
if "." not in dataset_id:
    dataset_id = f"{client.project}.{dataset_id}"

answer = input(f"Delete {', '.join(COURSE_TABLES)} from {dataset_id}? Type yes: ")
if answer.strip().lower() != "yes":
    print("Nothing deleted.")
    raise SystemExit(0)

for table in COURSE_TABLES:
    client.delete_table(f"{dataset_id}.{table}", not_found_ok=True)
    print(f"Deleted {dataset_id}.{table}")
