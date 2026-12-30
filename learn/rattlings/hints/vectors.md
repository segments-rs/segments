# vectors

`0..=n` includes `n`, and the last index of a slice of length `n` is `n - 1`. Either use `0..n`, or iterate over the
slice itself: `for length in lengths { sum += length; }`.

The proof said the program is safe, and it was: it panicked rather than read past the end. World 2 leaves the
dialect, and there the same mistake doesn't build at all.
