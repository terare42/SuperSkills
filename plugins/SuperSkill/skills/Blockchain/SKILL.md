---
name: Blockchain
description: Use when building or reviewing a blockchain, ledger, wallet, proof of work, Merkle tree, UTXO model or signed transactions, or bugs like invalid signatures, balance drift, forks (blokzincir, cüzdan, işlem doğrulama). Not for trading advice or general cryptography.
---

# Blockchain

## Core model

A blockchain is a log that strangers may append to, so **validity is computed by everyone, from bytes, with the same result.** The state (balances, unspent outputs) is only a cache of replaying the log. Two things carry the security: one exact way to turn data into bytes, and checking everything again at every door.

## Build order

1. **Canonical bytes, block hash, fixed first block.** Prove: flipping any byte makes the chain invalid.
2. **Proof of work.** Prove: validation recomputes the hash and compares it with the target.
3. **Storage.** Prove: after a restart the tip is the same.
4. **Transactions on unspent outputs, plus the block reward.** Prove: balances after several sends; overspending is refused.
5. **Keys, addresses, signatures.** Prove: changing any output, or using another key, is refused.
6. **Unspent-output index and Merkle root.** Prove: the index equals a full rebuild.
7. **Difficulty and choice of chain by most work.** Prove: a short heavy chain beats a long light one.
8. **Peers and waiting pool.** Prove: a new node reaches the same tip; conflicting spends never both confirm.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Two transactions share an id | Fields joined without lengths | Length-prefix every field |
| A transaction's id changes after sending | ECDSA has a second valid signature for the same message | Leave signatures out of the id, or accept only the low `s` |
| Signatures fail once in a few hundred | Leading zero bytes dropped from `r`, `s`, `x`, `y` | Fixed 32-byte padding, or DER |
| Nodes disagree on a valid block | JSON key order, floats, local time | Canonical integers and bytes |
| Money from nothing | Negative amounts, overflow, or an output used twice in one transaction | Integers, range checks, a spent set per block |
| Wrong output spent | Id compared, index not | Match the pair |
| Long worthless fork wins | Longest chain chosen | Largest total of declared work, and check that the declared difficulty is the required one |
| Difficulty manipulated | Timestamps trusted | Bound them against the previous block and the clock |
| Peer data crashes the node | Used before its structure was checked | Shape, then hashes, then signatures, then state |
| Balance drifts | Index updated for a block that later failed, or crash in between | Validate all, apply in one transaction, store which block the index reflects |
| Pool keeps dead transactions | Not cleaned after a block or fork | Recheck the pool against the new state |
| Two trees, one root | Odd last hash duplicated | Refuse duplicates, or carry the odd hash up unpaired. Also tag leaf and inner hashes differently, so that an inner node cannot pose as a leaf |

### Contracts and wallets

- Update state before calling another contract, and assume it calls back.
- Bind a signature to its chain, contract and a number used once, or it can be replayed.
- Prices from one pool can be moved within a transaction.
- Use a reviewed library for curves, hashes and random numbers. Keys come from the system's secure source and never appear in logs.
- Work on a test network. Moving real funds is the user's own act.

## Invariants

- Inputs equal outputs plus fee, except in the reward transaction; total supply equals the reward schedule.
- Each output is spent at most once on a chain.
- After a fork is resolved, state equals replaying the winning chain from the start.

## Prove it

- [ ] Every field changed in turn, each refused
- [ ] Addresses, hashes and roots compared with published vectors
- [ ] Network split, both sides mined, joined again, states equal
- [ ] Killed between block write and index update
- [ ] Low difficulty and a fake clock in tests

## Beyond blockchains

- Any signed data (webhooks, tokens, licences) needs one canonical byte form. Sign and check the bytes, not a rebuilt object.
- A derived table should record which version of its source it reflects.
- Usually an append-only table with a hash of the previous row gives tamper evidence without a chain.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
