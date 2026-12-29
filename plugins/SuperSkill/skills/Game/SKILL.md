---
name: Game
description: Use when building or fixing a game, game loop, entities, collision, levels, scoring, field of view, enemies or game input in 2D or 3D, with or without an engine (oyun yapımı, oyun döngüsü, çarpışma). Not for a physics engine itself, renderers, voxel worlds or gamified web pages.
---

# Game

## Core model

A game is **a state, a fixed step that advances it, and a drawing of it.** Keep the three apart. If the rules can run without a window, they can be tested, replayed, saved and sent over a network. If they cannot, every bug has to be found by playing.

## Build order

1. **Window, loop, quit.** Prove: closes cleanly; the processor is not at 100%.
2. **Fixed step with separate drawing.** Prove: same distance travelled at 30, 60 and 500 frames per second.
3. **Input as state that the step reads.** Prove: both arrows held means standing still; a quick tap is not lost.
4. **One thing moves inside bounds.**
5. **Find collisions, then resolve them.** Prove: nothing overlaps at the end of a step.
6. **The whole small game:** start, play, lose, restart. Prove: a script reaches each state, and restart leaves nothing behind.
7. **Content, sound, feel,** once it is fun with plain boxes.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Faster on faster machines | Movement per frame | Fixed step; keep the leftover time |
| Freezes after a pause or slow frame | Catching up without limit | Cap the steps per frame and drop the time beyond the cap, or the game runs in fast-forward afterwards |
| Jerky though fast | Draws only whole steps | Interpolate between the last two states |
| Bullet passes through a wall | Moved further than the wall is thick | Swept test or smaller steps |
| Ball sticks to the paddle | Speed negated each frame while inside | Set the direction (`-abs(v)`), and push it out |
| Ball reverses twice on two bricks | Both contacts handled | Resolve the deepest, then test again |
| Diagonal movement is faster | Two axes added | Scale the direction to length 1 only when it is longer: zero input stays zero, a half-tilted stick stays slow |
| Some enemies skipped when one dies | Removed while looping | Mark, remove after; or do not advance after swap-remove |
| Pressing feels slow | Acts on key release | Act on press |
| Full row left after a double clear | Moved on after shifting | Check the same row again; clear the top row |
| Rotation goes out of the board | Committed before testing | Test the new state, then commit |
| Enemies visible in the fog | One draw call not checked | Gate every draw on `visible`; keep `explored` apart |
| Shot or sound silently missing | Fixed pool full | Count it, or replace the oldest |
| Works in the first round only | Old state survives restart | Build the state anew |

### Feel

Rules make it correct, and small things make it good. Allow a jump just after leaving an edge, and remember a press just before landing. Add a short pause, a sound and a small shake on a hit. Put these numbers in one file so they can be tuned while the game runs.

## Invariants

- The rules never read the frame time, the clock or an unseeded random source.
- Every state in the game can be entered and left.
- After a collision is resolved, nothing overlaps by more than a tiny tolerance.

## Prove it

- [ ] Headless run with recorded inputs and a seed gives the same final state twice
- [ ] Same result at different frame rates
- [ ] A very fast object against a thin wall
- [ ] Rule tables: corners, first and last row, two at once
- [ ] Window loses focus, is resized, pad unplugged
- [ ] Played by you, or in a screenshot, before saying it works

## Beyond games

- "Rules without input or output" is the same idea as a testable core in any application.
- Test the new state, then commit it. It works for a rotation, a form and a bank transfer.
- Producer and consumer at different speeds need a fixed step and a limit on catching up.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
