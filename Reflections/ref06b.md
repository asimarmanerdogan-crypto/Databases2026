# Module 06b · Reflection

**Polyglot Persistence** · [Module work](../Module06b/README.md)

---

## Take-away

I tried using two SQLite connections to write to the same database. While the first connection held the write transaction open, the second got `database is locked`. After the first one committed, the second could try again. The final count was 2, so both updates went through.

## What did I find in the other tests?

The two JSON queries found the same devices. The query using `json_extract` used the index, while the one using `->>` scanned the table. I also compared SQLite and Python’s `shelve` with 20,000 session keys. Reads took about the same time, and SQLite was much faster when I wrote all the records in one batch. [Tests and results](../Module06b/study-notes.md)

## What would change on a server?

With a server, people on different devices could connect to the same database. I’d also need to think about who can connect and what happens if the network drops during a write.
