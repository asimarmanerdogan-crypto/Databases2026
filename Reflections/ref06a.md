<p align="center">
  <a href="../Module06a/README.md"><img src="../Module06a/assets/module06a-banner.svg" alt="Module 06a banner" width="100%"></a>
</p>

<p align="center"><sub>DATABASES 2026 &nbsp; / &nbsp; MODULE 06A &nbsp; / &nbsp; REFLECTION</sub></p>

<h1 align="center">DuckDB and Parquet</h1>

<table align="center">
  <tr>
    <td align="center"><strong>200,000</strong><br><sub>source rows</sub></td>
    <td align="center"><strong>2 million</strong><br><sub>history rows</sub></td>
    <td align="center"><strong>SQLite and DuckDB</strong><br><sub>compared engines</sub></td>
  </tr>
</table>

<p align="center"><a href="../Module06a/README.md">Module work</a> &nbsp; · &nbsp; <a href="../README.md">Portfolio</a></p>

---

## Take-away

I worked through this module on my own. I used the 200,000 rows from Module 5 to build a history with 2 million rows, then compared SQLite with DuckDB reading the same data from Parquet. What surprised me was how much the way an engine reads data can change its performance. DuckDB can read only the Parquet columns a report needs and process values in batches. The difference became much more noticeable as the data grew.

Adding or updating a few records and scanning a large dataset to build a report are two different jobs. I would use SQLite for everyday tasks like adding a record or looking one up by ID. For the large reports I tested, I would choose DuckDB.

![Analytical benchmark overview](../Module06a/assets/analytical-evidence.svg)

## What did the speedup mean in practice?

On the two-million-row monthly report, the median run took about **1.49 seconds in SQLite** and **46 milliseconds in DuckDB over Parquet**. A roughly **33× speedup** sounds huge, but the time saved on one run was about **1.45 seconds**. If the report runs only once a month, I’d ask whether that saving is worth keeping a separate Parquet copy up to date. If it runs often, the savings can add up.

## How did I check the results?

For a fair comparison, both engines need to do the same work. Before comparing the times, I checked that they returned the same groups and values. I also learned that if the report uses a copy of the data, it helps to show when that copy was last updated. [Measurements and notes](../Module06a/duckdb-notes.md)
