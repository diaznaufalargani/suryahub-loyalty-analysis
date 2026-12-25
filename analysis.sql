-- SQLite. Each row contributes one amount, regardless of purchase frequency.
WITH flagged AS (
  SELECT *, COUNT(*) OVER (PARTITION BY customer_id) AS id_count
  FROM purchases
), scenarios AS (
  SELECT 'all_records' AS scenario, * FROM flagged
  UNION ALL
  SELECT 'exclude_repeated_ids', * FROM flagged WHERE id_count = 1
), summary AS (
  SELECT scenario,
    COUNT(*) AS records,
    COUNT(DISTINCT customer_id) AS unique_ids,
    SUM(member) AS member_records,
    COUNT(*) - SUM(member) AS nonmember_records,
    AVG(CASE WHEN member = 1 THEN amount END) AS member_avg,
    AVG(CASE WHEN member = 0 THEN amount END) AS nonmember_avg
  FROM scenarios
  GROUP BY scenario
)
SELECT scenario, records, unique_ids, member_records, nonmember_records,
       ROUND(member_avg, 2) AS member_avg_idr,
       ROUND(nonmember_avg, 2) AS nonmember_avg_idr,
       ROUND(100.0 * (member_avg / NULLIF(nonmember_avg, 0) - 1), 2) AS gap_pct
FROM summary
ORDER BY scenario;
