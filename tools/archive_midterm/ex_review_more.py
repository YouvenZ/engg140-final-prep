"""Extra review exercises for the final: 2 more per topic deck, 3 more for the mock."""


def register(add):
    # =========================================================================
    D = "01-basics"
    add(D, "predict", "fixed and setprecision", "Medium",
        q="What does this print?",
        body='''double x = 2.0 / 3;
cout << setprecision(3) << x << endl;
cout << fixed << setprecision(2) << x << endl;
cout << 5.0 << " " << 10 / 4 << endl;''',
        expect="0.667\n0.67\n5.00 2",
        why="Without `fixed`, `setprecision(3)` means 3 significant digits; with `fixed` it means 2 digits after the point, "
            "and it stays on for later doubles (5.00). `10 / 4` is an int, so it prints 2 with no decimals.")

    add(D, "write", "Receipt with two decimals", "Easy",
        task="Read a quantity (whole number) and a unit price. Display the subtotal, a 5% tax and the total, "
             "each with exactly 2 decimals.",
        runs=[["3 4.20"], ["2 9.99"]],
        full='''#include <iostream>
#include <iomanip>
using namespace std;

int main()
{
    int qty;
    double price;
    cout << "Quantity and unit price: ";
    cin >> qty >> price;
    double subtotal = qty * price;
    double tax = subtotal * 0.05;            // 5% tax
    cout << fixed << setprecision(2);  // 2 decimals
    cout << "Subtotal: " << subtotal << endl;
    cout << "Tax: " << tax << endl;
    cout << "Total: " << subtotal + tax << endl;
    return 0;
}
''')

    # =========================================================================
    D = "02-conditions"
    add(D, "predict", "The ternary operator", "Medium",
        q="What does this print?",
        body='''int a = 7, b = 12;
int big = (a > b) ? a : b;
cout << big << endl;
cout << (a % 2 == 0 ? "even" : "odd") << endl;
string s = (b > 10) ? ((b > 20) ? "huge" : "big") : "small";
cout << s << endl;''',
        expect="12\nodd\nbig",
        why="`cond ? x : y` gives x when the condition is true, otherwise y: a short if/else that produces a value. "
            "In the nested one, b > 10 is true, then b > 20 is false, so s is \"big\".")

    add(D, "bug", "Impossible condition", "Medium",
        q="A mark must be from 0 to 100. For 120 this prints \"Pass\" instead of \"Invalid mark\". Fix it.",
        body='''int mark = 120;
if (mark < 0 && mark > 100)
    cout << "Invalid mark" << endl;
else
{
    if (mark >= 50) cout << "Pass" << endl;
    else cout << "Fail" << endl;
}''',
        fixed='''int mark = 120;
if (mark < 0 || mark > 100)
    cout << "Invalid mark" << endl;
else
{
    if (mark >= 50) cout << "Pass" << endl;
    else cout << "Fail" << endl;
}''',
        buggy_out="Pass", expect="Invalid mark",
        why="No number is both below 0 **and** above 100, so the `&&` condition is always false. "
            "Outside a range means below **or** above: use `||`.")

    # =========================================================================
    D = "03-loops"
    add(D, "write", "Bank menu with do-while", "Medium",
        task="Show a menu: 1) Deposit 2) Balance 3) Quit. Repeat until the user picks 3. "
             "A deposit asks for an amount and adds it to the balance (starting at 0).",
        runs=[[1, 50, 1, 25.5, 2, 3], [7, 3]],
        full='''#include <iostream>
using namespace std;

int main()
{
    int choice;
    double balance = 0;
    do
    {
        cout << "1) Deposit 2) Balance 3) Quit: ";
        cin >> choice;
        if (choice == 1)
        {
            double amount;
            cout << "Amount: ";
            cin >> amount;
            balance += amount;
        }
        else if (choice == 2)
            cout << "Balance: " << balance << endl;
        else if (choice != 3)
            cout << "Invalid choice." << endl;
    } while (choice != 3);      // menu shown at least once
    cout << "Bye!" << endl;
    return 0;
}
''')

    add(D, "bug", "The sentinel is added", "Medium",
        q="It should add numbers until -1 (not counted). With 4 6 5 -1 it prints 14 instead of 15. Fix it.",
        body='''int x, sum = 0;
do
{
    cin >> x;
    sum += x;
} while (x != -1);
cout << sum << endl;''',
        fixed='''int x, sum = 0;
cin >> x;                  // read the first value
while (x != -1)            // test BEFORE using it
{
    sum += x;
    cin >> x;              // read the next value
}
cout << sum << endl;''',
        inputs=[4, 6, 5, -1], buggy_out="14", expect="15",
        why="The do-while adds x **before** checking it, so the -1 is added too. "
            "Read once before the loop and again at the end of the body, so the test happens before each use.")

    # =========================================================================
    D = "04-functions"
    add(D, "predict", "Default parameters", "Medium",
        q="What does this print?",
        full='''#include <iostream>
using namespace std;

int area(int w, int h = 1) { return w * h; }

void line(char c = '-', int n = 3)
{
    for (int i = 0; i < n; i++) cout << c;
    cout << endl;
}

int main()
{
    cout << area(4, 5) << " " << area(4) << endl;
    line();
    line('*');
    line('=', 5);
    return 0;
}
''',
        expect="20 4\n---\n***\n=====",
        why="A missing argument takes its default value: `area(4)` uses h = 1, `line()` uses '-' and 3. "
            "Arguments fill parameters from the left, so `line('*')` sets c and keeps n = 3.")

    add(D, "concept", "Which overload is called?", "Hard",
        q="Given `double pay(double hours, double rate = 40.0);` and `int pay(int days);`, "
          "which function runs, and with what `rate`, for: (a) `pay(8.0)` (b) `pay(8.0, 55.5)` (c) `pay(5)`?",
        answer="(a) the `double` version with rate = 40.0 (the default). (b) the `double` version with rate = 55.5. "
               "(c) the `int` version: 5 is an int, an exact match.",
        why="With overloading, C++ picks the function whose parameter types best match the arguments. "
            "A default value is used only when that argument is left out.")

    # =========================================================================
    D = "05-strings"
    add(D, "predict", "replace, insert, erase", "Medium",
        q="What does this print? (positions start at 0)",
        body='''string s = "C++ is hard";
s.replace(7, 4, "fun");
cout << s << endl;
s.insert(7, "so ");
cout << s << endl;
s.erase(0, 4);
cout << s << " " << s.length() << endl;''',
        expect="C++ is fun\nC++ is so fun\nis so fun 9",
        why="`replace(pos, n, t)` swaps n characters from pos for t; `insert(pos, t)` puts t before position pos; "
            "`erase(pos, n)` removes n characters. Here \"C++ \" is removed, leaving 9 characters.")

    add(D, "write", "Shout it: uppercase a line", "Easy",
        task="Read a whole line (it may contain spaces). Display it in uppercase, then how many letters it contains.",
        runs=[["hello world 2026"], ["C++ rocks"]],
        full='''#include <iostream>
#include <string>
#include <cctype>
using namespace std;

int main()
{
    string line;
    cout << "Type a line: ";
    getline(cin, line);         // keeps the spaces
    int letters = 0;
    for (int i = 0; i < (int)line.length(); i++)
    {
        if (isalpha(line[i])) letters++;  // a-z, A-Z
        line[i] = toupper(line[i]);  // others unchanged
    }
    cout << line << endl;
    cout << "Letters: " << letters << endl;
    return 0;
}
''')

    # =========================================================================
    D = "06-problem-solving"
    add(D, "count", "A doubling loop inside a loop", "Hard",
        q="For n = 16, how many times does `count++` run? Roughly how does the work grow with n?",
        body='''int count = 0;
for (int i = 0; i < n; i++)
    for (int j = 1; j < n; j = j * 2)
        count++;''',
        count_body='''int n = 16, count = 0;
for (int i = 0; i < n; i++)
    for (int j = 1; j < n; j = j * 2)
        count++;
cout << count << endl;''',
        expect="64",
        why="The inner j takes 1, 2, 4, 8 (4 = log2(16) times) for each of the 16 values of i: 16 x 4 = 64. "
            "The work grows like n x log2(n), much less than the n x n of two counting loops.")

    add(D, "trace", "Trace pseudocode: sum of digits", "Medium",
        q="Trace n, d and total for the input n = 4071. What is the output?",
        pseudo='''INPUT n
SET total = 0
WHILE n > 0
    SET d = n MOD 10
    SET total = total + d
    SET n = n DIV 10
ENDWHILE
OUTPUT total''',
        cols=["n", "d", "total"],
        trace_body='''int n = 4071, total = 0, d;
cout << n << "\\t\\t" << total << endl;
while (n > 0)
{
    d = n % 10; total = total + d; n = n / 10;
    cout << n << "\\t" << d << "\\t" << total << endl;
}
cout << "output\\t\\t" << total << endl;''',
        why="`MOD 10` takes the last digit and `DIV 10` removes it, so each pass handles one digit. "
            "The loop stops when n reaches 0: 1 + 7 + 0 + 4 = 12.")

    # =========================================================================
    D = "07-mock-midterm"
    add(D, "bug", "Mock: the average loses its decimals", "Medium",
        q="It should print 7.67 for 7, 8 and 8, but prints 7. Fix it.",
        full='''#include <iostream>
#include <iomanip>
using namespace std;

int average(int a, int b, int c)
{
    return (a + b + c) / 3.0;
}

int main()
{
    cout << fixed << setprecision(2);
    cout << average(7, 8, 8) << endl;
    return 0;
}
''',
        fixed_full='''#include <iostream>
#include <iomanip>
using namespace std;

double average(int a, int b, int c)      // return a double
{
    return (a + b + c) / 3.0;
}

int main()
{
    cout << fixed << setprecision(2);
    cout << average(7, 8, 8) << endl;
    return 0;
}
''',
        buggy_out="7", expect="7.67",
        why="The division gives 7.666..., but the **return type** `int` cuts it to 7, and `fixed` does nothing to an int. "
            "Make the function return `double`.")

    add(D, "trace", "Mock: trace a string loop", "Hard",
        q="Trace i, whether `w[i]` is 'a', count and w. What is printed?",
        body='''string w = "banana";
int count = 0;
for (int i = 0; i < (int)w.length(); i++)
{
    if (w[i] == 'a')
    {
        count++;
        w[i] = toupper(w[i]);
    }
}
cout << w << " " << count << endl;''',
        cols=["i", "w[i] == 'a'?", "count", "w"],
        trace_body='''string w = "banana";
int count = 0;
for (int i = 0; i < (int)w.length(); i++)
{
    bool isA = (w[i] == 'a');
    if (isA) { count++; w[i] = toupper(w[i]); }
    cout << i << "\\t" << (isA ? "yes" : "no") << "\\t"
         << count << "\\t" << w << endl;
}
cout << "output\\t\\t\\t" << w << " " << count << endl;''',
        why="Only the 'a' characters (positions 1, 3, 5) are counted and changed to 'A' in place. "
            "`w[i] = ...` changes the string itself, so the final w is \"bAnAnA\".")

    add(D, "write", "Mock: password checker", "Hard",
        task="Read a password (a whole line). If it has fewer than 8 characters, display \"Too short.\". "
             "Otherwise, if it has no digit or no capital letter, display \"Needs a digit and a capital.\". "
             "Otherwise display \"Strong password.\".",
        runs=[["Hello2026"], ["hello world"], ["abc"]],
        full='''#include <iostream>
#include <string>
#include <cctype>
using namespace std;

int main()
{
    string pw;
    cout << "Password: ";
    getline(cin, pw);
    int digits = 0, capitals = 0;
    for (int i = 0; i < (int)pw.length(); i++)
    {
        if (isdigit(pw[i])) digits++;     // count digits
        if (isupper(pw[i])) capitals++;   // count capitals
    }
    if (pw.length() < 8)
        cout << "Too short." << endl;
    else if (digits == 0 || capitals == 0)
        cout << "Needs a digit and a capital." << endl;
    else
        cout << "Strong password." << endl;
    return 0;
}
''')
