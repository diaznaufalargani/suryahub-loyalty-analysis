SELECT channel, COUNT(*) AS records, SUM(amount) AS amount_idr,
       ROUND(100.0 * SUM(amount) / NULLIF(SUM(SUM(amount)) OVER (), 0), 2) AS share_pct
FROM purchases
GROUP BY channel
ORDER BY amount_idr DESC;
