-- The main question. Among inspections with at least one deficiency, what share
-- of Pass and of Conditional Pass inspections cite each category at least once?
-- Denominators are inspections, not deficiency rows, so a messy inspection counts once.
WITH cited AS (
  SELECT DISTINCT d.inspection_id, d.category, i.status
  FROM deficiencies d JOIN inspections i USING (inspection_id)
  WHERE i.status IN ('Pass', 'Conditional Pass')
),
base AS (
  SELECT status, COUNT(*) AS n
  FROM inspections
  WHERE n_deficiencies > 0 AND status IN ('Pass', 'Conditional Pass')
  GROUP BY status
)
SELECT c.category,
       ROUND(100.0 * SUM(c.status = 'Pass')             / (SELECT n FROM base WHERE status = 'Pass'), 1)             AS pct_pass,
       ROUND(100.0 * SUM(c.status = 'Conditional Pass') / (SELECT n FROM base WHERE status = 'Conditional Pass'), 1) AS pct_conditional,
       ROUND((1.0 * SUM(c.status = 'Conditional Pass') / (SELECT n FROM base WHERE status = 'Conditional Pass'))
           / NULLIF(1.0 * SUM(c.status = 'Pass') / (SELECT n FROM base WHERE status = 'Pass'), 0), 1)               AS ratio
FROM cited c
GROUP BY c.category
ORDER BY ratio DESC;
