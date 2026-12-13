# Episode 08, step 4: the %%bigquery cell magic (notebooks only)

Needs the table from `01_seed.py`. Replace `my-project.my_dataset` with your project and dataset.

```
%load_ext bigquery_magics
```
(Older installs: `%load_ext google.cloud.bigquery`. In Workbench it is often loaded already.)

```
%%bigquery df
SELECT country, COUNT(*) AS transactions, SUM(amount) AS total
FROM `my-project.my_dataset.course_transactions`
GROUP BY country
ORDER BY total DESC
```
The result is in the DataFrame `df`.
