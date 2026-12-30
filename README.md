# FIRDS reference pipeline

Every week, ESMA (the European financial markets regulator) publishes the list of instruments traded in Europe, as very large XML files that are hard to use directly.

This project is a data pipeline that downloads the equity files from the ESMA website, reads the XML and turns it into one clean Parquet table. SQL queries then answer questions such as: how many instruments are there, where are they traded, and what are they?

## How it works

```
ESMA API  ->  zipped XML  ->  CSV  ->  Parquet  ->  SQL queries
              data/raw        data/clean            sql/
```

| Step | File | What it does |
|---|---|---|
| 1 | `src/download.py` | Asks the ESMA API for the files of a given date and downloads the equity ones. Files already on disk are skipped. |
| 2 | `src/read_xml.py` | Reads the XML directly from the zip, record by record, and keeps 7 fields. |
| 3 | `sql/00_csv_to_parquet.sql` | Converts the CSV to Parquet with real date types. |
| 4 | `sql/01` to `sql/09` | Answer the questions, run with `src/run_sql.py`. |

One row is one instrument on one trading venue, so the same instrument appears once per venue.

| Column | Meaning |
|---|---|
| `isin` | Instrument identifier |
| `full_name` | Instrument name |
| `currency` | Currency |
| `cfi` | Instrument type code |
| `mic` | Trading venue code |
| `first_day` | First trading day on this venue |
| `last_day` | Last trading day, empty if unknown |

## Run it

Requires Python 3.12 or later. Commands are for Linux or macOS.

```bash
git clone https://github.com/rafikblhji/firds-reference-pipeline.git
cd firds-reference-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python src/download.py 2026-12-19
python src/read_xml.py 2026-12-19
python src/run_sql.py sql/00_csv_to_parquet.sql
python src/run_sql.py sql/01_count_instruments.sql
```

The date must be a day when ESMA published a full file. If there is none, the script says so and stops.

## Results for 19 December 2026

- 710,646 rows for 178,427 distinct instruments.
- 88% of these instruments are structured products issued by banks (CFI codes starting with `EY`). Only 10% are ordinary shares (`ES`).
- The ten venues with the most instruments are all German, led by Stuttgart.
- The table takes 72 MB as CSV and 4.4 MB as Parquet.

New instruments by first trading year:

| Year | Ordinary shares | Structured products |
|---|---|---|
| 2026 | 1,922 | 125,312 |
| 2025 | 1,508 | 16,191 |
| 2024 | 950 | 1,826 |

This does not mean that structured products suddenly took off in 2026. The file is a snapshot: most products that ended earlier are no longer in it.

## Choices

- **Streaming the XML.** The first file alone is 366 MB once unzipped. It is read with `iterparse` and each record is cleared after use, so it never has to fit in memory.
- **Counting by ISIN, not by name.** The same instrument can have a different name on each venue.
- **Checking row counts.** The number of rows written was compared with the number of records counted separately in the XML files.
- **Missing fields stay empty.** They do not stop the pipeline, and `sql/06_quality_checks.sql` counts suspicious values such as start dates in 1900 or 9999.

## Limits

- The pipeline handles one date at a time and replaces the previous table.
- `sql/03_active_vs_ended.sql` uses 19 December 2026 as a fixed reference date.
- Dates are taken in Paris time, so a day can differ from the UTC date in the source.

## Next steps

- Apply the daily ESMA update files to keep the table current.
- Split the table into a star schema and add automated tests with dbt.

## Source

[ESMA FIRDS](https://registers.esma.europa.eu/publication/searchRegister?core=esma_registers_firds_files), public data.
