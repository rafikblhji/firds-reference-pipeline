COPY (
    SELECT
        isin,
        full_name,
        currency,
        cfi,
        mic,
        CAST(first_day AT TIME ZONE 'Europe/Paris' AS DATE) AS first_day,
        CAST(last_day AT TIME ZONE 'Europe/Paris' AS DATE) AS last_day
    FROM 'data/clean/instruments.csv'
)
TO 'data/clean/instruments.parquet' (FORMAT parquet)