<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# raft_rules

Three rules of Raft, each as one function without state: how many servers make a majority, which of two logs is newer, and how far a follower's log is committed.

The contracts prove these rules, not the protocol. [An example](https://segments.rs/learn/algorithms#raft) shows it in use.

- Package: <https://segments.rs/s/raft_rules>
- Targets: `//algo/raft:raft_rules`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add raft_rules
```

## See also

- [paxos_acceptor](https://segments.rs/s/paxos_acceptor) — a Paxos acceptor
- [logical_clocks](https://segments.rs/s/logical_clocks) — Lamport clocks and vector clocks
- [dekker_lock](https://segments.rs/s/dekker_lock) — the first step of Dekker's lock
- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [restart_policy](https://segments.rs/s/restart_policy) — when a program that ended starts again
- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
