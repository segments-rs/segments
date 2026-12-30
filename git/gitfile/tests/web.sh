#!/bin/sh
# SPDX-FileCopyrightText: 2026 Andrii Co.
# SPDX-License-Identifier: PolyForm-Small-Business-1.0.0
# web.sh GITFILE: the part `web` of try.py, as root, with a network, an /etc, a /run and a /tmp of its own. Nothing else of the computer
# changes. It doesn't run under Docker's Rosetta, which has no openat2.
here=$(cd "$(dirname "$0")" && pwd)
exec unshare --mount --net --pid --fork --kill-child sh -ec '
    ip link set lo up
    for folder in /etc /run /tmp; do mount -t tmpfs none "$folder"; done
    touch /run/.containerenv
    exec python3 "$1/try.py" "$2" web' sh "$here" "$(realpath "$1")"
