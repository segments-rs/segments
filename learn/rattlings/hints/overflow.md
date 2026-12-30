# overflow

Read the goal the build prints: it asks you to show that `a + b` fits in a u8, and it can't, for every `a` and `b`.

Check first, so that `a + b` only runs when it fits: `if a > 255 - b { 255 } else { a + b }`. (`255 - b` can't go
below zero, since `b` is at most 255, and in the `else` branch the tactic knows `a ≤ 255 - b`.) A library method
such as `saturating_add` would also do.
