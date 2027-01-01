<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rate_limit

A rate limit with bursts, also known as a token bucket or a leaky bucket (GCRA): so many calls at once, and after that one for each interval.

It takes 48 bytes for each client, and no timer. The contract is about the times of all the calls that got through. In any stretch of time, however it is chosen, there are at most as many as the burst and one more for each interval in it.

- Package: <https://segments.rs/s/rate_limit>
- Targets: `//algo/limit:rate_limit`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rate_limit
```

## See also

- [dekker_lock](https://segments.rs/s/dekker_lock) — the first step of Dekker's lock
- [logical_clocks](https://segments.rs/s/logical_clocks) — Lamport clocks and vector clocks
- [restart_policy](https://segments.rs/s/restart_policy) — when a program that ended starts again
- [paxos_acceptor](https://segments.rs/s/paxos_acceptor) — a Paxos acceptor
- [raft_rules](https://segments.rs/s/raft_rules) — majority, newer log and commit index of Raft
- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
