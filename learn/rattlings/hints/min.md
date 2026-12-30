# min

Both tests take the `if`'s first arm or have `x` equal to `y`, so they can't tell `x` from `y` in the `else` arm.
The proof has to cover `x > y` too, say `min(9, 3)`, where `specs.smaller 9 3` is `3` and the body returns `9`.

The build's message names the branch whose goal failed. Return `y` there. Keep the condition `x < y`: the proof
refers to that `if` by its condition, as `known.if-x-y`.

A test would have caught this only if someone had thought to write `min(9, 3)`. The `ensures` didn't need anyone to.
