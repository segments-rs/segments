<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# logical_clocks

Lamport clocks and vector clocks: how the machines of a distributed system put events in order without a shared clock.

After Lamport (1978), and Fidge and Mattern (1988). [An example](https://segments.rs/learn/algorithms#clocks) shows it in use.

- Package: <https://segments.rs/s/logical_clocks>
- Targets: `//algo/clocks:logical_clocks`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add logical_clocks
```

## See also

- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
- [paxos_acceptor](https://segments.rs/s/paxos_acceptor) — a Paxos acceptor
- [raft_rules](https://segments.rs/s/raft_rules) — majority, newer log and commit index of Raft
- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [restart_policy](https://segments.rs/s/restart_policy) — when a program that ended starts again
- [dekker_lock](https://segments.rs/s/dekker_lock) — the first step of Dekker's lock
- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
