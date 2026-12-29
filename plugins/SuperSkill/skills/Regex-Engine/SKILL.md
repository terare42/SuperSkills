---
name: Regex-Engine
description: Use when building or fixing a regex or pattern matching engine, NFA, DFA, backtracking, glob matcher, or when a regular expression hangs, blows up or matches wrongly (düzenli ifade, desen eşleştirme, ReDoS). Not for full language parsers or full text search.
---

# Regex Engine

## Core model

A regular expression is a small machine. **Backtracking tries one path at a time and may retry exponentially many; a set simulation follows all paths at once, in time pattern × text.** Use the set simulation by default. Backtrack only for features that need it, such as backreferences, and then with a visible limit.

## Build order

1. **Tiny matcher:** literal, `.`, `^`, `$`, `c*`. Prove: `a*` matches the empty text; `^ab$` refuses `abc`.
2. **Parser to a tree:** alternation, then concatenation, then repetition, then atom. Prove: `a|bc` is a choice between `a` and `bc`; a stray `)` and a leading `*` are errors.
3. **Backtracker returning every end position.** Prove: `(a|ab)c` matches `abc`. Keep it as the judge.
4. **NFA with set simulation.** Prove: `a?` n times then `a` n times, on n letters `a`, stays fast at n = 30 and n = 1000.
5. **Captures and greediness** (threads that carry positions, in priority order). Prove: spans equal the host engine's.
6. **DFA states built on demand,** if speed is needed. Prove: same answers with the cache limited to a few states.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| `x*` misses the empty match | Loop consumes before trying zero | Zero rounds is always one of the choices: tried last if greedy, first if lazy |
| Match is shorter than expected | Star tries few before many | Greedy takes the longest run, then backs off |
| Pattern that matches empty fails at the end of text | Search stops before the last position | Try every start, the end included |
| Hangs on `(a*)*` | Cycle of empty edges | Visited set for each closure; stop when no new position appears |
| Seconds or minutes on short input | Exponential backtracking | Set simulation; for a library pattern, remove nested or overlapping repeats |
| Hard input says "no match" | A step limit reported as failure | Raise an error for the limit |
| Accepts too early | Inner fragment kept its accept mark | Clear it when fragments join |
| State list grows within a step | Same state added twice | Stamp each state with the step number |
| `.` in the pattern acts as concatenation | Internal operator shares the character | Use tokens, not characters |
| `{,n}`, `{3,1}` or huge counts crash | Counts not checked | Validate, cap, and report |
| Spans differ from the reference on `(\|a)*` or `((b)*?)+` | Engines disagree on a loop round that matches empty: Python and Perl accept it and leave the loop (`(\|a)*` on `aab` gives the empty match), JavaScript rejects it and tries the next choice (gives `aa`) | Pick one engine as the reference, write its rule down, and fuzz with bodies that can match empty |
| Deeply nested groups or long repeats overflow the stack | Parser or closure recurses once per level or character | Use an explicit stack, or cap the depth and raise the pattern error |
| DFA eats memory | States without limit | Build on demand, flush over a limit |
| Wrong on non-English text | Runs on bytes | Run on decoded code points |

### Fixing a slow pattern in an existing program

Find the part where the same text can be split between two repeats: `(a+)+`, `(a|a)*`, `\s*\s*$`. Rewrite it so that each character has only one way to match, anchor it, or limit the input length. Under an unanchored search one repeat is enough: `\s+$` rescans from every start and is quadratic on a long run of spaces, so trim with a string function instead. If users supply the pattern, use an engine without backtracking (RE2, Rust `regex`, Go `regexp`). Test with a long near-miss, not with a match.

## Invariants

- The current set never holds more states than the NFA has, and none twice.
- Every loose edge is connected before the run starts.
- The matcher never answers "no" when it means "gave up".

## Prove it

- [ ] Table of pattern, text and expected span
- [ ] Random patterns over two or three letters agree with the host engine
- [ ] Each syntax error has a test
- [ ] Time grows in line with the text for the known bad patterns
- [ ] Greediness checked by span, since a full match cannot show it

## Beyond regex

- When a search retries the same (state, position), remember it or walk all states together.
- "Too slow" and "no" are different answers. Keep them apart in every interface.
- A generation number clears a "seen" set in constant time.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
