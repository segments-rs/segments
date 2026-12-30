<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->

# GW-BASIC demo apps

Original example programs for `gwbasic`, one per folder entry: `NAME.bas` is the program, `NAME.json`
names the plan phase it needs (`needs`) and the answers its `INPUT`s read, and `NAME.expected` is the
normalized output a run must print, checked by hand. `calc` runs on Core-0 today; the rest of the demos
land with their phases (see `reports/GW-BASIC demos.md`).

Run them on the build host, where `gwbasic` is built:

```sh
python3 tools/vectors/gwbasic_demos.py [NAME...]
```

Demos whose phase hasn't landed are skipped, never failed.
