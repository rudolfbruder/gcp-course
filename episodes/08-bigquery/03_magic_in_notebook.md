# The %%bigquery cell magic (notebooks only)

```
%load_ext bigquery_magics
```
(Older installs: `%load_ext google.cloud.bigquery`. In Workbench it is often loaded already.)

```
%%bigquery df
SELECT word, SUM(word_count) AS count
FROM `bigquery-public-data.samples.shakespeare`
GROUP BY word ORDER BY count DESC LIMIT 10
```
The result is in the DataFrame `df`.
