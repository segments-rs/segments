# measure

The build says `contains-given` is missing `loop-i-measure`. How much of the slice is left to look at falls by one
on every turn, and can't go below zero:

    loop-i-measure = λ now. length now.items - now.i;

Add that line to the record, after `loop-i`. A measure is a natural number, so `-` stops at 0; inside the loop
`i < items.len()`, so `i += 1` makes it smaller by one. A `return` leaves the loop, and needs nothing.
