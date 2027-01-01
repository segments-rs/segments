<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->

<a href="https://segments.rs"><img src="art/logo.svg" align="right" width="72" height="72" alt="segments.rs"></a>

# Segments

Reusable, formally proved libraries and programs for [Rattle](https://github.com/anthropics/rattle), a Rust-like language
from Anthropic. You write a contract for what a function must do, and a verified build fails unless a proof shows that the
code meets it.

This is the monorepo for the public *segments*, the packages of Rattle code published on [segments.rs](https://segments.rs).
It is a copy, made at each release from the repository where we work. Each version of a segment is one commit, on the oldest
state that has what it needs, and is then merged into `main`. The commit's message says what the segment does, or what changed
for its callers, and links to its page. [Find the commit that broke something](#find-the-commit-that-broke-something) uses that.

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

A project from `rattle-new` already knows where our packages are. In another Bazel project, add this line
to `.bazelrc`:

```python
# .bazelrc
common --registry=https://segments.rs/bazel/ --registry=https://bcr.bazel.build/
```

[Use a package](https://segments.rs/learn/use-a-package) shows every file. New to Rattle? Start with
[Hello, proved](https://segments.rs/learn/hello).

## Build and run everything

You need Linux on x86-64 with AVX2, about 16 GB of memory, and gcc (on Ubuntu and Debian:
`sudo apt install gcc libc6-dev`). [Install Rattle](https://segments.rs/install), which brings Bazel, and open a new
terminal. Then tell Bazel where Rattle is, once, in this folder:

```sh
echo "common --override_module=rattle=$HOME/.rattle/current/src/rattle" > user.bazelrc
```

That is where `install.sh` puts it. After a `.deb`, `.rpm` or `.apk`, it is `/usr/lib/rattle/src/rattle`.

```sh
bazel run //:build_all    # builds every segment, which checks its proofs
bazel run //:run_all      # does that too, and runs every test and example
```

They are short for `bazel build //...` and `bazel test //...`. With all segments, the first time takes hours and 75 GB of
disk or more, so start with one:

```sh
bazel build //codec/base64                  # build it, which checks its proofs
bazel test //codec/base64/...               # run its tests
bazel test //examples:base64_example_test   # prove and run its example
bazel query 'rdeps(//..., //codec/base64)'  # what a change to it can break
git log -- codec/base64                     # its commits
```

The first build takes a few minutes and downloads some tools.

## Find the commit that broke something

`git bisect` finds the change between a release that worked and one that doesn't. Follow `main` first: each step there is one
change, with all of its callers. For a test of your own in `codec/base64`, for example:

```sh
git bisect start --first-parent BAD GOOD    # two tags or commits
git bisect run bazel test //codec/base64/...
```

Without `--first-parent`, git also looks at the commits that were merged. Such a commit has the segment that it changes and
all that this one needs, but not every other segment: answer `git bisect skip` if yours is missing. `rattle-toolchain.json` says which Rattle and Bazel a commit
was built with. If that changes between the two, a build needs the version that the commit names.

## Where things are

| Folder | What it holds |
|---|---|
| `examples/` | Small examples for most of the libraries, `NAME.rt` |
| `learn/` | The exercises of the tutorial, `rattlings` |
| `art/` | The logo, a trademark of Andrii Co. |
| Every other folder | Segments. Each has `BUILD.bazel`, `src/`, and most have `specs/` (what is promised) and `proofs/` |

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

The full text is in [LICENSE](LICENSE). Parts that come from others keep their own terms, which are in [NOTICE](NOTICE)
and in the `LICENSES.txt` of some segments. NOTICE also covers files that are only in the repository where we work.

segments.rs is an independent project by Andrii Co. It isn't affiliated with or endorsed by Anthropic.
