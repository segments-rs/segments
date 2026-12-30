<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->

# Security policy

Please report a security problem privately, not in a public issue or pull request.

## Where to report

Write to [security@andrii.co](mailto:security@andrii.co). You can encrypt the message with our
[release key](https://segments.rs/keys/release.asc). Its fingerprint is
`E9544B15 4F39D88C 08FA56B2 A0414659 C0DE5EA1`, and [Release keys](https://segments.rs/keys) says how to check it.

If this repository's **Security** tab shows **Report a vulnerability**, you can use that instead. Only you and we can see
the report.

## What we want to hear about

- **A segment that breaks its contract:** code that does something its contract rules out.
- **A security bug that the contract doesn't cover:** for example, a secret that leaks through timing, or a contract that
  promises too little to be safe.
- **A proof that should not have passed:** any way to make the toolchain accept something false. We treat a false theorem
  as a security bug.

For the installer, the toolchain, the container images, the GitHub Actions and the websites, see the
[policy for all our repositories](https://github.com/segments-rs/.github/blob/main/SECURITY.md). Rattle itself comes from
Anthropic, and its authors don't take fixes. Tell us if a bug in it affects a segment.

Known problems are listed in [Security advisories](https://segments.rs/advisories).

## Which versions get fixes

Only the newest release on [segments.rs](https://segments.rs/s).

## What to include

- The segment, and its version or the commit
- What an attacker could do with it
- The steps to see it, or a small example
- Whether anyone else knows, and when you plan to publish

## What we do

- We answer within 5 business days.
- We tell you whether we could reproduce it, and what we plan to do.
- When there is a fix or a workaround, we publish an advisory that names what is affected. It credits you, unless you
  would rather it didn't.

Please give us 90 days before you publish, or less if people are already being attacked. We don't pay rewards for reports.
