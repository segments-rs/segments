# progress

A length byte of 0 is an empty record, and the body then adds 0 to `at`: the same turn runs again, forever. The
goal `loop-at-smaller` asks that the measure fall on that path, and it doesn't.

A record is its length byte and then its payload, so step past both: `at += 1 + data[at] as usize;`. Now `at`
moves by at least one on every turn. The tests don't try a zero byte: add one, such as `whole_records(&[0])`.
