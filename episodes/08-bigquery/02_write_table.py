"""Episode 08: write a DataFrame to a BigQuery table. The dataset must exist."""
import os

import pandas as pd
from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()
client = bigquery.Client()
table_id = f"{client.project}.{os.environ['COURSE_BQ_DATASET']}.course_demo"

df = pd.DataFrame({"name": ["alice", "bob"], "score": [3, 5]})
job = client.load_table_from_dataframe(df, table_id)
job.result()                                    # wait until the load is finished
print(f"Wrote {len(df)} rows to {table_id}")
