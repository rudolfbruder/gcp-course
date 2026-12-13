# Episode 08, step 4: the %%bigquery cell magic (notebooks only)

Needs the table from `01_seed.py`. Replace `my-project.course` with your project and dataset.

```
%load_ext bigquery_magics
```
(Older installs: `%load_ext google.cloud.bigquery`. In Workbench it is often loaded already.)

```
%%bigquery df
SELECT country, COUNT(*) AS transactions, SUM(amount) AS total
FROM `my-project.course.transactions`
GROUP BY country
ORDER BY total DESC
```
The result is in the DataFrame `df`.
