# keep

`specs.above limit` counts the readings strictly above `limit`: `ltb limit x` is `limit < x`. The body counts `x`
when `x >= limit`, so a reading equal to the limit, such as `alarms(&[10], 10)`, makes a turn that adds one to
`count` and none to what the invariant says it should be. That is the goal `loop-x-preserved`.

Make the condition `x > limit`. The invariant is the same; now every turn keeps it.
