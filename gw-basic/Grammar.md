<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->

# Core-0, A1, A2, A3, A4 and A5 grammar and semantics

The language `gwbasic` runs today: what is valid, what each form means, and how it can fail. Words match in
any case; blanks (space, tab) stand between tokens anywhere unless a rule says otherwise. A4 adds control
flow: `WHILE` with `WEND`, `ON` with `GOTO` and `GOSUB`, `CHAIN` with `MERGE`, `ALL` and `DELETE`, and
`TRON` with `TROFF`. A5 adds errors as values: `ON ERROR GOTO`, `RESUME` in its three forms, the `ERROR`
statement, real `ERR` and `ERL`, and `FRE`. A word that starts a
name (`PRINTX`) is a name, never a keyword: matching takes the longest word. Numbers glue across blanks
(`1 2` reads 12, even in line numbers), except hex, which stops dead. Anything valid GW-BASIC 1.0 outside
this page answers `Syntax error` for now.

Notation is EBNF: `|` choice, `[ ]` optional, `{ }` repeated, `( )` grouped, `"x"` a literal byte, `(* *)` a
comment. Section 2 pins the meaning; the rules alone only say what parses.

## 1. Files, lines, commands

```ebnf
program     := { line } ;
line        := lineno , [ blank ] , body , newline ;
lineno      := digit , { digit } ;            (* 0 to 65529; past that, Syntax error *)
body        := statements | comment ;
comment     := "'" , { any } | "REM" , { any } ;
newline     := "\r" | "\n" ;              (* either ends a line, as in 1.0 *)
```

A file ends at `SUB` (byte 26) if one stands there. A line whose body is blank deletes its number. `LIST` shows
each line as `number`, one blank, the stored body, in ascending order. A file line past 255 bytes is `Line buffer
overflow`, like 1.0's own buffer. Plain `SAVE` writes tokenized bytes (1.0's token format, `FF`
first, then the program, then a zero link); `SAVE` with `,A` writes ASCII lines with `CR LF` and a
closing `SUB`. ASCII `LOAD` reads `LF`, `CR LF` or `CR` lines and stops at `SUB`.

Direct commands, typed without a number (`parse_command`):

```ebnf
command     := list | delete | "NEW" | "SYSTEM" | "CONT"
             | "LOAD" , string , [ "," , "R" ]
             | "SAVE" , string , [ "," , "A" ]
             | "MERGE" , string
             | "RUN" , string ;
list        := "LIST" , [ range ] ;
delete      := "DELETE" , range ;
range       := lineno , [ "-" , [ lineno ] ] | "-" , [ lineno ] ;
```

`LIST 99-1` (inverted) is `Syntax error`, as are `SAVE` with `,P` or `,B` and `LOAD` with any flag but `,R`.
`RUN` with a file loads and runs it, ignoring the rest of the line. Filenames are literals; an empty one finds
nothing (`File not found`), except `SAVE`, which refuses it (`Bad file name`). (`CHAIN`, a statement, takes
a string expression instead.) `LOAD` reads tokenized or ASCII bytes, atomically over the old program;
`MERGE` reads ASCII only. A protected (`FE`) file is refused either way.

## 2. Statements

One line holds statements between colons; `'` or `REM` ends the line wherever it stands (outside a string).

