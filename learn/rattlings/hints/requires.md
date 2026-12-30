# requires

Contracts see a slice as a list, and a shared reference's value as `.now`, so the length is `length lengths.now`:

    pub fn segment(lengths: &[u32], i: usize) -> u32
        requires { i < length lengths.now }
    {

Now the test has to prove `1 < length [3, 4, 5]`, and the default tactic does. Try `segment(&[3], 1)` in the test
and watch the build refuse the call, not the index.
