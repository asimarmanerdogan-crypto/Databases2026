# Module 04 · Reflection

**Data Integrity, Constraints and Triggers** · [Module work](../Module04-Restyle/README.md)

---

## Take-away

I liked seeing how much the database can do on its own. It can check the data as it comes in, update a reading that already exists, or raise an alarm when a machine gets too hot. It felt like making the system a bit smarter by giving it clear rules.

## What was good?

The CSV example made sense to me. Loading the same file twice still left four readings. With UPSERT, a corrected value can update the existing reading. I also liked STRICT tables because the database checks the types for you.

## What was difficult?

Foreign keys were the hardest part for me. I’ve generally needed more time to understand the different kinds of keys. In this module, a foreign key checks that a reading refers to a sensor that actually exists.

## Exploration and show stoppers

The alarm trigger showed me that these rules can add extra work. In the benchmark, inserting 10,000 readings took about 39 ms without the alarm trigger and 66 ms with it. With the trigger, the database also wrote 5,000 alarm rows. [Benchmark results](../Module04-Restyle/benchmark-results.md)

The BEFORE-trigger experiment showed that an alarm does not remain when the reading is rejected. The sample energy calculation has a units problem, and the audit table can still be changed by a writer. These are useful points to discuss with the pod or instructor.

## Interaction with peers and instructors

I worked on Module 4 with Asmin at the library. Asmin joined our pod later and is also on my final project team. We talked about what the module was about, what we had done, and how to work through the parts we found difficult.

## How did you verify AI suggestions?

The [verification script](../Module04-Restyle/verify_module04.py), prepared and run with AI assistance, checks rejected values, reading counts, generated values, alarms, audit records and read-only access. It also measures five batches with and without the alarm trigger. The [recorded results](../Module04-Restyle/verification.txt) show what happened.

## Help and extra work

I used AI for explanations, code and checks. I also included the optional BEFORE-trigger experiment.