```ebnf
statements  := statement , { ":" , statement } , [ "'" , { any } ] ;
statement   := rem | data | print | let | assign | mid | goto | gosub | return
             | if | for | next | while | wend | ongoto | ongosub | chain
             | tron | troff | input | randomize | end | stop | run | clear
             | dim | erase | optionbase | read | restore | swap | deffn | defx
             | onerr | resume | errorstmt
             | open | close | reset | field | get | put | lset | rset | kill | name | files
             | fileprint | fileinput | fileline | filewrite
             | cls | locate | color | width | lprint | llist | lineinput ;
rem         := "REM" , { any } ;
data        := "DATA" , { any } ;
print       := ( "PRINT" | "?" ) , ( print-using | [ print-list ] ) ;
print-using := "USING" , expr , ";" , expr , { separator , expr } , [ separator ] ;
print-list  := print-item , { separator , print-item } , [ separator ] ;
separator   := "," | ";" ;
print-item  := expr | string | tab | spc ;
tab         := "TAB" , "(" , expr , ")" ;
spc         := "SPC" , "(" , expr , ")" ;
let         := "LET" , target , "=" , expr ;
assign      := target , "=" , expr ;
target      := name , [ suffix ] , [ subscripts ] ;
subscripts  := ( "(" | "[" ) , expr , { "," , expr } , ( ")" | "]" ) ;
mid         := "MID$" , "(" , target , "," , expr , [ "," , expr ] , ")" , "=" , expr ;
suffix      := "%" | "!" | "#" | "$" ;
goto        := "GOTO" , lineno ;
gosub       := "GOSUB" , lineno ;
return      := "RETURN" ;
if          := "IF" , expr , ( "GOTO" , lineno
                             | "THEN" , ( lineno | statements ) ) ,
               [ "ELSE" , ( lineno | statements ) ] ;
for         := "FOR" , name , [ suffix ] , "=" , expr , "TO" , expr ,
               [ "STEP" , expr ] ;
next        := "NEXT" , [ name , [ suffix ] ] ;
while       := "WHILE" , expr ;
wend        := "WEND" ;
ongoto      := "ON" , expr , "GOTO" , lineno , { "," , lineno } ;
ongosub     := "ON" , expr , "GOSUB" , lineno , { "," , lineno } ;
chain       := "CHAIN" , [ "MERGE" ] , expr , [ "," , [ expr ] , [ "ALL" ] ,
               [ "DELETE" , chainrange ] ] ;
chainrange  := [ lineno ] , [ "-" , [ lineno ] ] ;
               (* open ends read 0 and 65530; a comma ends the range *)
tron        := "TRON" ;
troff       := "TROFF" ;
input       := "INPUT" , [ string , ( ";" | "," ) ] , varlist ;
varlist     := target , { "," , target } ;
randomize   := "RANDOMIZE" , [ expr ] ;
end         := "END" ;
stop        := "STOP" ;
run         := "RUN" , [ lineno ] ;
clear       := "CLEAR" ;
dim         := "DIM" , dimitem , { "," , dimitem } ;
dimitem     := name , [ suffix ] , [ subscripts ] ;
erase       := "ERASE" , name , [ suffix ] , { "," , name , [ suffix ] } ;
optionbase  := "OPTION" , "BASE" , ( "0" | "1" ) ;
read        := "READ" , varlist ;
restore     := "RESTORE" , [ lineno ] ;
swap        := "SWAP" , target , "," , target ;
deffn       := "DEF" , fnhead , [ "(" , params , ")" ] , [ "=" , expr ] ;
fnhead      := fnname , [ suffix ] ;
fnname      := "FN" , name | "FN" , blank , { blank } , name ;
             (* one word (`FNA`), or `FN` with the name past blanks *)
params      := name , [ suffix ] , { "," , name , [ suffix ] } ;
defx        := ( "DEFINT" | "DEFSNG" | "DEFDBL" | "DEFSTR" ) , range , { "," , range } ;
range       := letter , [ "-" , letter ] ;
onerr       := "ON" , "ERROR" , "GOTO" , lineno ;
resume      := "RESUME" , [ "NEXT" | lineno ] ;
errorstmt   := "ERROR" , expr ;
open        := "OPEN" , expr , "," , [ "#" ] , expr , "," , expr , [ "," , expr ]
             | "OPEN" , expr , [ "FOR" , ( "INPUT" | "OUTPUT" | "APPEND" ) ] ,
               "AS" , [ "#" ] , expr , [ "LEN" , "=" , expr ] ;
close       := "CLOSE" , [ expr , { "," , expr } ] ;
reset       := "RESET" ;
field       := "FIELD" , [ "#" ] , expr , "," , expr , "AS" , name , "$" ,
               { "," , expr , "AS" , name , "$" } ;
get         := "GET" , [ "#" ] , expr , [ "," , expr ] ;
put         := "PUT" , [ "#" ] , expr , [ "," , expr ] ;
lset        := ( "LSET" | "RSET" ) , name , "$" , "=" , expr ;
kill        := "KILL" , expr ;
name        := "NAME" , expr , "AS" , expr ;
files       := "FILES" , [ expr ] ;
fileprint   := ( "PRINT" | "?" ) , "#" , expr , "," , ( print-using | [ print-list ] ) ;
fileinput   := "INPUT" , "#" , expr , "," , varlist ;
fileline    := "LINE" , "INPUT" , "#" , expr , "," , name , "$" ;
filewrite   := "WRITE" , "#" , expr , "," , expr , { "," , expr } ;
cls         := "CLS" ;
locate      := "LOCATE" , [ expr ] , { "," , [ expr ] } ;
             (* row, column, cursor, start line, stop line; omitted keep *)
color       := "COLOR" , [ expr ] , { "," , [ expr ] } ;
             (* foreground, background, border; omitted keep *)
width       := "WIDTH" , ( expr | "#" , expr , "," , expr | expr , "," , expr ) ;
lprint      := "LPRINT" , ( print-using | [ print-list ] ) ;
llist       := "LLIST" , [ range ] ;
lineinput   := "LINE" , "INPUT" , [ string , ";" ] , name , "$" ;
```

