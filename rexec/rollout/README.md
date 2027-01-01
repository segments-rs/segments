<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rollout

Decides in which order the machines of a cluster get a new program: one after the other, and once one of them fails, those that have it get the old one back, the last first.

Sans IO: the caller does what a `Step` says, and tells how it went. `proofs/Theorems.antt` says what this comes to for any number of machines and any answers: a machine is asked only once all before it serve the new program, after a failure no other one gets it, and each that was asked is taken back.

- Package: <https://segments.rs/s/rollout>
- Targets: `//rexec/rollout:rollout`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rollout
```

## See also

- [logical_clocks](https://segments.rs/s/logical_clocks) — Lamport clocks and vector clocks
- [dekker_lock](https://segments.rs/s/dekker_lock) — the first step of Dekker's lock
- [paxos_acceptor](https://segments.rs/s/paxos_acceptor) — a Paxos acceptor
- [raft_rules](https://segments.rs/s/raft_rules) — majority, newer log and commit index of Raft
- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [restart_policy](https://segments.rs/s/restart_policy) — when a program that ended starts again
