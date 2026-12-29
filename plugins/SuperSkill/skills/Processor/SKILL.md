---
name: Processor
description: Use when writing Verilog, VHDL or other RTL for a CPU, pipeline or FPGA design, or when simulation and hardware disagree (işlemci tasarımı, RISC-V, FPGA). Not for software emulation of a CPU, which is Emulator-VM.
---

# Processor

## Core model

Hardware description is not a program: everything happens at once, and state changes only at the clock edge. A CPU is a state machine around a register file. **Decide for each value in which cycle it is valid**, and give each wait its own state. Assuming that data is ready is the classic error.

## Build order (RV32I)

1. **Blinky, clock divider, reset, testbench.** Prove: it counts in simulation and on the board.
2. **Instruction ROM and PC.** Prove: words appear in order.
3. **Decoder: class, registers, five immediates.** Prove: print the decoded form of known encodings.
4. **Register file, and a fetch, read, execute state machine.** Prove: an ADD sequence.
5. **ALU, branches, jumps.** Prove: a loop ends with the right count.
6. **Memory as its own module, with a wait state.** Prove: the same programs still pass.
7. **Loads, stores with byte masks, then memory-mapped I/O.** Prove: a byte-copy test, then text on a UART.
8. **Compiled C.** Prove: `riscv-tests` pass. Their stock start code uses CSRs, `mret` and an `ecall` trap; for a core without them, supply your own `riscv_test.h`.
9. **Pipeline or area work last**, with all earlier tests as the oracle.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Inferred latch | A combinational path leaves a signal unset | Defaults at the top of the block, plus `default:` |
| Simulation passes, hardware fails | Wrong assignment type, or a timing failure | `<=` in clocked blocks, `=` in combinational ones; read the timing report |
| Data one cycle old | Block RAM reads are synchronous | Add a wait state |
| State machine jumps back | State register too narrow for the new states | Size it from the number of states |
| ADDI subtracts at times | Bit 30 tested without checking the register form | Qualify it with the opcode; SRAI does use it |
| Branch or jump target wrong | B and J immediates are scattered with an implied zero bit | Test each immediate against an assembler |
| x0 holds a value | Writes not discarded | Gate the write enable |
| Wrong instruction fetched | PC is a byte address | Index words with `PC[31:2]` |
| Signed compare wrong | Verilog defaults to unsigned | `$signed`, or handle the sign bits |
| Byte store damages its neighbours | No lane mask | Replicate the data, mask the lanes |
| JALR wrong when rd equals rs1 | Link written before the target was read | Compute the target first; clear bit 0 |
| Pipeline returns stale values | Read-after-write hazard | Forward, but never from an instruction whose rd is x0, and stall one cycle on load-use |
| Garbage at random moments | Asynchronous input or clock crossing | Two-flop synchroniser; a FIFO for buses |

## Invariants

- Register 0 reads zero, and PC is aligned.
- At most one instruction class is decoded; an unknown opcode raises a flag.
- The state is always a legal one.
- The write mask is nonzero only in the store state, and selects are mutually exclusive.

Write them as assertions in the RTL.

## Prove it

- [ ] `verilator --lint-only -Wall` is clean, and the synthesis log shows no latches
- [ ] `riscv-tests` and `riscv-arch-test` pass
- [ ] Commit trace (pc, rd, value) matches Spike instruction by instruction
- [ ] Timing closes at the target clock, with the slack stated

## Beyond hardware

- Modelling latency as an explicit state beats assuming that data has arrived. The same goes for async UI and remote calls.
- Get a slow, observable version right, then optimise with its tests as the oracle.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
