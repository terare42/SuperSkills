---
name: Core-Algorithms
description: Use when implementing or fixing a data structure or algorithm, such as hash tables, trees, heaps, graphs, promises, LRU, sorting, or when code is too slow for its input or wrong on edge cases (algoritma, veri yapısı, karmaşıklık). Not for SQL tuning or machine learning.
---

# Core Algorithms

## Core model

A data structure is **an invariant plus operations that keep it.** Write the invariant as a sentence before the code, then as a check function you can call after each operation. An algorithm is right when you can say what holds before and after each loop step. Nearly all bugs here are a boundary, a missed state or an unstated assumption about the input.

## Build order

1. **State the input:** size, range, sorted or not, duplicates, empty. Work out the budget: about 10^8 simple steps per second in a compiled language, 10^7 in Python.
2. **Write the obvious slow version.** Prove: right on hand-made small cases. Keep it as the judge.
3. **Name the waste** (repeated search, repeated sum, repeated subproblem) and pick the structure that removes it.
4. **Write the invariant and its check.** Prove: the check fails on a structure you broke on purpose.
5. **Write the fast version.** Prove: equal to the slow one on thousands of small random inputs.
6. **Measure at real size,** and at double size. Prove: growth fits the claimed order.

## Choosing

| Need | Structure |
|---|---|
| Look up by key | Hash map |
| Ordered keys, ranges, nearest | Balanced tree, or a sorted array if rarely changed |
| Smallest or top k again and again | Heap |
| Recently used | Hash map with a linked list |
| Are these connected | Union-find |
| Prefix of text | Trie, or a sorted array with binary search |
| Sum over a range | Prefix sums; Fenwick tree if values change |
| Contiguous window | Two pointers, if growing it moves the condition one way only; sums with negative numbers need prefix sums and a hash map |
| Shortest path | BFS for equal weights, Dijkstra for non-negative, Bellman-Ford for negative |

Use the standard library's version unless building it is the point.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Wrong only for empty, one item or the end | Mixed closed and half-open ranges | Use `[lo, hi)` everywhere |
| Binary search never ends | The range does not shrink | `lo = mid + 1` or `hi = mid`, nothing else |
| Hash table slows, then hangs | Tombstones not counted in the load | Count them; rebuild; keep one slot empty |
| Duplicate keys after delete and insert | Inserted at the first tombstone | Search to an empty slot first, then reuse the tombstone |
| Probing skips slots | Step is zero or shares a factor with the size | Step 1 to n-1: any with a prime size, only odd ones with a power of two |
| Count is wrong | Decremented for an absent key | Only on a real removal |
| Hash is poor on long keys | Overflow or floating `pow` | Horner's rule with the modulus at each step |
| Strange results after changing an item | A key changed while inside the structure | Immutable keys, or remove, change, insert |
| Sort is inconsistent or crashes | Comparator not a strict order, or `a - b` overflows | Compare, do not subtract |
| Stack overflow | Recursion as deep as the input | Explicit stack |
| Quadratic by surprise | `list.pop(0)`, `in list`, string `+=` in a loop | Deque, set, join |

### Promises

Settle once. `then` always returns a new promise, and its handlers run after the current stack, never at once. When a handler returns a promise, take on its state. Resolving a promise with itself is a `TypeError`. Read `then` from a foreign object once, inside a `try`. Run the Promises/A+ suite.

`call` and `apply`: attach the function under a unique symbol, call it, and remove it in `finally`. A bound function called with `new` ignores the bound `this`.

## Invariants

- The check function passes after every operation in tests.
- Size equals the number of reachable items.
- Input is not changed unless the name or documentation says so.

## Prove it

- [ ] Random operations compared with a plain model (dict, sorted list)
- [ ] Empty, one, two, all equal, sorted, reversed, largest values
- [ ] Bad hash (all keys in one bucket) still correct
- [ ] Time measured at n and 2n

## Beyond algorithms

- A slow, clear judge plus random small inputs finds more bugs than any list of examples, in any domain.
- Shrink a failing input to its smallest form before you start to think about it.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
