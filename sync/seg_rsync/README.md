<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# seg_rsync

seg_rsync makes one folder like another on the same computer, and copies only what has changed.

seg_rsync photos/ backup/                       # what is in photos, into backup seg_rsync photos backup                         # the folder itself, as backup/photos seg_rsync -n --delete photos/ backup/           # what would change, and change nothing seg_rsync --delete --exclude '*.tmp' --exclude /cache photos/ backup/ It copies folders and files with their times and modes. A file is copied if its size or its time differs. The new contents go into a file `.seg_rsync-000` beside the old one and take its name when they are complete, so nobody ever sees half a file.

- Package: <https://segments.rs/s/seg_rsync>
- Targets: `//sync/seg_rsync:seg_rsync`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/seg_rsync).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [mirror](https://segments.rs/s/mirror) — what has to change to make one folder like another
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [protoc_gen_rattle](https://segments.rs/s/protoc_gen_rattle) — a protoc plugin
- [secretfetch](https://segments.rs/s/secretfetch) — fetches a server's keys from a cloud's secret manager
- [timeset](https://segments.rs/s/timeset) — sets the clock once, by what ntpcheck found
- [traindict](https://segments.rs/s/traindict) — learns a dictionary from files, for zstd -D and brotli -D
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
