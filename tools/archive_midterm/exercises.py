"""Midterm exercise bank: ONE slide per exercise.

Kinds
  predict : show code, answer = its exact output        (needs expect=, checked by running)
  write   : a task + sample runs, answer = a full program (sample runs come from running it)
  bug     : buggy code, answer = fixed code + why        (expect= is the fixed output, checked)
  trace   : code, answer = trace table                  (rows printed by a hidden instrumented copy)
  count   : a loop, answer = how many times it runs      (expect= checked by a hidden counter)
  concept : a short question with a written answer      (no code to run)

Code given as `body` is placed inside int main() { ... } (shown without the wrapper);
code given as `full` is shown and compiled as it is.
"""

DECKS = [
    ("01-basics", "Basics: variables, input/output, arithmetic"),
    ("02-conditions", "Conditions: if, else, logical operators, switch"),
    ("03-loops", "Loops: for, while, do-while, nested loops"),
    ("04-functions", "Functions"),
    ("05-strings", "Strings and characters"),
    ("06-problem-solving", "Problem solving: trace, pseudocode, flowcharts, loop work"),
    ("07-mock-midterm", "Mock midterm: mixed exercises"),
]

EX = []


def add(deck, kind, title, level, **k):
    EX.append(dict(deck=deck, kind=kind, title=title, level=level, **k))


# =============================================================================
# 01 BASICS
# =============================================================================
D = "01-basics"
add(D, "predict", "Operator precedence", "Easy",
    q="What does this print?",
    body='''int a = 2 + 3 * 4 - 6 / 4;
int b = (2 + 3) * (4 - 6) / 4;
cout << a << " " << b << endl;''',
    expect="13 -2",
    why="`*` and `/` before `+` and `-`: 2 + 12 - 1 = 13 (6 / 4 is 1 in int). "
        "Then 5 x -2 = -10 and -10 / 4 = -2: int division drops the decimals (rounds towards zero).")

add(D, "predict", "Division and remainder", "Easy",
    q="What does this print?",
    body='''int n = 47;
cout << n / 5 << " " << n % 5 << endl;
cout << n / 10 << " " << n % 10 << endl;
cout << 5 / 47 << " " << 5 % 47 << endl;''',
    expect="9 2\n4 7\n0 5",
    why="`/` gives the whole quotient, `%` the remainder: 47 = 9 x 5 + 2. "
        "`n % 10` is the last digit, `n / 10` removes it. When the left number is smaller, the quotient is 0 and the remainder is the number itself.")

add(D, "predict", "int or double?", "Medium",
    q="What does this print?",
    body='''int a = 7, b = 2;
double x = a / b;
double y = (double)a / b;
double z = a / 2.0;
cout << x << " " << y << " " << z << endl;
cout << (int)3.99 << endl;''',
    expect="3 3.5 3.5\n3",
    why="`a / b` is computed in int **before** it is stored, so x is 3. A cast or a `2.0` makes it a decimal division. "
        "Casting 3.99 to int cuts the decimals: 3 (no rounding).")

add(D, "predict", "Increment and compound assignment", "Medium",
    q="What does this print?",
    body='''int x = 5;
x++;
x += 3;
x *= 2;
x %= 7;
int y = x--;
cout << x << " " << y << endl;''',
    expect="3 4",
    why="x goes 5, 6, 9, 18, then 18 % 7 = 4. `y = x--` stores the **old** value in y (4) and then decreases x to 3.")

add(D, "predict", "Characters are numbers", "Medium",
    q="What does this print?",
    body='''char c = 'A';
c = c + 2;
cout << c << " " << (int)c << endl;
char d = 'a' + 3;
cout << d << " " << '9' - '0' << endl;''',
    expect="C 67\nd 9",
    why="A char stores a code: 'A' is 65, so 'A' + 2 is 'C' (67). 'a' + 3 is 'd'. "
        "`'9' - '0'` converts a digit character to its value: 9.")

add(D, "trace", "Trace three assignments", "Easy",
    q="Trace the variables after each line.",
    body='''int a = 4, b = 7, c;
c = a + b;     // line 1
a = c - a;     // line 2
b = c - b;     // line 3
c = a * 2;     // line 4''',
    cols=["line", "a", "b", "c"],
    trace_body='''int a = 4, b = 7, c = 0;
c = a + b;  cout << 1 << "\\t" << a << "\\t" << b << "\\t" << c << endl;
a = c - a;  cout << 2 << "\\t" << a << "\\t" << b << "\\t" << c << endl;
b = c - b;  cout << 3 << "\\t" << a << "\\t" << b << "\\t" << c << endl;
c = a * 2;  cout << 4 << "\\t" << a << "\\t" << b << "\\t" << c << endl;''',
    why="Lines 2 and 3 swap a and b using their sum, without a third variable.")

add(D, "bug", "The average is wrong", "Medium",
    q="The average of 7, 8 and 8 should be 7.66667. What is wrong? Fix it.",
    body='''int a = 7, b = 8, c = 8;
double avg = (a + b + c) / 3;
cout << avg << endl;''',
    fixed='''int a = 7, b = 8, c = 8;
double avg = (a + b + c) / 3.0;
cout << avg << endl;''',
    buggy_out="7", expect="7.66667",
    why="`(a + b + c) / 3` is an **int** division: 23 / 3 = 7, then 7 is stored in the double. "
        "Divide by `3.0` (or cast) so the division itself is done with decimals.")

