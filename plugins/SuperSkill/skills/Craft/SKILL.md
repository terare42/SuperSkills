---
name: Craft
description: Use when a coding task is non-trivial and no domain skill fits, when a build keeps failing for unclear reasons, or when planning any from-scratch implementation. Covers walking skeletons, oracles, invariants and root-cause debugging. Not for one-line edits.
---

# Craft

What nearly every build-your-own-x tutorial does, whatever it builds: a tiny thing that runs end to end, a trusted reference to compare with, and one mechanism added at a time. Correctness then comes from comparison, not from rereading the code.

## Start

Write these four lines before the first edit. If one is blank, find it out first: a blank line is where the rework comes from.

1. **Mechanism**: the one hard idea here (a page cache, a retry with side effects, a parser with recovery).
2. **Boundary**: the bytes, types or calls that enter and leave, including the malformed ones.
3. **Oracle**: what decides that the output is right.
4. **First slice**: the smallest path from real input to real output.

### Choosing an oracle

Take the first that exists:

| Situation | Oracle |
|---|---|
| A mature implementation exists | Run both on the same input and diff (`git`, `sqlite3`, `redis-cli`, CPython) |
| A spec has test vectors | The vectors, copied in as fixtures |
| There is an inverse | Round trip: `decode(encode(x)) == x`, over generated `x` |
| You are replacing old code | Characterise the old code's output first, then diff |
| Only a slow obvious way exists | Keep the slow way as the test's reference |
| None of these | Invariants checked after every operation, over random operation sequences |

An expected value computed by the code under test is not an oracle.

## Build

1. Make the first slice run on real input. Hard-code what is not the mechanism.
2. Add one mechanism. Before writing it, state the observation that will prove it.
3. Run it and look at the actual output. Compiling is not an observation.
4. Record the check as a test, then go to 2.

When a step fails, look in the last step first: it is usually the cause, or it exposed an older one. That only helps if steps are small enough to throw away.

## Rules that prevent most rework

- **Parse once, at the edge.** Turn raw input into a typed value there, and let nothing past the edge re-check it. Repeated checks deep inside mean that the edge is leaking.
- **Every read can be short, and every write too.** Sockets, pipes and files return partial data. Loop until the framing says that the message is complete.
- **Lengths from input are hostile.** Check a length against what remains before allocating or slicing.
- **One owner for each piece of state.** If two places can write it, name which one wins, or remove one.
- **Order is part of the design.** Write data before the pointer to it, log before applying, validate before mutating. For each pair ask: if it dies between these two lines, what does the next start see?
- **Bound everything that grows**: queues, caches, retries, recursion, buffers. Say what happens at the bound.
- **An error carries what was being attempted and on which input.** Add context where it is known, and handle it once, where a decision can be made.
- **Measure before optimising.** Take a baseline number, change one thing, take it again. Keep the change only if the number moved.

## Debugging

1. Reproduce it with one command. If it is intermittent, loop it and count the failures.
2. Find the first wrong value, not the last symptom. Halve the pipeline: is the data right at the midpoint?
3. Write the hypothesis as a prediction: "if X, then printing Y shows Z". Run it. A wrong prediction is progress; an untested fix is not.
4. Fix the cause where the value first goes wrong. Then ask what else that cause touches, and check it.
5. Keep the reproduction as a test, and confirm that it fails without the fix.

After two failed fixes, stop editing. The model of the system is wrong: go back to step 2 and print more.

| Symptom | Look first at |
|---|---|
| Works on small input, fails on large | Partial reads, buffer or page boundary, integer width, recursion depth |
| Off by a constant amount | Header size, 0 or 1 based, inclusive or exclusive end |
| Works once, fails the second time | State not reset, handle not closed, cache not invalidated |
| Passes alone, fails in the suite | Shared global, clock, port, temp path, test order |
| Fails only under load | Race, unbounded queue, pool exhausted, timeout shorter than the queue wait |
| Garbled numbers | Endianness, signedness, struct padding, text mode on a binary file |

## Before saying it is done

- [ ] It ran on real input, and the output was read
- [ ] Compared with the oracle, malformed input included
- [ ] Empty, one, many, and exactly at the limit
- [ ] What happens on a failure half-way is known
- [ ] The diff holds only what the task needed
- [ ] The report says what was not checked
