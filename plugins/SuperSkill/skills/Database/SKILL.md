---
name: Database
description: Use when building or debugging a storage engine, B-tree, LSM tree, WAL, index, transaction or query executor, and when a slow query, lost write or corrupted file needs explaining from the inside (yavaş sorgu, indeks, veri kaybı). Not for plain CRUD through an ORM.
---

# Database

## Core model

A database is a promise about what survives a crash, wrapped around a structure that finds a key in few page reads. Everything durable follows one rule: **make the new state durable first, then flip one small pointer to it.** Unreferenced leftovers are harmless; a dangling reference is corruption.

Pick the engine by workload:

| Need | Structure | Price |
|---|---|---|
| Range reads, read-heavy, in-place updates | B+tree | Random writes, page splits |
| Write-heavy | LSM tree (memtable, sorted files, compaction) | Read and space amplification |
| Small data, simplest crash safety | Append-only log + in-memory index | Memory for keys, needs compaction |

## Build order

1. **Interface with an in-memory map.** Prove: insert then read returns it. Keep this map: it is the oracle for every later step.
2. **Pager.** Page `n` lives at `n * PAGE_SIZE`; one cache owns all page reads and writes. Prove: insert, exit, reopen, row still there.
3. **One sorted node** with binary search that returns "match, or insert position". Prove: a tree dump shows sorted keys, and a duplicate key is rejected.
4. **Split a leaf, grow a root, then split internal nodes.** Set the fan-out to 3 in tests, so that depth 3 happens with a handful of keys. Prove: dump the tree on each side of every size threshold.
5. **Durability.** Write changed pages to unused page numbers, never over live ones (or log them in a WAL first), fsync, write the meta page (root, page count), fsync. Prove: with a fake file that drops or reorders writes not yet fsynced, crash between every pair of steps, then reopen to the old or the new state, never a mix. Killing the process proves nothing about fsync: the OS still holds the writes.
6. **Reuse space** with a free list. Prove: every page is exactly one of reachable, free or meta.
7. **Concurrency, then a query layer.** Readers take a snapshot; writers serialise, or detect conflicts. Compare SQL results with SQLite.

LSM route after step 1: memtable, WAL, flush to a sorted file, merged read path, compaction, manifest. After each: the newest value wins, and deleted keys stay deleted across flush, compaction and restart.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Root points at garbage after power loss | Meta written before its pages were fsynced | Two fsyncs: data, then meta |
| New file is missing after a crash | Only the file was fsynced | fsync the parent directory too |
| Works after a failed fsync, corrupt later | A failed write was treated as "unchanged" | Disk state is unknown: go back to the last good meta, then rewrite and fsync it before the next update |
| Bad record in the middle of the log, later writes silently gone | Recovery cut the log at the first bad checksum | Cut only what was never fsynced. If each record is fsynced before the next is written, a valid record after the bad one proves damage: raise an error and leave the file untouched. If records share an fsync, the unsynced tail can have holes: store the last fsynced offset in each record, and call it damage only below an offset that a later valid record names |
| Corruption only after a crash following deletes | A page freed in this update was reused in the same update | Reuse only pages freed before the update began, and before the oldest reader |
| Lookup fails after an internal split | Moved children keep the old parent pointer | Repoint every moved child, the rightmost included, also when the root is copied |
| Parent keys wrong at depth 3 | The max key was taken from the node's own last key | Descend through the right child to a leaf |
| Cells overwritten during a split | Copied low to high within one page | Iterate from the high end down |
| Deleted key comes back (read) | Lookup continued past a tombstone | Stop at the first source that holds the key |
| Deleted key comes back (compaction) | Tombstone dropped too early | Drop it only when no older version can exist below |
| Wrong row returned | Seek landed on the next greater key | Compare for equality after seeking |
| Flush lost during compaction | Install step replaced the whole level | Remove only the inputs named in the task |
| Writes lost after a restart | "Flushed" to the OS, not to disk; or the WAL was deleted early | Flush the userspace buffer, then fsync; delete the WAL only when the flush record is durable |
| Records overwrite each other, though every write succeeded | The same store was opened twice, and each opener kept its own end of file | Take an exclusive OS file lock at open; refuse the second writer |
| Lost update between writers | Root read before the lock was taken | Lock, re-read the root, then modify |

### Slow queries on an existing database

1. Get the plan before touching anything: `EXPLAIN ANALYZE` for real numbers, `EXPLAIN QUERY PLAN` in SQLite. `ANALYZE` runs the statement, so wrap a write in a transaction and roll it back.
2. Find the node where actual rows far exceed the estimate, or where many rows are read and few kept.
3. Composite index order: equality columns first, then the range or sort column. A column after a range cannot narrow the scan.
4. A function or a cast on the column hides it from a plain index. Rewrite the predicate or index the expression.
5. `OFFSET n` reads and throws away `n` rows. Page by the last seen key.
6. Many fast queries instead of one: look for N+1 in the caller.
7. Compare the plan again. Each index also slows every write, so remove the ones that did not help.

## Invariants

- Keys strictly ascend within a node, and all leaves are at the same depth.
- A separator bounds its subtree on the side that the design says.
- Every child pointer is a real page, and every page has exactly one owner.
- The manifest or meta page never names a missing file or page.
- After a failed update, the last committed state still reads correctly.

Write these as a `check()` that walks the whole file, and run it after every operation in tests.

## Prove it

- [ ] Random operations against an ordered in-memory map, reopening often, with `check()` each time
- [ ] Crash injected between every write, fsync and rename, unsynced writes lost, torn last record included
- [ ] fsync and write errors injected
- [ ] Each size threshold crossed: full leaf, full internal node, new root, empty node
- [ ] WAL and manifest records carry a length and a checksum, a cut tail is ignored, and one flipped byte mid-file is reported, never dropped

## Beyond databases

- Saving a config or a document has the same shape: temp file, fsync, rename.
- "No longer needed" and "safe to reuse" are different moments, in caches and connection pools as well.
- Take a snapshot under the lock, do the I/O outside it, install only your own change.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
