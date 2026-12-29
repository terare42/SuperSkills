---
name: Systems-Tools
description: Use when building or debugging a debugger, system call, terminal emulator, pty wrapper, window manager, codec or other low-level Linux tool (hata ayıklayıcı, terminal emülatörü, ptrace, syscall). Not for kernels, shells or everyday command-line programs.
---

# Systems Tools

## Core model

These tools sit between a program and the kernel, and each has a protocol that others already follow: ptrace, the tty line discipline, X11, a bitstream format. **Read the protocol's own state machine first, then build the thinnest thing that passes bytes through unchanged, and only then interpret them.** Anything you patch or intercept must look untouched from outside.

## Build order

**Debugger:** run a child under ptrace; breakpoint by address (`0xCC`); registers and memory; step over a breakpoint; source lines from DWARF; step, next, finish; backtrace. Prove each against `gdb` on a `-O0 -g` build, both `-pie` and `-no-pie`.

**Terminal emulator:** open a pty; child calls `setsid`, takes the controlling terminal, dups the slave to 0, 1 and 2, then execs; forward keys; draw output; then escape sequences, UTF-8, wrap, resize. Prove: `ls`, then `vim` and `htop` draw correctly.

**System call:** boot your own build of the running kernel; add the table entry; add `SYSCALL_DEFINE`; call it by number. Prove: `strace` shows it, and a bad pointer gives EFAULT.

**Window manager:** run in a nested server (Xephyr); map and frame a window; focus, move, close. Prove: windows opened before the manager started are adopted, and it survives a client that dies mid-request.

**Codec:** header and bit reader; one frame of the simplest type; compare with a reference decoder (exact bytes, or within the format's tolerance for JPEG and MP3); then the other types.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Patching a breakpoint damages code | ptrace moves 8-byte words | Change the low byte only; restore it by reading the word again |
| Program crashes after a breakpoint | rip is one past the `int3` | Step it back, for breakpoint traps only, not single steps |
| Breakpoint fires for ever | Continued onto the patched byte | Disable, single-step, wait, enable, continue |
| Breakpoint address is nowhere | PIE: file offsets are not addresses | Add the load base from `/proc/pid/maps` |
| Peek seems to fail | -1 can be real data | Clear and check errno |
| Program ignores signals under the debugger | Signals not passed on | Forward every signal that is not yours |
| Ctrl-C dead in the terminal | Only printable keys forwarded | Send byte 0x03 to the pty; the line discipline makes the signal |
| No job control in the child shell | No controlling terminal | `setsid`, then TIOCSCTTY |
| EIO when reading the pty master | The child exited | Treat it as end-of-file |
| Garbage on screen at times | A sequence was split across two reads | A resumable parser state machine |
| Programs draw at the wrong size | Window size never set | TIOCSWINSZ at start and on resize |
| Kernel oops from a syscall | User pointer dereferenced | `copy_from_user` or `strncpy_from_user`; check the length |
| Decoder reads out of bounds | A size in the file was trusted | Check every length against the bytes left |

## Invariants

- A breakpoint is enabled exactly when its byte is `0xCC`, and memory shown to the user hides the patch.
- Splitting input at any offset gives the same final state.
- No input sequence makes the tool panic, and the cursor stays inside the grid.
- The host terminal, child and server are restored on every exit path.

## Prove it

- [ ] Compared with the reference tool (`gdb`, `xterm` with `vttest`, `ffmpeg`)
- [ ] Parser fuzzed, and replayed with random split points
- [ ] Child that exits, crashes or is killed is handled
- [ ] Kernel work done in QEMU, never first on the real machine

## Beyond these tools

- Stream boundaries are arbitrary. A parser that needs a whole message in one read is broken.
- Instrumentation that changes state must restore it, and hide it from readers.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
