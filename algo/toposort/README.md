<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# topological_sort

Topological sorting: puts things in an order in which each one comes before all that depend on it, as build tools, package managers and spreadsheets do.

If there is no such order, it shows why: a cycle of things that wait for each other. The things are numbered from 0. The caller has the memory, two slices with one number for each thing.

- Package: <https://segments.rs/s/topological_sort>
- Targets: `//algo/toposort:topological_sort`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add topological_sort
```

## See also

- [digraph](https://segments.rs/s/digraph) — Shared graph definitions for proved algorithms: adjacency lists (`specs.Lists`) and row-major weight tables (`specs.Matrix`).
- [name_index](https://segments.rs/s/name_index) — which item has a name, for tables without duplicates
- [shortest_path](https://segments.rs/s/shortest_path) — Dijkstra's algorithm
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [majority_vote](https://segments.rs/s/majority_vote) — the item with more than half of the votes
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [prefix_trie](https://segments.rs/s/prefix_trie) — the longest prefix of a text, and all keys that begin with one
- [sorting](https://segments.rs/s/sorting) — binary search, heapsort, quickselect
- [union_find](https://segments.rs/s/union_find) — groups that grow together
- [bit_set](https://segments.rs/s/bit_set) — a set of small numbers, with one bit for each
- [maximum_subarray](https://segments.rs/s/maximum_subarray) — the largest sum of neighbors, by Kadane's algorithm
- [ring_buffer](https://segments.rs/s/ring_buffer) — a queue of fixed size, for any item type
