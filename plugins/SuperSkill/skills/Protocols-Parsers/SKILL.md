---
name: Protocols-Parsers
description: Use when parsing, encoding or decoding a file format, binary layout or wire protocol, such as JSON, INI, CSV, DNS, RESP, MQTT, or fixing a parser that hangs, truncates, or breaks on odd input (ayrıştırıcı, format çözme). Not for programming language syntax or HTTP servers.
---

# Protocols Parsers

## Core model

A format is a set of **boundaries**: where one item ends and the next starts. There are three ways to mark them, and each has its own bug: a delimiter (which can appear in the data), a length (which can lie), or a fixed size (which has byte order and padding). A decoder answers one of three things: *value and bytes used*, *need more*, or *invalid*. Mixing up the last two is the classic failure.

If a mature library exists and the user did not ask to build one, use the library. Write a parser when the format is small, odd or undocumented.

## Build order

1. **Collect real samples** and read a hexdump next to the specification. Prove: you can label every byte of one sample.
2. **Encoder and decoder for the simplest item.** Prove: `decode(encode(v)) == v`, and used bytes equal the encoded length.
3. **Nested and variable parts,** passing an offset instead of slicing. Prove: a 10 MB input takes linear time.
4. **Incremental input.** Prove: the result is the same when split at every byte.
5. **Errors that give position and expectation.** Prove: each malformed sample names the right offset.
6. **Limits** on size, depth and count. Prove: a few bytes cannot ask for gigabytes.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Data cut at a newline inside a value | Searched for the delimiter although a length was given | Read exactly N bytes, then require the delimiter |
| Works in tests, fails on the network | One read treated as one message | Buffer; return "need more" |
| Null, empty and `-1` confused | One sentinel for all | A separate null type |
| Lines vanish without a word | Malformed input skipped | Report line and reason, or a strict mode |
| Values with `=` or `,` broken | Split on every delimiter | Split on the first; honour quotes |
| Last section missing | Stored only when the next one starts | Flush at the end of input |
| All sections share values | One object reused | A new one per section |
| Parser hangs | A pointer loop, or no progress | Cap jumps; assert the offset moves |
| Text garbled | Bytes decoded piece by piece or guessed | Join bytes first; one declared encoding; strip a BOM |
| Large ids change | Parsed into a float | Integers or strings above 2^53 |
| Numbers wrong on one computer | Locale-dependent parsing | A fixed locale |
| Struct fields shifted | Compiler padding or byte order | Read field by field |

### Format facts worth having

- **DNS names:** length-prefixed labels ending in 0. A length byte with its top two bits set is a 14-bit pointer from the packet start. After the first pointer, continue two bytes past it. Skip unknown records by their length. If the reply is truncated (TC), ask again over TCP.
- **MQTT remaining length:** 7 bits per byte, top bit means more, at most 4 bytes, and it does not count itself.
- **RESP:** arrays have no terminator of their own. `$-1` and `*-1` are null.
- **JSON:** decide on duplicate keys, depth, big numbers and lone surrogates; parsers differ, and differences become security holes.
- **CSV:** quoted fields contain newlines, so never split into lines first.

### Working out an unknown format

Compare two files that differ in one known thing. Look for magic bytes, a count that matches, offsets that point inside the file, and a trailing checksum. Write each guess as an assertion and run it over all samples.

## Invariants

- Every loop iteration uses at least one byte or stops.
- No read passes the input or the declared end of its container.
- Unknown types can be skipped or are an error, never misread.

## Prove it

- [ ] Round trip on generated values, with empty, null, largest and binary
- [ ] Split at every byte offset; truncated at every length
- [ ] Varint limits: 127, 128, 16383, 16384
- [ ] Fuzzed for a minute with no crash, hang or memory jump
- [ ] Compared with a reference program (`dig`, `redis-cli`, JSONTestSuite)

## Beyond formats

- Parse once at the edge into a type that cannot hold invalid data. Code inside then needs no checks.
- When you design a format: a version field, length prefixes, a defined byte order, and room to skip unknown fields.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
