
SELECT
  j.job_title,
  ROUND(AVG(j.salary),2)::FLOAT as average_salary,
  COUNT(p.id) as total_people,
  ROUND(SUM(j.salary),2)::FLOAT as total_salary
  FROM people AS p
    JOIN job AS j ON p.id = j.people_id
  GROUP BY j.job_title
  ORDER BY average_salary DESC

-------------------------------------------------------------------------
-- SELECT DISTINCT
--   job.job_title AS job_title,
--   CAST(SUM(job.salary) / COUNT(people) AS FLOAT(2)) AS average_salary,
--   COUNT(people.id) AS total_people,
--   CAST(SUM(job.salary) AS FLOAT(2)) AS total_salary
-- FROM
--     people
-- JOIN
--     job ON people.id = job.id
-- GROUP BY
--     job_title
-- ORDER BY
--     total_salary DESC;