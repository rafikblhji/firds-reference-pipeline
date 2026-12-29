WITH keep_first_year_apparition AS ( 

    SELECT isin,LEFT(cfi,2) AS instrument_type, MIN(YEAR(first_day)) AS year
    FROM 'data/clean/instruments.parquet'
    GROUP BY isin,instrument_type

)

SELECT year,  
COUNT(*) FILTER( WHERE instrument_type='ES' )  AS nb_shares,
COUNT(*) FILTER( WHERE instrument_type ='EY')  AS  nb_structured
FROM  keep_first_year_apparition
WHERE year BETWEEN 2015 AND 2026 -- RANDOM CHOICE years limited to 2015-2026 for readability (1900 and 9999 are placeholder dates)
GROUP BY year 
ORDER BY year DESC