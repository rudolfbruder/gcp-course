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

- [`magic_in_notebook.md`](magic_in_notebook.md)
- [`query_to_pandas.py`](query_to_pandas.py)
- [`write_table.py`](write_table.py)
