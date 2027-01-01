<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# restart_policy

Decides what a supervisor of processes does when one ends: whether to start it again, how long to wait first, when to give up, and which of its group restart with it.

The rules are those of Erlang/OTP's supervisors. Sans IO: the caller has the clock and the processes. `rexecd` compiles this same file with rustc, without its contracts (`rexec/daemon/build.rs`), so it keeps to what Rust and Rattle both have.

- Package: <https://segments.rs/s/restart_policy>
- Targets: `//rexec/policy:restart_policy`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add restart_policy
```

## See also

- [dekker_lock](https://segments.rs/s/dekker_lock) — the first step of Dekker's lock
- [logical_clocks](https://segments.rs/s/logical_clocks) — Lamport clocks and vector clocks
- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [paxos_acceptor](https://segments.rs/s/paxos_acceptor) — a Paxos acceptor
- [raft_rules](https://segments.rs/s/raft_rules) — majority, newer log and commit index of Raft
- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
