"""Episode 08, step 5: change a row: mark a task as done.

Change TASK_ID below, then run it: python 05_finish_task.py
(or paste the whole file into a notebook cell).
"""
import os

from dotenv import load_dotenv
from google.cloud import bigquery

TASK_ID = 2   # <- the task to mark as done

load_dotenv()

client = bigquery.Client()
dataset_id = os.environ["COURSE_BQ_DATASET"]
if "." not in dataset_id:
    dataset_id = f"{client.project}.{dataset_id}"

sql = f"UPDATE `{dataset_id}.course_tasks` SET done = TRUE WHERE task_id = @task_id"
config = bigquery.QueryJobConfig(query_parameters=[
    bigquery.ScalarQueryParameter("task_id", "INT64", TASK_ID),
])
job = client.query(sql, job_config=config)
job.result()
if job.num_dml_affected_rows == 0:
    print(f"No task with id {TASK_ID}.")
else:
    print(f"Task {TASK_ID} is done.")
