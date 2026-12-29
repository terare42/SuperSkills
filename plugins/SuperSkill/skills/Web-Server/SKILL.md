---
name: Web-Server
description: Use when writing or debugging an HTTP or WebSocket server, reverse proxy or raw socket service, such as request framing, keep-alive, slow clients, hung or leaking connections, backpressure (web sunucusu, bağlantı kopuyor, zaman aşımı). Not for ordinary routes in an existing framework.
---

# Web Server

## Core model

A connection is an endless stream of bytes, not a series of messages. The server is a loop: **cut exactly one request out of the buffer, answer it, leave the buffer at the first byte of the next request.** Most server bugs are a wrong cut, a byte nobody read, or a peer slower than assumed.

## Build order

1. **Accept, answer a fixed response, close.** Prove: `curl -i` prints it.
2. **Buffered reads and awaited writes.** Prove: with a client that never reads, server memory stays flat.
3. **Request parser with `Content-Length` bodies.** Prove: `curl --data-binary @big /echo | sha1sum` matches the file.
4. **Keep-alive and pipelining.** Prove: two requests sent in one write get two answers in order.
5. **Routing and static files,** as an ordered list of handlers with a catch-all last. Prove: a missing file is a 404, and `/../` cannot leave the root.
6. **Concurrency.** Prove: a handler that sleeps does not delay a second client.
7. **Timeouts and limits.** Prove: a client sending one byte per second is cut off.
8. **Chunked bodies, then WebSocket upgrade.** Prove: a browser `WebSocket` echoes.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Fails only under load or from far away | One `read` treated as one request | Accumulate to the blank line, keep the leftover |
| Second request on a connection is garbage | The handler ignored the body | Drain or close before the next loop |
| Memory grows with slow clients | Writes not awaited | Wait for drain; bound the queue |
| Pipelining client and server both stop | Both send buffers full | Bound output, and keep reading or apply a timeout |
| About 40 ms extra per response | Header and body in small separate writes | One buffer, or `TCP_NODELAY` |
| About 1 s pause before a large `curl` upload | The client sent `Expect: 100-continue` and waits | Answer `100 Continue` before reading the body, or a final error |
| Client never sees the end | Another process or copy still holds the socket | Close it in every holder |
| "Too many open files" after hours | An error path skips close | Close in `finally`; test with a low `ulimit -n` |
| Non-ASCII text cut short | Length counted in characters | Count encoded bytes |
| Files outside the root served | Path checked before decoding | Decode, resolve the real path, then compare with the root |
| Proxy and server disagree on boundaries | Ambiguous framing | Reject `Content-Length` with `Transfer-Encoding`, and conflicting lengths |
| `await` never returns | The close event fired with no reader waiting | Store end and error as state; check before waiting |
| WebSocket frames unreadable | Mask or length form ignored | Client frames are masked; length 126 means 2 more bytes, 127 means 8, big endian |

### When an existing server misbehaves

1. Reproduce with `curl -v` or a raw socket, so the framework's client is out of the picture.
2. Decide which side is waiting: look at socket states and queue sizes (`ss -tnp`). Many `CLOSE_WAIT` means your code did not close. A full send queue means the peer does not read.
3. Put a proxy's timeouts and the server's side by side. The inner keep-alive timeout must be longer than the outer one, or reused connections get reset.

## Invariants

- The parser gives the same result for every way of splitting the input.
- After a response, the buffer starts at the next request.
- Declared length equals bytes sent. `HEAD`, 204 and 304 carry no body.
- Every size taken from the network is limited before memory is allocated.
- Every accepted socket is closed exactly once per process.

## Prove it

- [ ] Parser tested at all split points, one byte at a time included
- [ ] Pipelined, slow, half-closed and abandoned connections
- [ ] Oversized headers and body get 431 and 413
- [ ] `ulimit -n 256` with 300 clients in a row
- [ ] A load tool (`wrk`, `ab`) run, with error count and descriptors compared before and after
- [ ] For WebSocket, ping, close, fragmentation and an oversized frame

## Beyond web servers

- "Return one complete message or nothing yet" is the right shape for any stream parser: serial ports, queues, subprocess output.
- Backpressure has to be passed on by every layer. One unbounded queue removes it.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
