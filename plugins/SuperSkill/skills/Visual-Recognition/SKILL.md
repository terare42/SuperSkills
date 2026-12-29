---
name: Visual-Recognition
description: Use when building or fixing image recognition, face recognition, OCR, licence plates, traffic signs, object detection or image classification pipelines (görüntü tanıma, yüz tanıma, plaka okuma). Not for augmented reality overlays, document scanning crops or drawing graphics.
---

# Visual Recognition

## Core model

Recognition is a pipeline: **find, straighten, describe, decide.** The network is usually the strongest part and the steps around it the weakest. Take a pretrained model for the description, train only a thin layer on top, and spend your time on input quality, on the "none of these" answer and on honest measurement.

## Build order

1. **Look at the data.** Prove: counts per class, a page of random samples, wrong labels found.
2. **Split by person, scene or session,** not by picture. Prove: no near-copies on both sides.
3. **One preprocessing function** for training and use. Prove: same bytes out for the same picture.
4. **Baseline** with a pretrained model. Prove: beats the most common class; confusion matrix read.
5. **Find and align.** Prove: a montage where eyes or letters sit at the same place.
6. **Decide, with "unknown".** Prove: threshold chosen from a curve on validation pairs.
7. **Real conditions.** Prove: dark, blurred, turned, covered and far pictures measured apart.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Pretrained model does badly | Size, colour order, scaling or crop differs from its training | Copy its preprocessing exactly (OpenCV gives BGR) |
| Works in tests, fails live | Another code path prepares the picture | Share the function |
| A stranger gets a name | The classifier must choose someone | Distance threshold and "unknown" |
| Suspiciously high score | Same person or video on both sides | Split by group |
| Data shrinks quietly | Detector found nothing and skipped | Count in = used + skipped; look at the skipped |
| High accuracy, useless on rare classes | Unbalanced data | Recall per class; rebalance |
| Augmentation hurts | Mirrored digits, arrows or text | Only changes that keep the label |
| Names shifted by one | Label order not saved | Save the label map with the model |
| Phone pictures sideways | Orientation tag ignored | Apply EXIF rotation first |
| Many boxes for one object | No suppression | Non-maximum suppression per class |
| OCR mixes 0/O, 1/I | Characters read alone | Use the format of the plate or field as a rule |
| Small text unreadable | Shrunk before detection | Find first, then crop from the original |

### Choosing

| Need | Start with |
|---|---|
| Text in pictures | A ready OCR engine, plus clean-up and format rules |
| Is this the same person? | Face embeddings and a distance |
| Which of these classes? | Pretrained classifier, new last layer |
| Where are the objects? | Pretrained detector, fine-tuned |
| Fixed camera, fixed shapes | Threshold and contours, without a network |

Faces are personal data. Ask what consent and storage rules apply, keep embeddings rather than pictures where possible, and never let one match alone decide something serious about a person.

## Invariants

- Training and use share one preprocessing function.
- Every picture in is counted as used or skipped, with a reason.
- Model, label map, threshold and preprocessing version are saved together.

## Prove it

- [ ] Confusion matrix and recall per class on a grouped split
- [ ] The worst mistakes looked at one by one
- [ ] Pictures that hold no target at all
- [ ] False accept and false reject rates at the chosen threshold
- [ ] Human score on the same pictures, for scale

## Beyond vision

- Log and count everything that is dropped.
- Reuse the strong general part and train the thin special part.
- A decision without "none of these" is wrong for every unexpected input.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
