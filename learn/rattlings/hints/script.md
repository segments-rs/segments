# script

A script has no `proofs/` folder, so a goal that Rattle can't discharge by itself has nowhere to be answered. The
way out is code that leaves no such goal: `checked_mul`, `checked_add` and `checked_sub` give `None` where `*`, `+`
and `-` would overflow, so there is nothing to prove about them. A cast such as `as u32` leaves a goal too, unless
Rattle knows the value fits: a `match` from each digit byte to its value needs neither a cast nor a range check.

`number` can return `Option<u32>`: `None` for a byte that isn't a digit, and for a number too large for a `u32`.
`main` turns each `None` into an exit code other than 0, and adds the one segment of the newborn with
`checked_add` too.

`rattle-script dev main.rt` shows the open goals without building anything to run.
