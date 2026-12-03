# Module 06a · Reflection

**DuckDB and Parquet** · [Module work](../Module06a/README.md)

---

## Take-away

I worked through this module on my own. I used the 200,000 rows from Module 5 to build a history with 2 million rows, then compared SQLite with DuckDB reading the same data from Parquet. What surprised me was how much the way an engine reads data can change its performance. DuckDB can read only the Parquet columns a report needs and process values in batches. The difference became much more noticeable as the data grew.

Adding or updating a few records and scanning a large dataset to build a report are two different jobs. I would use SQLite for everyday tasks like adding a record or looking one up by ID. For the large reports I tested, I would choose DuckDB.

## How did I check the results?

For a fair comparison, both engines need to do the same work. Before comparing the times, I checked that they returned the same groups and values. I also learned that if the report uses a copy of the data, it helps to show when that copy was last updated. [Measurements and notes](../Module06a/duckdb-notes.md)
