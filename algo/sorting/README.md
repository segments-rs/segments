<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sorting

Searching and sorting a slice of numbers in place: binary search, insertion sort, heapsort, the partition of the Dutch national flag, and quickselect.

Each contract says that the slice is sorted, or split, and that it still holds the same numbers. Rattle's standard library has `sort_unstable`, `select_nth_unstable` and `binary_search` for every ordered type. Here the code is short enough to read next to its contract.

- Package: <https://segments.rs/s/sorting>
- Targets: `//algo/sorting:sorting`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add sorting
```

## See also

- [bit_set](https://segments.rs/s/bit_set) — a set of small numbers, with one bit for each
- [majority_vote](https://segments.rs/s/majority_vote) — the item with more than half of the votes
- [prefix_trie](https://segments.rs/s/prefix_trie) — the longest prefix of a text, and all keys that begin with one
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [digraph](https://segments.rs/s/digraph) — Shared graph definitions for proved algorithms: adjacency lists (`specs.Lists`) and row-major weight tables (`specs.Matrix`).
- [maximum_subarray](https://segments.rs/s/maximum_subarray) — the largest sum of neighbors, by Kadane's algorithm
- [name_index](https://segments.rs/s/name_index) — which item has a name, for tables without duplicates
- [topological_sort](https://segments.rs/s/topological_sort) — puts things in order by what depends on what
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [ring_buffer](https://segments.rs/s/ring_buffer) — a queue of fixed size, for any item type
- [shortest_path](https://segments.rs/s/shortest_path) — Dijkstra's algorithm
- [union_find](https://segments.rs/s/union_find) — groups that grow together
