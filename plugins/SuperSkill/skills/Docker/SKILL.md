---
name: Docker
description: Use when isolating processes with namespaces, cgroups, overlay filesystems or seccomp, or when a container ignores signals, leaks mounts, leaves zombies, cannot reach another container, gets OOM-killed or can be escaped (konteyner, sandbox yazma). Not for writing a plain Dockerfile or compose file.
---

# Docker

## Core model

A container is an ordinary process whose view (namespaces), budget (cgroups) and powers (capabilities, seccomp) were reduced before `exec`. There is no container object in the kernel. **Setup is an ordered pipeline: each step needs powers that a later step removes, and any failure must stop before `exec`.**

Order in the child, started as root: hostname, mounts and `pivot_root`, user namespace, capabilities, seccomp, `execve`. Rootless: create the user namespace first, because it grants the powers the other steps need.

## Build order

1. **Re-exec self in a new UTS namespace.** Prove: the hostname changes inside only.
2. **PID and mount namespaces.** Prove: `echo $$` prints 1, and `ps` shows only the container once `/proc` is remounted.
3. **Root filesystem with `pivot_root`.** Prove: host paths are absent, and `findmnt` on the host shows nothing new.
4. **cgroup limits (v2).** Prove: a fork bomb stops at `pids.max`; with `memory.swap.max` at 0, a memory hog is killed at `memory.max`.
5. **User namespace with uid and gid maps.** Prove: uid 0 inside is unprivileged outside.
6. **Drop capabilities, then seccomp last.** Prove: blocked calls fail.
7. **Network: namespace, veth pair, bridge, route.** Prove: ping the gateway.
8. **Images: read-only layers plus a writable one.** Prove: a write in one container is invisible to another.

Work in a VM: most of this needs root.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Container mounts appear on the host | Shared mount propagation | Remount `/` with `MS_REC\|MS_PRIVATE` first |
| `pivot_root` gives EINVAL | The new root is not a mount point | Bind-mount it onto itself; old root inside it; `chdir("/")`; detach the old one |
| Escape from a chroot | `chroot` changes only path lookup | `pivot_root`, and drop `CAP_SYS_CHROOT` |
| `ps` shows host processes | Old `/proc` | Mount a new one inside the PID namespace |
| PID namespace has no effect | It applies to children only | Fork after `unshare` |
| Parent cannot wait for the child | `clone` without SIGCHLD | Add it to the flags; pass the top of the stack |
| gid map refused | Unprivileged writer | Write `deny` to `setgroups` first |
| Powers come back at `exec` | File capabilities | Clear the bounding set and the inheritable set |
| seccomp filter refused with EACCES | No `CAP_SYS_ADMIN` and no promise to gain nothing | Set `no_new_privs` first; it also stops setuid programs from gaining powers |
| Filter bypassed | An alias of the call was missed (`fchmodat2`, `clone3`) | Allowlist; return ENOSYS for `clone3` |
| Container types into the host terminal | TIOCSTI ioctl | Block it, or give a new pty |
| Workload escapes its limits | Joined the cgroup after it forked | Join before `exec` |
| cgroup `rmdir` fails | A member is still inside | Kill or move members first |
| `docker stop` takes ten seconds | PID 1 has no handler for SIGTERM, or a shell wraps the app | Exec-form command, handle SIGTERM, or use an init |
| `localhost` refuses between containers | Each network namespace has its own loopback | Use the service name and the container port; the server must listen on `0.0.0.0` |
| Zombies pile up | PID 1 does not reap | Reap in a loop, or use an init |

## Invariants

- After the pivot, no old-root mount is left in `/proc/self/mountinfo`.
- Effective and bounding capabilities equal the expected set.
- Only file descriptors 0, 1 and 2 cross `exec`.
- Mounts, cgroup, veth and snapshot are removed on every exit path, errors included.
- An unsupported isolation feature stops the start; it is never skipped silently.

## Prove it

- [ ] Every escape test runs twice: it fails with the control on and succeeds with it off
- [ ] Compared with `runc`: `/proc/self/status`, `mountinfo`, `/proc/self/ns`
- [ ] Killed at each setup step, nothing is left on the host
- [ ] Image unpacking rejects `..`, absolute paths and links that leave the root

This is a teaching design. For untrusted code in production, use a maintained runtime or a VM.

## Beyond containers

- A negative test ("it is blocked") means nothing without its positive control.
- Deny lists must cover every alias of an operation. Prefer allowlists.
- Write down why each step of a privileged setup precedes the next.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
