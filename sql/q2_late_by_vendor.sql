SELECT s.Vendor as vendor,
COUNT(*) as order_count,
COUNT(DISTINCT s."ASN/DN #") as shipment_count,
ROUND(AVG(CASE WHEN s."Delivered to Client Date" > s."Scheduled Delivery Date" THEN 1 ELSE 0 END) * 100, 1) AS late_line_pct,
RANK() OVER (ORDER BY late_line_pct DESC) AS rank
FROM shipments as s
JOIN order_lines as o 
ON s."ASN/DN #" = o."ASN/DN #"
WHERE "Fulfill Via" = 'Direct Drop'
GROUP BY vendor HAVING order_count >=50
ORDER BY late_line_pct DESC
