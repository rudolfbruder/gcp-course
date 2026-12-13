"""Episode 08, step 3: write a DataFrame back to BigQuery, as a new table.

Reads the transactions (step 1), makes a monthly summary in pandas, and saves it.
"""
import os

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
client = bigquery.Client()
dataset_id = os.environ["COURSE_BQ_DATASET"]          # "dataset" or "project.dataset"
if "." not in dataset_id:
    dataset_id = f"{client.project}.{dataset_id}"

df = client.query(f"SELECT booked_on, amount FROM `{dataset_id}.course_transactions`").to_dataframe()
df["month"] = df["booked_on"].astype("datetime64[ns]").dt.strftime("%Y-%m")
df["amount"] = df["amount"].astype(float)
summary = df.groupby("month", as_index=False)["amount"].sum()

config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
client.load_table_from_dataframe(summary, f"{dataset_id}.course_monthly_summary", job_config=config).result()
print(summary)
print(f"Saved {len(summary)} rows to {dataset_id}.course_monthly_summary")
