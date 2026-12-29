SELECT mic, COUNT(DISTINCT isin) AS nb_instruments
FROM 'data/clean/instruments.csv'
GROUP BY mic
ORDER BY nbr_instruments DESC
LIMIT 10