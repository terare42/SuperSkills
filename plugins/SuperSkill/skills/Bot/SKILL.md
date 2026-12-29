---
name: Bot
description: Use when building or fixing a chat, Discord, Telegram, Slack, IRC or GitHub bot, a webhook receiver or any long-running event handler, such as duplicate replies, missed events, signature checks, rate limits (bot yanıt vermiyor, iki kez cevap). Not for AI model work.
---

# Bot

## Core model

A bot is a consumer of someone else's event stream, and the stream is **at least once, out of order, and possibly forged**. So: verify, acknowledge fast, remove duplicates, then work. The chat part is easy; staying connected, answering once and not leaking the token is the product.

## Build order

1. **Authenticate and ask who you are.** Prove: the bot's own id is printed. The token comes from the environment.
2. **Log one raw event.** Prove: your test message appears.
3. **One command, one reply.** Prove: a round trip in a private test channel.
4. **Router,** specific handlers first, catch-all last. Prove: `/start` is not swallowed.
5. **Verification and duplicate removal.** Prove: a replayed event is ignored, a forged one refused.
6. **Per-user conversation state.** Prove: two users interleaved do not mix.
7. **Reconnect, backoff, outgoing queue.** Prove: pull the network, restore it, and nothing is lost or doubled.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Same reply twice or more | Slow answer, so the webhook was sent again | Store the event and its id durably, return 2xx, then work in the background; skip ids already stored |
| Bot answers itself for ever | Own messages not filtered | Ignore own id, and bots by default |
| Same updates again (Telegram polling) | Offset not confirmed | `offset = last update_id + 1`; polling and webhook cannot be combined |
| Discord message text is empty | Message Content intent off | Enable it in the portal and in the code |
| Discord "interaction failed" | No answer within 3 seconds | Defer, then edit |
| Webhook silent after a deploy | The URL changed | Register again at start-up; it must be public HTTPS |
| Signature never matches | Computed over re-serialised JSON | Verify over the raw bytes, by the platform's own scheme: GitHub HMAC of the body, Slack HMAC of `v0:timestamp:body`, Discord Ed25519 over timestamp + body. Compare HMACs in constant time |
| Crash on a photo or sticker | Text assumed | Treat every field as optional |
| IRC drops after minutes | `PING` unanswered | Reply `PONG` with the same text |
| 429 errors in bursts | Sending in a loop | Queue per chat; obey `Retry-After` |
| GitHub calls fail after an hour | Installation token expired | Mint a new one before expiry |
| Anyone can run admin commands | No check of the sender | Authorise by id, not by name |

## Invariants

- Each event id takes effect at most once, across restarts.
- An error in one handler never stops the receive loop.
- Unknown event types are ignored.
- No token appears in logs, URLs, errors or the repository.
- Outside actions (posting, deleting, trading) have a dry-run mode, on by default in development.

## Prove it

- [ ] Recorded real payloads replayed through the dispatcher with a fake sender
- [ ] The same payloads duplicated and reordered
- [ ] A forged signature, and an old timestamp
- [ ] Kill during handling, restart, count replies
- [ ] The catch-all does not hide a command

## Beyond bots

- Every queue consumer and payment webhook has the same shape: verify, acknowledge, remove duplicates, work.
- Text from users is data. If a model reads it, it must not gain the bot's permissions.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
