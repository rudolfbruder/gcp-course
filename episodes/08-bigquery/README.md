# 8. BigQuery from Python

## Goal
Build a tiny project tracker in BigQuery: tables made by clicking, rows added with plain SQL,
then the same from Python. No public datasets: we use the dataset we were given (we may not
create datasets).

## What to show
- **Create tables in the console**: dataset, Create table, Empty table, Add field.
- **INSERT by hand** in the query editor, then the table's Preview tab.
- **BigQuery in the Workbench sidebar**: browse, preview, "Copy code for DataFrame".
- `bigquery.Client()` with no login (episode 05).
- Read into pandas; add and change rows from Python with **query parameters** (`@name`), never
  by pasting values into SQL.
- No automatic ids in BigQuery: next id = biggest id + 1 (fine for a course, not for many users).
- `%%bigquery` cell magic.
- Later: tables as SQL migrations (KCT: `database/migrations/` and `./kct.sh migrate`).

## Screenshots
Screenshots: [Workbench codelab](https://codelabs.developers.google.com/vertex-workbench-intro), [Executor codelab](https://codelabs.developers.google.com/vertex_notebook_executor) (older console, JupyterLab looks the same).

## Examples

Needs episodes: 05, 06.

Read in this order:

1. [`01_create_tables.md`](01_create_tables.md): Create `course_projects` and `course_tasks` by clicking in the console (or with the SQL shown there).
2. [`02_insert_rows.sql`](02_insert_rows.sql): Add a few projects and tasks by hand, and read them back. Paste into the console query editor.
3. [`03_list_projects.py`](03_list_projects.py): The same read from Python, into a DataFrame.
4. [`04_add_project.py`](04_add_project.py): Add a project from Python, with query parameters.
5. [`05_finish_task.py`](05_finish_task.py): Change a row: mark a task as done.
6. [`06_magic_in_notebook.md`](06_magic_in_notebook.md): The step 3 query with `%%bigquery`, and how to clean up.
