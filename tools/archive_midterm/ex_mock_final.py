"""Mock final: mixed final-exam style exercises (arrays + functions + loops + strings + conditions)."""


def register(add):
    D = "12-mock-final"

    # ------------------------------------------------------------------ predict
    add(D, "predict", "Final: a function that changes the array", "Hard",
        q="`mystery` is called three times. What does this print?",
        full='''#include <iostream>
using namespace std;

int mystery(int a[], int n)
{
    int k = 0;
    for (int i = 1; i < n; i++)
        if (a[i] > a[k]) k = i;
    a[k] = 0;            // changes the caller's array
    return k;
}
int main()
{
    int v[5] = {4, 9, 2, 9, 7};
    int p = mystery(v, 5), q = mystery(v, 5);
    cout << p << " " << q << " " << mystery(v, 5) << endl;
    for (int i = 0; i < 5; i++) cout << v[i] << " ";
}
''',
        expect="1 3 4\n4 0 2 0 0 ",
        why="Each call finds the position of the **first** largest value (`>` not `>=`) and sets it to 0: 9 at 1, then 9 at 3, then 7 at 4. "
            "Arrays are not copied, so every call sees the changes made by the previous one.")

    add(D, "predict", "Final: Caesar shift", "Medium",
        q="Each letter is shifted 3 places in the alphabet. What does this print?",
        body='''string s = "Zoo Day!";
string r = "";
for (int i = 0; i < (int)s.length(); i++)
{
    char c = s[i];
    if (c >= 'a' && c <= 'z')
        c = 'a' + (c - 'a' + 3) % 26;
    else if (c >= 'A' && c <= 'Z')
        c = 'A' + (c - 'A' + 3) % 26;
    r += c;              // other characters unchanged
}
cout << r << endl;
cout << r.length() << " " << s.substr(4) << endl;''',
        expect="Crr Gdb!\n8 Day!",
        why="`% 26` wraps around the end of the alphabet: Z becomes C and y becomes b. "
            "The space and `!` are copied as they are, and `substr(4)` starts at index 4 of the original string.")

    add(D, "predict", "Final: min and max by reference", "Medium",
        q="What does this print?",
        full='''#include <iostream>
using namespace std;

void minMax(const int a[], int n, int& lo, int& hi)
{
    lo = hi = a[0];
    for (int i = 1; i < n; i++)
        if (a[i] < lo) lo = a[i];
        else if (a[i] > hi) hi = a[i];
}
int main()
{
    int t[6] = {12, -3, 8, 25, 0, 7}, x = 0, y = 0;
    minMax(t, 6, x, y);
    cout << x << " " << y << " " << y - x << endl;
    minMax(t, 3, x, y);
    cout << x << " " << y << endl;
    return 0;
}
''',
        expect="-3 25 28\n-3 12",
        why="`lo` and `hi` are references, so the function writes directly into x and y: that is how one function can give back two results. "
            "The second call only looks at the first 3 values: 12, -3 and 8.")

    # ------------------------------------------------------------------ write
    add(D, "write", "Final: grade statistics with functions", "Medium",
        task="Read 5 grades into an array. Write `double average(const int a[], int n)` and "
             "`int countAbove(const int a[], int n, double limit)`, then display the average and how many grades are above it.",
        runs=[["70 85 60 92 78"], ["50 50 50 50 100"]],
        full='''#include <iostream>
using namespace std;

// Average of the n values in a.
double average(const int a[], int n)
{
    int sum = 0;
    for (int i = 0; i < n; i++) sum += a[i];
    return (double)sum / n;              // decimal division
}

// How many values are greater than limit.
int countAbove(const int a[], int n, double limit)
{
    int c = 0;
    for (int i = 0; i < n; i++)
        if (a[i] > limit) c++;
    return c;
}

int main()
{
    const int N = 5; int g[N];
    cout << "Enter 5 grades: ";
    for (int i = 0; i < N; i++) cin >> g[i];
    double avg = average(g, N);
    cout << "Average: " << avg << endl;
    cout << "Above avg: " << countAbove(g, N, avg) << endl;
    return 0;
}
''')

    add(D, "write", "Final: count the words", "Medium",
        task="Read a whole line with `getline`. Display how many words it has and the length of the longest word. "
             "Words are separated by one or more spaces.",
        runs=[["the quick  brown fox"], ["  hello world  "]],
        full='''#include <iostream>
#include <string>
using namespace std;

int main()
{
    string line;
    cout << "Enter a sentence: ";
    getline(cin, line);
    int words = 0, len = 0, longest = 0;
    for (int i = 0; i < (int)line.length(); i++)
    {
        if (line[i] != ' ')
        {
            len++;                       // one more letter
            if (len == 1) words++;   // new word
            if (len > longest) longest = len;
        }
        else
            len = 0;                 // end of a word
    }
    cout << "Words: " << words << endl;
    cout << "Longest: " << longest << " letters" << endl;
    return 0;
}
''')

    add(D, "write", "Final: cinema seat booking", "Hard",
        task="A small cinema has 3 rows of 4 seats, all free (`.`). Read bookings as row and seat (1-based) until `0 0`. "
             'Mark a booked seat `X`; display "Taken" or "Invalid seat" when needed. '
             "At the end, display the seat map and the number of free seats.",
        runs=[["1 2", "3 4", "1 2", "5 1", "0 0"], ["2 2", "0 0"]],
        full='''#include <iostream>
using namespace std;

int main()
{
    char seat[3][4];
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 4; j++)
            seat[i][j] = '.';            // all seats free
    int r, c, booked = 0;
    cout << "Row and seat (0 0 to stop): ";
    while (cin >> r >> c && r != 0)
    {
        if (r < 1 || r > 3 || c < 1 || c > 4)
            cout << "Invalid seat" << endl;
        else if (seat[r - 1][c - 1] == 'X')
            cout << "Taken" << endl;
        else { seat[r - 1][c - 1] = 'X'; booked++; }
    }
    for (int i = 0; i < 3; i++)          // print the map
    {
        for (int j = 0; j < 4; j++) cout << seat[i][j];
        cout << endl;
    }
    cout << "Free seats: " << 12 - booked << endl;
    return 0;
}
''')

    add(D, "write", "Final: sort then find your rank", "Hard",
        task="Read 6 scores, sort them from largest to smallest with a bubble sort and display them. "
             'Then read your score and display your rank (1 = best), or "Not in the list".',
        runs=[["40 85 72 90 66 85", 72], ["10 20 30 40 50 60", 35]],
        full='''#include <iostream>
#include <algorithm>
using namespace std;

int main()
{
    const int N = 6; int a[N];
    cout << "Enter 6 scores: ";
    for (int i = 0; i < N; i++) cin >> a[i];
    for (int p = 0; p < N - 1; p++)      // bubble sort
        for (int i = 0; i < N - 1 - p; i++)
            if (a[i] < a[i + 1])         // largest first
                swap(a[i], a[i + 1]);
    cout << "Ranking: ";
    for (int i = 0; i < N; i++) cout << a[i] << " ";
    cout << endl << "Your score: ";
    int s, rank = -1;
    cin >> s;
    for (int i = 0; i < N && rank == -1; i++)
        if (a[i] == s) rank = i + 1;     // first match
    if (rank == -1) cout << "Not in the list" << endl;
    else cout << "Your rank: " << rank << endl;
    return 0;
}
''')

    # ------------------------------------------------------------------ bug
    add(D, "bug", "Final: three bugs in the grade report", "Hard",
        q="A pass is 50 or more. This should print `63.6 4` but prints `63 0`. Find the **three** bugs and fix them.",
        full='''#include <iostream>
using namespace std;

int stats(int a[], int n, int pass)
{
    int sum = 0;
    for (int i = 0; i < n; i++)
    {
        sum += a[i];
        if (a[i] > 50) pass++;
    }
    return (double)sum / n;
}
int main()
{
    int g[5] = {50, 72, 45, 90, 61}, pass = 0;
    double avg = stats(g, 5, pass);
    cout << avg << " " << pass << endl;
}
''',
        fixed_full='''#include <iostream>
using namespace std;

double stats(int a[], int n, int& pass)  // 1, 2
{
    int sum = 0;
    for (int i = 0; i < n; i++)
    {
        sum += a[i];
        if (a[i] >= 50) pass++;          // 3
    }
    return (double)sum / n;
}
int main()
{
    int g[5] = {50, 72, 45, 90, 61}, pass = 0;
    double avg = stats(g, 5, pass);
    cout << avg << " " << pass << endl;
}
''',
        buggy_out="63 0", expect="63.6 4",
        why="1: an `int` return type cuts 63.6 to 63. 2: `pass` is a copy, so main never sees the count: use `int&`. "
            "3: `> 50` misses the grade of exactly 50.")

    # ------------------------------------------------------------------ trace
    add(D, "trace", "Final: trace the palindrome check", "Medium",
        q="Trace i, j, the two characters compared and ok. What is printed?",
        body='''string w = "abcxba";
int i = 0, j = w.length() - 1;
bool ok = true;
while (i < j && ok)
{
    if (w[i] != w[j]) ok = false;
    i++;
    j--;
}
if (ok) cout << "palindrome" << endl;
else cout << "not a palindrome" << endl;''',
        cols=["i", "j", "w[i]", "w[j]", "ok"],
        trace_body='''string w = "abcxba";
int i = 0, j = w.length() - 1;
bool ok = true;
while (i < j && ok)
{
    if (w[i] != w[j]) ok = false;
    cout << i << "\\t" << j << "\\t" << w[i] << "\\t" << w[j] << "\\t" << ok << endl;
    i++;
    j--;
}
cout << "output\\t\\t\\t\\t" << (ok ? "palindrome" : "not a palindrome") << endl;''',
        why="Two indexes walk towards the middle and compare the outer letters. "
            "c and x differ, so ok becomes 0 (false) and the loop stops early.")

    add(D, "trace", "Final: trace a selection sort with a function", "Hard",
        q="Trace each pass: where the smallest value is found and the array after the swap. What is printed?",
        full='''#include <iostream>
#include <algorithm>
using namespace std;

int posOfMin(const int a[], int from, int n)
{
    int m = from;
    for (int i = from + 1; i < n; i++)
        if (a[i] < a[m]) m = i;
    return m;
}
int main()
{
    int a[5] = {7, 3, 9, 1, 5};
    for (int p = 0; p < 4; p++)
        swap(a[p], a[posOfMin(a, p, 5)]);
    for (int i = 0; i < 5; i++)
        cout << a[i] << (i < 4 ? " " : "\\n");
    return 0;
}
''',
        cols=["p", "posOfMin", "array after swap"],
        trace_full='''#include <iostream>
#include <algorithm>
using namespace std;
int posOfMin(const int a[], int from, int n)
{
    int m = from;
    for (int i = from + 1; i < n; i++)
        if (a[i] < a[m]) m = i;
    return m;
}
int main()
{
    int a[5] = {7, 3, 9, 1, 5};
    for (int p = 0; p < 4; p++)
    {
        int m = posOfMin(a, p, 5);
        swap(a[p], a[m]);
        cout << p << "\\t" << m << "\\t";
        for (int i = 0; i < 5; i++) cout << a[i] << (i < 4 ? " " : "\\n");
    }
    cout << "output\\t\\t1 3 5 7 9" << endl;
    return 0;
}
''',
        why="Each pass puts the smallest remaining value at position p. "
            "When the smallest is already in place (p = 1 and p = 3), the swap changes nothing.")