`IF` takes its clauses from the same line: taken, they run and the `ELSE` (if any) skips to the newline;
untaken, the `THEN` skips to the `ELSE` or the newline. Clauses nest (`IF` and `FOR` both); a stray `ELSE` is
`Syntax error`. `GOTO`, `GOSUB`, `RETURN` and `RUN` with a line ignore the rest of the line and jump; `END` and
`STOP` check it. `RUN` with a value is `TypeMismatch`, with a file inside a program `Syntax error`.
`NEXT` names a variable or nothing: it walks down the open loops for the name, popping abandoned
ones onto the match (never past a live `GOSUB`), and the match must be the `FOR`'s own `NEXT`,
found by scanning forward for the first one at depth zero (names are checked when it runs, so a
zero-trip loop skips silently past even a wrong one). Anything else is `NEXT without FOR`. A `FOR`
double or string variable is `TypeMismatch` at once, and a subscripted one is `Syntax error`.
`WHILE` scans for its `WEND` first (a missing one is `WHILE without WEND`, before the test),
then loops while its number is true (a string is `TypeMismatch`); `WEND` takes nothing else and
jumps back to its `WHILE`, dropping whatever loops opened above it but never past a live `GOSUB`
(a stranger is `WEND without WHILE`). `ON` takes its selector through `CINT` (0 to 255, else
`Illegal function call`) and jumps down its 1-based list like a `GOTO` or `GOSUB`; 0 or past the
end falls through where the list ends (an oversized skipped number stops the scan with a digit
left, which fails). `CHAIN` evaluates its file (a string expression, a number is `TypeMismatch`)
and opens it before it scans its options: a line number (through `FRQINT`, like `HEX$`'s argument;
0 runs the first line, a missing one is `Undefined line number`; `ALL` there reads as a variable,
since 1.0 never tokenized it), `ALL`, and a `DELETE` range
(whose end must match exactly and whose start must be at or before it, else `Illegal function
call`; whatever follows the range is ignored). Then it deletes the range of the old program, loads
(merging over it, prefix kept on a bad file, or atomically over nothing), resets the run keeping
`OPTION BASE` and tracing, and runs (`ALL` keeps the variables and arrays; the stacks, functions,
defaults, `DATA` pointer, `RND` and the `INPUT$` characters always reset). `TRON` prints each
program line number in brackets as the run arrives (`[10]`, no newline, counted as columns); only
`TROFF` stops it, and direct lines never print. `MID$` overwrites its variable in place (see section 4);
`LET MID$` is `Syntax error`.
`DATA` never runs (it is skipped); `REM` and `'`
skip to the newline. `CONT` as a statement is `Can't continue`. Bare `RANDOMIZE` asks
`Random number seed (-32768 to 32767)? ` and reads a seed line (blank reads 0, garbage asks again);
with an expression it seeds from that. Either way it steps once after storing.

