# total

`unwrap` panics on `None`, and `digit` returns `None` for any byte that isn't a digit, so `two_digits(b'4', b'x')`
would panic. Those are the goals `unwrap-tens-allowed` and `unwrap-ones-allowed`. Match on both results, and
return `None` unless both are digits:

    match (digit(tens), digit(ones)) {
        (Some(tens), Some(ones)) => Some(tens as u32 * 10 + ones as u32),
        _ => None,
    }

Marking `two_digits` `#[partial]` would also build, and then it would promise nothing: not that it returns, and
not that it doesn't panic.
