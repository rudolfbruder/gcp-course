# Episode 08, step 1: create the tables in the BigQuery console (no code)

We build a tiny **project tracker**: projects, and tasks that belong to a project.
The dataset already exists; we only add two tables to it. In the examples it is called
`my_dataset`: use your own name.

## The tables

**course_projects**

| Field | Type | Example |
|---|---|---|
| project_id | INTEGER | 1 |
| name | STRING | Course videos |
| owner | STRING | Alice |
| status | STRING | active / done |
| start_date | DATE | 2026-12-01 |

**course_tasks**

| Field | Type | Example |
|---|---|---|
| task_id | INTEGER | 1 |
| project_id | INTEGER | 1 (the project it belongs to) |
| title | STRING | Record episode 08 |
| assignee | STRING | Bob |
| done | BOOLEAN | false |

## Way A: click it (show this on video)

1. Open **BigQuery** in the Cloud console (or the BigQuery button in the Workbench sidebar).
2. In **Explorer**, open your project and find your dataset.
3. Click the three dots next to the dataset, then **Create table**.
4. Source: **Empty table**. Table: `course_projects`.
5. Schema: click **Add field** for each field in the table above (name and type).
6. Click **Create table**.
7. Do the same for `course_tasks`.

## Way B: the same with SQL (paste into the console query editor and click Run)

```sql
CREATE TABLE IF NOT EXISTS my_dataset.course_projects (
  project_id INT64,
  name STRING,
  owner STRING,
  status STRING,
  start_date DATE
);

CREATE TABLE IF NOT EXISTS my_dataset.course_tasks (
  task_id INT64,
  project_id INT64,
  title STRING,
  assignee STRING,
  done BOOL
);
```

Then go on with `02_insert_rows.ipynb`.
