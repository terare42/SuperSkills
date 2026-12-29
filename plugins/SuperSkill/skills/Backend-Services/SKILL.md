---
name: Backend-Services
description: Use when building or fixing the parts behind an app, such as a cache, load balancer, CDN, chat, URL shortener, single sign-on, collaborative sync or MVC backend, or bugs like stale data, stampedes, double writes (önbellek, yük dengeleyici, arka uç). Not for raw HTTP parsing or consensus.
---

# Backend Services

## Core model

A backend is correct when it still gives the right answer with **two requests at once, one of them repeated, and one dependency slow**. Code that works in a single browser tab has passed none of these. For every piece of state, name its owner, its key, when it expires, and what happens if the write runs twice.

## Build order

1. **The smallest path through every layer:** one route, one table, one response. Prove: `curl` for success, unknown id (404) and wrong verb (405).
2. **Validation and authorisation at the edge.** Prove: another user's id is refused, not only hidden in the interface.
3. **Rules in the database:** unique keys, foreign keys, transactions. Prove: 50 parallel identical requests leave one row.
4. **Timeouts on every outgoing call,** then bounded retries. Prove: with a hung dependency, the request ends on time.
5. **The special part** (see below), behind an interface.
6. **Cache last,** once something measured is slow. Prove: the origin call count drops and an update is seen within the stated time.

## The special parts

**Cache.** Per-entry expiry, not a flush of everything. The key names all that changes the answer: host, path, query, user, language. On a cold key let one caller fetch while others wait, with a time limit on the wait. Consider serving stale on origin failure. Never share a response that sets cookies or is private.

**Load balancer.** Atomic counter, skip backends marked down, cap attempts per request. Health check an application path, not only an open port. Retry only what is safe to repeat. Consistent hashing keeps caches warm, but needs a load bound for one very popular key.

**Chat and other push.** A bounded queue per client; drop or disconnect the slow one. On reconnect the client says the last id it saw, and the server fills the gap.

**URL shortener.** Fixed routes before `/:id`. Allow only `http` and `https`. Random codes with retry on conflict. A 301 is cached by browsers, so use 302 if clicks are counted or targets change.

**Collaborative sync (CRDT).** Updates apply in any order and any number of times. Both sides send their state on connect, or offline edits are lost. Mark remote updates so they are not echoed. Enforce read-only on the server. Compact stored updates.

**Single sign-on.** Use a maintained library. Use the code flow with PKCE. Check issuer, audience, expiry, signature, `state` and `nonce`; match redirect addresses exactly.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Duplicates now and then | Check, then insert | Unique constraint and upsert |
| Lost updates | Read, change, write without a lock | Atomic update, version column, or row lock |
| Users see each other's data | Cache key misses something | Add it, or do not cache |
| Origin collapses when a key expires | Everyone refetches | One fetch at a time; jitter expiry |
| Outage gets worse | Retries multiply at each layer | Retry in one layer, with backoff and a budget |
| Paid twice | Retry of a non-repeatable call | Claim an idempotency key (unique insert) before the call and add the result after it; pass the key to the provider too |
| Pages slow as data grows | One query per row | Join or batch; count queries in a test |
| Other sites read private data | `Origin` reflected with credentials | Exact allow-list |
| Injected SQL or script | Text joined into a query or page | Bound parameters; escape on output |
| Event sent, row rolled back | Side effect inside a transaction | Write to an outbox, send after commit |

## Invariants

- Any request can be repeated without harm, or is refused the second time.
- No unbounded queue, wait, retry or response size.
- An expired value is never returned as fresh.
- Every read and write checks the caller's right to that record.

## Prove it

- [ ] The same request sent in parallel and repeated
- [ ] Each dependency made slow, then dead
- [ ] A foreign origin and another user's id
- [ ] Cache compared with a plain model under random operations and a fake clock
- [ ] One of three backends killed under load, then returned

## Beyond backends

- Work that is idempotent and commutative removes most ordering and retry problems.
- Let the store enforce what must always hold. Application checks only give nicer messages.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
