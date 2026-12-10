"""Bank for theory Q1 (counting work): 10 versions of kind "parts".
Check with:  python3 tools/build_final.py --check final_theory_q1
"""


def register(add):
    # ---------------------------------------------------------------- 1
    add("theory-q1", "parts", "Counting handshakes", "Medium",
        intro="""**Algorithm H2**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = i + 1 TO n
        SET count = count + 1
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm H2 output for n = 7? Explain how you found it.",
                 answer="**21.** For i = 1 the inner loop runs for j = 2 to 7 (6 times), then 5, 4, 3, 2, 1 and 0 times for i = 7: 6 + 5 + 4 + 3 + 2 + 1 + 0 = 21.",
                 check_body="int n = 7, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = i + 1; j <= n; j++)\n        count++;\ncout << count << endl;",
                 expect="21"),
            dict(label="(b)", marks=10, text="A loop starts with SET j = 1 and repeats SET j = j * 3 while j < n. How many times does it run for n = 100? *Hint:* write down the values j takes.",
                 answer="**5 times.** j takes 1, 3, 9, 27, 81, 243: five multiplications, then 243 < 100 is false.",
                 check_body="int n = 100, j = 1, runs = 0;\nwhile (j < n) { j = j * 3; runs++; }\ncout << runs << endl;",
                 expect="5"),
        ],
        why="Starting the inner loop at i + 1 counts each pair (i, j) with i < j once: n(n-1)/2. Multiplying by 3 each time reaches n in about log3(n) steps.")

    # ---------------------------------------------------------------- 2
    add("theory-q1", "parts", "A staircase of stars", "Easy",
        intro="""**Algorithm S4**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = 1 TO i
        SET count = count + 1
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm S4 output for n = 8? Explain how you found it.",
                 answer="**36.** The inner loop runs i times: 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 = 36.",
                 check_body="int n = 8, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = 1; j <= i; j++)\n        count++;\ncout << count << endl;",
                 expect="36"),
            dict(label="(b)", marks=10, text="A loop starts with SET k = 64 and repeats SET k = k / 2 (whole division) while k >= 1. How many times does it run?",
                 answer="**7 times.** k takes 64, 32, 16, 8, 4, 2, 1, 0: seven divisions (the last one turns 1 into 0), then 0 >= 1 is false.",
                 check_body="int k = 64, runs = 0;\nwhile (k >= 1) { k = k / 2; runs++; }\ncout << runs << endl;",
                 expect="7"),
        ],
        why="Inner loop up to i: the counts grow by one each row, so the total is n(n+1)/2. With >= 1 the loop also runs once for k = 1, which gives one more step than k > 1.")

    # ---------------------------------------------------------------- 3
    add("theory-q1", "parts", "Same-parity pairs", "Medium",
        intro="""**Algorithm P6**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = 1 TO n
        IF (i + j) MOD 2 = 0 THEN
            SET count = count + 1
        ENDIF
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm P6 output for n = 6? Explain how you found it.",
                 answer="**18.** i + j is even when i and j are both odd or both even. For each of the 6 values of i, exactly 3 values of j (out of 1..6) have the same parity: 6 x 3 = 18.",
                 check_body="int n = 6, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = 1; j <= n; j++)\n        if ((i + j) % 2 == 0)\n            count++;\ncout << count << endl;",
                 expect="18"),
            dict(label="(b)", marks=10, text="A loop starts with SET j = 2 and repeats SET j = j * 2 while j <= n. How many times does it run for n = 70?",
                 answer="**6 times.** j takes 2, 4, 8, 16, 32, 64, 128: six doublings, then 128 <= 70 is false.",
                 check_body="int n = 70, j = 2, runs = 0;\nwhile (j <= n) { j = j * 2; runs++; }\ncout << runs << endl;",
                 expect="6"),
        ],
        why="The inner body runs n x n = 36 times, but the IF lets only half of them add 1. The doubling loop counts how many times we can double 2 before passing 70.")

    # ---------------------------------------------------------------- 4
    add("theory-q1", "parts", "Every other row", "Medium",
        intro="""**Algorithm R3**

```text
SET count = 0
FOR i = 1 TO n STEP 2
    FOR j = 1 TO n
        SET count = count + 1
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm R3 output for n = 9? Explain how you found it.",
                 answer="**45.** The outer loop takes i = 1, 3, 5, 7, 9 (5 values) and the inner loop runs 9 times each: 5 x 9 = 45.",
                 check_body="int n = 9, count = 0;\nfor (int i = 1; i <= n; i += 2)\n    for (int j = 1; j <= n; j++)\n        count++;\ncout << count << endl;",
                 expect="45"),
            dict(label="(b)", marks=10, text="A loop starts with SET k = 100 and repeats SET k = k / 2 (whole division) while k > 0. How many times does it run?",
                 answer="**7 times.** k takes 100, 50, 25, 12, 6, 3, 1, 0: seven divisions, then 0 > 0 is false.",
                 check_body="int k = 100, runs = 0;\nwhile (k > 0) { k = k / 2; runs++; }\ncout << runs << endl;",
                 expect="7"),
        ],
        why="STEP 2 halves the number of outer passes (rounded up for odd n). Whole division drops the remainder: 25 / 2 = 12 and 3 / 2 = 1.")

    # ---------------------------------------------------------------- 5
    add("theory-q1", "parts", "Three loops deep", "Hard",
        intro="""**Algorithm T9**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = i TO n
        FOR k = 1 TO 3
            SET count = count + 1
        ENDFOR
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm T9 output for n = 4? Explain how you found it.",
                 answer="**30.** The j loop runs 4, 3, 2, 1 times (10 pairs in total) and for each pair the k loop adds 3: (4 + 3 + 2 + 1) x 3 = 30.",
                 check_body="int n = 4, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = i; j <= n; j++)\n        for (int k = 1; k <= 3; k++)\n            count++;\ncout << count << endl;",
                 expect="30"),
            dict(label="(b)", marks=10, text="A loop starts with SET p = 1 and repeats SET p = p * 4 while p < n. How many times does it run for n = 1000?",
                 answer="**5 times.** p takes 1, 4, 16, 64, 256, 1024: five multiplications, then 1024 < 1000 is false.",
                 check_body="int n = 1000, p = 1, runs = 0;\nwhile (p < n) { p = p * 4; runs++; }\ncout << runs << endl;",
                 expect="5"),
        ],
        why="Count the two outer loops first (a triangle of 10), then multiply by the fixed inner loop of 3. Multiplying by 4 reaches 1000 in log4(1000), about 5, steps.")

    # ---------------------------------------------------------------- 6
    add("theory-q1", "parts", "Halving inside a loop", "Hard",
        intro="""**Algorithm L5**

```text
SET count = 0
FOR i = 1 TO n
    SET k = i
    WHILE k > 1
        SET k = k / 2          (whole division)
        SET count = count + 1
    ENDWHILE
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm L5 output for n = 8? Explain how you found it.",
                 answer="**13.** The WHILE loop runs 0 times for i = 1, 1 time for i = 2 and 3, 2 times for i = 4 to 7, and 3 times for i = 8 (8, 4, 2, 1): 0 + 1 + 1 + 2 + 2 + 2 + 2 + 3 = 13.",
                 check_body="int n = 8, count = 0;\nfor (int i = 1; i <= n; i++)\n{\n    int k = i;\n    while (k > 1) { k = k / 2; count++; }\n}\ncout << count << endl;",
                 expect="13"),
            dict(label="(b)", marks=10, text="A loop starts with SET j = 3 and repeats SET j = j * 2 while j < n. How many times does it run for n = 50?",
                 answer="**5 times.** j takes 3, 6, 12, 24, 48, 96: five doublings (48 < 50 still runs), then 96 < 50 is false.",
                 check_body="int n = 50, j = 3, runs = 0;\nwhile (j < n) { j = j * 2; runs++; }\ncout << runs << endl;",
                 expect="5"),
        ],
        why="The inner WHILE depends on i, so count it separately for each i and add. Halving i reaches 1 in about log2(i) steps.")

    # ---------------------------------------------------------------- 7
    add("theory-q1", "parts", "Multiples of 3 in a table", "Medium",
        intro="""**Algorithm M8**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = 1 TO n
        IF (i * j) MOD 3 = 0 THEN
            SET count = count + 1
        ENDIF
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm M8 output for n = 6? Explain how you found it.",
                 answer="**20.** i * j is a multiple of 3 when i or j is 3 or 6. For i = 3 and i = 6 all 6 values of j count (12); for the other 4 values of i only j = 3 and j = 6 count (4 x 2 = 8): 12 + 8 = 20.",
                 check_body="int n = 6, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = 1; j <= n; j++)\n        if ((i * j) % 3 == 0)\n            count++;\ncout << count << endl;",
                 expect="20"),
            dict(label="(b)", marks=10, text="A loop starts with SET j = 1 and repeats SET j = j * 2 while j <= n. How many times does it run for n = 32?",
                 answer="**6 times.** j takes 1, 2, 4, 8, 16, 32, 64: with <= the loop also runs for j = 32, so six doublings, then 64 <= 32 is false.",
                 check_body="int n = 32, j = 1, runs = 0;\nwhile (j <= n) { j = j * 2; runs++; }\ncout << runs << endl;",
                 expect="6"),
        ],
        why="Another way for (a): 36 cells minus the 4 x 4 = 16 cells where neither i nor j is a multiple of 3 gives 20. With <= and n a power of 2 the loop runs one extra time.")

    # ---------------------------------------------------------------- 8
    add("theory-q1", "parts", "Both diagonals", "Medium",
        intro="""**Algorithm D1**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = 1 TO n
        IF i = j OR i + j = n + 1 THEN
            SET count = count + 1
        ENDIF
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm D1 output for n = 7? Explain how you found it.",
                 answer="**13.** Each of the 7 rows has one cell with i = j and one with i + j = 8, which is 14, but in row 4 both are the same cell (4, 4) and it is counted only once: 14 - 1 = 13.",
                 check_body="int n = 7, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = 1; j <= n; j++)\n        if (i == j || i + j == n + 1)\n            count++;\ncout << count << endl;",
                 expect="13"),
            dict(label="(b)", marks=10, text="A loop starts with SET k = 729 and repeats SET k = k / 3 (whole division) while k >= 3. How many times does it run?",
                 answer="**6 times.** k takes 729, 243, 81, 27, 9, 3, 1: six divisions, then 1 >= 3 is false.",
                 check_body="int k = 729, runs = 0;\nwhile (k >= 3) { k = k / 3; runs++; }\ncout << runs << endl;",
                 expect="6"),
        ],
        why="The inner body still runs 49 times; the IF picks the cells on the two diagonals, which cross in the middle when n is odd. 729 = 3^6, so dividing by 3 takes 6 steps to reach 1.")

    # ---------------------------------------------------------------- 9
    add("theory-q1", "parts", "Even rows of a staircase", "Medium",
        intro="""**Algorithm E2**

```text
SET count = 0
FOR i = 2 TO n STEP 2
    FOR j = 1 TO i
        SET count = count + 1
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm E2 output for n = 10? Explain how you found it.",
                 answer="**30.** i takes 2, 4, 6, 8, 10 and the inner loop runs i times: 2 + 4 + 6 + 8 + 10 = 30.",
                 check_body="int n = 10, count = 0;\nfor (int i = 2; i <= n; i += 2)\n    for (int j = 1; j <= i; j++)\n        count++;\ncout << count << endl;",
                 expect="30"),
            dict(label="(b)", marks=10, text="A loop starts with SET x = 1 and repeats SET x = x * 10 while x <= n. How many times does it run for n = 5000?",
                 answer="**4 times.** x takes 1, 10, 100, 1000, 10000: four multiplications, then 10000 <= 5000 is false.",
                 check_body="int n = 5000, x = 1, runs = 0;\nwhile (x <= n) { x = x * 10; runs++; }\ncout << runs << endl;",
                 expect="4"),
        ],
        why="Only the even values of i are used, and each adds i to the count. Multiplying by 10 counts the digits: 5000 has 4 digits.")

    # ---------------------------------------------------------------- 10
    add("theory-q1", "parts", "A square plus a line", "Easy",
        intro="""**Algorithm Q4**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = 1 TO n
        SET count = count + 1
    ENDFOR
ENDFOR
FOR k = 1 TO n
    SET count = count + 1
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm Q4 output for n = 12? Explain how you found it.",
                 answer="**156.** The nested loops run 12 x 12 = 144 times; the second loop comes after them (it is not inside) and adds 12: 144 + 12 = 156.",
                 check_body="int n = 12, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = 1; j <= n; j++)\n        count++;\nfor (int k = 1; k <= n; k++)\n    count++;\ncout << count << endl;",
                 expect="156"),
            dict(label="(b)", marks=10, text="A loop starts with SET k = n and repeats SET k = k / 2 (whole division) while k > 1. How many times does it run for n = 100?",
                 answer="**6 times.** k takes 100, 50, 25, 12, 6, 3, 1: six divisions, then 1 > 1 is false.",
                 check_body="int n = 100, k = n, runs = 0;\nwhile (k > 1) { k = k / 2; runs++; }\ncout << runs << endl;",
                 expect="6"),
        ],
        why="Loops one after the other add their counts; loops one inside the other multiply them. Halving 100 reaches 1 in about log2(100), so 6 steps.")
