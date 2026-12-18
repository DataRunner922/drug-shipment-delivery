SELECT EXTRACT('year' FROM "Scheduled Delivery Date") AS year, 
"fulfill Via",
COUNT(*) AS shipment_count, 
ROUND(AVG(CASE WHEN "Delivered to Client Date" > "Scheduled Delivery Date" THEN 1 ELSE 0 END) * 100, 1) AS late_pct
FROM shipments
GROUP BY year, "Fulfill Via"
ORDER BY year, "Fulfill Via" 