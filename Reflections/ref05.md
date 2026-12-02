# Module 05 · Reflection

**Normalization and Denormalization** · [Module work](../Module05/README.md)

---

## Take-away

I learned why it helps to keep machine details in their own table. When a machine changed location, one row changed in 3NF. In the reporting table, the same change affected 4,000 rows. The reporting query was faster, but the 3NF query was already fast enough for this dashboard.

## What was good?

The machine location example made the difference between the two designs easier to understand.

## What was difficult?

I missed the Module 5 class and tried to study it on my own. At first, it felt quite a bit harder than the first four modules, and I had trouble getting started.

## Exploration and show stoppers

The report query ran faster without the machine index in this test. The query filtered by date, so the machine index did not help narrow down the rows. [Benchmark results](../Module05/benchmark-results.md)

## Interaction with peers and instructors

In the next class, my classmate Yara Ajak gave me a quick explanation of Module 5. That helped me understand the basics. We’re also working together on the final project. [Yara’s portfolio](https://github.com/yaAjak/Portfolio-Yara-Ajak)

## How did you verify AI suggestions?

AI suggested that each machine had one technician. That fit the five-row sample, but it didn’t hold up in the larger dataset. The benchmark script also checked that both queries returned the same results before comparing their speed.

## Help and extra work

I used AI to help with the code and the checks. The benchmark also includes a wider SQLite query and a short DuckDB comparison.
