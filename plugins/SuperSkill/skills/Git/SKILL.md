---
name: Git
description: Use when building or debugging content-addressed storage, diff, merge, history or packfiles, or untangling a repository by its object model, such as lost commits, a bad rebase or a detached HEAD (kayıp commit, çakışma, birleştirme). Not for routine add, commit and push.
---

# Git

## Core model

Git is two things: an immutable store where **the name of an object is the hash of its exact bytes**, and a few mutable names (refs, HEAD, index) that point into it. "What happened" never changes; "where we are" is a pointer. So history edits create new objects and move a pointer, and almost nothing committed is lost at once.

## Build order

Check each step against real git.

1. **init.** Prove: `git status` accepts the directory.
2. **hash-object, cat-file.** Prove: the same hashes as git, read in both directions.
3. **Trees.** Prove: equal to `git write-tree`, and `git fsck` is clean.
4. **Commits, refs, log.** Prove: `git log` shows yours.
5. **Index, add, status.** Prove: `git ls-files --stage` agrees.
6. **Checkout, branches, tags.** Prove: bytes round-trip.
7. **Diff, then merge:** already up to date, fast-forward, three-way. Prove: the same tree as `git merge`.
8. **Packs and the wire protocol.** Prove: a real server answers `unpack ok`.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Hash differs from git | Hashed the content alone | Hash `"<type> <size>\0"` plus the content |
| Tree hash differs, same files | Wrong order | Sort by name bytes, directories compared as `name/` |
| Tree unreadable | Hex hash, or mode `040000` | 20 raw bytes; mode `40000` |
| Commit hash changes on rewrite | Header order or continuation lines lost | Keep both; a repeated `parent` is a list |
| Index rejected | Padding | 1 to 8 NULs, to a multiple of 8, never 0 |
| Executable bit lost | Mode fixed at 0644 | Keep 100755 |
| Commit on a detached HEAD disappears | Only a branch was updated | Write the new hash into HEAD |
| Merge brings back a deleted line | Wrong merge base | Best common ancestor; criss-cross history has several |
| False conflict | Compared only the two sides | A conflict needs ours, theirs and base all different |
| Uncommitted work destroyed | Checkout wrote before checking | Refuse if a dirty file differs between source and target |
| Push frames wrong | Length excludes itself | The 4 hex digits count themselves |

### Repairing a repository

1. Make a safety point: `git branch rescue`, or copy the folder. Uncommitted work exists nowhere else.
2. Look before moving: `git status`, `git reflog`, `git log --graph --all --oneline`.
3. A commit lost to a reset, rebase or deleted branch is in the reflog. Otherwise `git fsck --lost-found`.
4. Recover by pointing a new branch at it. Do not reset the current one.
5. Rewriting pushed history affects others. Ask first, then use `--force-with-lease`.

## Invariants

- Decoding and encoding an object gives the same bytes.
- Every referenced hash exists, and objects are written before the ref that names them.
- Refs change by temp file and rename.
- Trees and the index are sorted.

## Prove it

- [ ] The same command script run with git and with yours, author and dates fixed, hashes compared
- [ ] Names `foo`, `foo.c`, `foo/`, non-ASCII names, empty repository, negative timezone
- [ ] Three-way merge run over all small combinations of add, change and delete
- [ ] `git fsck --strict` after each test

## Beyond Git

- Content addressing gives deduplication, integrity and cache keys at no cost, but the byte form must be canonical.
- Keep immutable facts apart from the mutable pointer to the current one. Undo, audit and atomic deploys follow.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
