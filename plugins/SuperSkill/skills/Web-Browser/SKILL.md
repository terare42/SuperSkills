---
name: Web-Browser
description: Use when building an HTML or CSS parser, layout or rendering engine, or explaining why a page lays out, reflows, blocks or refuses a cross-origin call the way it does (tarayıcı motoru, sayfa kayıyor, CORS). Not for everyday styling or building a site.
---

# Web Browser

## Core model

A browser is a chain of phases, each turning one tree into the next: bytes → DOM → computed style → layout tree → display list → pixels. Each output can be printed and tested alone. Speed comes from redoing only what changed, and **redoing too little is a silent bug**, so invalidation must be tracked, not guessed.

## Build order

1. **URL and HTTP(S) fetch.** Prove: prints the body of an http and an https page.
2. **Text with real font metrics.** Prove: mixed sizes share a baseline, words do not overlap.
3. **HTML parser.** Prove: a page without `html`, `head` or `body` gets them in the tree dump.
4. **Layout and display list.** Prove: backgrounds lie under text; off-screen items are skipped.
5. **CSS parsing, cascade, inheritance.** Prove: a style attribute beats a sheet, and a more specific rule beats a later weaker one.
6. **Links, forms, script bindings.** Prove: `preventDefault` stops navigation.
7. **Cookies and same-origin policy.** Prove: a cross-origin read fails; a cross-site POST carries no `SameSite=Lax` cookie.
8. **Task queue, then incremental layout.** Prove: the result equals a from-scratch layout after every edit.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Parser hangs | A parse function did not advance | Assert progress in each loop |
| Void or attributed tags misread | Compared the whole tag text | Split off the name first |
| `<` inside a script breaks the page | One lexer state for everything | Separate states for scripts and comments |
| One bad rule drops the whole sheet | No recovery point | Skip a bad declaration to the next `;` or `}` outside strings and brackets (a `data:` URL holds `;`), a bad rule past its block |
| Geometry stale or zero | Read before computed | Width and position before children, height after |
| Text width slightly off | Summed letter widths | Measure whole runs; shaping changes widths |
| Slow layout | A font object per word | Cache by size, weight and style |
| Percent sizes compound wrongly | Resolved after children | Inherit, apply rules, resolve, then recurse |
| Animation loops within one frame | Frame callbacks run from the live list | Copy and clear the list first |
| Old page's timers touch the new page | Tasks outlive navigation | Discard the old context's tasks |

### Explaining a real page

- **Jank or slow interaction:** record a performance trace. Reading layout (`offsetHeight`) after writing style forces layout; batch reads, then writes.
- **Layout shift:** space was not reserved for something that loaded late.
- **Element in the wrong place:** find its containing block and formatting context before changing values.
- **CORS error:** the server must allow the read, and for a call a form could not make (JSON body, custom header, PUT) also answer the `OPTIONS` preflight without asking for a login. The policy stops scripts reading replies; it does not stop forms or navigation from sending, so it is not protection against CSRF.

## Invariants

- No phase reads a field that is marked dirty.
- Incremental output equals full output.
- `child.parent` is right after every change.
- An origin is scheme, host and port. Cookies do not follow it: they go by domain and path, and ignore the port.

## Prove it

- [ ] Text dumps of the DOM, layout tree and display list as test fixtures
- [ ] Computed styles and boxes compared with a real browser
- [ ] Malformed input from html5lib-tests
- [ ] Random edits, with incremental and full layout compared

## Beyond browsers

- Any cache needs its dependencies recorded where they are read.
- Parsers that forgive errors should have a strict mode for development, or they hide their own bugs.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
