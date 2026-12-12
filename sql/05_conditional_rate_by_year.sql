-- Conditional pass rate by calendar year, to check the pattern is not one odd year.
-- 2023 and 2026 are partial years in this extract (2023-11-10 to 2026-10-24).
SELECT SUBSTR(inspection_date, 1, 4)                                   AS year,
       COUNT(*)                                                        AS inspections,
       SUM(status = 'Conditional Pass')                                AS conditional,
       ROUND(100.0 * SUM(status = 'Conditional Pass') / COUNT(*), 2)   AS pct_conditional
FROM inspections
GROUP BY year
ORDER BY year;
