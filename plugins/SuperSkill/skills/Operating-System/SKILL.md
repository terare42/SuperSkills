---
name: Operating-System
description: Use when writing kernel or bare-metal code (boot, interrupts, paging, scheduling, system calls, drivers) or chasing a triple fault, page fault or hang below user space (çekirdek, kernel, işletim sistemi yazma). Not for shell scripts or ordinary use of OS APIs.
---

# Operating System

## Core model

A kernel is a set of entry points (boot, trap, interrupt, syscall) plus the state that must survive each entry. Most bugs are one of two kinds: state saved wrongly at an entry, or a protection that you believe is on and is not. There is no layer below to catch you, so **build the means of seeing (serial output, panic, trap handler) before anything that can fail.**

## Build order

1. **Boot, stack, serial output.** Prove: "Hello" on the QEMU serial port.
2. **printf, PANIC, linker map.** Prove: INT_MIN prints correctly, and an address resolves to a source line.
3. **Trap handler, installed early.** Prove: run an illegal instruction; the panic names the cause and the right line.
4. **x86 only: GDT, TSS, separate double-fault stack.** Prove: overflow the kernel stack, and the handler runs instead of a reboot loop.
5. **Timer and keyboard interrupts.** Prove: more than one tick arrives.
6. **Page allocator, then cooperative context switch.** Prove: two tasks interleave A and B. Cooperative first, because it is deterministic.
7. **Paging.** Unchanged output proves nothing. Prove: `info mem` in the QEMU monitor shows the mappings.
8. **User mode and syscalls.** Prove: a user write to a kernel address faults.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Endless reboot | Triple fault: a fault with no working handler | Handlers first; QEMU `-d int,cpu_reset -no-reboot` |
| Stack overflow reboots despite a double-fault handler | The frame is pushed on the dead stack | Own IST stack, store its top, reload CS and `ltr` |
| Exactly one tick | No end-of-interrupt | Acknowledge; both PICs for a secondary line |
| Double fault on enabling interrupts | PIC vectors overlap CPU exceptions | Remap to 32 and 40 first |
| Keyboard fires once | Scancode not read | Always read port 0x60 |
| Random hang in print | Interrupt handler wants a lock that the interrupted code holds | Mask interrupts around the locked section |
| Locals change at random after interrupts (x86-64) | The interrupt frame overwrote the red zone below `rsp` | Build the kernel with `-mno-red-zone` |
| Variables change after a trap | Save order differs from the struct, or a register is used before it is saved | One layout, asserted; restore sp last |
| Kernel dies on a bad user sp | Trap entry trusted the user stack | Swap to a kernel stack first (`sscratch`, TSS `esp0`), updated at every switch |
| Page fault right after enabling paging | An address where a page number belongs, or the running code is not mapped | Shift correctly; map the kernel in every table |
| Paging on, nothing translated | The mode bit is missing | Check with `info mem` |
| Old mapping still used | TLB not flushed | `sfence.vma` or `invlpg` after each change |
| Misaligned interrupt frame on x86 | Only some vectors push an error code | Push a dummy for the others, pop before `iret` |
| Syscall from ring 3 faults | Gate privilege is 0 | Gate DPL 3 |
| Allocator hands out kernel memory | The boot memory map does not reserve the image | Reserve it from linker symbols |

## Invariants

- Physical and virtual addresses are page aligned at `map_page`, else panic.
- Kernel mappings never carry the user bit, and page 0 stays unmapped.
- The trap frame struct matches the assembly offsets (static assert).
- A frame has one owner, and new frames are zeroed.
- No user-supplied pointer, length or stack value is used before it is checked.

## Prove it

- [ ] Tests boot in QEMU, report over serial and exit with a status
- [ ] A test that cannot continue (double fault) has its own binary
- [ ] Each protection is shown by a forbidden access that fails
- [ ] Each such test fails again when the fix is taken out
- [ ] `gdb` over `qemu -s -S` works before you need it

## Beyond kernels

- "It still works" is no evidence that a new protection is active. Show the forbidden thing failing.
- A lock shared with a callback or signal handler needs masking, or a path that does not block.
- At every privilege boundary, copy and validate the caller's data before using it.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
