# Episode 08, step 6: the %%bigquery cell magic (notebooks only)

The query from step 3, straight into a DataFrame. Replace `my_dataset` with your dataset.

```
%load_ext bigquery_magics
```
(Older installs: `%load_ext google.cloud.bigquery`. In Workbench it is often loaded already.)

```
%%bigquery df
SELECT p.name, p.owner, COUNTIF(NOT t.done) AS open_tasks
FROM my_dataset.course_projects AS p
LEFT JOIN my_dataset.course_tasks AS t USING (project_id)
GROUP BY p.name, p.owner
```
The result is in the DataFrame `df`.

To clean up at the end: in the console, open each `course_` table and click **Delete**
(or run `DROP TABLE my_dataset.course_tasks;` and `DROP TABLE my_dataset.course_projects;`).
The dataset stays.
