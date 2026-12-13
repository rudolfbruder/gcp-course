"""Episode 08, step 4: add a project from Python.

Usage: python 04_add_project.py "New project name" Alice

The values go in as query parameters (@name, @owner), never pasted into the SQL text:
that keeps quotes in names working and stops SQL injection.
BigQuery has no automatic ids, so the next id is the biggest id + 1.
"""
import os
import sys

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
if len(sys.argv) != 3:
    print('Usage: python 04_add_project.py "Project name" Owner')
    raise SystemExit(1)
name, owner = sys.argv[1], sys.argv[2]

client = bigquery.Client()
dataset_id = os.environ["COURSE_BQ_DATASET"]
if "." not in dataset_id:
    dataset_id = f"{client.project}.{dataset_id}"

sql = f"""
    INSERT INTO `{dataset_id}.course_projects` (project_id, name, owner, status, start_date)
    SELECT COALESCE(MAX(project_id), 0) + 1, @name, @owner, 'active', CURRENT_DATE()
    FROM `{dataset_id}.course_projects`
"""
config = bigquery.QueryJobConfig(query_parameters=[
    bigquery.ScalarQueryParameter("name", "STRING", name),
    bigquery.ScalarQueryParameter("owner", "STRING", owner),
])
job = client.query(sql, job_config=config)
job.result()                                        # wait until it is done
print(f"Added project {name!r} for {owner} ({job.num_dml_affected_rows} row)")
