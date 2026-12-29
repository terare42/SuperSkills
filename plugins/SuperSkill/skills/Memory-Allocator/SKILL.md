---
name: Memory-Allocator
description: Use when writing malloc, an arena, pool or free list, or when a program fragments, leaks, corrupts its heap, double-frees or spends its time allocating (bellek ayırıcı, heap bozulması, bellek sızıntısı). Not for tuning a garbage-collected app's memory flags.
---

# Memory Allocator

## Core model

An allocator owns one range of memory and must always know, for each byte, whether it is header, payload or free. **Speed comes from finding a fitting block quickly; correctness comes from the block layout being the same in every function that touches it.** So compute both directions (header to payload, payload to header) from one expression.

Pick the simplest that fits:

| Lifetimes | Use |
|---|---|
| All freed together (a request, a frame, a parse) | Arena: bump a pointer, reset at the end |
| Many objects of one size | Pool with an intrusive free list |
| Mixed sizes and lifetimes | Segregated free lists, with split and coalesce |

## Build order

1. **Bump allocator.** Prove: a small program runs.
2. **Header and first-fit free list.** Prove: malloc, free, malloc returns the same pointer.
3. **Alignment to 16.** Prove: assert it for sizes 1 to 4096.
4. **calloc and realloc.** Prove: reused memory is zeroed; contents survive growth; a failed realloc leaves the old block intact.
5. **Split.** Prove: one big free block serves several small requests.
6. **Coalesce.** Prove: allocate a, b, c, free them in all six orders, and one large request fits without growing.
7. **One global lock, then run real programs** through `LD_PRELOAD`. Many of them start threads, and without the lock that looks like a layout bug. Prove: they give the same output as with the system allocator.
8. **Per-thread caches.** Prove: ThreadSanitizer is clean.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Crash only in real programs, in SSE code | Header size is not a multiple of 16 | Pad the header; align the payload |
| Free finds the wrong header | Offset worked out by hand, padding forgotten | `offsetof`, or `header + 1`, everywhere |
| Tiny block for a huge request | Size arithmetic wrapped | Check before adding the header and before rounding |
| calloc returns a short block | `n * size` overflowed | Checked multiply |
| calloc returns old data | Only fresh memory is zero | Clear recycled blocks |
| realloc reads past the old block | Copied the new size | Copy the smaller of the two |
| Failure is not noticed | `sbrk` returns `(void*)-1`, `mmap` returns `MAP_FAILED` | Compare with those, not NULL |
| Useless slivers | Split with no room for a minimum block | Absorb the remainder |
| Coalescing merges foreign memory | Assumed that `sbrk` is contiguous | Check that neighbours touch |
| Hang or crash under preload | `printf` inside the allocator allocates | `write(2)` with a fixed buffer |
| free gets a foreign pointer | Only part of the family is replaced | Provide malloc, calloc, realloc, free and the aligned variants |
| Child deadlocks after fork | Another thread held the lock | `pthread_atfork` |

### Heap trouble in an existing program

1. Run it under AddressSanitizer or Valgrind before reading code. The report names the first bad access, while the crash is only where it was noticed.
2. Growing memory: compare two heap snapshots under steady load. Live objects that grow are a leak. A flat live size with a growing process is fragmentation or caching.
3. Slow: profile allocation sites, then allocate less (reuse, reserve, arena) before changing the allocator.

## Invariants

- Blocks do not overlap, and their sizes add up to the heap.
- No two neighbouring blocks are both free.
- A block is on the free list exactly when it is marked free, and the list has no cycle.
- Header magic is valid at every free, and a second free is caught.

Walk the heap and check all of these after every operation in tests.

## Prove it

- [ ] Random malloc, free and realloc trace; each block filled with its own byte pattern, verified before free
- [ ] Sizes 0, 1, around each class boundary, and near SIZE_MAX
- [ ] Sanitizers run on the allocator under its own names, since they replace `malloc`
- [ ] Peak heap divided by peak live bytes is reported next to the speed

## Beyond allocators

- A magic field makes corruption fail near its cause. Any long-lived handle can carry one.
- Infrastructure must not call itself through logging.
- Objects that die together should be allocated together.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