add(D, "write", "Seconds to minutes and seconds", "Easy",
    task='Read a number of seconds and display it as minutes and seconds, e.g. 135 gives "2 min 15 s".',
    runs=[[135], [59], [3600]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int total;                               // seconds typed by the user
    cout << "Enter seconds: ";
    cin >> total;
    int minutes = total / 60;                // whole minutes
    int seconds = total % 60;                // seconds left over
    cout << minutes << " min " << seconds << " s" << endl;
    return 0;
}
''')

add(D, "write", "Celsius to Fahrenheit", "Easy",
    task="Read a temperature in Celsius (it may have decimals) and display it in Fahrenheit: F = C x 9 / 5 + 32.",
    runs=[[100], [-40], [36.6]],
    full='''#include <iostream>
using namespace std;

int main()
{
    double c;                                // Celsius
    cout << "Enter Celsius: ";
    cin >> c;
    double f = c * 9 / 5 + 32;               // c is double: decimal maths
    cout << "Fahrenheit: " << f << endl;
    return 0;
}
''')

add(D, "write", "Reverse a three-digit number", "Medium",
    task="Read a number from 100 to 999 and display its digits in reverse order, using only `/` and `%`. 472 gives 274.",
    runs=[[472], [120]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int n;
    cout << "Enter a 3-digit number: ";
    cin >> n;
    int units = n % 10;                      // last digit
    int tens = (n / 10) % 10;                // middle digit
    int hundreds = n / 100;                  // first digit
    cout << "Reversed: " << units << tens << hundreds << endl;
    return 0;
}
''')

