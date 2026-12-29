-- Active vs ended lines on 2026-12-19, the date of the ESMA file
SELECT
    COUNT(*) FILTER (WHERE last_day IS NULL OR last_day >= '2026-12-19') AS nb_active,
    COUNT(*) FILTER (WHERE last_day < '2026-12-19') AS nb_ended
FROM 'data/clean/instruments.parquet'