# A6 corpus: files and tokenized BASIC

Each case is a `.bas` program (run by loading it), an optional `.stdin` (typed after the
run), and an `.expected` (the full stdout). `run.sh <gwbasic-binary>` runs every case in a
fresh directory and diffs. `pc_foreign.b`/`.bas` and `pc_prot.p` are PC-BASIC-made fixtures
(tokenized and protected); PC-BASIC is GPL and used only as a separate black-box program.

File cases (`f_`): sequential write/read, mode errors, past-EOF reads, random access,
`KILL`/`NAME`/`FILES`, open modes and devices, lifecycle. Tokenized cases (`t_`): number
forms, crunch quirks, save/load round-trips, save flags, foreign and protected files, `CHAIN`
plain/`ALL`/`MERGE`.
