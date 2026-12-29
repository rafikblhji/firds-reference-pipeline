SELECT  LEFT(cfi,2) AS instrument_type, COUNT(DISTINCT isin) AS nb_instruments
FROM 'data/clean/instruments.csv'
GROUP BY instrument_type
ORDER BY nb_instruments DESC