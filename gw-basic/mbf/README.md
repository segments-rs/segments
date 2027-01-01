<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gwbasic_mbf

Microsoft Binary Format arithmetic, as GW-BASIC 1.0 computes it.

Singles are u32 and doubles u64, holding the little-endian word of the storage bytes: the fraction low, the sign above it, the exponent on top. The exponent bias is 129 and byte 0 means zero; there are no subnormals, infinities or NaNs. Arithmetic rounds half to even and every operation reports overflow; a zero divisor reports division by zero instead.

- Package: <https://segments.rs/s/gwbasic_mbf>
- Specs: [Microsoft Binary Format](https://qed.re/vendor/#microsoft-mbf)
- Targets: `//gw-basic/mbf:gwbasic_mbf`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gwbasic_mbf
```

## See also

- [gwbasic](https://segments.rs/s/gwbasic) — a GW-BASIC interpreter for the terminal
- [gwbasic_run](https://segments.rs/s/gwbasic_run) — runs GW-BASIC programs: the store, the parser and the evaluator
- [gwbasic_screen](https://segments.rs/s/gwbasic_screen) — the terminal-cell canvas behind GW-BASIC's graphics
- [gwbasic_sound](https://segments.rs/s/gwbasic_sound) — GW-BASIC sound without the speaker: checks and note schedules
- [gwbasic_token](https://segments.rs/s/gwbasic_token) — the byte classes and runs of GW-BASIC text
