---
name: Applied-ML
description: Use when building or fixing a recommender, spam filter, spell checker, text or tabular classifier, decision tree, time series forecast, GAN or document scanner (makine öğrenmesi, öneri sistemi, tahmin). Not for language models, networks from scratch or image recognition.
---

# Applied ML

## Core model

In applied machine learning the model is rarely the problem. **The question is whether the score is true.** Most impressive results come from a leak, an easy split or a missing baseline. Begin with the dumbest method that could work, measure it honestly, and make every later step beat it.

## Build order

1. **State the decision** that the output serves, and what each kind of mistake costs. Prove: a metric that follows from it.
2. **Split** as the thing will be used: by time for forecasts, by user or group where they repeat. Prove: no user or group on both sides; for forecasts, every training date is before every test date.
3. **Dumb baseline:** most popular, most common class, last value. Prove: its score is written down.
4. **Simple model** (counts, linear, one tree), with all fitting inside the training part. Prove: beats the baseline by more than the spread.
5. **Look at the mistakes,** then improve the data. Prove: the change helps on validation.
6. **Serve it:** compute ahead and look up. Prove: same output offline and online.
7. **Watch it:** input drift, score over time, a way back.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Score too good | Scaler, words or target seen before the split | Fit on training rows only; use one pipeline |
| Price forecast hugs the line | It repeats the last value | Compare with "same as yesterday"; predict the change |
| Forecast fails when live | Features use later data | Change the row's own target and everything after the moment of prediction: its features must stay the same (a rolling mean needs a shift by one) |
| 99% accuracy, catches nothing | Rare class | Precision, recall, and a chosen threshold |
| 10-vote film beats the classic | Plain average | Pull toward the mean by number of votes |
| Item recommends itself, or twice | Self and duplicates kept | Drop self, remove duplicates by id |
| Memory runs out on similarities | All pairs stored | Best k per item, in blocks |
| New users get nothing | Cold start | Fall back to popular or content-based |
| Tree building never ends | Split with an empty side | Make a leaf; limit the depth |
| Tree loves the id column | Many values look informative | Drop ids; gain ratio |
| Unknown category crashes live | Mapping made on training data only | An "unknown" slot |
| Better on one seed only | Noise | Several folds or seeds, report the spread |

### Notes by task

- **Spell checker:** candidates one or two edits away, ranked by word frequency times error likelihood. Keep names and code words as they are. Test on real typing mistakes.
- **Spam or text class:** word counts with naive Bayes or a linear model is a strong start. Smooth zero counts and add logarithms. A lost real message costs more than one spam let through.
- **Recommender:** weighted popularity, then content similarity, then behaviour. Judge with a split in time and precision at k, then with a live test.
- **Document scanner:** find edges on a small copy, take the largest outline with four corners, put them in a fixed order (top left, then clockwise), scale them back and warp the original. If there are no four corners, use the whole picture or ask.
- **GAN:** start with 2-D points. Detach the generator's output in the discriminator step. Look at a fixed set of samples, since the losses do not show quality.

## Invariants

- The test set is used once, at the end.
- Anything learned from data (scaler, vocabulary, category map) is saved with the model.
- No feature uses anything unknown when the prediction is made, the row's own target included.

## Prove it

- [ ] Baseline, model and spread in one table
- [ ] Shuffled labels bring the score down to chance
- [ ] Twenty mistakes read by eye
- [ ] Empty input, unknown category, missing values
- [ ] Offline and online outputs equal for the same rows

## Beyond machine learning

- Before believing a number, ask what a trivial method would score.
- "Nothing found" is a normal result and needs its own path.
- Compute ahead and serve by lookup, when the answers change slower than the questions.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
