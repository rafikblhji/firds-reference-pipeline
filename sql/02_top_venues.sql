SELECT mic, COUNT(DISTINCT isin) AS nb_instruments
FROM 'data/clean/instruments.parquet'
GROUP BY mic
ORDER BY nb_instruments DESC
LIMIT 10