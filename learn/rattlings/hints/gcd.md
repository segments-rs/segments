# gcd

Each call `gcd(a, b)` with `b ≠ 0` makes the call `gcd(b, a % b)`. Its second argument, `a % b`, is a remainder
after dividing by `b`, so it is less than `b`. So `b` falls on every call, which is what the goal
`gcd-smaller` asks of the size:

    gcd-size a b = b

`a` doesn't: in `gcd(4, 10)`, the next call is `gcd(10, 4)`.
