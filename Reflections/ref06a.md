# Module 06a · Reflection

**DuckDB and Parquet** · [Module work](../Module06a/README.md)

---

## Take-away

I used the 200,000 rows from Module 5 to build a history with 2 million rows. Then I compared SQLite with DuckDB reading the same data from Parquet. DuckDB was much faster for the reports I tested. I’d still use SQLite for everyday tasks like adding a record or looking one up by ID.

## How did I check the results?

Before comparing the times, I checked that both engines returned the same groups and values. I also learned that if the report uses a copy of the data, it helps to show when that copy was last updated. [Measurements and notes](../Module06a/duckdb-notes.md)
