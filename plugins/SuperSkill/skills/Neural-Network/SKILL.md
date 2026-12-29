---
name: Neural-Network
description: Use when writing a neural network, backpropagation, autograd, convolution or an optimiser from scratch, or when a small network does not learn, overfits or gives NaN (sinir ağı, geri yayılım, derin öğrenme). Not for transformers and language models or for tabular machine learning.
---

# Neural Network

## Core model

A network is a function with many numbers in it, and training moves each number a little against its gradient. **The gradient is the only hard part, and it can be checked:** compare it with the slope measured by nudging the number. A network with a wrong gradient often still learns, only worse, so never skip that check.

## Build order

1. **One neuron forward.** Prove: weights 0 and 1, bias 4, input (2, 3), sigmoid gives 0.999.
2. **Loss and backward by hand.** Prove: matches the numeric gradient.
3. **Automatic backward:** record operations, walk them in reverse order. Prove: numeric check for each operation, and for a value used twice.
4. **XOR with one hidden layer.** Prove: solved; without the hidden layer it is not.
5. **Batches, softmax with cross-entropy, a good start for the weights.** Prove: first loss is about ln(number of classes).
6. **Overfit ten samples.** Prove: 100%.
7. **Real data with validation.** Prove: beats the most common class and a linear model.
8. **Momentum, Adam, dropout, batch norm, convolution,** one at a time. Prove: each matches a library or the numeric gradient. Keep it only if it helps over several seeds; helping alone does not show that it is right.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Trains to nonsense, no error | `(n,)` against `(n,1)` broadcasts to `(n,n)` | Assert shapes before the loss |
| Learns slowly, gradient check fails | Sigmoid slope given the wrong value | `a(1-a)` takes the output, not the input |
| Loss goes up | Sign, or rate too high | `w -= rate × grad`; try a tenth |
| Gradients grow each step | Not reset | Clear before each backward |
| Wrong when a value is used twice | Gradient overwritten | Add, do not assign |
| NaN | `log(0)` or `exp` overflow | Softmax and loss together, with the maximum subtracted |
| All hidden units equal | Weights start at the same value | Random start: Xavier for tanh, He for ReLU |
| Stuck at the most common class | Inputs not scaled, classes unbalanced | Centre and scale with training numbers; weight or resample |
| Dead ReLU units | Rate too high | Lower it, He start, leaky ReLU |
| Good in training, poor in use | Overfitting, or dropout and batch norm in the wrong mode | Validation, early stop, switch the mode |
| Validation too good | Copies of a sample on both sides | Split first, augment later |
| Mirrored pictures hurt | Label changes with the flip | Augment only where the label stays |

### It does not learn: in this order

Look at one batch as the network sees it, labels included. Check the first loss. Overfit ten samples. Check gradients. Try rates 10 times apart. Only then change the architecture.

## Invariants

- A gradient has the shape of its parameter.
- Softmax rows sum to 1, and the loss is finite.
- Test data never influences a choice.

## Prove it

- [ ] Central difference, `h = 1e-5`, 64-bit numbers, relative error below 1e-6, away from the corner of ReLU
- [ ] First loss and ten-sample overfit
- [ ] Same seed, same curve
- [ ] Several seeds before saying that one setting is better
- [ ] Against a library with the same weights

## Beyond networks

- Check clever code against slow, obvious code.
- Fix the random seed so that your change is the only difference.
- One good run proves little. Compare averages and their spread.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
