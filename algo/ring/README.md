<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ring_buffer

A queue in an array of fixed size, for items of any type.

It writes after the last item, and starts again at the front of the array when it reaches the end, so neither `push` nor `pop` ever moves the other items. Network drivers, sound and logs use this. In a contract, a `Ring` is the list of its items, the oldest first.

- Package: <https://segments.rs/s/ring_buffer>
- Targets: `//algo/ring:ring_buffer`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ring_buffer
```

## See also

- [bit_set](https://segments.rs/s/bit_set) — a set of small numbers, with one bit for each
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [digraph](https://segments.rs/s/digraph) — Shared graph definitions for proved algorithms: adjacency lists (`specs.Lists`) and row-major weight tables (`specs.Matrix`).
- [majority_vote](https://segments.rs/s/majority_vote) — the item with more than half of the votes
- [maximum_subarray](https://segments.rs/s/maximum_subarray) — the largest sum of neighbors, by Kadane's algorithm
- [name_index](https://segments.rs/s/name_index) — which item has a name, for tables without duplicates
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [prefix_trie](https://segments.rs/s/prefix_trie) — the longest prefix of a text, and all keys that begin with one
- [shortest_path](https://segments.rs/s/shortest_path) — Dijkstra's algorithm
- [sorting](https://segments.rs/s/sorting) — binary search, heapsort, quickselect
- [topological_sort](https://segments.rs/s/topological_sort) — puts things in order by what depends on what
- [union_find](https://segments.rs/s/union_find) — groups that grow together
