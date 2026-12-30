# SPDX-FileCopyrightText: 2026 Andrii Co.
# SPDX-License-Identifier: PolyForm-Small-Business-1.0.0

"""One example for each library, as segments.rs shows it (tools/segments/site.py reads the same files)."""

load("@rattle//bazel:rules.bzl", "rattle_library", "rattle_test")

def example(name, deps, size = "small", **kwargs):
    """NAME.rt, a crate that uses the library NAME as anybody's project would: proved, and its tests run.

    `deps` starts with the library itself. The site shows the crate without its header, so NAME.rt has to make sense
    alone.
    """
    crate = name + "_example"
    rattle_library(
        name = crate,
        root = name + ".rt",
        srcs = [name + ".rt"],
        deps = deps + ["@rattle//library/std"],
        **kwargs
    )
    rattle_test(
        name = crate + "_test",
        size = size,
        crate = ":" + crate,
    )
