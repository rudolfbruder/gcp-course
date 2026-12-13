# 8. BigQuery from Python

## Goal
Seed our own table with fake data, query it into pandas, write a table, keep tables as SQL migrations.
No public datasets: we use the dataset we were given (we may not create datasets).

## What to show
- **BigQuery in the sidebar**: browse datasets, preview a table, run a query, "Copy code for
  DataFrame". From query to DataFrame in 3 clicks.
- `%%bigquery` cell magic:
```
%%bigquery df
SELECT * FROM `my-project.my_dataset.course_transactions` LIMIT 10
```
- The seeder: fill a `course_` table with fake rows in the existing dataset, safe to run again.
- `bigquery.Client()` with no login (episode 05).
- Writing a DataFrame to a table.
- KCT: `database/migrations/` and `./kct.sh migrate`.

## Screenshots
Screenshots: [Workbench codelab](https://codelabs.developers.google.com/vertex-workbench-intro), [Executor codelab](https://codelabs.developers.google.com/vertex_notebook_executor) (older console, JupyterLab looks the same).

## Examples

Needs episodes: 05, 06.

Read in this order:

1. [`01_seed.py`](01_seed.py): The seeder. Checks that the dataset `COURSE_BQ_DATASET` exists and fills the table `course_transactions` with 200 fake transactions. Run it first; safe to run again.
2. [`02_query_to_pandas.py`](02_query_to_pandas.py): A query into a DataFrame (totals per country).
3. [`03_write_table.py`](03_write_table.py): A DataFrame back into a new table, `course_monthly_summary`.
4. [`04_magic_in_notebook.md`](04_magic_in_notebook.md): The same query as step 2, with `%%bigquery` in a notebook.
5. [`05_cleanup.py`](05_cleanup.py): Deletes the two `course_` tables when you are done (asks first). The dataset stays.
