---
name: 3D-Renderer
description: Use when building or fixing a renderer, ray tracer, rasteriser, raycaster, shaders, camera and matrices, z-buffer, shadow maps, textures or skeletal animation (3B çizim, ışın izleme, gölgelendirici). Not for game rules, physics simulation or voxel chunk management.
---

# 3D Renderer

## Core model

A renderer answers one question for each pixel: **what is visible here, and how much light comes from it?** A ray tracer loops over pixels and searches for objects; a rasteriser loops over triangles and searches for pixels. The mathematics is short. The bugs are in conventions: handedness, matrix order, which way y points, and whether a colour is linear or encoded. Write the conventions down before the first matrix.

## Build order

1. **Write an image that is not square,** with a different colour on each side. Prove: opens, not flipped or transposed.
2. **One shape in flat colour,** then its normals as colour. Prove: a smooth ramp.
3. **Visibility:** nearest hit in a ray tracer, z-buffer in a rasteriser. Prove: a concave model looks right from all sides.
4. **Camera and perspective,** with clipping before the divide. Prove: moving through an object does not explode.
5. **Light,** in linear colour, encoded at the end. Prove: a surface reflecting half the light under an even white sky is written as about 188 of 255, not 128.
6. **Textures.** Prove: a checkerboard on a tilted square has straight lines.
7. **Shadows, reflection, many samples.** Prove: same seed gives the same image.
8. **Speed:** an acceleration structure, then the GPU. Prove: same image as the slow path.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Speckles all over surfaces | Ray hits the surface it starts from | Smallest distance about 0.001, or offset along the normal |
| Stripes in mapped shadows | Limited depth resolution | Depth bias, scaled by slope |
| Black dots that spread | NaN from a zero-length vector | Check before normalising; assert no NaN |
| Everything too dark | Linear values written as sRGB | Encode once, at the end |
| Textures swim | Interpolated in screen space | Interpolate value/z and 1/z, then divide |
| Far objects show through near ones | No z-buffer, or camera-space z interpolated linearly on screen | Interpolate 1/z, or use the depth after the divide, which is already linear on screen; culling alone works only for convex shapes |
| Giant triangles near the camera | Points behind it were divided | Clip against the near plane first |
| Bright or dark seams between triangles | Shared edge drawn twice or never | Top-left rule |
| Curved walls in a raycaster | Real distance used | Use the distance perpendicular to the camera plane |
| Glass looks wrong | Index ratio not inverted on leaving | Record at the hit which side was struck |
| Inside out or invisible model | Winding or handedness differs | Draw normals; check one triangle by hand |
| Stack overflow | Bounces without limit | Depth limit |
| Skinned mesh collapses | Matrix order, or parent after child | `pose × inverse bind`; parents first; bind pose must give identity |
| Limbs twist the long way round | Quaternion signs differ | Negate one if the dot product is below zero, then slerp |

### When the screen is simply black

Go through the chain and output each stage as a colour: a constant, then position, normal, texture coordinate, depth, light. The first stage that looks wrong holds the bug. On the GPU, turn on the validation layer and read the shader log before anything else.

## Invariants

- Normals have length 1, and face the incoming ray at the hit.
- Barycentric weights sum to 1; skin weights too.
- Each pixel on a shared edge is covered exactly once.
- No NaN or infinity reaches the image.

## Prove it

- [ ] Reference images with a small tolerance and a fixed seed
- [ ] Two triangles as a square with adding colours: no pixel drawn 0 or 2 times
- [ ] Camera inside, behind and very near an object
- [ ] Zero-area triangle, empty scene, window resized to one pixel
- [ ] Two GPU vendors, if there are shaders

## Beyond rendering

- Show intermediate values as pictures. The eye finds a wrong pattern faster than a log does.
- Record a fact where it is known (which side was hit) instead of working it out again later.
- Build the reload and camera tools first; they pay back on every later change.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
