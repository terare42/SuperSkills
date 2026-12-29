---
name: Distributed-Systems
description: Use when several machines or processes must agree or share data, such as Raft, Paxos, replication, leader election, a Kafka-like log, distributed locks or sagas, or lost and doubled messages (dağıtık sistem, eşzamanlama, tutarlılık). Not for threads in one process.
---

# Distributed Systems

## Core model

A message can be lost, delayed, repeated or reordered, and **silence never tells you which of these happened, or whether the other side is dead.** So safety (never two answers) must not depend on time; only progress may. Agreement comes from majorities: two majorities always share a node, and that node remembers.

First ask whether one database with a transaction would do. It often does, and it is far easier to get right.

## Build order

1. **A simulated network and clock,** driven by a seed. Prove: the same seed gives the same message log.
2. **The state machine on one node,** deterministic. Prove: replaying the log gives the same state.
3. **Persistence before reply:** promises, votes and entries on disk first. Prove: a node restarted at any point breaks no promise.
4. **Replication with acknowledgement after a quorum.** Prove: kill the leader right after an acknowledgement, and the data is still there.
5. **Leader change,** with a term number that only grows. Prove: an old leader that wakes up is refused.
6. **Catch-up, snapshots.** Prove: an empty node joins and reaches the same state.
7. **Membership change,** one node at a time, after the leader has committed an entry of its own term. Prove: no moment has two separate majorities.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Old value read after a newer write | A deposed leader answers from local state | Confirm leadership with a quorum before the read, or put reads through the log |
| Two leaders write | Lease or lock trusted after a pause | Fencing token: storage refuses older numbers |
| Acknowledged data lost | Acknowledged before followers had it | Acknowledge after a quorum; readers see only up to that mark |
| Safety broken after restart | Vote or promise kept in memory | Write to disk before replying |
| Repeated effects | "Exactly once" expected from the network | Request id stored together with the result |
| Endless elections | Equal timeouts, duelling candidates | Random timeouts; a stable leader |
| Stuck for ever after one lost message | No retry, or the retry is ignored | Retry until answered; answer a repeat with the known result |
| Follower differs from leader | Offset or term not checked on append | Check the previous entry, cut the conflicting tail |
| Out-of-date node wins | Any live node may lead | Only one with a complete enough log |
| Garbage after a crash | Half-written last record kept | Checksum; cut the tail that was never fsynced (after a batched write it can hold valid records past the bad one). A bad record below the fsynced mark is damage: refetch it from peers or stop |
| A committed entry is overwritten later (Raft) | The leader counted replicas for an entry of an older term | Commit by counting only in its own term; older entries follow |
| Wrong order by time | Clocks compared between machines | Sequence numbers or logical clocks |
| Partial business operation | Two services, no shared transaction | Outbox, and compensating steps that can repeat |
| Works in the simulator, then odd hangs | Nodes share a mutable object | Copy at the send boundary |

### Debugging

The symptom appears long after the cause, because these protocols hide faults well. Add an assertion for every invariant where the state changes, replay the seed, and go back from the first violation, not from the hang.

## Invariants

- At most one value is ever chosen per slot.
- A term or ballot never goes down on a node, restarts included.
- Commands are applied in slot order, each once, with no gaps.
- A follower's log up to the committed mark is a prefix of the leader's.

## Prove it

- [ ] Thousands of seeds with loss, delay, repeats, reordering, partitions and crashes, assertions on
- [ ] Crash with disk kept, and crash between write and reply
- [ ] Client histories checked for linearizability (Porcupine, Elle)
- [ ] A long pause of the leader (`SIGSTOP`), then resume
- [ ] State bounded over a long run

## Beyond clusters

- Pass in time, randomness and the network. Then any flaky behaviour can be replayed.
- A browser and its server are already a distributed system. Double clicks and retries need the same request ids.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
