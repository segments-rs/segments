# bounds

Only index when there's something there: `if lengths.len() == 0 { 0 } else { lengths[0] }`. In the `else` branch the
tactic knows the length isn't zero, which is what the index needs.
