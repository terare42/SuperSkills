---
name: Command-Line-Tool
description: Use when building or fixing a command-line tool or script with arguments, flags, stdin and pipes, exit codes, progress bars, coloured output, --json or config files (komut satırı aracı, CLI). Not for shells themselves or full-screen terminal editors.
---

# Command Line Tool

## Core model

A command-line tool has two users: **a person at a terminal and another program in a pipe.** Results go to standard output, everything else to standard error, and the exit code says whether the work was done. Keep `main` thin: it reads arguments, calls a function that takes its input and output as parameters, and turns errors into messages.

## Build order

1. **Arguments into one typed object.** Prove: `--help` works; a missing argument prints usage and exits with 2.
2. **Core function with reader and writer passed in.** Prove: tested without starting a process.
3. **Errors with context.** Prove: a missing file is named in the message and the exit code is not 0.
4. **Pipes:** `-` for standard input, terminal detection. Prove: `cat f | tool`, `tool f | head` and `tool f > out` all behave.
5. **`--json`, progress, config, Ctrl-C.** Prove: JSON output parses, also when the work fails.
6. **Package it.** Prove: runs on a clean machine.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Hangs with no output | Waiting for input from a terminal | If input is required, none was named and stdin is a terminal, show usage and exit 2 |
| Colour codes in a file | Terminal not checked | Colour only for a terminal; respect `NO_COLOR` |
| Pipeline gets log lines | Messages on standard output | Use standard error |
| Traceback after `| head` | Closed pipe not handled | Stop quietly |
| Script carries on after a failure | Exit code 0 on error | Non-zero when any requested work failed |
| Failed download looks fine | HTTP status not checked | Treat anything outside 2xx as an error |
| Slow with many lines | Flushing or locking for each line | Buffer, flush once at the end, check that flush |
| Broken progress bar | Other prints in between | Print through the bar; hide it when not a terminal |
| `-5` taken as an option | Hand-made parser | Use the standard parser; support `--` and `--name=value` |
| Half the work done, then a usage error | Checked while working | Validate everything before the first side effect |
| Ctrl-C does nothing | Handler swallows it | Set a flag, clean up; a second one quits at once |
| Table columns do not line up | Bytes counted | Count display cells; expand tabs first |
| Garbled letters on Windows | Console code page | Set UTF-8 for output explicitly |
| Result file is cut off after a crash | Written in place | Temporary file, then rename |

## Invariants

- Exit code 0 means that all the requested work was done.
- With `--json`, standard output holds JSON and nothing else.
- Destructive actions have a dry run, and say what they will touch.
- Running it twice does no harm, or it says why it refuses.

## Prove it

- [ ] The built program run as a process: output, error output and exit code
- [ ] Missing file, no permission, empty input, huge input
- [ ] Paths with spaces and non-English letters
- [ ] Input from a pipe, output to a pipe, closed pipe
- [ ] Help text matches the real options

## Beyond command-line tools

- Passing input and output in as parameters makes any program testable.
- Add what you were doing to an error at each level: "reading config `x.toml`: permission denied".
- Order the flags by safety: the shortest command should be the harmless one.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
