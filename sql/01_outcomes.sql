-- How inspections split by outcome, and how many had at least one deficiency.
-- Unit: one inspection (establishment + date).
SELECT status,
       COUNT(*)                                        AS inspections,
       SUM(n_deficiencies > 0)                         AS with_deficiency,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM inspections), 2) AS pct_of_all
FROM inspections
GROUP BY status
ORDER BY inspections DESC;
