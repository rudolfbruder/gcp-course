"""Episode 08, step 5: change a row: mark a task as done.

Usage: python 05_finish_task.py 2
"""
import os
import sys

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
if len(sys.argv) != 2:
    print("Usage: python 05_finish_task.py TASK_ID")
    raise SystemExit(1)
task_id = int(sys.argv[1])

client = bigquery.Client()
dataset_id = os.environ["COURSE_BQ_DATASET"]
if "." not in dataset_id:
    dataset_id = f"{client.project}.{dataset_id}"

sql = f"UPDATE `{dataset_id}.course_tasks` SET done = TRUE WHERE task_id = @task_id"
config = bigquery.QueryJobConfig(query_parameters=[
    bigquery.ScalarQueryParameter("task_id", "INT64", task_id),
])
job = client.query(sql, job_config=config)
job.result()
if job.num_dml_affected_rows == 0:
    print(f"No task with id {task_id}.")
    raise SystemExit(1)
print(f"Task {task_id} is done.")
