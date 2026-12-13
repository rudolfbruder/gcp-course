"""Episode 08: run a query and get a pandas DataFrame.

Uses a public dataset (in the US). If your project only allows the EU, use one of your own tables.
"""
from google.cloud import bigquery

client = bigquery.Client()
sql = """
    SELECT word, SUM(word_count) AS count
    FROM `bigquery-public-data.samples.shakespeare`
    GROUP BY word
    ORDER BY count DESC
    LIMIT 10
"""
df = client.query(sql).to_dataframe()
print(df)
