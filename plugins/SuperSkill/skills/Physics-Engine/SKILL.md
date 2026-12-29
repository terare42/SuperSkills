---
name: Physics-Engine
description: Use when building or fixing a physics engine or simulation, rigid bodies, integration, collision detection, constraints, joints, stacking, friction, or when objects jitter, sink, explode or tunnel (fizik motoru, çarpışma simülasyonu). Not for plain game movement or drawing.
---

# Physics Engine

## Core model

Each step: **apply forces to velocities, find contacts, correct velocities until contacts are satisfied, then move.** Correct velocities, not positions. The solver improves one contact at a time and goes round several times; it never reaches the exact answer, so tolerances are part of the design.

## Build order

1. **Particles with semi-implicit Euler** (velocity first, then position). Prove: free fall is close to the formula; an orbit does not gain energy.
2. **Fixed step.** Prove: identical runs at any frame rate.
3. **Rotation:** torque and inertia. Prove: a push off centre spins, a push at the centre does not.
4. **Narrow phase:** circles, then boxes by separating axes. Prove: draw contact points and normals.
5. **Normal impulses, repeated.** Prove: a box rests on the floor.
6. **Position bias and slop, friction, bounce.** Prove: a box on a slope stays or slides at the right angle.
7. **Contacts kept between steps, warm starting.** Prove: ten boxes stand for a minute.
8. **Broad phase.** Prove: every truly overlapping pair is in its list.
9. **GJK/EPA, joints, continuous collision,** if needed.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Energy grows, orbits spiral out | Position moved with the old velocity | Velocity first |
| Bodies sink slowly | Only velocity is corrected | Add bias `beta/dt × depth`; start beta small (about 0.1 to 0.2) |
| Trembling at rest | Tiny depth corrected every step | Allow a small slop |
| Ball never stops bouncing | Bounce applied at tiny speeds | No bounce below a speed limit |
| Stacks weak or sticky | Each correction clamped alone | Clamp the accumulated impulse, apply the difference |
| Stack falls after a while | Solver starts from zero each step | Warm start from the matching old contact |
| Warm start makes it worse | Old contacts matched wrongly, or stale depth | Match by feature id; compute depth again each step |
| Friction pulls things along | Limit not tied to the normal impulse | Limit `mu ×` accumulated normal impulse |
| Fast bodies pass through | Checked only at step ends | Smaller steps or time of impact |
| Spin behaves oddly | Inertia not rotated to the world | `R × I⁻¹ × Rᵀ` after each turn |
| Shapes shear over time | Rotation drifts | Normalise the quaternion |
| GJK or EPA never ends | Exact comparisons | Stop on small progress; cap the iterations |
| Ghost contact in a hollow | Convex hull of a concave shape | Split it into convex parts |
| Everything explodes at once | Bodies start overlapping, or huge mass ratio | Limit the correction speed; keep ratios below about 10 to 1 |

### Looking for the cause

Freeze on the step before it goes wrong and draw contact points, normals and depths. A wrong normal looks like a solver bug and is ten times more common. Then turn features off one at a time: warm start, friction, bounce, bias.

## Invariants

- The accumulated normal impulse is never negative.
- Impulses on a pair are equal and opposite: momentum stays the same without outside forces.
- Static bodies have inverse mass and inverse inertia 0, and never move.
- Units are fixed (metres, kilograms, seconds) and no value is NaN.

## Prove it

- [ ] Equal masses meeting head on swap speeds when restitution is 1
- [ ] Pendulum energy stays within bounds for ten minutes
- [ ] Ten boxes for a minute, with a limit on drift
- [ ] Random boxes: GJK agrees with separating axes, also when just touching
- [ ] Broad phase against all pairs on random scenes
- [ ] Same start gives the same end, bit for bit, on one machine

## Beyond physics

- Many small local corrections reach a global answer, but contradictory rules never settle. Detect that and stop.
- Start from the last solution, and throw it away when its inputs changed.
- A small dead zone stops anything with feedback from trembling: thermostats, autoscalers, layouts.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
