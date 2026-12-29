SELECT COUNT(*) AS nb_lines, COUNT( DISTINCT isin) AS nb_instruments
FROM 'data/clean/instruments.parquet'