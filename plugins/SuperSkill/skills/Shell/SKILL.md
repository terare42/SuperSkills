---
name: Shell
description: Use when code spawns or wires processes, as in a shell, job runner, supervisor or subprocess wrapper, and with pipelines that hang, zombies, Ctrl-C that kills the wrong thing or leaked descriptors (kabuk, alt süreç, pipe takılıyor). Not for writing a short bash script.
---

# Shell

## Core model

A shell is a loop that parses a line into a tree, then arranges **who inherits what**: descriptors, signal dispositions, process group, terminal. `fork` copies the arrangement, `exec` keeps it. Nearly every bug is something inherited that should have been closed or reset.

## Build order

1. **Read, tokenise, fork, exec, wait.** Prove: `ls -l` runs; Ctrl-D exits; an empty line does nothing.
2. **Builtins (`cd`, `exit`) in the shell process.** Prove: `cd /tmp`, then `pwd`.
3. **Exit status, `&&`, `||`, `!`.** Prove: `false || echo x`.
4. **Redirections, applied left to right.** Prove: `>f 2>&1` differs from `2>&1 >f`.
5. **Pipes.** Prove: `echo foo | cat | cat` ends.
6. **Signals.** Prove: Ctrl-C kills the child, not the shell.
7. **Job control: process groups and terminal ownership.** Prove: Ctrl-Z in vim, then `fg`.
8. **Quoting and expansion.** Prove: compare with `dash -c`.

Parse the whole line before forking, so that a syntax error runs nothing.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Two prompts after "command not found" | The child returned from a failed `exec` | `_exit(127)`; 126 if not executable |
| Output appears twice | The child flushed copied stdio buffers | Flush before `fork`; `_exit` in the child |
| Pipeline never ends | Some process, often the parent, holds a write end | Close every unused end at once |
| Long pipeline deadlocks | Waited after each spawn | Spawn all, then wait; status is the last command's |
| Parent and child both stuck | Parent waits while the child blocks on a full stdout pipe | Drain stdout and stderr together, then wait |
| `cd` does nothing | Ran in a child | Run it in the shell |
| Shell output goes to a file for good | A builtin's redirection was not undone | Save and restore descriptors |
| Child ignores Ctrl-C | Inherited SIG_IGN | Before `exec`, restore the dispositions that the shell itself started with; a blanket reset breaks `nohup` |
| Job group is wrong now and then | `setpgid` race | Call it in both parent and child |
| Shell stops itself | SIGTTOU on taking the terminal back | Ignore SIGTTOU, SIGTTIN and SIGTSTP in the shell |
| Terminal dead after a job | Not reclaimed on exit or stop | `tcsetpgrp` and restore termios on both |
| Stopped job vanishes | `waitpid` without WUNTRACED | Add it; keep the job in the table |
| `yes \| head` hangs or complains | Ignored SIGPIPE was inherited | Restore the default in children |
| Command injection from a wrapper | A string is passed to a shell | Pass an argument vector; no shell |

## Invariants

- The shell's open descriptors after a command equal those before it.
- The foreground group is the shell's own whenever it prompts.
- Every forked pid stays in the job table until it is reaped.
- `argv` ends in NULL and `argv[0]` exists.

## Prove it

- [ ] stdout, stderr and status compared with `dash -c` for a list of command lines
- [ ] Interactive cases run on a pty (`expect`), not a pipe
- [ ] `/proc/self/fd` compared before and after each command
- [ ] A child that writes more than 64 KB to both streams does not hang
- [ ] `strace -f -e trace=process,desc` read once for a three-stage pipeline

## Beyond shells

- A handle still held somewhere means that end-of-stream never comes. This is as true of channels and sockets.
- Fix a race by having both sides perform the same idempotent step.
- Reset inheritable state at each process boundary instead of hoping that it is clean.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
