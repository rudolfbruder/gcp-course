"""Episode 08, step 2: a query into a pandas DataFrame. Needs the table from 01_seed.py."""
import os

from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
client = bigquery.Client()
table_id = f"{client.project}.{os.environ['COURSE_BQ_DATASET']}.transactions"

sql = f"""
    SELECT country, COUNT(*) AS transactions, SUM(amount) AS total
    FROM `{table_id}`
    GROUP BY country
    ORDER BY total DESC
"""
df = client.query(sql).to_dataframe()
print(df)
