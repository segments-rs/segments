<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# replay_window

The replay window of IPsec, DTLS and SRTP: tells whether a packet's number is new, when packets may come out of order, get lost, or be sent again by an attacker.

It keeps the highest number that it has seen, and one bit for each of the 64 numbers up to there. The contracts are about all the numbers that were ever marked. A number is fresh exactly if it was never marked and is less than 64 below each one that was.

- Package: <https://segments.rs/s/replay_window>
- Targets: `//algo/replay:replay_window`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add replay_window
```

## See also

- [dekker_lock](https://segments.rs/s/dekker_lock) — the first step of Dekker's lock
- [logical_clocks](https://segments.rs/s/logical_clocks) — Lamport clocks and vector clocks
- [paxos_acceptor](https://segments.rs/s/paxos_acceptor) — a Paxos acceptor
- [raft_rules](https://segments.rs/s/raft_rules) — majority, newer log and commit index of Raft
- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [restart_policy](https://segments.rs/s/restart_policy) — when a program that ended starts again
- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
