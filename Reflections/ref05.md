# Module 05 · Reflection

**Normalization and Denormalization** · [Module work](../Module05/README.md)

---

## Take-away

I would keep the 3NF design for this dashboard. If a machine moves, I only have to update one row. In the reporting table, the same change affects 4,000 rows. The reporting query was faster, but the dashboard refreshes every 30 seconds, so I think keeping the machine information in one place is worth the small difference in query time.

## What was good?

The machine location example made the difference between the two designs easier to understand.

## What was difficult?

I missed the Module 5 class and tried to study it on my own. At first, it felt quite a bit harder than the first four modules, and I had trouble getting started.

## Exploration and show stoppers

What surprised me most was that removing the machine index made the reporting query faster. I usually think of indexes as a way to speed things up. This query filtered by date, so the machine index did little to narrow down the rows. I liked seeing that an index can add extra work when it does not help the query find the rows it needs. I think this way of looking at trade-offs will be useful when we make design decisions for our final project. [Benchmark results](../Module05/benchmark-results.md)

## Interaction with peers and instructors

In the next class, my classmate Yara Ajak gave me a quick explanation of Module 5. Her explanation helped me understand the basic idea of normalization and denormalization. We’re also working together on the final project. [Yara’s portfolio](https://github.com/yaAjak/Portfolio-Yara-Ajak)

## How did you verify AI suggestions?

AI suggested that each machine had one technician. That fit the five-row sample, but it didn’t hold up in the larger dataset. The benchmark script also checked that both queries returned the same results before comparing their speed.

## Help and extra work

I used AI to help with the code and the checks. The benchmark also includes a wider SQLite query and a short DuckDB comparison.
