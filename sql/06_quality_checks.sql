SELECT 

COUNT(*) FILTER( WHERE currency IS NULL )  AS nb_no_currency,
COUNT(*) FILTER( WHERE LENGTH(isin)<> 12 )  AS nb_bad_isin ,
COUNT(*) FILTER( WHERE last_day < first_day  )  AS nb_end_before_start ,
COUNT(*) FILTER( WHERE  YEAR(first_day)= 1900)  AS nb_start_1900 ,
COUNT(*) FILTER( WHERE YEAR(first_day)=9999 )  AS nb_start_9999 , 

FROM 'data/clean/instruments.parquet'