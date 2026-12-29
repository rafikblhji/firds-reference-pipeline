WITH first_apparition AS (

    SELECT isin, MIN(YEAR(first_day)) AS year

    FROM 'data/clean/instruments.parquet'
    GROUP BY isin
    

)

SELECT year, COUNT(isin) as nb_instruments
FROM first_apparition 
GROUP BY year
ORDER BY year DESC