add(D, "write", "Swap two values", "Easy",
    task="Read two whole numbers into `a` and `b`, swap them using a third variable, and display both.",
    runs=[["3 9"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int a, b;
    cout << "Enter a and b: ";
    cin >> a >> b;
    int temp = a;                            // keep a safe
    a = b;
    b = temp;
    cout << "a = " << a << ", b = " << b << endl;
    return 0;
}
''')

add(D, "concept", "Which type?", "Easy",
    q="Choose a type (`int`, `double`, `char`, `bool`, `string`) for: (a) a number of students, (b) an average mark, "
      "(c) a grade letter, (d) whether a student passed, (e) a student's name.",
    answer="(a) `int`, (b) `double`, (c) `char`, (d) `bool`, (e) `string` (needs `#include <string>`).",
    why="Counts are whole numbers; averages need decimals; one character fits in a `char`; yes/no is a `bool`.")

# =============================================================================
# 02 CONDITIONS
# =============================================================================
D = "02-conditions"
add(D, "predict", "Grade with else if", "Easy",
    q="What does this print?",
    body='''int mark = 74;
if (mark >= 90)
    cout << "A";
else if (mark >= 80)
    cout << "B";
else if (mark >= 70)
    cout << "C";
else
    cout << "F";
cout << endl;''',
    expect="C",
    why="Conditions are tested **top to bottom** and only the first true branch runs: 74 >= 70 is the first true one.")

add(D, "predict", "Separate ifs vs else if", "Medium",
    q="What does this print?",
    body='''int t = 35;
if (t > 30) cout << "hot ";
if (t > 20) cout << "warm ";
if (t > 10) cout << "mild ";
cout << endl;
if (t > 30) cout << "hot ";
else if (t > 20) cout << "warm ";
cout << endl;''',
    expect="hot warm mild \nhot ",
    why="Three separate `if`s are **all** tested, so three words print. With `else if`, only the first true branch runs.")

add(D, "predict", "Evaluate the conditions", "Medium",
    q="Each line prints 1 (true) or 0 (false). What does it print?",
    body='''int a = 5, b = 10, c = 0;
cout << (a < b && b < 20) << endl;
cout << (a > b || c == 0) << endl;
cout << (!(a == 5) || b > 5 && c > 0) << endl;
cout << (a > 1 && a < 4 || b % 2 == 0) << endl;''',
    expect="1\n1\n0\n1",
    why="`!` first, then `&&`, then `||`. Line 3: !true is false; `b > 5 && c > 0` is false; false || false is false. "
        "Line 4: (false) || (true) is true.")

add(D, "predict", "Missing braces", "Hard",
    q="What does this print? Look at the indentation **and** at the braces.",
    body='''int x = 3;
if (x > 5)
    cout << "big" << endl;
    cout << "checked" << endl;
if (x % 2 == 1)
{
    cout << "odd" << endl;
}''',
    expect="checked\nodd",
    why="Without braces an `if` controls **one** statement. The indented `checked` line is not part of the `if`: it always runs.")

add(D, "bug", "= instead of ==", "Medium",
    q="With x = 3 this prints \"x is ten\". Why? Fix it.",
    body='''int x = 3;
if (x = 10)
    cout << "x is ten" << endl;
else
    cout << "x is not ten" << endl;''',
    fixed='''int x = 3;
if (x == 10)
    cout << "x is ten" << endl;
else
    cout << "x is not ten" << endl;''',
    buggy_out="x is ten", expect="x is not ten",
    why="`x = 10` **assigns** 10 to x, and the value 10 counts as true. `==` compares. It compiles, so only testing shows it.")

add(D, "predict", "switch without break", "Medium",
    q="What does this print?",
    body='''int day = 2;
switch (day)
{
case 1: cout << "Mon ";
case 2: cout << "Tue ";
case 3: cout << "Wed ";
    break;
default: cout << "Other ";
}
cout << endl;''',
    expect="Tue Wed ",
    why="The switch jumps to `case 2` and keeps going (**falls through**) until a `break`.")

add(D, "write", "Even or odd", "Easy",
    task='Read a whole number and display "even" or "odd".',
    runs=[[14], [-7]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int n;
    cout << "Enter a number: ";
    cin >> n;
    if (n % 2 == 0)                          // remainder 0: even
        cout << "even" << endl;
    else
        cout << "odd" << endl;
    return 0;
}
''',
    note="`-7 % 2` is -1, not 1: test `== 0`, never `== 1`, to cover negatives.")

add(D, "write", "Largest of three", "Easy",
    task="Read three whole numbers and display the largest.",
    runs=[["4 9 2"], ["8 8 3"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int a, b, c;
    cout << "Enter three numbers: ";
    cin >> a >> b >> c;
    int largest = a;                         // assume a, then check
    if (b > largest) largest = b;
    if (c > largest) largest = c;
    cout << "Largest: " << largest << endl;
    return 0;
}
''')

add(D, "write", "Leap year", "Medium",
    task="A year is a leap year if it is divisible by 4, except years divisible by 100 that are not divisible by 400. Read a year and display \"leap\" or \"not leap\".",
    runs=[[2024], [1900], [2000]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int y;
    cout << "Enter a year: ";
    cin >> y;
    bool leap = (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
    if (leap)
        cout << "leap" << endl;
    else
        cout << "not leap" << endl;
    return 0;
}
''')

add(D, "write", "Letter grade with validation", "Medium",
    task='Read a mark. If it is not from 0 to 100 display "Invalid mark.". Otherwise display A (90+), B (80+), C (70+), D (60+) or F.',
    runs=[[85], [101], [60]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int m;
    cout << "Enter mark: ";
    cin >> m;
    if (m < 0 || m > 100)
        cout << "Invalid mark." << endl;
    else if (m >= 90) cout << "A" << endl;
    else if (m >= 80) cout << "B" << endl;
    else if (m >= 70) cout << "C" << endl;
    else if (m >= 60) cout << "D" << endl;
    else cout << "F" << endl;
    return 0;
}
''')

add(D, "write", "Calculator with switch", "Medium",
    task="Read a number, an operator (+ - * /) and another number. Display the result. "
         'Division by zero displays "Cannot divide by zero."; any other operator "Unknown operator.".',
    runs=[["12 * 4"], ["9 / 0"], ["7 % 2"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    double a, b;
    char op;
    cout << "Enter a op b: ";
    cin >> a >> op >> b;
    switch (op)
    {
    case '+': cout << a + b << endl; break;
    case '-': cout << a - b << endl; break;
    case '*': cout << a * b << endl; break;
    case '/':
        if (b == 0) cout << "Cannot divide by zero." << endl;
        else cout << a / b << endl;
        break;
    default: cout << "Unknown operator." << endl;
    }
    return 0;
}
''')

add(D, "write", "Type of triangle", "Hard",
    task='Read three side lengths. Display "invalid" if any side is 0 or less or if one side is at least the sum of the other two; '
         'otherwise "equilateral", "isosceles" or "scalene".',
    runs=[["3 3 3"], ["5 5 8"], ["1 2 3"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int a, b, c;
    cout << "Enter three sides: ";
    cin >> a >> b >> c;
    if (a <= 0 || b <= 0 || c <= 0 || a >= b + c || b >= a + c || c >= a + b)
        cout << "invalid" << endl;
    else if (a == b && b == c)
        cout << "equilateral" << endl;
    else if (a == b || b == c || a == c)
        cout << "isosceles" << endl;
    else
        cout << "scalene" << endl;
    return 0;
}
''')

add(D, "concept", "Choose test inputs", "Medium",
    q="A program prints a grade from a mark (A for 90 to 100, ..., invalid outside 0 to 100). "
      "Which marks would you test, and why?",
    answer="One mark inside each grade (e.g. 95, 85, 75, 65, 30); each **boundary** (90, 89, 80, 79, ..., 60, 59); "
           "the ends of the valid range (0 and 100); and invalid marks just outside (-1 and 101).",
    why="Most mistakes are at the boundaries: `>` written instead of `>=`, or a missing validation.")

# =============================================================================
# 03 LOOPS
# =============================================================================
D = "03-loops"
add(D, "predict", "A for loop that adds", "Easy",
    q="What does this print?",
    body='''int sum = 0;
for (int i = 1; i <= 5; i++)
    sum += i * 2;
cout << sum << endl;''',
    expect="30",
    why="It adds 2 + 4 + 6 + 8 + 10 = 30.")

add(D, "count", "How many times? (step 3)", "Easy",
    q="How many times does the body run? What is i after the loop?",
    body='''int i;
for (i = 0; i < 20; i += 3)
{
    // body
}''',
    count_body='''int i, runs = 0;
for (i = 0; i < 20; i += 3) runs++;
cout << runs << " " << i << endl;''',
    expect="7 21",
    why="i takes 0, 3, 6, 9, 12, 15, 18: **7 runs**. Then i becomes 21, the test 21 < 20 fails and the loop stops with i = 21.")

add(D, "predict", "while: doubling", "Easy",
    q="What does this print?",
    body='''int x = 1, steps = 0;
while (x < 100)
{
    x *= 2;
    steps++;
}
cout << x << " " << steps << endl;''',
    expect="128 7",
    why="x: 2, 4, 8, 16, 32, 64, 128. After 7 steps x = 128 and 128 < 100 is false.")

add(D, "predict", "do-while runs at least once", "Medium",
    q="What does this print?",
    body='''int n = 50;
do
{
    cout << n << " ";
    n += 10;
} while (n < 40);
cout << endl;
int k = 50;
while (k < 40)
{
    cout << k << " ";
    k += 10;
}
cout << "done" << endl;''',
    expect="50 \ndone",
    why="A `do ... while` runs the body **before** testing, so it prints 50 once. The `while` tests first and never runs.")

add(D, "trace", "Trace a while loop", "Medium",
    q="Trace `a`, `b` and the test at each check of the condition. What is printed?",
    body='''int a = 48, b = 18;
while (b != 0)
{
    int r = a % b;
    a = b;
    b = r;
}
cout << a << endl;''',
    cols=["check", "a", "b", "b != 0?"],
    trace_body='''int a = 48, b = 18, k = 1;
while (true)
{
    cout << k++ << "\\t" << a << "\\t" << b << "\\t" << (b != 0 ? "true" : "false: stop") << endl;
    if (b == 0) break;
    int r = a % b; a = b; b = r;
}
cout << "output\\t" << a << "\\t\\t" << endl;''',
    why="This is Euclid's algorithm: it prints the greatest common divisor of 48 and 18, which is 6.")

add(D, "bug", "Off by one", "Easy",
    q="This should print 1 to 10 on one line. What is wrong? Fix it.",
    body='''for (int i = 1; i < 10; i++)
    cout << i << " ";
cout << endl;''',
    fixed='''for (int i = 1; i <= 10; i++)
    cout << i << " ";
cout << endl;''',
    buggy_out="1 2 3 4 5 6 7 8 9 ", expect="1 2 3 4 5 6 7 8 9 10 ",
    why="`i < 10` stops **before** 10. Count the runs: from 1 to 10 inclusive needs `<=`.")

add(D, "bug", "The loop never ends", "Medium",
    q="This should print 5 4 3 2 1 and stop, but it never ends. Fix it.",
    body='''int n = 5;
while (n > 0)
{
    cout << n << " ";
}
cout << endl;''',
    fixed='''int n = 5;
while (n > 0)
{
    cout << n << " ";
    n--;                 // the update was missing
}
cout << endl;''',
    buggy_out=None, expect="5 4 3 2 1 ",
    why="Nothing inside the loop changes `n`, so `n > 0` stays true for ever. Every loop needs a step towards its end.")

add(D, "write", "Sum from 1 to n", "Easy",
    task="Read n (1 or more) and display 1 + 2 + ... + n with a loop.",
    runs=[[10], [1]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int n, sum = 0;                          // a sum starts at 0
    cout << "Enter n: ";
    cin >> n;
    for (int i = 1; i <= n; i++)
        sum += i;
    cout << "Sum: " << sum << endl;
    return 0;
}
''')

add(D, "write", "Factorial", "Easy",
    task="Read n (0 to 12) and display n! = 1 x 2 x ... x n (0! is 1).",
    runs=[[5], [0]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int n;
    cout << "Enter n: ";
    cin >> n;
    int product = 1;                         // a product starts at 1
    for (int i = 2; i <= n; i++)
        product *= i;
    cout << n << "! = " << product << endl;
    return 0;
}
''')

add(D, "write", "Count the digits", "Medium",
    task="Read a positive whole number and display how many digits it has, using a loop with `/ 10`.",
    runs=[[40372], [7]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int n, digits = 0;
    cout << "Enter a positive number: ";
    cin >> n;
    do
    {
        n = n / 10;                          // remove the last digit
        digits++;
    } while (n > 0);
    cout << "Digits: " << digits << endl;
    return 0;
}
''')

add(D, "write", "Ask again until valid", "Medium",
    task='Ask "Enter a mark (0 to 100): " again and again until the mark is valid, then display it.',
    runs=[[-5, 120, 75]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int mark;
    do
    {
        cout << "Enter a mark (0 to 100): ";
        cin >> mark;
    } while (mark < 0 || mark > 100);        // repeat while INVALID
    cout << "Mark accepted: " << mark << endl;
    return 0;
}
''')

add(D, "write", "Average until -1", "Medium",
    task="Read marks until the user types -1. Display how many marks and their average (with decimals). If there are none, say so.",
    runs=[["70 85 90 -1"], ["-1"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int mark, count = 0, sum = 0;
    cout << "Enter marks, -1 to stop: ";
    cin >> mark;
    while (mark != -1)                       // -1 is the sentinel
    {
        sum += mark;
        count++;
        cin >> mark;
    }
    if (count == 0)
        cout << "No marks." << endl;
    else
        cout << count << " marks, average " << (double)sum / count << endl;
    return 0;
}
''')

add(D, "predict", "Nested loops: a pattern", "Medium",
    q="What does this print?",
    body='''for (int i = 1; i <= 4; i++)
{
    for (int j = 1; j <= i; j++)
        cout << "*";
    cout << endl;
}''',
    expect="*\n**\n***\n****",
    why="The inner loop runs i times, so row i has i stars. `endl` is outside the inner loop: one per row.")

add(D, "count", "Nested loops: how many?", "Medium",
    q="How many times does `count++` run when n = 6?",
    body='''int count = 0;
for (int i = 1; i <= n; i++)
    for (int j = i; j <= n; j++)
        count++;''',
    count_body='''int n = 6, count = 0;
for (int i = 1; i <= n; i++)
    for (int j = i; j <= n; j++)
        count++;
cout << count << endl;''',
    expect="21",
    why="For i = 1 the inner loop runs 6 times, then 5, 4, 3, 2, 1: 6 + 5 + 4 + 3 + 2 + 1 = 21 = 6 x 7 / 2.")

add(D, "predict", "break and continue", "Hard",
    q="What does this print?",
    body='''for (int i = 1; i <= 10; i++)
{
    if (i % 3 == 0)
        continue;
    if (i > 7)
        break;
    cout << i << " ";
}
cout << endl;''',
    expect="1 2 4 5 7 ",
    why="`continue` skips the rest of this run (3 and 6 are not printed). At i = 8, `break` leaves the loop.")

add(D, "write", "Multiplication table", "Easy",
    task="Read n and display the table of n from n x 1 to n x 10, one line each, like \"7 x 3 = 21\".",
    runs=[[7]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int n;
    cout << "Enter n: ";
    cin >> n;
    for (int i = 1; i <= 10; i++)
        cout << n << " x " << i << " = " << n * i << endl;
    return 0;
}
''')

# =============================================================================
# 04 FUNCTIONS
# =============================================================================
D = "04-functions"
add(D, "predict", "Value parameters are copies", "Medium",
    q="What does this print?",
    full='''#include <iostream>
using namespace std;

void addTen(int x)
{
    x = x + 10;
    cout << "inside: " << x << endl;
}

int main()
{
    int n = 5;
    addTen(n);
    cout << "outside: " << n << endl;
    return 0;
}
''',
    expect="inside: 15\noutside: 5",
    why="`x` is a **copy** of n. Changing the copy does not change n. To change n, return a value or use `int& x`.")

add(D, "predict", "Return values in expressions", "Medium",
    q="What does this print?",
    full='''#include <iostream>
using namespace std;

int square(int x)
{
    return x * x;
}

int twicePlus(int x)
{
    return 2 * x + 1;
}

int main()
{
    cout << square(3) + twicePlus(4) << endl;
    cout << square(twicePlus(1)) << endl;
    cout << twicePlus(square(2) - 5) << endl;
    return 0;
}
''',
    expect="18\n9\n-1",
    why="Work from the inside out: 9 + 9 = 18; twicePlus(1) = 3 and 3 x 3 = 9; square(2) - 5 = -1 and 2 x -1 + 1 = -1.")

add(D, "write", "maxOf", "Easy",
    task="Write `int maxOf(int a, int b)` that returns the larger value. In main, read three numbers and display the largest using only maxOf.",
    runs=[["4 11 7"]],
    full='''#include <iostream>
using namespace std;

// Returns the larger of a and b.
int maxOf(int a, int b)
{
    if (a > b) return a;
    return b;
}

int main()
{
    int x, y, z;
    cout << "Enter three numbers: ";
    cin >> x >> y >> z;
    cout << "Largest: " << maxOf(maxOf(x, y), z) << endl;
    return 0;
}
''')

add(D, "write", "isPrime", "Medium",
    task="Write `bool isPrime(int n)` (true when n > 1 has no divisor from 2 to n - 1). Display the primes up to 30.",
    runs=[[]],
    full='''#include <iostream>
using namespace std;

// True when n is a prime number.
bool isPrime(int n)
{
    if (n < 2) return false;
    for (int d = 2; d * d <= n; d++)
        if (n % d == 0) return false;        // found a divisor
    return true;
}

int main()
{
    for (int n = 1; n <= 30; n++)
        if (isPrime(n)) cout << n << " ";
    cout << endl;
    return 0;
}
''',
    note="Testing divisors up to the square root (`d * d <= n`) is enough and much faster.")

add(D, "write", "average of three", "Easy",
    task="Write `double average(int a, int b, int c)`. In main read three marks and display their average.",
    runs=[["7 8 8"]],
    full='''#include <iostream>
using namespace std;

// Average with decimals.
double average(int a, int b, int c)
{
    return (a + b + c) / 3.0;                // 3.0: decimal division
}

int main()
{
    int a, b, c;
    cout << "Enter three marks: ";
    cin >> a >> b >> c;
    cout << "Average: " << average(a, b, c) << endl;
    return 0;
}
''')

add(D, "predict", "A function called in a loop", "Medium",
    q="What does this print?",
    full='''#include <iostream>
using namespace std;

int digitSum(int n)
{
    int s = 0;
    while (n > 0)
    {
        s += n % 10;
        n /= 10;
    }
    return s;
}

int main()
{
    for (int n = 18; n <= 21; n++)
        cout << digitSum(n) << " ";
    cout << endl;
    return 0;
}
''',
    expect="9 10 2 3 ",
    why="digitSum adds the digits: 1+8 = 9, 1+9 = 10, 2+0 = 2, 2+1 = 3.")

add(D, "bug", "The function forgets to return", "Medium",
    q="`cube(3)` should be 27, but the program prints 3. What is wrong? Fix it.",
    full='''#include <iostream>
using namespace std;

void cube(int x)
{
    int result = x * x * x;
}

int main()
{
    int n = 3;
    cube(n);
    cout << n << endl;
    return 0;
}
''',
    fixed_full='''#include <iostream>
using namespace std;

int cube(int x)
{
    return x * x * x;
}

int main()
{
    int n = 3;
    cout << cube(n) << endl;
    return 0;
}
''',
    buggy_out="3", expect="27",
    why="`result` is a local variable: it disappears when the function ends. The function must be `int` and `return` the value, "
        "and main must **use** the returned value.")

add(D, "write", "power with a loop", "Easy",
    task="Write `int power(int base, int exp)` using a loop (no pow). Read base and exponent (0 or more) and display the result.",
    runs=[["2 10"], ["5 0"]],
    full='''#include <iostream>
using namespace std;

// base multiplied by itself exp times.
int power(int base, int exp)
{
    int result = 1;
    for (int i = 1; i <= exp; i++)
        result *= base;
    return result;
}

int main()
{
    int b, e;
    cout << "Enter base and exponent: ";
    cin >> b >> e;
    cout << b << "^" << e << " = " << power(b, e) << endl;
    return 0;
}
''')

add(D, "predict", "Reference parameters", "Hard",
    q="What does this print? Notice the `&`.",
    full='''#include <iostream>
using namespace std;

void swapValues(int& a, int& b)
{
    int t = a;
    a = b;
    b = t;
}

int main()
{
    int x = 1, y = 2;
    swapValues(x, y);
    cout << x << " " << y << endl;
    return 0;
}
''',
    expect="2 1",
    why="With `int&` the parameter **is** the caller's variable (not a copy), so the swap is visible in main.")

add(D, "write", "Menu calling functions", "Hard",
    task='Ask "Choose (1 square, 2 cube): " then a number. Call `int square(int)` or `int cube(int)`. Any other choice: "Invalid choice.".',
    runs=[["1 7"], ["2 3"], ["5 2"]],
    full='''#include <iostream>
using namespace std;

int square(int x) { return x * x; }
int cube(int x)   { return x * x * x; }

int main()
{
    int choice, n;
    cout << "Choose (1 square, 2 cube): ";
    cin >> choice;
    cout << "Enter n: ";
    cin >> n;
    switch (choice)
    {
    case 1: cout << square(n) << endl; break;
    case 2: cout << cube(n) << endl; break;
    default: cout << "Invalid choice." << endl;
    }
    return 0;
}
''')

# =============================================================================
# 05 STRINGS AND CHARS
# =============================================================================
D = "05-strings"
add(D, "predict", "length, substr, [ ]", "Easy",
    q="What does this print?",
    body='''string s = "ENGINEERING";
cout << s.length() << endl;
cout << s[0] << s[6] << endl;
cout << s.substr(3, 4) << endl;
cout << s.substr(8) << endl;''',
    expect="11\nEE\nINEE\nING",
    why="Positions start at **0**. `substr(start, length)`; `substr(start)` goes to the end.")

add(D, "predict", "Joining strings", "Easy",
    q="What does this print?",
    body='''string first = "Ada", last = "Lovelace";
string full = first + " " + last;
cout << full << " " << full.length() << endl;
string initials = full.substr(0, 1) + last.substr(0, 1);
cout << initials << endl;''',
    expect="Ada Lovelace 12\nAL",
    why="`+` joins strings. The space counts in the length: 3 + 1 + 8 = 12.")

add(D, "predict", "find", "Medium",
    q="What does this print?",
    body='''string email = "s2026@uni.ae";
int at = email.find('@');
cout << at << endl;
cout << email.substr(0, at) << endl;
cout << email.substr(at + 1) << endl;''',
    expect="5\ns2026\nuni.ae",
    why="`find` returns the position of the first match. Everything before it is `substr(0, at)`, everything after is `substr(at + 1)`.")

add(D, "write", "Count the vowels", "Medium",
    task="Read one word (lower case) and display how many vowels (a, e, i, o, u) it has.",
    runs=[["programming"], ["rhythm"]],
    full='''#include <iostream>
#include <string>
using namespace std;

int main()
{
    string w;
    cout << "Enter a word: ";
    cin >> w;
    int vowels = 0;
    for (int i = 0; i < (int)w.length(); i++)
    {
        char c = w[i];
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u')
            vowels++;
    }
    cout << "Vowels: " << vowels << endl;
    return 0;
}
''')

add(D, "write", "Reverse a word", "Medium",
    task="Read a word and display it backwards.",
    runs=[["stressed"]],
    full='''#include <iostream>
#include <string>
using namespace std;

int main()
{
    string w, r = "";
    cout << "Enter a word: ";
    cin >> w;
    for (int i = (int)w.length() - 1; i >= 0; i--)
        r += w[i];                           // add characters from the end
    cout << "Reversed: " << r << endl;
    return 0;
}
''')

add(D, "write", "Palindrome", "Hard",
    task='Read a word and display "palindrome" if it reads the same both ways, otherwise "not a palindrome". Use two positions moving inwards.',
    runs=[["level"], ["levels"]],
    full='''#include <iostream>
#include <string>
using namespace std;

int main()
{
    string w;
    cout << "Enter a word: ";
    cin >> w;
    int low = 0, high = (int)w.length() - 1;
    bool same = true;
    while (low < high && same)
    {
        if (w[low] != w[high]) same = false;
        low++;
        high--;
    }
    cout << (same ? "palindrome" : "not a palindrome") << endl;
    return 0;
}
''')

add(D, "predict", "Looping over characters", "Medium",
    q="What does this print?",
    body='''for (char c = 'a'; c <= 'e'; c++)
    cout << c;
cout << endl;
string code = "B7";
cout << (char)(code[0] + 1) << code[1] - '0' + 1 << endl;''',
    expect="abcde\nC8",
    why="chars can be counted like numbers. 'B' + 1 is 'C'; the digit '7' minus '0' is 7, plus 1 is 8.")

add(D, "write", "Capitalise the first letter", "Easy",
    task="Read a word in lower case and display it with a capital first letter. Use `toupper` from `<cctype>`.",
    runs=[["dubai"]],
    full='''#include <iostream>
#include <string>
#include <cctype>
using namespace std;

int main()
{
    string w;
    cout << "Enter a word: ";
    cin >> w;
    w[0] = toupper(w[0]);                    // change only position 0
    cout << w << endl;
    return 0;
}
''')

# =============================================================================
# 06 PROBLEM SOLVING
# =============================================================================
D = "06-problem-solving"
add(D, "trace", "Trace pseudocode with a WHILE", "Medium",
    q="Trace `n` and `steps` for n = 10. What is output?",
    pseudo='''SET n = 10
SET steps = 0
WHILE n <> 1
    IF n MOD 2 = 0 THEN
        SET n = n / 2
    ELSE
        SET n = 3 * n + 1
    ENDIF
    SET steps = steps + 1
ENDWHILE
OUTPUT steps''',
    cols=["n", "steps"],
    trace_body='''int n = 10, steps = 0;
cout << n << "\\t" << steps << endl;
while (n != 1)
{
    if (n % 2 == 0) n = n / 2; else n = 3 * n + 1;
    steps++;
    cout << n << "\\t" << steps << endl;
}
cout << "output\\t" << steps << endl;''',
    why="Halve even numbers, triple-plus-one odd numbers, until n is 1.")

add(D, "write", "From pseudocode to C++", "Medium",
    task="Translate into C++:\n\n```text\nINPUT n\nSET largest = -1\nFOR i = 1 TO n\n    INPUT x\n    IF x > largest THEN\n        SET largest = x\n    ENDIF\nENDFOR\nOUTPUT largest\n```",
    runs=[["4 12 7 30 9"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int n, x, largest = -1;
    cout << "Enter n then the values: ";
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        cin >> x;
        if (x > largest)
            largest = x;
    }
    cout << largest << endl;
    return 0;
}
''')

add(D, "concept", "Write the pseudocode", "Medium",
    q="Write pseudocode that reads n numbers and outputs how many are positive and how many are negative (zeros are not counted).",
    answer="```text\nINPUT n\nSET pos = 0\nSET neg = 0\nFOR i = 1 TO n\n    INPUT x\n    IF x > 0 THEN\n        SET pos = pos + 1\n"
           "    ELSE IF x < 0 THEN\n        SET neg = neg + 1\n    ENDIF\nENDFOR\nOUTPUT pos, neg\n```",
    why="Two counters start at 0 before the loop; one decision with two branches inside the loop.")

add(D, "concept", "Read a flowchart", "Easy",
    q="Follow the flowchart with input 7. What is output?",
    flow='''flowchart TD
  S([Start]) --> I[/Input n/]
  I --> A["total = 0, i = 1"]
  A --> C{"i <= n?"}
  C -- yes --> E{"i MOD 2 = 1?"}
  E -- yes --> T["total = total + i"]
  E -- no --> N["i = i + 1"]
  T --> N
  N --> C
  C -- no --> O[/Output total/]
  O --> X([End])''',
    answer="**16**: it adds the odd numbers 1 + 3 + 5 + 7.",
    why="The diamond `i MOD 2 = 1` sends only odd values of i to the box that adds them.")

add(D, "count", "Counting the work of nested loops", "Medium",
    q="For n = 8, how many times is `x++` executed?",
    body='''int x = 0;
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
        x++;''',
    count_body='''int n = 8, x = 0;
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
        x++;
cout << x << endl;''',
    expect="64",
    why="The inner loop runs n times for each of the n values of i: n x n = 64. Doubling n makes the work 4 times bigger.")

add(D, "count", "Counting a halving loop", "Medium",
    q="For n = 1000, how many times does the loop body run?",
    body='''int steps = 0;
while (n > 1)
{
    n = n / 2;
    steps++;
}''',
    count_body='''int n = 1000, steps = 0;
while (n > 1) { n = n / 2; steps++; }
cout << steps << endl;''',
    expect="9",
    why="n: 500, 250, 125, 62, 31, 15, 7, 3, 1. Halving needs about log2(n) steps: very few even for a large n.")

add(D, "concept", "Find the error in the pseudocode", "Medium",
    q="This should output the sum of the numbers from 1 to n. Find and fix the error.\n\n```text\nINPUT n\nSET i = 1\nWHILE i <= n\n    SET sum = sum + i\n    SET i = i + 1\nENDWHILE\nOUTPUT sum\n```",
    answer="`sum` is never set before the loop. Add `SET sum = 0` before the `WHILE`.",
    why="Every counter or total must be **initialised** before the loop that updates it.")

add(D, "concept", "Algorithm properties", "Easy",
    q="Give three properties every algorithm must have, with a one-line example of breaking each.",
    answer="**Finite**: it must stop (a loop with no update never stops). **Definite**: each step is unambiguous "
           "(\"add some numbers\" is not). **Effective with input/output**: it produces the required output from its input "
           "(a search that never reports the result is useless).",
    why="These are the usual textbook properties: finiteness, definiteness, input, output, effectiveness.")

# =============================================================================
# 07 MOCK MIDTERM
# =============================================================================
D = "07-mock-midterm"
add(D, "predict", "Mixed: time and strings", "Medium",
    q="What does this print?",
    body='''int t = 4000;
int h = t / 3600, m = t % 3600 / 60, s = t % 60;
cout << h << ":" << m << ":" << s << endl;
string label = "T" + to_string(h * 100 + m);
cout << label << " " << label.length() << endl;''',
    expect="1:6:40\nT106 4",
    why="4000 = 1 x 3600 + 400; 400 / 60 = 6 and 4000 % 60 = 40. `to_string(106)` is \"106\".")

add(D, "predict", "Mixed: loop and condition", "Medium",
    q="What does this print?",
    body='''int count = 0, total = 0;
for (int i = 1; i <= 20; i++)
{
    if (i % 4 == 0 || i % 6 == 0)
    {
        count++;
        total += i;
    }
}
cout << count << " " << total << endl;''',
    expect="7 84",
    why="Multiples of 4 or 6 up to 20: 4, 6, 8, 12, 16, 18, 20 (12 only once): 7 numbers, sum 84.")

add(D, "bug", "Mixed: three bugs", "Hard",
    q="This should read n and print the average of the even numbers from 1 to n (n = 9 gives 5). Find three bugs.",
    full='''#include <iostream>
using namespace std;

int main()
{
    int n, sum, count = 0;
    cin >> n;
    for (int i = 1; i < n; i++)
        if (i % 2 == 0)
            sum += i;
            count++;
    cout << sum / count << endl;
    return 0;
}
''',
    fixed_full='''#include <iostream>
using namespace std;

int main()
{
    int n, sum = 0, count = 0;               // 1: sum = 0
    cin >> n;
    for (int i = 1; i <= n; i++)             // 2: <= n
        if (i % 2 == 0)
        {                                    // 3: braces
            sum += i;
            count++;
        }
    cout << (double)sum / count << endl;
    return 0;
}
''',
    inputs=[9], buggy_out=None, expect="5",
    why="Bug 1: `sum` is not initialised. Bug 2: `i < n` skips n. Bug 3: without braces `count++` runs for **every** i. "
        "The cast keeps decimals when the average is not whole.")

add(D, "write", "Mock: number classifier", "Medium",
    task='Read whole numbers until 0. Display how many were positive, how many negative, and the largest positive (or "none").',
    runs=[["5 -3 12 -8 7 0"], ["-1 -2 0"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    int x, pos = 0, neg = 0, best = 0;
    cout << "Enter numbers, 0 to stop: ";
    cin >> x;
    while (x != 0)
    {
        if (x > 0) { pos++; if (x > best) best = x; }
        else neg++;
        cin >> x;
    }
    cout << "Positive: " << pos << ", negative: " << neg << endl;
    if (pos == 0) cout << "Largest positive: none" << endl;
    else cout << "Largest positive: " << best << endl;
    return 0;
}
''')

add(D, "write", "Mock: shipping cost", "Medium",
    task="Read a weight in kg (decimals allowed) and a zone (1 to 3). Cost = 10 AED + 4 AED per kg; zone 2 adds 15 AED, zone 3 adds 30 AED. "
         'Invalid zone: "Invalid zone.". Display "Cost: x AED".',
    runs=[["2.5 1"], ["4 3"], ["1 7"]],
    full='''#include <iostream>
using namespace std;

int main()
{
    double kg;
    int zone;
    cout << "Enter weight (kg) and zone: ";
    cin >> kg >> zone;
    double cost = 10 + 4 * kg;
    switch (zone)
    {
    case 1: break;
    case 2: cost += 15; break;
    case 3: cost += 30; break;
    default:
        cout << "Invalid zone." << endl;
        return 0;
    }
    cout << "Cost: " << cost << " AED" << endl;
    return 0;
}
''')

add(D, "write", "Mock: perfect numbers", "Hard",
    task="Write `int sumDivisors(int n)` (sum of the divisors of n smaller than n). A number is perfect when sumDivisors(n) == n. Display the perfect numbers up to 1000.",
    runs=[[]],
    full='''#include <iostream>
using namespace std;

// Sum of the divisors of n that are smaller than n.
int sumDivisors(int n)
{
    int s = 0;
    for (int d = 1; d < n; d++)
        if (n % d == 0) s += d;
    return s;
}

int main()
{
    for (int n = 2; n <= 1000; n++)
        if (sumDivisors(n) == n) cout << n << " ";
    cout << endl;
    return 0;
}
''')

add(D, "trace", "Mock: trace a function call in a loop", "Hard",
    q="Trace i, f(i) and total. What is printed?",
    full='''#include <iostream>
using namespace std;

int f(int x)
{
    if (x % 2 == 0) return x / 2;
    return 3 * x;
}

int main()
{
    int total = 0;
    for (int i = 1; i <= 5; i++)
        total += f(i);
    cout << total << endl;
    return 0;
}
''',
    cols=["i", "f(i)", "total"],
    trace_full='''#include <iostream>
using namespace std;
int f(int x) { if (x % 2 == 0) return x / 2; return 3 * x; }
int main()
{
    int total = 0;
    for (int i = 1; i <= 5; i++) { total += f(i); cout << i << "\\t" << f(i) << "\\t" << total << endl; }
    cout << "output\\t\\t" << total << endl;
    return 0;
}
''',
    why="Odd i gives 3i, even i gives i / 2: 3 + 1 + 9 + 2 + 15 = 30.")


# =============================================================================
# FINAL-EXAM EXTENSION: extra exercise sets, one file per set (tools/ex_*.py).
# Each file defines register(add) and calls add(...) exactly like above.
# =============================================================================
DECKS += [
    ("08-arrays", "Arrays and vectors"),
    ("09-2d-arrays", "2D arrays and tables"),
    ("10-search-sort", "Searching and sorting"),
    ("11-functions-2", "Functions II: references, arrays as parameters, recursion"),
    ("12-mock-final", "Mock final: mixed exercises"),
]
EXTRA_SETS = ["ex_review_more", "ex_arrays", "ex_2d_arrays", "ex_search_sort",
              "ex_functions_2", "ex_mock_final"]

import importlib as _il  # noqa: E402
for _m in EXTRA_SETS:
    _il.import_module(_m).register(add)
