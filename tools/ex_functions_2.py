"""Functions II: references, const references, arrays as parameters, overloading,
default arguments, scope, static locals and recursion."""


def register(add):
    D = "11-functions-2"

    # ------------------------------------------------------------------ predict
    add(D, "predict", "One copy, one reference", "Medium",
        q="What does this print? Look at which parameter has `&`.",
        full='''#include <iostream>
using namespace std;

void twice(int a, int& b)
{
    a = a * 2;
    b = b * 2;
}

int main()
{
    int x = 3, y = 5;
    twice(x, y);
    twice(y, x);
    cout << x << " " << y << endl;
    return 0;
}
''',
        expect="6 10",
        why="Only the second argument is changed, because only `b` is a reference. "
            "The first call doubles y (10), the second call doubles x (6).")

    add(D, "predict", "A static local variable", "Medium",
        q="What does this print?",
        full='''#include <iostream>
using namespace std;

int counter()
{
    static int calls = 0;
    int local = 0;
    calls++;
    local++;
    return calls * 10 + local;
}

int main()
{
    for (int i = 0; i < 3; i++)
        cout << counter() << " ";
    cout << endl;
    return 0;
}
''',
        expect="11 21 31 ",
        why="A `static` local is created once and keeps its value between calls, so calls goes 1, 2, 3. "
            "A normal local like `local` is created again (as 0) at every call, so it is always 1.")

    add(D, "predict", "Which x is it?", "Hard",
        q="What does this print? There are three different variables named x.",
        full='''#include <iostream>
using namespace std;

int x = 1;
void show(int x) { cout << x + 1 << " "; }

int main()
{
    show(x);
    int x = 5;
    {
        int x = 9;
        show(x);
    }
    show(x);
    cout << x << endl;
    return 0;
}
''',
        expect="2 10 6 5",
        why="The closest declaration wins: first the global x (1), then the inner block's x (9), "
            "then main's x (5) once the block has ended. The parameter x is only a copy, so main's x stays 5.")

    add(D, "predict", "Overloading and default arguments", "Medium",
        q="What does this print? Decide which `f` is called each time.",
        full='''#include <iostream>
using namespace std;

int f(int a) { return a * 2; }
int f(int a, int b) { return a + b; }
double f(double a) { return a / 2; }
int g(int a, int b = 10) { return a - b; }

int main()
{
    cout << f(7) << " " << f(7, 3) << endl;
    cout << f(7.0) << " " << g(4) << " " << g(4, 1) << endl;
    return 0;
}
''',
        expect="14 10\n3.5 -6 3",
        why="The compiler picks the overload whose parameters match the arguments: one int, two ints, or one double (7.0). "
            "`g(4)` uses the default b = 10, so 4 - 10 = -6; `g(4, 1)` replaces it: 3.")

    add(D, "predict", "How many calls does fib make?", "Hard",
        q="What does this print? `calls` counts every call to fib.",
        full='''#include <iostream>
using namespace std;

int calls = 0;

int fib(int n)
{
    calls++;
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}

int main()
{
    cout << fib(5) << " " << calls << endl;
    return 0;
}
''',
        expect="5 15",
        why="fib(5) = 5 (0, 1, 1, 2, 3, 5). Calls for n = 0, 1, 2, 3, 4, 5 are 1, 1, 3, 5, 9, 15: "
            "each call costs 1 plus the calls of its two smaller calls.")

    # -------------------------------------------------------------------- write
    add(D, "write", "minMax with two reference results", "Medium",
        task="Write `void minMax(const int a[], int n, int& lo, int& hi)` that gives back the smallest and the largest "
             "of the n values. In main, read n (1 to 100) and n values, and display both results.",
        runs=[[5, "4 -2 9 7 0"], [1, 6]],
        full='''#include <iostream>
using namespace std;

// Smallest and largest of a[0..n-1], put in lo and hi.
void minMax(const int a[], int n, int& lo, int& hi)
{
    lo = hi = a[0];
    for (int i = 1; i < n; i++)
    {
        if (a[i] < lo) lo = a[i];
        if (a[i] > hi) hi = a[i];
    }
}

int main()
{
    int a[100], n;
    cout << "How many values? ";
    cin >> n;
    cout << "Enter the values: ";
    for (int i = 0; i < n; i++) cin >> a[i];
    int lo, hi;
    minMax(a, n, lo, hi);          // two results at once
    cout << "Min: " << lo << ", max: " << hi << endl;
    return 0;
}
''',
        note="A function can `return` only one value; reference parameters let it give back several. "
             "`const` promises the function will not change the array.")

    add(D, "write", "isSorted with a const reference", "Medium",
        task="Write `bool isSorted(const vector<int>& v)` that returns true when every value is less than or equal to "
             'the next one. In main, read n and n values, then display "Sorted" or "Not sorted".',
        runs=[[4, "1 3 3 8"], [3, "5 2 9"]],
        full='''#include <iostream>
#include <vector>
using namespace std;

// True when the values never go down.
bool isSorted(const vector<int>& v)
{
    for (int i = 1; i < (int)v.size(); i++)
        if (v[i - 1] > v[i]) return false;  // a drop
    return true;
}

int main()
{
    int n;
    cout << "How many values? ";
    cin >> n;
    vector<int> v(n);
    cout << "Enter the values: ";
    for (int i = 0; i < n; i++) cin >> v[i];
    if (isSorted(v)) cout << "Sorted" << endl;
    else cout << "Not sorted" << endl;
    return 0;
}
''',
        note="`const vector<int>&` avoids copying the whole vector and still forbids changing it. "
             "Return false as soon as one pair is in the wrong order.")

    add(D, "write", "Recursive sum of digits", "Easy",
        task="Write a **recursive** `int digitSum(int n)` (no loop) that returns the sum of the digits of n >= 0. "
             "Read a number and display the sum of its digits.",
        runs=[[4096], [7]],
        full='''#include <iostream>
using namespace std;

// Sum of the digits of n (n >= 0), without a loop.
int digitSum(int n)
{
    if (n < 10) return n;              // one digit: stop
    return n % 10 + digitSum(n / 10);  // last + rest
}

int main()
{
    int n;
    cout << "Enter a number: ";
    cin >> n;
    cout << "Sum of digits: " << digitSum(n) << endl;
    return 0;
}
''',
        note="Every recursive function needs a base case that stops, and a recursive call on a smaller problem (n / 10).")

    add(D, "write", "Recursive power", "Medium",
        task="Write a **recursive** `long long power(int base, int exp)` for exp >= 0, using base^exp = base x base^(exp-1) "
             "and base^0 = 1. Read base and exponent and display the result.",
        runs=[["2 10"], ["3 0"]],
        full='''#include <iostream>
using namespace std;

// base to the power exp (exp >= 0), recursively.
long long power(int base, int exp)
{
    if (exp == 0) return 1;              // base case
    return base * power(base, exp - 1);  // smaller problem
}

int main()
{
    int b, e;
    cout << "Enter base and exponent: ";
    cin >> b >> e;
    cout << b << "^" << e << " = " << power(b, e) << endl;
    return 0;
}
''',
        note="Each call lowers exp by 1, so the calls always reach the base case exp == 0.")

    # ---------------------------------------------------------------------- bug
    add(D, "bug", "Factorial is always 0", "Medium",
        q="`factorial(5)` should be 120, but the program prints 0. What is wrong? Fix it.",
        full='''#include <iostream>
using namespace std;

int factorial(int n)
{
    if (n == 0) return 0;
    return n * factorial(n - 1);
}

int main()
{
    cout << factorial(5) << endl;
    return 0;
}
''',
        fixed_full='''#include <iostream>
using namespace std;

int factorial(int n)
{
    if (n == 0) return 1;            // 0! is 1
    return n * factorial(n - 1);
}

int main()
{
    cout << factorial(5) << endl;
    return 0;
}
''',
        buggy_out="0", expect="120",
        why="Every call multiplies by the base case's value, so returning 0 makes the whole product 0. "
            "The base case must return 1 (0! = 1).")

    add(D, "bug", "The results never come back", "Easy",
        q="`split(7.25, w, f)` should store 7 in w and 0.25 in f, but the program prints `0 0`. Fix it.",
        full='''#include <iostream>
using namespace std;

void split(double x, int whole, double frac)
{
    whole = (int)x;
    frac = x - whole;
}

int main()
{
    int w = 0;
    double f = 0;
    split(7.25, w, f);
    cout << w << " " << f << endl;
    return 0;
}
''',
        fixed_full='''#include <iostream>
using namespace std;

void split(double x, int& whole, double& frac)
{
    whole = (int)x;        // & : changes w in main
    frac = x - whole;      // & : changes f in main
}

int main()
{
    int w = 0;
    double f = 0;
    split(7.25, w, f);
    cout << w << " " << f << endl;
    return 0;
}
''',
        buggy_out="0 0", expect="7 0.25",
        why="Without `&` the parameters are copies, so only the copies change. "
            "Reference parameters (`int&`, `double&`) make whole and frac the caller's own variables.")

    # -------------------------------------------------------------------- trace
    add(D, "trace", "Before and after the recursive call", "Hard",
        q="Trace `show(3)`: for each step give n and what is printed.",
        full='''#include <iostream>
using namespace std;

void show(int n)
{
    if (n == 0) return;
    cout << "in " << n << endl;
    show(n - 1);
    cout << "out " << n << endl;
}

int main()
{
    show(3);
    return 0;
}
''',
        cols=["step", "n", "printed"],
        trace_full='''#include <iostream>
#include <string>
using namespace std;
int step = 0;
void row(int n, string s)
{
    step++;
    cout << step << "\\t" << n << "\\t" << s << endl;
}
void show(int n)
{
    if (n == 0) { row(0, "(nothing: returns)"); return; }
    row(n, "in " + to_string(n));
    show(n - 1);
    row(n, "out " + to_string(n));
}
int main() { show(3); return 0; }
''',
        why='Each call prints "in" before its recursive call and "out" only after that call has finished. '
            'So the "out" lines come back in reverse order: 1, 2, 3.')

    # -------------------------------------------------------------------- count
    add(D, "count", "Reversing an array: how many swaps?", "Medium",
        q="How many times does the loop body run? What is i after the loop?",
        body='''int a[9] = {1, 2, 3, 4, 5, 6, 7, 8, 9};
int n = 9;
int i = 0, j = n - 1;
while (i < j)
{
    int t = a[i]; a[i] = a[j]; a[j] = t;
    i++;
    j--;
}''',
        count_body='''int a[9] = {1, 2, 3, 4, 5, 6, 7, 8, 9};
int n = 9, runs = 0;
int i = 0, j = n - 1;
while (i < j)
{
    int t = a[i]; a[i] = a[j]; a[j] = t;
    i++;
    j--;
    runs++;
}
cout << runs << " " << i << endl;''',
        expect="4 4",
        why="The pairs (0,8), (1,7), (2,6), (3,5) are swapped: **4 runs**, n / 2 in int. "
            "Then i = j = 4, the middle value stays in place and the test 4 < 4 fails.")
