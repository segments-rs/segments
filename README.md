<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->

<a href="https://segments.rs"><img src="art/logo.svg" align="right" width="72" height="72" alt="segments.rs"></a>

# Segments

Reusable, formally proved libraries and programs for [Rattle](https://github.com/anthropics/rattle), a Rust-like language
from Anthropic. You write a contract for what a function must do, and a verified build fails unless a proof shows that the
code meets it.

This is the monorepo for the public *segments*, the packages of Rattle code published on [segments.rs](https://segments.rs).

> **The code isn't here yet.** The segments will be added with the next release of segments.rs. Until then, their source,
> contracts and downloads are in the [catalog](https://segments.rs/s).

## Use a segment

You don't need this repository for that. [Install Rattle](https://segments.rs/install), then add two lines to a project
made with `rattle-new`. For [`sha256`](https://segments.rs/s/sha256):

```python
# MODULE.bazel
bazel_dep(name = "segments.sha256", version = "0.1.0", repo_name = "sha256")
```

```python
# BUILD.bazel, in your target
deps = ["@rattle//library/std", "@sha256//:sha256"]
```

[Use a package](https://segments.rs/learn/use-a-package) shows every file. New to Rattle? Start with
[Hello, proved](https://segments.rs/learn/hello).

## What "proved" means

The code meets the contract on its page, and no more than that. A function without an `ensures` is proved to end, never
panic and stay in bounds, but not to compute the right answer. So read the contract, and see
[what a proof shows and what it doesn't](https://segments.rs/why-rattle).

Rattle is a research preview. It hasn't had a security audit, and Anthropic doesn't maintain it.

## Help and contributing

- **Bugs:** [open an issue](https://github.com/segments-rs/segments/issues/new/choose).
- **Security problems:** report them privately, as the [security policy](SECURITY.md) says.
- **Code:** contributions are welcome, under Apache-2.0. [CONTRIBUTING.md](CONTRIBUTING.md) has the details.
- **Anything else:** [where to get help](https://github.com/segments-rs/.github/blob/main/SUPPORT.md).

## License

The code is source-available under the [PolyForm Small Business License 1.0.0](https://segments.rs/policies/licenses#commercial).
Most people can use it for free. Businesses over a certain size need a commercial license.

The full text is in [LICENSE](LICENSE). Parts that come from others keep their own terms, which are in [NOTICE](NOTICE).

segments.rs is an independent project by Andrii Co. It isn't affiliated with or endorsed by Anthropic.
