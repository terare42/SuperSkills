---
name: Dev-Tools
description: Use when building or fixing developer tooling, such as a bundler, build system, test runner, package manager, CI, static site generator, git hook or browser extension, or odd stale and flaky builds (derleme aracı, paketleyici, test çatısı). Not for ordinary command-line apps.
---

# Dev Tools

## Core model

Nearly every developer tool is a **dependency graph plus a decision about what can be skipped.** Collect nodes, find edges, order them, run each once, remember the result under a key that includes *everything* that affected it. When the key misses an input, the tool gives stale results and people stop trusting it. Its real interface is the exit status: a tool that fails and returns 0 is worse than no tool.

## Build order

1. **One real project from start to finish,** no cache, no parallelism. Prove: output equals the reference tool's in behaviour.
2. **The graph,** keyed by resolved absolute path. Prove: a diamond runs the shared node once; a cycle ends, with the cycle printed.
3. **Failure.** Prove: a broken step stops its dependents, names itself, and exits non-zero.
4. **Skipping,** keyed by content hash of inputs, command, tool version and used environment. Prove: change each in turn, and only what depends on it reruns.
5. **Parallel run.** Prove: same output as serial, over many runs.
6. **Watch mode.** Prove: add, rename and delete are seen, not only edits.

## Notes per tool

- **Bundler:** each module gets its own `require`, since the same relative path means different files. Put the module in the cache *before* running it, so cycles see partial exports instead of looping. Resolve extensions, `index` and packages. Check that the bundle prints what the sources print.
- **Test runner:** count failures and exit with them. Isolate tests from each other. Show the expression and both values. Test the runner with a test that must fail.
- **Package manager:** resolve, lock (name, range, version, address, hash), download, verify the hash before extracting, refuse archive paths that leave the folder, link. Install scripts are code from strangers. A second install from the lock gives an identical tree.
- **CI:** every commit is waiting, on exactly one live runner, or has a result. Heartbeats run apart from the test. When a runner dies, its job goes back. Queue every commit, not only the newest at each poll.
- **Site generator:** await every write. Build into a temporary folder and swap, so a failed build leaves the old site standing. Escape by default.
- **Link checker:** resolve against the page's address, remove duplicates, limit requests per host, try `GET` when `HEAD` is refused, and report 403 and 429 as unknown, not dead.
- **Git hook:** check the staged content, not the working file. Be fast, or it will be bypassed.
- **Browser extension or ad blocker:** least permissions; expect pages to add content later (observe changes); test on pages that must not break.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| "Try a clean build" helps | An input is missing from the key | Find it by comparing both builds; add it |
| CI green, code broken | Exit status lost, often in a pipe or `forEach(async)` | Propagate it; `pipefail`; await everything |
| Shared step runs twice | "Seen" noted but not acted on | Return early |
| Different output each run | Unsorted maps, times, absolute paths | Sort; leave times and paths out |
| Fails only in parallel | Two steps write one file | One owner per output |
| Works here, not in CI | Undeclared tool or variable | Clean environment, pinned versions |
| Rebuilds after `git checkout` | Decision based on timestamps | Hash content |
| Half-written output used | Interrupted write | Temporary file, then rename |

## Invariants

- Same inputs, same bytes out.
- An incremental result equals a clean one.
- Every node runs after its dependencies, at most once.

## Prove it

- [ ] Fixtures: diamond, cycle, missing file, two files with one name, empty project
- [ ] Clean and incremental output compared after random edits
- [ ] Killed in the middle, then run again
- [ ] Exit status checked in every failure case

## Beyond tooling

- The same graph and key idea drives spreadsheets, reactive interfaces and data pipelines.
- A tool's error message is its documentation. Say what failed, where, and what to do.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
