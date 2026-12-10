"""FORMAT EXAMPLES for the final-exam banks (not part of the site). Copy this shape.
Check with:  python3 tools/build_final.py --check final_example
"""


def register(add):
    # ---------------------------------------------------------------- kind "exam" (coding Q1, Q2, bonus)
    add("coding-q1", "exam", "Daily Rainfall", "Medium",
        marks=50,
        functions=["void sortDescending(int list[], int n)",
                   "int countAbove(const int list[], int n, int limit)"],
        task='''Sort and analyse the rainfall of several days.

**Input**

- Ask "Enter number of days (1 to 7): ". If it is not from 1 to 7, display "Invalid number of days." and end.
- Otherwise ask "Enter the rainfall: " and read one integer (0 to 200 mm) for each day, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the values into an array in `main`. The functions do not read input or display anything; `main` does that.
- `sortDescending` sorts the first n elements from the highest to the lowest. Write your own sort (selection or insertion sort); no library sort.
- `countAbove` returns how many of the first n elements are strictly greater than limit.
- Report 1: sort and display "Sorted:" followed by the values, each one after a space.
- Report 2: ask "Enter limit: " and display "Days above limit: " and the count.
''',
        tests=[  # (label, level, marks, inputs typed by the user: one list per run)
            ("Test 1: 0 days.", "Easy", 3, [0]),
            ("Test 2: report 2.", "Easy", 14, [4, 12, 0, 30, 7, 2, 10]),
            ("Test 3: report 2, none above.", "Easy", 11, [3, 5, 9, 1, 2, 20]),
            ("Test 4: report 1, equal values.", "Hard", 17, [5, 8, 15, 8, 0, 15, 1]),
        ],
        # hand-computed text that MUST appear in each run's output (a string or a list of strings)
        expect=["Invalid number of days.", "Days above limit: 2", "Days above limit: 0", "Sorted: 15 15 8 8 0"],
        full='''// Daily Rainfall: sorts the rainfall of up to 7 days or counts the days above a limit.
#include <iostream>
using namespace std;

// Sorts the first n values from highest to lowest (selection sort).
void sortDescending(int list[], int n)
{
    for (int i = 0; i < n - 1; i++)
    {
        int best = i;                          // index of the largest value found so far
        for (int j = i + 1; j < n; j++)
            if (list[j] > list[best])
                best = j;
        int temp = list[i];                    // swap it into position i
        list[i] = list[best];
        list[best] = temp;
    }
}

// Returns how many of the first n values are greater than limit.
int countAbove(const int list[], int n, int limit)
{
    int count = 0;                             // days above the limit
    for (int i = 0; i < n; i++)
        if (list[i] > limit)
            count++;
    return count;
}

int main()
{
    int n;                                     // number of days
    cout << "Enter number of days (1 to 7): ";
    cin >> n;
    if (n < 1 || n > 7)
    {
        cout << "Invalid number of days." << endl;
        return 0;
    }
    int rain[7];                               // rainfall of each day
    cout << "Enter the rainfall: ";
    for (int i = 0; i < n; i++)
        cin >> rain[i];
    int report;                                // 1 = sorted list, 2 = count
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)
    {
        sortDescending(rain, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << rain[i];
        cout << endl;
    }
    else
    {
        int limit;                             // threshold typed by the user
        cout << "Enter limit: ";
        cin >> limit;
        cout << "Days above limit: " << countAbove(rain, n, limit) << endl;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- kind "parts" (theory Q1: counting work)
    add("theory-q1", "parts", "Counting a triangle of work", "Medium",
        intro="""**Algorithm C7**

```text
SET count = 0
FOR i = 1 TO n
    FOR j = i TO n
        SET count = count + 1
    ENDFOR
ENDFOR
OUTPUT count
```""",
        parts=[
            dict(label="(a)", marks=10, text="What does Algorithm C7 output for n = 6? Explain how you found it.",
                 answer="**21.** For i = 1 the inner loop runs 6 times, then 5, 4, 3, 2, 1: 6 + 5 + 4 + 3 + 2 + 1 = 21.",
                 check_body="int n = 6, count = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = i; j <= n; j++)\n        count++;\ncout << count << endl;",
                 expect="21"),
            dict(label="(b)", marks=10, text="A loop starts with SET k = 81 and repeats SET k = k / 3 (whole division) while k > 1. How many times does it run? *Hint:* write down the values k takes.",
                 answer="**4 times.** k takes 81, 27, 9, 3, 1: four divisions, then k > 1 is false.",
                 check_body="int k = 81, runs = 0;\nwhile (k > 1) { k = k / 3; runs++; }\ncout << runs << endl;",
                 expect="4"),
        ],
        why="Inner loop starting at i: the counts go down by one each time. A loop that divides by 3 runs about log3(n) times.")

    # ---------------------------------------------------------------- kind "predict" with a full program (theory Q2(a))
    add("theory-q2a", "predict", "Money, words and loops", "Medium",
        q="Write the exact output of this program, one line for each comment (i) to (v).",
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int cents = 1234;                      // an amount in cents
    cout << cents / 100 << " " << cents % 100 << endl;   // (i)

    string code = "AB-2026";
    cout << code.length() << " " << code.substr(3) << " " << code[1] << endl;   // (ii)

    int x = 50, steps = 0;
    while (x > 10) { x -= 15; steps++; }
    cout << steps << " " << x << endl;     // (iii)

    int y = 100;
    do { y /= 4; } while (y > 50);
    cout << y << endl;                     // (iv)

    bool ok = (x < 0) && (steps == 3) || (y == 1);
    cout << ok << endl;                    // (v)
    return 0;
}
""",
        expect="12 34\n7 2026 B\n3 5\n25\n0",
        why="(i) / and % split cents. (ii) substr(3) runs to the end; code[1] is the 2nd character. (iii) 50, 35, 20, 5. "
            "(iv) the body runs once: 25 is not > 50. (v) && is done before ||: false && true = false, then false || false = 0.")

    # ---------------------------------------------------------------- kind "exam" with no functions (theory Q2(b))
    add("theory-q2b", "exam", "Parking ticket", "Medium",
        functions=[],
        task="""A car park charges **5 AED per started hour** (61 minutes cost 2 hours). Write a complete C++ program that reads
a parking time in minutes (ask again while it is 0 or negative) and prints the hours charged and the price.
*Hint:* the number of started hours is (minutes + 59) / 60 with int division.""",
        tests=[("Example 1", "Easy", 10, [61]), ("Example 2: invalid first.", "Medium", 15, [-5, 0, 180])],
        expect=["2 h = 10 AED", "3 h = 15 AED"],
        full="""// Parking ticket: reads a time in minutes and prints the hours charged and the price.
#include <iostream>
using namespace std;

int main()
{
    int minutes;                           // parking time typed by the user
    cout << "Enter minutes: ";
    cin >> minutes;
    while (minutes <= 0)                   // ask again while invalid
    {
        cout << "Enter minutes: ";
        cin >> minutes;
    }
    int hours = (minutes + 59) / 60;       // started hours (rounded up)
    cout << hours << " h = " << hours * 5 << " AED" << endl;
    return 0;
}
""",
        why="Adding 59 before the int division rounds **up**. The while loop re-asks as long as the input is invalid.")

    # ---------------------------------------------------------------- kind "design" (theory Q3: makes TWO slides)
    add("theory-q3", "design", "Is the list sorted?", "Medium",
        problem="""A list `A[0..n-1]` of numbers is given. The task is to decide whether it is sorted in **ascending** order
(each element is less than or equal to the next one). The idea: compare each element with the next one, from the start,
and stop at the first pair that is out of order.""",
        part_a='Write this algorithm in pseudocode and draw its flowchart. It must output "sorted" or "not sorted at i" where i is the first index with A[i] > A[i+1].',
        part_b="Trace it on A = 2, 5, 5, 9, 7, 10: list each index i compared, the two values, and the decision.",
        pseudocode="""INPUT n, A[0..n-1]
SET i = 0
WHILE i < n - 1
    IF A[i] > A[i + 1] THEN
        OUTPUT "not sorted at ", i
        STOP
    ENDIF
    SET i = i + 1
ENDWHILE
OUTPUT "sorted\"""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A/]
  I --> Z["i = 0"]
  Z --> C{"i < n - 1?"}
  C -- no --> O1[/Output sorted/]
  C -- yes --> D{"A[i] > A[i+1]?"}
  D -- yes --> O2[/Output not sorted at i/]
  D -- no --> N["i = i + 1"]
  N --> C
  O1 --> E([End])
  O2 --> E""",
        cols=["i", "A[i]", "A[i+1]", "decision"],
        trace_body="""int A[] = {2, 5, 5, 9, 7, 10}, n = 6, i = 0;
while (i < n - 1)
{
    bool bad = A[i] > A[i + 1];
    cout << i << "\\t" << A[i] << "\\t" << A[i + 1] << "\\t" << (bad ? "out of order: stop" : "ok, i = i + 1") << endl;
    if (bad) { cout << "output\\tnot sorted at " << i << endl; break; }
    i++;
}
if (i == n - 1) cout << "output\\tsorted" << endl;""",
        expect_output="not sorted at 3",
        why="Equal neighbours (5, 5) are allowed. The loop stops at the first bad pair, so later pairs are never compared.")

    # ---------------------------------------------------------------- kind "essay" (bonus)
    add("bonus", "essay", "Tests before code", "Medium",
        statement="“Write the tests before you write the code: a test you write afterwards only checks what the code already does.”",
        points=["explain what a test case is (input + expected output) and why the expected output must be decided first;",
                "explain how you choose test inputs: normal values, boundaries, invalid input;",
                "say what a trace table adds that running the program does not;",
                "say why passing all tests does not prove a program is correct;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""A test case is an input together with the output we expect, and the expected output has to be worked out by hand
before the program runs; otherwise we are tempted to accept whatever the program prints. ...(10 to 12 sentences)...""",
        marking=["Defines a test case and explains expected-output-first (2)", "Normal, boundary and invalid inputs with an example (2)",
                 "Role of trace tables (2)", "Tests cannot prove correctness (2)", "Two concrete examples, continuous prose (2)"])
