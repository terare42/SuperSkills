---
name: AI-Model
description: Use when building, training or fixing a language model, transformer, attention, tokenizer, fine-tuning, LoRA, diffusion model, text generation, answers over documents (RAG), or an LLM agent loop with tools and evals (yapay zekâ modeli, dil modeli, ajan). Not for small networks from scratch or classic machine learning.
---

# AI Model

## Core model

A language model turns tokens into scores for the next token, and training compares them with the text shifted by one. **Broken models still train.** The loss falls, the output is only a bit worse, and nothing raises an error. So each part needs a check with a known answer before any long run.

## Build order

1. **Tokeniser and batches.** Prove: decode(encode(x)) = x; targets are inputs shifted by one; split into train and validation before cutting windows.
2. **Causal attention.** Prove: changing a later token leaves earlier outputs the same.
3. **Blocks and output head.** Prove: first loss is about ln(vocabulary size), 10.8 for 50,257.
4. **Overfit one batch.** Prove: loss goes near zero. If not, stop here and fix.
5. **Train,** with a validation loss averaged over many batches. Prove: resuming from a checkpoint continues the same curve.
6. **Load known weights.** Prove: scores match a reference implementation within about 1e-4.
7. **Generate:** temperature, top-k, stop token. Prove: cached generation gives the same scores as uncached.
8. **Fine-tune or align.** Prove: better than the base model on a held-out task.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Loss is far too good | Future tokens visible, or validation text in training | Causality test; split by document |
| Attention is weak | Mask after softmax, or scaled by the wrong size | `-inf` before softmax; divide by √(head size) |
| Loss does not fall | Softmax applied twice | Give raw scores to the loss |
| Loss becomes NaN | Rate too high, half precision overflow | Warm-up, clip gradients, check the first bad layer |
| Validation loss jumps about | One batch, or dropout still on | Average; `eval()` and no gradients, then back to `train()` |
| Loaded weights give nonsense | Matrices transposed | Check shapes, and compare outputs, as square ones pass a shape check |
| More parameters than expected | Head not tied to the embedding | Share the tensor, do not copy it |
| Crash on long prompts | Context exceeded | Keep the last tokens |
| Output with a KV cache differs from output without | Positions restart at 0 for each new token | Offset positions by the cached length; compare both paths |
| Division by zero in sampling | Temperature 0 | Take the largest score |
| One finished sequence stops the batch | Global stop check | Track the end for each sequence |
| Fine-tuned model talks to itself | Prompt or padding counted in the loss, chat format differs | Mask them, but keep the real end token in the loss: masking by id drops it when the pad token is the end token. Use the same template as in use |
| Diffusion images grey or noisy | Images not in [-1, 1], uniform noise, step not given | Scale, Gaussian noise, pass t |

### Agents

An agent is a loop: model, tool calls, results, again. Give every call a matching result, errors included. Limit the turns and the cost. Run tools in a sandbox, and ask before what cannot be undone. Text from tools is data, not orders. Shorten the history before the window is full. Turn each real failure into a test case, check with rules first, and use a model as judge only after comparing it with people.

### Answers over documents

When the answer is in the files but not in the reply, split the pipeline and look at the first broken stage:

1. Is the passage in the index, whole, or was it cut between two chunks?
2. Is it in the retrieved set for this question? Measure recall at k on real questions before touching the prompt.
3. Is it in the final prompt, or trimmed for length?
4. Only then is it the model or the instructions.

Embed questions and passages with the same model, with the separate query and passage prefixes if its card asks for them. Add keyword search for names and codes, which embeddings miss.

## Invariants

- Attention rows sum to 1; no position sees a later one.
- In evaluation mode, the same input gives the same scores.
- A checkpoint holds model, optimiser, step, random state and config.

## Prove it

- [ ] First loss, causality, one-batch overfit
- [ ] Reference comparison with known weights
- [ ] Compared with a simple baseline on data never trained on
- [ ] Samples read by a person, not only the loss
- [ ] Agent: fixed set of tasks, several runs each, pass rate reported

## Beyond models

- When failure is silent, test facts with known answers before the expensive run.
- Check shapes and values at every border where foreign data enters.
- A copy and a shared reference look equal today and differ tomorrow. Test identity.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
