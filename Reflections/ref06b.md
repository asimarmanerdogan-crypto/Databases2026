# Module 06b · Reflection

**Polyglot Persistence** · [Module work](../Module06b/README.md)

---

## Take-away

Module 5 taught me to weigh faster reads against the cost of updating duplicated data. In Module 6a, I saw how much the database engine matters when scanning large amounts of data. In Module 6b, I learned to think about how I store data based on what the application needs to do with it.

JSON was the part that stood out to me. If only some records need a new field, I can put it in a JSON column without changing the table each time. That flexibility needs some rules. If the same field ends up with different names or types, the data can quickly become hard to query and maintain.

## What happened with concurrent writes?

I tried using two SQLite connections to write to the same database. While the first connection held the write transaction open, the second got `database is locked`. After the first one committed, the second could try again. The final count was 2, so both updates went through.

## What did I find in the other tests?

The two JSON queries found the same devices. The query using `json_extract` used the index, while the one using `->>` scanned the table. I also compared SQLite and Python’s `shelve` with 20,000 session keys. Reads took about the same time, and SQLite was much faster when I wrote all the records in one batch. [Tests and results](../Module06b/study-notes.md)

## What would change on a server?

With a server, people on different devices could connect to the same database. I’d also need to think about who can connect and what happens if the network drops during a write.
