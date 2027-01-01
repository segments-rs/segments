<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# paxos_acceptor

A Paxos acceptor: what it does with a prepare request (phase 1b) and with a proposal (phase 2b).

It sets what Lamport's TLA+ specification sets. This proves one acceptor, not the protocol. A real one saves its state to disk before it answers.

- Package: <https://segments.rs/s/paxos_acceptor>
- Targets: `//algo/paxos:paxos_acceptor`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add paxos_acceptor
```

## See also

- [raft_rules](https://segments.rs/s/raft_rules) — majority, newer log and commit index of Raft
- [logical_clocks](https://segments.rs/s/logical_clocks) — Lamport clocks and vector clocks
- [dekker_lock](https://segments.rs/s/dekker_lock) — the first step of Dekker's lock
- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [restart_policy](https://segments.rs/s/restart_policy) — when a program that ended starts again
- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
