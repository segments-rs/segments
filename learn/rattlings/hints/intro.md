# intro

A newborn rattlesnake has one segment, its button, and gains one each time it sheds its skin. `segments(0)`
should be 1.

The crate already proves: in the Rust dialect, `molts + 1` panics on overflow at run time rather than needing a
proof. World 2 shows what changes outside the dialect.
