---
name: Voxel-Engine
description: Use when building or fixing a voxel or block world, Minecraft-like game, chunks, chunk meshing, greedy meshing, terrain generation or chunk streaming (voksel, blok dünyası). Not for ordinary 3D models, general rendering or 2D tile games.
---

# Voxel Engine

## Core model

A voxel world is a very large array that is never drawn directly. **The array is the truth and the mesh is a cache of it, one per chunk.** Speed comes from emitting only faces that touch air. Most bugs are at chunk borders, where the cache of one chunk depends on the data of another.

## Build order

1. **One cube with right normals.** Prove: six faces, none inside out.
2. **Coordinates:** world to chunk and local, and back. Prove: round trip for negative numbers too.
3. **One chunk, one mesh, only visible faces.** Prove: 1 block gives 6 faces, 2 neighbours give 10, a full 16³ chunk gives 1536.
4. **Neighbouring chunks.** Prove: the same face counts across a border.
5. **Terrain from world coordinates and a seed.** Prove: no cliffs at borders; same world whatever order chunks load in.
6. **Editing blocks.** Prove: after random edits the mesh equals one built from scratch.
7. **Streaming** with a budget per frame. Prove: flying fast gives no stutter and no holes that stay.
8. **Frustum culling, greedy meshing, light, saving.** Measure each one.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| World broken at x < 0 | Division rounds toward zero | Floor division and positive remainder |
| Hole after editing a border block | Only its own chunk rebuilt | Rebuild the touching neighbour too |
| Walls between chunks, or gaps | Missing neighbour treated as fixed | Choose a rule, and mesh again when the neighbour loads |
| Cliffs at chunk edges | Noise from local coordinates | World coordinates |
| Trees cut at borders | Written into chunks not yet made | Generate in stages, after the neighbours exist |
| Few frames per second | One draw per block | One mesh per chunk |
| Stutter while moving | Loading and meshing without limit | Budget per frame, or worker threads |
| Some chunks never appear | Over-budget work thrown away | Queue that keeps what was not done |
| Old mesh replaces a newer edit | Worker finished late | Version number per chunk; drop old results |
| World scrambled | Index order differs between modules | One index function for all |
| Textures stretched | Faces merged with an atlas | Texture array, or repeat inside the shader |
| Merged faces lose shading | Merged across different light | Merge only when type, light and shading are equal |
| Falls through the floor | One point tested per tick | Move axis by axis, at most one block per step |
| Memory runs out | Objects per block | One or two bytes per block; palette for each chunk; share empty chunks |

## Invariants

- A face exists if and only if its block is not air and the neighbour is see-through and of another type, borders included. So water has a surface, and two glass blocks have no wall between them.
- When the queue is empty, each mesh equals a fresh one.
- Empty chunks have no mesh and no draw call.
- Generation depends only on seed and coordinates.

## Prove it

- [ ] Face counts for 1, 2 and full chunk, also across a border
- [ ] Random edits compared with a full rebuild
- [ ] Fast projectile against a wall one block thick, all six directions
- [ ] Load, unload and load again gives the same chunk, edits included
- [ ] Counters on screen: loaded, meshed, drawn, milliseconds per rebuild

## Beyond voxels

- A cache split into parts must be invalidated across the borders between them.
- Batch size trades steady cost against the cost of a change. Measure both.
- A budgeted queue may delay work, never lose it.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
