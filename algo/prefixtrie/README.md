<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# prefix_trie

A map from byte strings to numbers that answers two questions about beginnings: which is the longest key that a text begins with, and which keys begin with a text.

The first one picks the handler of a path or the country of a phone number, the second one completes what somebody has typed so far. The keys are in order: byte by byte, and a key comes before the longer ones that begin with it. So the keys that begin with a text stand side by side, and [`PrefixTrie::under`] gives them as a range of places, without a list.

- Package: <https://segments.rs/s/prefix_trie>
- Targets: `//algo/prefixtrie:prefix_trie`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add prefix_trie
```

## See also

- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [shortest_path](https://segments.rs/s/shortest_path) — Dijkstra's algorithm
- [majority_vote](https://segments.rs/s/majority_vote) — the item with more than half of the votes
- [name_index](https://segments.rs/s/name_index) — which item has a name, for tables without duplicates
- [sorting](https://segments.rs/s/sorting) — binary search, heapsort, quickselect
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [digraph](https://segments.rs/s/digraph) — Shared graph definitions for proved algorithms: adjacency lists (`specs.Lists`) and row-major weight tables (`specs.Matrix`).
- [maximum_subarray](https://segments.rs/s/maximum_subarray) — the largest sum of neighbors, by Kadane's algorithm
- [topological_sort](https://segments.rs/s/topological_sort) — puts things in order by what depends on what
- [union_find](https://segments.rs/s/union_find) — groups that grow together
- [bit_set](https://segments.rs/s/bit_set) — a set of small numbers, with one bit for each
- [ring_buffer](https://segments.rs/s/ring_buffer) — a queue of fixed size, for any item type
