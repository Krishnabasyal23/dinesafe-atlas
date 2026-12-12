-- Severity of each category's citations (M minor, S significant, C crucial).
-- A conditional pass is issued for significant or crucial findings, so a category
-- that is mostly S/C will look "linked" to conditional passes by definition.
SELECT category,
       COUNT(*)                                                    AS citations,
       ROUND(100.0 * SUM(severity_code = 'M') / COUNT(*), 1)       AS pct_minor,
       ROUND(100.0 * SUM(severity_code = 'S') / COUNT(*), 1)       AS pct_significant,
       ROUND(100.0 * SUM(severity_code = 'C') / COUNT(*), 1)       AS pct_crucial,
       ROUND(100.0 * SUM(severity_code IS NULL) / COUNT(*), 1)     AS pct_no_severity
FROM deficiencies
GROUP BY category
ORDER BY citations DESC;
