<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dekker_lock

The first step of Dekker's lock (1965), the first correct way for two threads to keep out of each other's way with nothing but reads and writes: raise your own flag, and go in only if the other one's is down.

Each thread may try once, and at most one of them gets in. Both may stay out: the rest of Dekker's algorithm, which lets one of them try again, isn't here. The proof needs `SeqCst`.

- Package: <https://segments.rs/s/dekker_lock>
- Targets: `//algo/dekker:dekker_lock`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dekker_lock
```

## See also

- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [restart_policy](https://segments.rs/s/restart_policy) — when a program that ended starts again
- [logical_clocks](https://segments.rs/s/logical_clocks) — Lamport clocks and vector clocks
- [paxos_acceptor](https://segments.rs/s/paxos_acceptor) — a Paxos acceptor
- [raft_rules](https://segments.rs/s/raft_rules) — majority, newer log and commit index of Raft
- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
