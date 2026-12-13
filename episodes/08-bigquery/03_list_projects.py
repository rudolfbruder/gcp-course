"""Episode 08, step 3: read the project tracker into a pandas DataFrame.

Needs the tables and rows from steps 1 and 2.
"""
import os

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
client = bigquery.Client()
dataset_id = os.environ["COURSE_BQ_DATASET"]          # "dataset" or "project.dataset"
if "." not in dataset_id:
    dataset_id = f"{client.project}.{dataset_id}"

sql = f"""
    SELECT p.project_id, p.name, p.owner, p.status, COUNTIF(NOT t.done) AS open_tasks
    FROM `{dataset_id}.course_projects` AS p
    LEFT JOIN `{dataset_id}.course_tasks` AS t USING (project_id)
    GROUP BY p.project_id, p.name, p.owner, p.status
    ORDER BY p.project_id
"""
df = client.query(sql).to_dataframe()
print(df)
