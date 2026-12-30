# loop_count

At the top of each turn, `count` holds the number of turns already taken, which is `turn`. And `turn` never
passes `limit`. Say both, joined by `×`:

    loop-turn = λ now. (now.count ≡ now.turn) × now.turn ≤ now.args.limit

The first half is what each turn keeps: it starts as `0 ≡ 0`, and `count = turn + 1` keeps it for the next `turn`.
The second half is what lets the proof see, when the loop ends, that `turn` reached `limit` and no further, so
`count` is `limit`. Try the invariant with only the first half and read the goal the build prints.
