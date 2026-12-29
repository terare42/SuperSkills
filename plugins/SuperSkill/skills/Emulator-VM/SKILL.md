---
name: Emulator-VM
description: Use when building a bytecode VM, CPU or console emulator (CHIP-8, Game Boy, LC-3) or any opcode interpreter, or finding why a ROM or program diverges (emülatör, sanal makine, opcode). Not for managing VirtualBox or cloud VMs.
---

# Emulator VM

## Core model

An emulator is a state struct and a step function: fetch, decode, execute, count cycles. The truth is outside your code, in the hardware's behaviour, so **do not debug the symptom on screen; find the first instruction where your state differs from a trusted one.** Send every memory access through one read and one write function: side effects, tracing and breakpoints then live in one place.

## Build order

1. **State, memory, program load.** Prove: dump the bytes at the load address.
2. **Loop that aborts on an unknown opcode**, printing PC, bytes and mnemonic. Run a real program and implement in the order it stops.
3. **Arithmetic, flags, branches.** Prove: a count-to-ten program, and a CPU test ROM.
4. **Input and output.** Prove: Hello World.
5. **Display.** Prove: known glyphs draw correctly.
6. **Timers and frame pacing.** Emulated cycles drive the timers; only whole frames are paced to the wall clock. Prove: 60 timer ticks per emulated second, headless too, and one emulated second per real second when paced.
7. **Interrupts and video hardware.** Prove: a game reaches its title screen.

Count cycles from the first opcode. Adding them later means touching every one.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Jumps go wild on negative offsets | No sign extension | One tested `sign_extend(value, bits)` |
| Every branch is off by one | Relative to the wrong PC | Most machines use the already incremented PC |
| Skipped instruction after a jump | PC set, then also incremented | Each opcode owns its PC change |
| Branches misbehave far from the cause | One instruction did not update flags | Set flags in one helper; check with an opcode table |
| Program loads as garbage | Byte order | Swap on load, header included |
| Flag result wrong when the target is the flag register | Written in the wrong order | Compute, store the result, then the flag |
| Sprite writes out of bounds | No wrap or clip | Follow the machine's rule for each axis |
| Some games work, others do not | Machine variants differ | Make each quirk a setting |
| Game too fast or slow | Timers run as fast as the host loop | Count timers in emulated cycles; pace frames to the wall clock |
| Game loops forever at the start | Waits for a flag that an interrupt sets | Fix interrupt delivery, not the game |
| Key press never seen | Status register has no read side effect | Handle it in the read function |
| Register pairs wrong on one host | Union depends on endianness | Build pairs with shifts |
| Terminal broken after exit | Raw mode not restored | Restore on exit and on SIGINT |

Never patch around one game: such a hack hides the real fault from the next one.

### Bytecode VMs for a language

- Verify bytecode, or bounds-check it: jump targets, constant indexes, stack depth.
- Know the stack effect of each opcode, and assert the depth at every call boundary.
- Values on the VM stack are garbage-collector roots, half-built objects included.

## Invariants

- PC, SP and index registers are in range at each access.
- Dispatch covers every opcode, and unknown ones trap loudly.
- Register widths are exact and unsigned, with forced-zero bits kept zero.

## Prove it

- [ ] Public test ROMs pass (CHIP-8 Timendus suite, Game Boy blargg and mooneye)
- [ ] Trace log diffed against a trusted emulator, down to the first divergence
- [ ] Headless run with seeded randomness and recorded input gives the same frame hash
- [ ] Random bytes as a program never crash the host

## Beyond emulators

- A loud failure on each unhandled case writes your to-do list in the right order.
- First divergence from a reference beats reasoning back from the symptom, in ports and rewrites too.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
