---
name: Network-Stack
description: Use when implementing or debugging Ethernet, ARP, IP, ICMP, UDP, TCP, tunnels, VPNs or raw sockets, or explaining what the network does below HTTP, such as resets, retransmits, MTU stalls (ağ yığını, paket kaybı, soket). Not for HTTP handling or REST clients.
---

# Network Stack

## Core model

Each layer is a header plus a payload, and trusts nothing it has not checked. Everything up to IP is stateless: parse, verify, act or drop. TCP is the hard part: **two peers each keep a window over a numbered byte stream, and every rule exists to agree on `snd_una`, `snd_nxt` and `rcv_nxt` while packets are lost, repeated and reordered.**

## Build order

1. **A TAP device,** with an address on the host side. Prove: your reader prints the host's ARP requests.
2. **Ethernet and ARP.** Prove: `ip neigh` shows your MAC.
3. **IPv4 and ICMP echo.** Prove: `ping` has no loss, and Wireshark finds no bad checksum.
4. **TCP active open.** Prove: the handshake with `nc -l` completes; a closed port gives "refused".
5. **Data, ACK, FIN.** Prove: an HTTP body fetched through the stack equals the one from system curl.
6. **Retransmission and timers.** Prove: a download and an upload both complete with 10% loss in each direction.
7. **Socket interface.** Prove: an unmodified program runs over it.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Replies ignored | Multi-byte fields not in network order | Convert on receive and send; MAC addresses are byte arrays, never swapped |
| Checksum wrong on some packets | Odd length, or pseudo-header left out | Pad one zero byte for the sum; seed with the pseudo-header; fold carries |
| Off by one ACK, close hangs | SYN and FIN not counted | Each consumes one sequence number |
| Works, then breaks after 4 GB or at random | Sequence numbers compared with `<` | `(int32_t)(a - b) < 0` |
| Stream cut short | FIN handled out of order | Act on it only when its number equals `rcv_nxt` |
| Endless loop in options | Not advanced by the length byte | Kind 0 ends, kind 1 is one byte, reject length < 2 |
| Connection resets at random | Segment checks in the wrong order | Window first, then RST, SYN, ACK, data, FIN |
| Transfer never ends after loss | Timer not restarted, or no backoff | One RTO timer while data is unacknowledged; double it; give up at a limit |
| Ping works, large transfers stall | Tunnel overhead exceeds the MTU | Lower the inner MTU or clamp MSS; do not block ICMP "too big" |
| Crash after a lost ACK | A queued buffer freed by the input path | One owner per buffer |

### Using sockets from an application

- `send` may take fewer bytes than given; loop.
- `recv` returning 0 means the peer closed. A negative value is an error.
- TCP keeps no message boundaries. Prefix a length and buffer.
- "Address already in use" after restart needs `SO_REUSEADDR` on Unix. On Windows it lets two programs take the same port; use `SO_EXCLUSIVEADDRUSE` there.
- Serialise field by field. Raw structs carry padding and byte order.

### Diagnosing a live connection

Capture on both ends before guessing. SYN with no answer is a filter or route. SYN then RST is no listener. Data resent with no ACK is loss or an MTU problem. A zero window means the receiver's program is not reading.

## Invariants

- `snd_una <= snd_nxt`, modulo 2^32. `rcv_nxt` only moves forward.
- Bytes given to the application are contiguous.
- Lengths are checked against the real frame before any field is indexed.
- A received header with its checksum sums to zero after complement.

## Prove it

- [ ] The kernel is the peer, and captures are compared
- [ ] `tc qdisc add dev tap0 root netem loss 10% delay 10ms reorder 25%`; this hits only host-to-stack packets, so also drop 10% of frames in your own TAP write
- [ ] A table test of every (state, flag) pair
- [ ] Sequence numbers starting just below 2^32
- [ ] Truncated and lying lengths fed to every parser

## Beyond networking

- Check a state machine's inputs in one fixed, written order.
- A timeout needs a backoff, a cap and a final error the caller can see.
- Partial progress is normal; treating it as an error, or as success, are both bugs.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
