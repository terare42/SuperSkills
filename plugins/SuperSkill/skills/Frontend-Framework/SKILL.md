---
name: Frontend-Framework
description: Use when building or debugging a UI framework, virtual DOM, reactivity, state store or scheduler, or hunting React, Vue or Redux bugs such as stale state, lost input focus, wrong list items, endless re-renders (önyüz, state güncellenmiyor). Not for styling or plain page markup.
---

# Frontend Framework

## Core model

A framework keeps the screen equal to a function of state. It does two jobs: **find out what changed, then apply the smallest set of DOM edits.** The more it knows about changes (signals, immutable updates), the less it recomputes and the more it asks of your data. Identity, not position, decides whether something was updated or replaced.

## Build order

1. **`createElement`** producing plain objects. Prove: the logged tree matches the JSX.
2. **Recursive mount.** Prove: nested DOM appears.
3. **Render split from commit.** Prove: no DOM call happens during render, counted with a fake DOM.
4. **Diff against the last tree:** update, place, delete. Prove: typing in an input survives a parent update.
5. **Function components, then hooks.** Prove: two states in one component stay independent.
6. **Keyed children.** Prove: swapping two of four items keeps the same DOM nodes.
7. **Batching scheduler.** Prove: two sets in one tick cause one render.
8. **Interruptible work.** Prove: input stays responsive while a large tree renders.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Typed text or focus jumps to another row | Index used as key | A stable id from the data |
| Old handler still fires | Listener added, old one not removed | Remove changed listeners before adding |
| State update lost or mixed | Hooks found by call order, called conditionally | Call them unconditionally at the top level |
| Counter stuck at an old value | Closure over old state | Updater form, `set(v => v + 1)`; list dependencies |
| Store changed, view did not | State mutated in place | Return a new object; freeze state in development |
| Everything re-renders | A new object or function per render | Select narrow values; memoise where measured |
| Endless update loop | An effect or watcher writes what it reads | Derive during render; cap iterations and throw |
| DOM read right after a set is old | The flush is asynchronous | Await the flush (`nextTick`) |
| Deleted nodes stay | They are not in the new tree | Keep a deletion list, apply it first, reset it each render |
| Crash on `null` or nested arrays | Children not normalised | Flatten; keep `null` and booleans as empty slots that render nothing, so unkeyed siblings keep their place and state |

### The keyed list algorithm

1. Map each new key to its index. Walk old children: a missing key unmounts, a found one is patched and its old index is recorded.
2. The longest increasing subsequence of recorded indices (not necessarily adjacent) stays put. Leave out new items, marked with a sentinel.
3. Walk the new list **from the end**, inserting new nodes and moving the rest before the node just handled, which is already in place.

Head and tail shortcuts are only an optimisation. Get the general path right first.

### Debugging an app on an existing framework

Ask in order: did the state change (log it in the store)? Did the component re-run? Did it get the new value, or a stale closure? Did the DOM change? Stop at the first "no"; the bug is there.

## Invariants

- Render writes nothing outside itself.
- After commit, the DOM equals a fresh mount of the same tree.
- A key that survives keeps its DOM node.
- A job is queued at most once, and parents run before children.
- A reducer returns the same reference when nothing changed.

## Prove it

- [ ] Random old and new keyed lists, patched DOM compared with a fresh mount
- [ ] Focus, selection and scroll kept across updates
- [ ] Unmount during update, update during render, unsubscribe during notify
- [ ] No listeners or subscriptions left after unmount
- [ ] Performance claims measured with a profiler, before and after

## Beyond front ends

- Diff first, then apply at once: the same shape as database migrations, infrastructure plans and file sync.
- Match records by identity in any reconciliation. Matching by position is wrong the first time something is inserted.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
