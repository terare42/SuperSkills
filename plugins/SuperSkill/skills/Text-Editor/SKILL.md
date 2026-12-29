---
name: Text-Editor
description: Use when building or fixing a text editor, terminal raw mode, cursor movement, scrolling, undo, syntax highlighting, full-screen TUI, or collaborative editing (metin editörü, terminal arayüzü). Not for one-shot command-line tools or web forms.
---

# Text Editor

## Core model

An editor is **a buffer, a view on it, and converters between them.** One position has several coordinates: byte, character, column on screen, row on screen. A tab, an emoji or a scrolled window makes them differ. Name each one and convert explicitly; nearly all cursor bugs are one coordinate used as another.

## Build order

1. **Raw mode with restore.** Prove: the terminal is normal after quit, after an error and after a crash.
2. **Decode keys, draw the frame.** Prove: arrows and a lone Escape are told apart; no flicker.
3. **View a file with scrolling.** Prove: tabs, very long lines, a tiny window, an empty file.
4. **Edit and save.** Prove: load then save gives the same bytes; quitting with changes warns.
5. **Undo.** Prove: undo everything gives the original; redo everything gives the final text.
6. **Search, then highlighting.** Prove: cancel puts back the cursor and the scroll position.
7. **Large files** (piece table or rope), only when measured to be needed.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Shell is broken after exit | Settings restored only on the normal path | Restore on exit, error, signal and panic |
| Output runs down like stairs | Output processing is off | Write `\r\n` |
| Ctrl-S freezes, Ctrl-C kills | Flow control and signals still on | Clear `IXON`, `ISIG`, `ICANON`, `ECHO`, `IEXTEN`, `ICRNL` |
| Escape key delayed or eaten | It also starts every arrow sequence | Short read timeout tells them apart |
| Flicker | Many small writes, full clear | One buffer, one write; clear line by line; hide the cursor |
| Screen scrolls by one | Newline after the last row | Leave it out |
| Cursor off after tabs or wide letters | Character index used as column | Convert with tab stops and cell widths |
| Crash moving down from a long line | Column not clamped | Clamp after each vertical move |
| Crash when the window is narrow | Unsigned subtraction below zero | Clamp to zero |
| Cuts a letter in half | Byte index inside a character | Move by grapheme |
| Comment colour wrong further down | Open-comment state not passed on | Redo the next row until its state stops changing |
| Each key counted twice on Windows | Press and release both arrive | Keep presses only |
| File lost when the disk is full | Truncated before writing | Resolve symlinks, write a temporary file beside the real one with the same mode, sync, rename |

### Editing together

Send operations, not whole texts. Give each a version, apply your own at once, and transform those still waiting against what the server sent first. Test that both orders end in the same text, with random pairs. Undo only your own changes. For a new product, a tested CRDT library is usually cheaper than writing transforms.

## Invariants

- `0 <= row <= rows` and `0 <= column <= length(row)` after every key.
- The cursor is always inside the window after scrolling.
- Colour data has the same length as the drawn row.
- Line endings and the final newline are kept as found.

## Prove it

- [ ] Random edits compared with a plain string
- [ ] Undo and redo over the same random run
- [ ] Buffer tested without a terminal; the program driven in a pseudo-terminal
- [ ] Killed during save, the old or the new file is whole
- [ ] Resize, 1-row window, non-terminal input

## Beyond editors

- Keep the stored form and the shown form apart, with named converters between them.
- Whatever global state you change (terminal, cursor, lock, working folder), restore it on every way out.
- Redo derived data only until it stops changing.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