`DIM` dimensions each item of its kind (a bare name skips silently); twice is `Duplicate Definition`.
`ERASE` drops each named array (scalars stay); a name without one is `Illegal function call`.
`OPTION BASE` takes one literal digit, 0 or 1 (glued is fine); the same base repeats free, another
after one was seen, or any with arrays dimensioned, is `Duplicate Definition`. `READ` fills each
variable from the next `DATA` item in turn; `RESTORE` rewinds, bare to the start or to the first
`DATA` at or after its line (which must exist). `SWAP` exchanges two variables of one kind.
`DEF FN` defines in a program (`Illegal direct` outside it) and redefines freely; its head parses
now, the rest of the line skips like `DATA`. The `DEFtype` words default letter ranges to a kind;
a bare word, a non-letter, or a reversed range is `Syntax error`. `CLEAR` and `RUN` drop arrays,
functions, defaults, base and the `DATA` pointer with the rest.

`OPEN` takes a mode, a file number and a filespec: the old form reads the mode from its first letter
(`O`, `I`, `R`, `A`; anything else is `Bad file mode`), the new form reads `FOR INPUT`, `OUTPUT`
or `APPEND` with random the default (an explicit `FOR RANDOM` is `Syntax error`, as in 1.0). The
record length rides last (`, expr` old, `LEN = expr` new), random files only. At most 15 files
stay open (`Too many files` past that); reopening an open number is `File already open`, and a
number past 255 never opens. `CLOSE` with numbers closes each (zero and unopened close silently);
bare it closes all, as does `RESET`, `RUN`, `CLEAR`, `NEW`, `END` and `SYSTEM`. `FIELD` binds string
variables to slices of a random file's record buffer (widths 0 to 255 through `CINT`; past the
record length is `FIELD overflow`, keeping the earlier bindings). `GET` and `PUT` move one record
(random files only; a missing number means the next one, wrapping past 65535). `LSET` and `RSET`
justify a value into a string variable of its own length, writing through to the record buffer
when bound. Sequential files read with `INPUT #` and `LINE INPUT #` (fields split like `INPUT`
pieces, 255 bytes at most) and write with `PRINT #` (no zone gaps, `CR LF` ends the line) and
`WRITE #` (commas between, quotes round strings). Past the end reads `Input past end`; a file
number never opened is `Bad file number` on every verb but `CLOSE`. `KILL` unlinks an exact name
or expands wildcards first (an open file never matches a pattern, as in 1.0); `NAME` renames
without wildcards, refusing to replace. `FILES` lists matching names in 8.3 columns, `File not
found` on none. `SAVE`, `OPEN`, `KILL` and `NAME` take only a bare name in the folder the program
runs in; drives read `Bad file name`, devices but the keyboard and screen read `Device
Unavailable`. `ON ERROR GOTO` with a line number arms the trap (the line must exist at once, else `Undefined line
number`); with 0 it drops the trap, and inside the handler re-raises the trapped error fatally, as
in 1.0. A second `ON ERROR` inside the handler only re-targets it. While a trap is armed outside
the handler, any error jumps to its line instead of stopping, with `ERR`, `ERL` and the failing
statement recorded; an error inside the handler is fatal, as is one whose handler line is gone (a
stale `CHAIN` target fails with the original error). `RESUME` outside the handler is `RESUME
without error`; in it, `ERR` clears at once and the run goes back — bare or 0 to the failing
statement, `NEXT` past it (the next statement of its line, or the next line), a line number there
(a missing one fails fatally) — and the trap re-arms, with an armed `ELSE` as it stood. Back to a
direct statement the run ends. `ERROR` takes its code through `CINT` (0 and past 255 are `Illegal
function call`, a string `TypeMismatch`) and raises 1.0's error of that number; a code without a
message here prints `Unprintable error` but still reports its number in `ERR`. `RUN`, `CLEAR` and
`NEW` drop the trap and clear `ERL` while `ERR` keeps its code; `CHAIN` drops the trap and keeps
both values. Float overflows and division by zero raise instead of printing while a trap is armed
(1.0's `TRAPER`); only `INPUT`'s based scan still prints and re-asks.

## 3. Expressions

Loosest first. Same-level operators run left to right. `NOT` and `-` are prefix and repeat (`NOT NOT 5`,
`--5`). `^` binds tightest, above negation; `/` sits with `*`.

```ebnf
expr        := imp ;
imp         := eqv , { "IMP" , eqv } ;
eqv         := xor , { "EQV" , xor } ;
xor         := or-expr , { "XOR" , or-expr } ;
or-expr     := and-expr , { "OR" , and-expr } ;
and-expr    := not-expr , { "AND" , not-expr } ;
not-expr    := { "NOT" } , comparison ;
comparison  := sum , { relop , sum } ;
relop       := "=" | "<>" | "><" | "<" | ">" | "<=" | ">=" | "=<" | "=>" ;
sum         := mod-expr , { ( "+" | "-" ) , mod-expr } ;
mod-expr    := idiv , { "MOD" , idiv } ;
idiv        := product , { "\" , product } ;
product     := unary , { ( "*" | "/" ) , unary } ;
unary       := { "+" | "-" } , power ;
power       := primary , { "^" , primary } ;
primary     := number | string | name , [ suffix ] | arrelem | fncall | call | "(" , expr , ")" | "ERR" | "ERL" | bare-rnd | "CSRLIN" ;
arrelem     := name , [ suffix ] , subscripts ;
fncall      := fnhead , [ "(" , expr , { "," , expr } , ")" ] ;
subscripts  := ( "(" | "[" ) , expr , { "," , expr } , ( ")" | "]" ) ;
call        := numcall | strcall | fre ;
fre         := "FRE" , "(" , expr , ")" ;   (* either kind of argument; reads 32767, always *)
numcall     := numfunc , "(" , expr , ")" ;
numfunc     := "ABS" | "INT" | "FIX" | "SGN" | "SQR" | "SIN" | "COS" | "TAN" | "ATN"
             | "EXP" | "LOG" | "RND" | "CINT" | "CSNG" | "CDBL"
             | "EOF" | "LOC" | "LOF" | "CVI" | "CVS" | "CVD" | "POS" | "LPOS" ;
strcall     := ( "ASC" | "LEN" | "VAL" ) , "(" , expr , ")"
             | ( "CHR$" | "STR$" | "HEX$" | "OCT$" | "SPACE$" | "INPUT$" ) , "(" , expr , ")"
             | "INPUT$" , "(" , expr , "," , [ "#" ] , expr , ")"
             | ( "MKI$" | "MKS$" | "MKD$" ) , "(" , expr , ")"
             | ( "LEFT$" | "RIGHT$" ) , "(" , expr , "," , expr , ")"
             | "MID$" , "(" , expr , "," , expr , [ "," , expr ] , ")"
             | "STRING$" , "(" , expr , "," , expr , ")"
             | "INSTR" , "(" , [ expr , "," ] , expr , "," , expr , ")"
             | "INKEY$" | "DATE$" | "TIME$" ;
bare-rnd    := "RND" ;                       (* steps and reads, like `RND` with a positive argument *)
number      := decimal | "&H" , { hex } | "&O" , { octal } | "&" , { octal } ;
decimal     := mantissa , expspec | mantissa , [ "%" | "!" | "#" ] ;
mantissa    := digit , { digit } , [ "." , { digit } ] | "." , digit , { digit } ;
expspec     := ( "E" | "D" ) , [ "+" | "-" ] , { digit } ;
             (* no suffix is read past an `E`/`D`; `E` before `L`, `l`, `Q`, `q` starts ELSE/EQV *)
hex         := digit | "A" | "B" | "C" | "D" | "E" | "F" ;
octal       := "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" ;
string      := '"' , { any-but-quote } , '"' ;
name        := letter , { letter | digit } ;
letter      := "A" | ... | "Z" ;
digit       := "0" | ... | "9" ;
blank       := " " | "\t" ;
```

Names fold case and may not be reserved words (169 of them, from the 1.0 token tables). `%` reads
integers, `#` doubles, `!` and no suffix singles, `$` strings (empty till assigned, each assignment its
own copy); the `DEFtype` table re-defaults the bare names by first letter. `ERR` reads the last
error's 1.0 code (0 with none, cleared by `RESUME`, kept by `RUN` and `CLEAR`) and `ERL` its line
(65535 with none); `FRE` reads 32767 whatever its argument. `RND` with empty parens is `Syntax
error`. A name starting with `FN` is never
a variable: whole, it calls a defined function (past blanks too); anything else there is `Syntax error`.

## 4. Values and errors

Integers are sixteen bits, singles and doubles are MBF. What doesn't fit an integer is `Overflow`, except
`-32768`, which fits through negation and promotion. Past 32767 a decimal promotes to single, past six digits to
double; `E` forces single, `D` and `#` force double, `!` forces single, `%` only ends the scan. `-32768.0`
as a single folds back to the integer (doubles never fold). Bare marks drop (`1E` reads single 1, `1D`
reads double 1, `1.` reads single 1) — unless `E` starts `ELSE`/`EQV`. A number that overflows while
parsing prints `Overflow` once and reads the saturated value of its kind.
`&H` reads hex, `&O` and a bare `&` read octal; past sixteen bits is `Overflow`, while `&HFFFF` wraps to -1.
Empty `&H`, `&O` or `&` reads 0, but 8 and 9 where octal digits stand are `Syntax error`, as is a
letter past `&` (octal or hex); a fifth hex digit is `Overflow`. String
literals hold 255 bytes; past that, `String too long`.

Comparisons and logic yield -1 and 0. `+` joins strings to 255 bytes (`String too long` past it).
Strings compare byte-wise, case-sensitive, trailing spaces significant, the shorter first on a prefix.
Mixed strings and numbers are `TypeMismatch`, except `=` and `<>`, which compare within each kind. Mixed
numbers meet as doubles to compare, exactly.
Integer arithmetic that overflows promotes to single; float arithmetic that overflows prints `Overflow`
once and saturates. `/` always floats (double if either side is one); `^` narrows both sides to singles
first. `\` and `MOD` round both sides (`CINT`, half away from zero, fatal `Overflow` past int16): equal
sides under `MOD` (even `0 MOD 0`) read 0, `-32768 \ -1` promotes to single 32768, `-32768 MOD -1`
reads 0. Division by zero prints `Division by zero` once and continues with a signed infinity.
`CINT` rounds half away from zero (fatal past int16); `CSNG` narrows (printing once and saturating past
single range); `CDBL` widens exactly. `SQR`, `SIN`, `COS`, `TAN`, `ATN`, `EXP` and `LOG` narrow doubles
first (past range they print once and return the saturated value, skipping the function); bad domains
are `Illegal function call`, including `LOG(0)`. `RND(0)` repeats the state, `RND` positive steps,
`RND` negative reseeds from the argument's bytes first (integers through singles); bare `RND` steps.
`RANDOMIZE` with an expression `CINT`s it (fatal past int16), stores it and steps; bare, its seed line
follows the same conversion. `RUN`, `CLEAR` and `NEW` reset the generator.
`INPUT` reads comma-separated values, a lineful at a time; what isn't a number asks again (`?Redo from start`),
as does a number that overflows while parsing (after printing `Overflow`); conversions to `%` are fatal
`Overflow`. `LET`, `FOR` and `RANDOMIZE` conversions to `%` are likewise fatal; `FOR` bounds convert to
the loop variable's kind first.

`PRINT` writes a number with a blank (or `-`) before it and a blank after, `,` moves to zones of 14, `;`
glues, `TAB(n)` moves to position `n`, counting columns from 1 (past `n`, a new line comes first; already
there stays; below 0 reads 0), `SPC(n)` writes `n` blanks (below 0 writes none), and a list with no trailing
separator ends the line. `PRINT USING` formats each value into the next `#` (numeric), `!`, `\..\` or `&`
(string), or literal of its format string, rescanning while values are left; a numeric field holds 24
digits at most, rounds half up, overflows with `%`, and `^^^^` scales to an exponent (`D` for doubles).
`PRINT #` and `LPRINT` share both forms. `CLS` clears the terminal and homes the cursor; `LOCATE`
moves it (rows 1 to 25, columns 1 to the width, cursor 0 to hide or 1 to show, scan lines checked
and ignored); `COLOR` sets the terminal colors (foreground 0 to 31, background 0 to 7, border
checked and ignored); omitted arguments keep their values and anything else is `Illegal function
call`. `WIDTH` sets the console width (`WIDTH n`), a file's (`WIDTH #n, m`), or a device's
(`WIDTH "SCRN:", n`, `WIDTH "LPT1:", n`); widths run 1 to 255. `POS(0)` and `LPOS(0)` read the
console and printer columns, `CSRLIN` the row. `LPRINT` prints to the printer, which is the
terminal here, and `LLIST` lists to it like `LIST`. `LINE INPUT` prints its prompt and assigns
the whole line to one string variable. `DATE$` and `TIME$` read the system clock in UTC
(`MM-DD-YYYY`, `HH:MM:SS`); setting them is `Illegal function call`. An expression
that ends where an operand stands is `Missing operand`. `FOR` trips zero times past its limit, and `STEP 0`
never ends, as in 1.0. `GOTO`, `GOSUB` and `RUN` to a missing line are `Undefined line number`.

String functions take their indices through `CINT` (half away from zero, fatal `Overflow` past int16) and
then 0 to 255 (`Illegal function call` outside). `ASC` of the empty string is `Illegal function call`, as
is `STRING$` of an empty second string; `LEN` of it reads 0. `LEFT$` and `RIGHT$` truncate past the end;
`MID$` with start 0 is `Illegal function call`, past the end reads empty, and a missing length reads 255.
`INSTR` searches from its start (default 1, 0 refused): past the haystack reads 0, an empty needle reads
the start, else the first match or 0. `MID$(var$, start [, length]) = expr` overwrites in place: its left
side must name a string variable (a numeric one is `TypeMismatch`, anything else `Syntax error`), a zero
start is `Illegal function call` at once, past the end only with a nonzero length, a zero length is a
silent no-op, and the length never changes. `CHR$`, `SPACE$` and two-argument `STRING$` build to 255;
`STRING$` takes a code or the first character of a string.

`STR$` writes `PRINT`'s digits with the leading blank (or `-`) but no trailing blank. `VAL` skips blanks,
takes one sign, and reads a numeric prefix: `&H`/`&O`/`&` sixteen bits (8 and 9 in octal place are
`Syntax error`, a letter stops the scan forgiving, past range fatal `Overflow`, and a sign before the
`&` reads zero), else decimal through
A1's scan (trailing garbage ignored, a parsed overflow prints once and saturates). A bare exponent reads 0
(1.0's `FIN` yields a tiny denormal there; see the verdicts).

`HEX$` and `OCT$` take sixteen bits through 1.0's `FRQINT`, quirks and all: integers pass; negative floats
`CINT` (fatal past int16); positives below 32768 `CINT` too (fatal rounding to 32768); 32768 to 65536
subtract 65536 and `CINT` (so exact halves round down a step, `HEX$(65535.5)` reads `FFFF`, and past it
reads `0`); past 65536, fatal `Overflow`. Digits print uppercase without leading zeros (`0` for zero), no
`&H`/`&O`, no sign or blanks.

`INPUT` fills string variables too, each field against its variable's kind: a quoted field (`"..."`) is
verbatim to its closing quote (an unterminated one runs to the line's end) and must be followed by a comma
or the end, else `?Redo from start`; an unquoted field trims its blanks; an empty field reads empty; a
quoted field for a number re-asks, as do missing and extra fields. `INPUT$(n)` reads `n` characters,
line-buffered: each statement holding it reads a whole line first (no prompt), characters feed a stream
each line ending with the Enter as CR (13), leftover characters feed later `INPUT$` calls, and a line too
short yields a short string. `INPUT$(0)` is `Illegal function call`; the file-number form is `Syntax error`
until files land. `INKEY$` takes one waiting byte a read, raw (no translation of escape sequences to the
two-character codes), and reads empty past the end: each statement holding it polls the keyboard once when
its buffer runs out, so two reads in one statement take two bytes, in order. Bytes arrive key-at-a-time on
pipes and scripted standard input, line-buffered on a live terminal.

Lookups match the name and the kind: `A!` and a default-single `A` are one variable, and a `DEFtype`
word hides the old kind's value under a fresh zeroed one (which returns when the default flips back).
Subscripts `CINT` (half away from zero, fatal `Overflow` past int16); below zero is `Illegal function
call`, 0 under base 1 and past the bound or rank `Subscript out of range`. First use dimensions ten
to a side (0 to 10, or 1 to 10 under base 1), zeroed. `INPUT` parses its prompt first, then asks;
values check against every variable before any assigns (else `?Redo from start`), and each assigns
in turn after, so a bad subscript leaves earlier ones assigned. `READ` resolves each target first (a
bad subscript beats `Out of DATA`), converts items like `INPUT` pieces, and assigns in turn; a bad
item reports `Syntax error` at its `DATA` line and stays unread, while conversions and names report
at the `READ` line. `SWAP` wants one kind (`TypeMismatch` else); its second variable made fresh is
`Illegal function call`, while a bare array name quietly means its scalar. `FN` arguments convert to
their parameters' kinds, which resolve at the call, as does the function's own kind for lookup;
parameters shadow globals and duplicate names read the last argument; a missing body, or one that
stops early, is `Syntax error` at the call; recursion past about two hundred deep answers `Out of
memory`. `DATA` feeds from every line in order (past `THEN` stays hidden); an edited-away line
re-anchors the pointer to the next `DATA` at or after it.

Every failure carries 1.0's code, which `ERR` reads and `ERROR` raises: 1 `NEXT without FOR`, 2
`Syntax error`, 3 `RETURN without GOSUB`, 4 `Out of DATA`, 5 `Illegal function call`, 6 `Overflow`,
7 `Out of memory`, 8 `Undefined line number`, 9 `Subscript out of range`, 10 `Duplicate Definition`,
11 `Division by zero`, 12 `Illegal direct`, 13 `Type mismatch`, 15 `String too long`, 17 `Can't
continue`, 18 `Undefined user function`, 20 `RESUME without error`, 21 `Unprintable error`, 22
`Missing operand`, 23 `Line buffer overflow`, 26 `FOR Without NEXT`, 29 `WHILE without WEND`, 30
`WEND without WHILE`, 50 `FIELD overflow`, 52 `Bad file number`, 53 `File not found`, 54 `Bad file
mode`, 55 `File already open`, 57 `Device I/O Error`, 58 `File already exists`, 61 `Disk full`, 62
`Input past end`, 63 `Bad record number`, 64 `Bad file name`, 66 `Direct statement in file`, 67 `Too
many files`, 68 `Device Unavailable`, 74 `Rename across disks`. Codes without a message here (string
space and the codes no statement raises yet) print `Unprintable error` when raised.

## 5. What is not this build yet

Graphics and sound statements, protected
files (refused), machine access, events, `COMMON` (a `CHAIN` without `ALL` clears every variable),
and the serial port. `RUN` with a file and `LOAD` work in direct mode only, `CHAIN` works anywhere, `LOAD`/`SAVE`/`MERGE`
filenames are literals (`CHAIN` takes a string expression), and `LIST` shows lines as typed
(1.0 shows them tokenized). The [crate docs](src/main.rt) say how each lands.
