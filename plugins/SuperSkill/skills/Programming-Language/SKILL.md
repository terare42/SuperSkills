---
name: Programming-Language
description: Use when building or fixing an interpreter, compiler, bytecode VM, lexer, parser, closures, scoping, macros, type checker, code generation or garbage collector (yorumlayıcı, derleyici, programlama dili). Not for regex engines, templates, data formats, or merely writing code in a language.
---

# Programming Language

## Core model

A language is a chain of forms: **text, tokens, tree, resolved tree, then a value, bytecode or machine code.** Each stage accepts only what the one before promises, and reports what it refuses with a line number. Most hard bugs are in names (which variable does this mean?) and in lifetime (who still holds this value?), not in the syntax.

Pick the back end by need. A tree-walking interpreter is the quickest to get right. A bytecode VM is several times faster. Native code comes last.

## Build order

1. **REPL that echoes,** ending cleanly on end of input. Prove: a test script can drive it.
2. **Lexer and parser, with a printer.** Prove: print then parse gives the same tree; `1-2-3` groups left, assignment groups right.
3. **Evaluate expressions.** Prove: an unknown name is an error with a line, not a crash.
4. **Environments and scope.** Prove: an inner name shadows, and the outer one is intact afterwards.
5. **Control flow and functions.** Prove: a missing `else` has a defined value; a wrong argument count is an error.
6. **Closures, with names resolved before running.** Prove: two closures over one variable see each other's writes; a later declaration does not change what an earlier closure sees.
7. **Bytecode or native code,** if needed. Prove: the same test suite gives the same output on both back ends.
8. **Garbage collector last.** Prove: the suite passes when it collects at every allocation.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Closure's variable changes meaning after a later `var` | Names looked up at run time by text | Resolver pass that stores how many scopes up each use is |
| `var a = a;` reads the wrong variable | Name visible inside its own initialiser | Declare, resolve the initialiser, then define |
| Two closures disagree on one variable | Each captured its own copy | One shared cell per variable; keep a list of open cells and reuse |
| All closures from a loop see the last value | One loop variable shared | Fresh variable for each pass |
| `a * b = c` is accepted | Prefix rule eats `=` at any precedence | Allow assignment only at the lowest precedence |
| `-a * b` groups wrong | Operand of unary parsed as a full expression | Parse it at unary precedence |
| Flood of errors after one mistake | Parser not resynchronised | Skip to `;` or a statement keyword, then go on |
| VM stack slowly grows | A path leaves a value behind | Pop on every path, the unwritten `else` and loop exit too |
| Jump lands a few bytes off | Offset does not count its own operand | Patch just before the target is emitted. The VM counts from the end of the operand: subtract its size for a forward jump, add it for a loop back |
| Deep tail recursion overflows | A tail position still recurses in the host | Loop in eval; replace both the tree and the environment |
| Macro arguments are evaluated | Call evaluated before the macro check | Check first, expand raw forms, loop on the result |
| `p && *p` crashes | Both sides generated eagerly | Emit a jump around the right side |
| Values corrupt only in big expressions | Registers freed that an outer expression holds | Free only what you own; spill last in, first out |
| Live object is collected | Held only in a host variable during an allocation | Push it on the VM stack first |

### Limits and the collector

- Say so when a limit is hit (constants per chunk, arguments, jump size, call depth). Wrapping round silently is the worst outcome.
- The table of interned strings holds them weakly: remove unmarked ones before the sweep.
- Mark with a work list, and return early for marked objects, or cycles never end.
- The collector's own memory comes from the raw allocator, or it triggers itself.

## Invariants

- Stack depth after a statement equals the depth before it, plus one for a local it declares in a stack slot; the end of a block takes those off again.
- Each scope in the resolver matches exactly one scope at run time.
- Every node and instruction knows its source line.
- Nothing runs if parsing or resolving failed.

## Prove it

- [ ] Script files with expected output, run on every back end
- [ ] A test for each error message, with its line number
- [ ] Two errors in one file are both reported
- [ ] Tail recursion a million deep, plain recursion gives a clean overflow error
- [ ] Suite passes with the collector on at every allocation
- [ ] Random programs do not crash the parser

## Beyond languages

- Resolve meaning once, early, and store the answer. Looking it up again later invites a different answer.
- Stress modes (collect always, smallest buffers, one worker) turn rare bugs into daily ones.
- A second simple implementation is the best test of a fast one.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
