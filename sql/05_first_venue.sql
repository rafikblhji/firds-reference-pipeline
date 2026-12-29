WITH ranking AS ( 

    SELECT *, ROW_NUMBER() OVER( PARTITION BY isin ORDER BY first_day ASC ,mic ) AS ranking
    FROM 'data/clean/instruments.csv'
)
SELECT isin,mic,first_day
FROM ranking
WHERE ranking=1