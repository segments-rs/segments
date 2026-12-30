10 REM round trip: save, clear, load, list, run
20 FOR I = 1 TO 3
30 PRINT I * 1.5; "!"
40 NEXT I
50 A$ = "a:b,cXd"
60 IF A$ = "a:b,cXd" THEN PRINT "STR-OK" ELSE PRINT "STR-BAD"
70 PRINT 1E7; 1D16; 9999999; 10000001
80 PRINT &O17; &HFF; -5; 2%; 2!; 2#
90 ' tail comment: ELSE WHILE FNX
