# max

`specs.larger x y` is `y` when `x < y`, and `x` otherwise. The body returns the other one in each branch.

The build's message names the branch whose goal failed. Keep the condition `x < y`: the proof refers to that
`if` by its condition, as `known.if-x-y`.
