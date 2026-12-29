---
name: Augmented-Reality
description: Use when building or fixing augmented reality, marker or image tracking, homography, camera calibration, pose estimation, or overlaying graphics on video (artırılmış gerçeklik, işaretçi takibi). Not for plain 3D rendering, VR menus or image classification.
---

# Augmented Reality

## Core model

Augmented reality is one question asked for each frame: **where is the camera relative to the real thing?** The answer is a pose, a rotation and a translation. Features give matches, matches give a homography or pose, and the pose draws the model. Some matches are always wrong, so vote. Some frames have no answer, so be ready to draw nothing.

## Build order

1. **Calibrate the camera.** Prove: reprojection error below about 1 pixel. Guessed numbers are only for a first look.
2. **Find features** on the reference image and on a frame. Prove: they sit on the marker.
3. **Match and filter.** Prove: drawn match lines agree with each other.
4. **Homography with RANSAC.** Prove: the outline hugs the marker as it moves.
5. **Pose.** Prove: three axes drawn on the marker stay put, "up" points out of it.
6. **Draw a small model,** far faces first or with a depth buffer. Prove: right size, right way round.
7. **Tracking and smoothing.** Prove: steady on a still scene, no visible lag in motion.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Model mirrored or behind the camera | Sign of the homography is free | Choose the sign that puts the marker in front |
| Model leans or stretches | Rotation columns not at right angles | Project to the nearest rotation (SVD); if its determinant is -1, flip the last column of U |
| Perspective wrong at the edges | Guessed focal length | Calibrate; scale the numbers when the resolution changes |
| Garbage outline though many matches | Inliers not counted | Need enough inliers, a convex outline and a sensible size |
| Crash on some frames | No homography came back | Check for none; skip the frame |
| Axes flip between two tilts | A small or distant flat marker has two poses that fit almost equally | Compute both (`solvePnPGeneric` with IPPE) and keep the one nearest the last pose, or use several markers |
| Trembling | Every frame estimated alone | Smooth the pose (slerp for rotation), not the matrix; or track between detections |
| Few matches | Plain, shiny or symmetric marker | Textured, matt, asymmetric marker |
| Matches are nonsense | Binary descriptors compared with L2 | Hamming distance |
| Model sits at a corner | Origins differ | Shift by half the marker size |
| Back faces drawn over front | Not sorted | Sort by depth |
| Upside down in the 3D engine | y and z point differently in vision and graphics | One conversion matrix, in one place |

### On a phone or headset

Use the platform's tracking (ARKit, ARCore, WebXR) rather than your own. Your work is then anchors, scale in metres, light, and what to show while tracking is lost. Attach objects to anchors, not to world coordinates, because the map is corrected as it grows. Check that camera permission refused has a clear path.

## Invariants

- The rotation satisfies `RᵀR = I` with determinant +1, and the marker is in front (`t_z > 0`).
- Corners projected with the pose land within a few pixels of those from the homography.
- Nothing is drawn below the confidence limit.

## Prove it

- [ ] Synthetic frame made with a known pose: error in degrees and in distance
- [ ] Pose variance on a still scene
- [ ] Half the marker covered: still tracked. Marker removed: the model disappears
- [ ] Motion blur, dim light, steep angle
- [ ] Time per frame on the real device

## Beyond augmented reality

- With noisy input, assume that some of it is false and let the rest vote.
- After estimating, move the result back to the nearest valid one.
- An answer needs a confidence, and a path for "I do not know".

Worked examples by language: [references/tutorials.md](references/tutorials.md).
