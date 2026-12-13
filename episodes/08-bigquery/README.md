# 8. BigQuery from Python

## Goal
Query into pandas, write a table, keep tables as SQL migrations.

## What to show
- **BigQuery in the sidebar**: browse datasets, preview a table, run a query, "Copy code for
  DataFrame". From query to DataFrame in 3 clicks.
- `%%bigquery` cell magic:
```
%%bigquery df
SELECT * FROM `project.dataset.table` LIMIT 10
```
- `bigquery.Client()` with no login (episode 05).
- Writing a DataFrame to a table.
- KCT: `database/migrations/` and `./kct.sh migrate`.

## Screenshots
Screenshots: [Workbench codelab](https://codelabs.developers.google.com/vertex-workbench-intro), [Executor codelab](https://codelabs.developers.google.com/vertex_notebook_executor) (older console, JupyterLab looks the same).

## Examples

Needs episodes: 05, 06.

Read in this order:

1. [`01_query_to_pandas.py`](01_query_to_pandas.py): A query into a DataFrame. Needs only the login (episode 05).
2. [`02_write_table.py`](02_write_table.py): A DataFrame into a table. Needs `COURSE_BQ_DATASET` in `.env`; the dataset must exist.
3. [`03_magic_in_notebook.md`](03_magic_in_notebook.md): The same query as step 1, with `%%bigquery` in a notebook.
