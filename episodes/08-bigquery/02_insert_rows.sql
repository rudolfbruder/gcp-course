-- Episode 08, step 2: add rows by hand, in the BigQuery console query editor.
-- Replace my_dataset with your dataset. Run, then look at the table's Preview tab.

INSERT INTO my_dataset.course_projects (project_id, name, owner, status, start_date)
VALUES
  (1, 'Course videos', 'Alice', 'active', DATE '2026-12-01'),
  (2, 'Office move',   'Bob',   'active', DATE '2026-11-15'),
  (3, 'Old website',   'Carla', 'done',   DATE '2026-06-01');

INSERT INTO my_dataset.course_tasks (task_id, project_id, title, assignee, done)
VALUES
  (1, 1, 'Write episode outlines', 'Alice', TRUE),
  (2, 1, 'Record episode 08',      'Bob',   FALSE),
  (3, 2, 'Order boxes',            'Bob',   TRUE),
  (4, 2, 'Book the van',           'Carla', FALSE);

-- Read them back: each project with how many tasks are open
SELECT p.name, p.owner, p.status, COUNTIF(NOT t.done) AS open_tasks
FROM my_dataset.course_projects AS p
LEFT JOIN my_dataset.course_tasks AS t USING (project_id)
GROUP BY p.name, p.owner, p.status
ORDER BY open_tasks DESC;
