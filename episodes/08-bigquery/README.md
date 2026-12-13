# 8. BigQuery from Python

## Goal
Seed our own table with fake data, query it into pandas, write a table, keep tables as SQL migrations.
No public datasets: everything stays in our own project and in the EU.

## What to show
- **BigQuery in the sidebar**: browse datasets, preview a table, run a query, "Copy code for
  DataFrame". From query to DataFrame in 3 clicks.
- `%%bigquery` cell magic:
```
%%bigquery df
SELECT * FROM `my-project.course.transactions` LIMIT 10
```
- The seeder: create a dataset in the EU and fill a table with fake rows, safe to run again.
- `bigquery.Client()` with no login (episode 05).
- Writing a DataFrame to a table.
- KCT: `database/migrations/` and `./kct.sh migrate`.

## Screenshots
Screenshots: [Workbench codelab](https://codelabs.developers.google.com/vertex-workbench-intro), [Executor codelab](https://codelabs.developers.google.com/vertex_notebook_executor) (older console, JupyterLab looks the same).

## Examples

Needs episodes: 05, 06.

Read in this order:

1. [`01_seed.py`](01_seed.py): The seeder. Creates the dataset `COURSE_BQ_DATASET` in `COURSE_BQ_LOCATION` (EU) and a table of 200 fake transactions. Run it first; safe to run again.
2. [`02_query_to_pandas.py`](02_query_to_pandas.py): A query into a DataFrame (totals per country).
3. [`03_write_table.py`](03_write_table.py): A DataFrame back into a new table (monthly summary).
4. [`04_magic_in_notebook.md`](04_magic_in_notebook.md): The same query as step 2, with `%%bigquery` in a notebook.
5. [`05_cleanup.py`](05_cleanup.py): Deletes the dataset when you are done (asks first).
