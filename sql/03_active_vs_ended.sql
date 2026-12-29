-- how many lines are still active compared to 19 december
SELECT 
COUNT(*) FILTER ( WHERE last_day IS NULL OR last_day >='2026-12-19') as active, 
COUNT(*) FILTER ( WHERE last_day <'2026-12-19') as terminee, 
FROM 'data/clean/instruments.parquet'