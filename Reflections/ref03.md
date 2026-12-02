# Module 03 · Reflection

**SQL and Query Profiling** · [Module work](../Module03-Restyle/README.md)

---

## Take-away

I learned that a query can return the right result but still be slow. An index does not automatically make every query faster. I need to look at the query plan and measurements together.

## What was good?

I understood query plans quite well. Indexes and SQL injection were especially interesting to me, and I enjoyed learning about them.

## What was difficult?

Relational algebra was the hardest part. Writing a SQL query as an algebra expression was difficult, and I needed AI explanations to work through it.

## Exploration and show stoppers

The index experiments were interesting because adding an index could also make a query slower. The injection example showed how user input could change the meaning of a query and why bound parameters matter.

## Interaction with peers and instructors

I met Habiba, Mohammed and Yara Ajak at the library over the weekend. Mohammed and Yara are also on my final project team. We asked each other about the parts we found difficult and explained what we understood. When someone got stuck, we helped them work through it.

After Module 3, Habiba and I spent a long time on Discord preparing for the first checkpoint. We went through Modules 1, 2 and 3 together and practised explaining what each module was about and what we had done, so we were ready to present our work.

## How did you verify AI suggestions?

The [benchmark](../Module03-Restyle/benchmark-results.md) compares query plans and the median of three measurements. The checks were prepared and run with AI assistance and also compare the SQL results with a separate Python calculation. The [injection demo](../Module03-Restyle/injection-output.txt) shows that the unsafe query returns all customers for the test payload, while the bound-parameter version treats it as data.

## Help and extra work

AI explanations helped me with relational algebra, and working with my pod helped me discuss the tasks. I want to practise translating a query into algebra without help and keep exploring indexes and SQL injection.
