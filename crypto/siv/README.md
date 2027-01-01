<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# siv

AES-SIV-CMAC-256 (RFC 5297): encryption that also shows whether somebody changed the data, for Network Time Security (RFC 8915), which makes it mandatory.

The tag is a MAC of everything that goes in, and the encryption starts from it. So if a nonce is ever used twice, only equal messages can be told to be equal, and nothing else is lost. What is authenticated but not encrypted goes in part by part: `parts`, then `with` for each part, in order.

- Package: <https://segments.rs/s/siv>
- Specs: [RFC 5297](https://qed.re/rfc/#5297), [RFC 5116](https://qed.re/rfc/#5116), [RFC 8915](https://qed.re/rfc/#8915), [SP 800-38B](https://qed.re/nist/#sp-800-38b)
- Targets: `//crypto/siv:siv`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add siv
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
