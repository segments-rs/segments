# tally

The goal the build prints is `overflow_add-count`: that `count + 1` fits. `count` only grows by one for each
reading it reads, so it is never more than the readings already read. With `now.x-iterator` as the readings still
to read, that is:

    now.count + length now.x-iterator ≤ length now.readings.now

Join it to the half that is there with `×`, each half in parentheses. Then `count + 1` is at most the slice's
length, and the proof knows that a slice's length is less than half the address space.
