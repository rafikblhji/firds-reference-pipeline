WITH COUNTING_VENUES AS ( SELECT isin, MIN(full_name) as name, COUNT(distinct mic) AS nb_venues
FROM 'data/clean/instruments.parquet'
GROUP BY isin
)
SELECT  *, RANK() OVER( ORDER BY nb_venues DESC) AS ranking
FROM COUNTING_VENUES
ORDER BY ranking, isin
LIMIT 20