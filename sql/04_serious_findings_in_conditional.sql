-- Which categories supply the significant or crucial finding in a conditional pass?
-- Share of Conditional Pass inspections with an S or C citation in each category.
-- Shares add to more than 100% because one inspection can have several.
SELECT d.category,
       COUNT(DISTINCT d.inspection_id) AS conditional_inspections,
       ROUND(100.0 * COUNT(DISTINCT d.inspection_id)
             / (SELECT COUNT(*) FROM inspections WHERE status = 'Conditional Pass'), 1) AS pct_of_conditional
FROM deficiencies d JOIN inspections i USING (inspection_id)
WHERE i.status = 'Conditional Pass' AND d.severity_code IN ('S', 'C')
GROUP BY d.category
ORDER BY conditional_inspections DESC;
