---
name: BitTorrent-Client
description: Use when building or debugging a torrent client, tracker or peer-to-peer or chunked download, such as bencode, info hash mismatch, no peers, stalled pieces, resumable parallel downloads (torrent istemcisi, parçalı indirme). Not for a plain single-file download.
---

# BitTorrent Client

## Core model

The file is cut into pieces with known hashes, so it can be fetched from anyone and trusted from no one. **The client is a scheduler:** each block is missing, asked for with a deadline, or received; each piece counts only after its hash matches. Stalls come from blocks that sit in "asked for" for ever.

## Build order

1. **Bencode over bytes.** Prove: a real `.torrent` decodes and encodes to the same bytes.
2. **Info hash.** Prove: it equals the one another client shows.
3. **Tracker,** HTTP then UDP. Prove: a non-empty peer list.
4. **Handshake.** Prove: the peer returns the same info hash.
5. **Messages, one piece.** Prove: its SHA-1 matches (v2 torrents use SHA-256 trees instead).
6. **Many peers, a work queue, files on disk.** Prove: the whole file's hash matches.
7. **Resume and seeding.** Prove: a restart rechecks and fetches only what is missing; a second client can download from yours.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Tracker says unknown torrent | Hash of a rebuilt dictionary, or bytes treated as text | Hash the original slice of bytes; percent-encode the raw 20 bytes |
| UDP tracker silent | Packet dropped, or a field at the wrong offset | Check total length (16 and 98 bytes); retry after 15·2^n seconds; match the transaction id |
| Garbage after a while | One read taken as one message | Length-prefixed buffer; length 0 is keep-alive |
| Peer sends nothing | Asked while choked | Send "interested", wait for "unchoke" |
| Peer closes at once | Block larger than 16 KiB | Ask for 16384 bytes |
| Slow with good peers | One request at a time | Keep several in flight per peer |
| Stuck at 99% | Last requests lost, or the last piece is shorter | Deadlines and re-queue; compute the last sizes; ask several peers at the end |
| Wrong pieces assumed available | Bit order | Highest bit of the first byte is piece 0; also handle "have" |
| Files damaged at borders | A piece spans two files | Loop over every overlapping file |
| Files written elsewhere | Path from the torrent trusted | Refuse absolute paths and `..` |
| Spins at full CPU | Piece re-queued though no peer has it | Wait for a peer that has it |

### Message ids

0 choke, 1 unchoke, 2 interested, 3 not interested, 4 have, 5 bitfield, 6 request, 7 piece, 8 cancel. Frame: `u32` length, `u8` id, payload, big endian. Handshake: 68 bytes, no length prefix.

## Invariants

- Nothing is written, announced or counted before its hash matches.
- Every requested block is received, expired or back in the queue.
- Lengths from peers are limited before memory is reserved.
- Requests from peers are checked against the piece's real range.

## Prove it

- [ ] A local swarm: tracker, a known client as seed, SHA-256 of the result
- [ ] A fake peer that splits bytes, lies about length, sends bad data, chokes mid-piece, goes silent
- [ ] Killed in the middle, then resumed
- [ ] Single-file and multi-file torrents, and a size that is an exact multiple of the piece size
- [ ] Legal test data, such as a Linux image

## Beyond torrents

- Resumable parallel HTTP downloads have the same shape: ranges, a deadline per range, a check at the end. Also check that the file's `ETag` did not change between parts.
- Anything assigned to a worker needs a deadline and a way back to the queue.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
