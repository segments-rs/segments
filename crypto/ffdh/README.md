<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ffdh

Diffie-Hellman modulo a prime of 2,048 to 8,192 bits, in any group: a fixed one (RFC 3526), or one that the other side sends, as in SSH's group exchange (RFC 4419).

It is proved that the results are the powers they should be, and that none leaves that RFC 4419 or RFC 8268 forbids. **What it can't tell** is whether a group is a good one: that p is prime, and that (p - 1)/2 is too. Take groups from a list, or from a server that has proved who it is over a hash of all it sent.

- Package: <https://segments.rs/s/ffdh>
- Specs: [RFC 4419](https://qed.re/rfc/#4419), [RFC 8268](https://qed.re/rfc/#8268), [RFC 3526](https://qed.re/rfc/#3526)
- Targets: `//crypto/ffdh:ffdh`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ffdh
```

## See also

- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
