"""Extra set: 1D arrays and std::vector (deck 08-arrays)."""


def register(add):
    D = "08-arrays"

    # ------------------------------------------------------------------ predict
    add(D, "predict", "Array indexes start at 0", "Easy",
        q="What does this print?",
        body='''int a[5] = {4, 8, 15, 16, 23};
cout << a[0] << " " << a[4] << endl;
a[2] = a[1] + a[3];
cout << a[2] << endl;
int b[4] = {7};
cout << b[0] << " " << b[3] << endl;''',
        expect="4 23\n24\n7 0",
        why="An array of 5 has indexes 0 to 4, so `a[4]` is the last one. "
            "With `{7}` only `b[0]` is given; the other elements are set to 0.")

    add(D, "predict", "push_back and size", "Easy",
        q="What does this print?",
        body='''vector<int> v;
cout << v.size() << endl;
v.push_back(3);
v.push_back(9);
v.push_back(1);
cout << v.size() << " " << v[1] << endl;
v.pop_back();
cout << v.size() << " " << v[v.size() - 1] << endl;''',
        expect="0\n3 9\n2 9",
        why="A vector starts empty and `push_back` adds at the end, so v is {3, 9, 1}. "
            "`pop_back` removes the last element; the last index is always `size() - 1`.")

    add(D, "predict", "Range-for: copy or reference?", "Medium",
        q="What does this print?",
        body='''vector<int> v = {1, 2, 3};
for (int x : v)
    x = x * 10;
for (int x : v)
    cout << x << " ";
cout << endl;
for (int& x : v)
    x = x * 10;
for (int x : v)
    cout << x << " ";
cout << endl;''',
        expect="1 2 3 \n10 20 30 ",
        why="`int x` is a **copy** of each element, so changing it leaves v unchanged. "
            "`int& x` is a reference to the element itself, so the vector really changes.")

    add(D, "predict", "Shift left by one", "Medium",
        q="What does this print?",
        body='''int a[5] = {1, 2, 3, 4, 5};
int first = a[0];
for (int i = 0; i < 4; i++)
    a[i] = a[i + 1];
a[4] = first;
for (int i = 0; i < 5; i++)
    cout << a[i] << " ";
cout << endl;''',
        expect="2 3 4 5 1 ",
        why="Each element takes the value of its right neighbour, and the saved first value goes to the end: a left rotation. "
            "The loop stops at `i < 4` so that `a[i + 1]` never goes past index 4.")

    add(D, "predict", "Counting with a frequency array", "Hard",
        q="Each mark is 0 to 3. What does this print?",
        body='''int marks[8] = {3, 1, 3, 0, 2, 3, 1, 3};
int freq[4] = {0};
for (int i = 0; i < 8; i++)
    freq[marks[i]]++;
for (int k = 0; k < 4; k++)
    cout << k << ":" << freq[k] << " ";
cout << endl;''',
        expect="0:1 1:2 2:1 3:4 ",
        why="Each mark is used as an **index** into `freq`, so `freq[k]` counts how many times k appears. "
            "There is one 0, two 1s, one 2 and four 3s.")

    # ------------------------------------------------------------------ write
    add(D, "write", "Sum and average of 5 marks", "Easy",
        task="Read 5 whole-number marks into an array, then display their sum and their average (with decimals).",
        runs=[["12 15 9 18 14"], ["10 10 10 10 11"]],
        full='''#include <iostream>
using namespace std;

int main()
{
    const int N = 5;
    int marks[N];
    cout << "Enter 5 marks: ";
    for (int i = 0; i < N; i++)  // indexes 0 to 4
        cin >> marks[i];
    int sum = 0;
    for (int i = 0; i < N; i++)
        sum += marks[i];
    double avg = (double)sum / N;  // decimal division
    cout << "Sum: " << sum << endl;
    cout << "Average: " << avg << endl;
    return 0;
}
''')

    add(D, "write", "Smallest value and its position", "Medium",
        task="Read 6 whole numbers into an array. Display the smallest one and its index (the first one if it appears twice).",
        runs=[["7 3 9 -2 5 -2"], ["4 8 6 5 9 7"]],
        full='''#include <iostream>
using namespace std;

int main()
{
    const int N = 6;
    int a[N];
    cout << "Enter 6 numbers: ";
    for (int i = 0; i < N; i++)
        cin >> a[i];
    int pos = 0;  // start with the first one
    for (int i = 1; i < N; i++)
        if (a[i] < a[pos])  // < keeps the first
            pos = i;
    cout << "Smallest: " << a[pos];
    cout << " at index " << pos << endl;
    return 0;
}
''')

    add(D, "write", "Price lookup with parallel arrays", "Medium",
        task="Two parallel arrays hold 4 items (pen, book, ruler, bag) and their prices (1.5, 12, 2.25, 30). "
             "Read an item name and display its price, or \"Not found\".",
        runs=[["ruler"], ["glue"]],
        full='''#include <iostream>
#include <string>
using namespace std;

int main()
{
    const int N = 4;
    string items[N] = {"pen", "book", "ruler", "bag"};
    // prices[i] is the price of items[i]
    double prices[N] = {1.5, 12, 2.25, 30};
    string name;
    cout << "Item: ";
    cin >> name;
    int found = -1;  // -1 means not found yet
    for (int i = 0; i < N; i++)
        if (items[i] == name)
            found = i;
    if (found == -1)
        cout << "Not found" << endl;
    else
        cout << "Price: " << prices[found] << endl;
    return 0;
}
''')

    add(D, "write", "Above the average (vector)", "Hard",
        task="Read positive numbers until 0 into a vector with `push_back`. Display how many there are, "
             "their average, and how many are above the average.",
        runs=[["4 8 6 2 10 0"], ["5 5 0"]],
        full='''#include <iostream>
#include <vector>
using namespace std;

int main()
{
    vector<double> v;
    double x;
    cout << "Numbers (0 to stop): ";
    cin >> x;
    while (x != 0)
    {
        v.push_back(x);  // grows by one each time
        cin >> x;
    }
    double sum = 0;
    for (double y : v)
        sum += y;
    double avg = sum / v.size();
    int above = 0;
    for (double y : v)  // second pass over the data
        if (y > avg)
            above++;
    cout << v.size() << " numbers, average " << avg << endl;
    cout << above << " above the average" << endl;
    return 0;
}
''',
        note="The data must be stored: the average is only known after reading everything, "
             "so a second loop is needed to compare each number with it.")

    # ------------------------------------------------------------------ bug
    add(D, "bug", "One step past the end", "Easy",
        q="This should print the sum of the 5 values (50), but its result is unpredictable. What is wrong? Fix it.",
        body='''int a[5] = {10, 20, 5, 7, 8};
int sum = 0;
for (int i = 0; i <= 5; i++)
    sum += a[i];
cout << sum << endl;''',
        fixed='''int a[5] = {10, 20, 5, 7, 8};
int sum = 0;
for (int i = 0; i < 5; i++)  // last index is 4
    sum += a[i];
cout << sum << endl;''',
        buggy_out=None, expect="50",
        why="Valid indexes are 0 to 4; `i <= 5` also reads `a[5]`, which is outside the array (undefined behaviour). "
            "C++ does not check bounds, so the loop must use `i < 5`.")

    add(D, "bug", "The maximum starts at 0", "Medium",
        q="This should print the warmest temperature, -2. What is wrong? Fix it.",
        body='''int t[5] = {-8, -3, -12, -2, -5};
int best = 0;
for (int i = 0; i < 5; i++)
    if (t[i] > best)
        best = t[i];
cout << best << endl;''',
        fixed='''int t[5] = {-8, -3, -12, -2, -5};
int best = t[0];  // start with a real value
for (int i = 1; i < 5; i++)
    if (t[i] > best)
        best = t[i];
cout << best << endl;''',
        buggy_out="0", expect="-2",
        why="0 is larger than every value, so no element ever replaces it and 0 is printed, though it is not in the array. "
            "Start the maximum (or minimum) with the first element.")

    # ------------------------------------------------------------------ trace
    add(D, "trace", "Trace counting matches", "Easy",
        q="Trace `i`, `v[i]`, the test and `count` for each pass. What is printed?",
        body='''vector<int> v = {5, 12, 7, 20, 9};
int count = 0;
for (int i = 0; i < (int)v.size(); i++)
    if (v[i] >= 9)
        count++;
cout << count << endl;''',
        cols=["i", "v[i]", "v[i] >= 9?", "count"],
        trace_body='''vector<int> v = {5, 12, 7, 20, 9};
int count = 0;
for (int i = 0; i < (int)v.size(); i++)
{
    if (v[i] >= 9) count++;
    cout << i << "\\t" << v[i] << "\\t" << (v[i] >= 9 ? "true" : "false") << "\\t" << count << endl;
}
cout << "output\\t\\t\\t" << count << endl;''',
        why="`count` goes up only when the test is true: for 12, 20 and 9. "
            "`(int)v.size()` avoids comparing an int with an unsigned size.")

    add(D, "trace", "Trace a reverse in place", "Medium",
        q="Trace `i`, `j` and the array before each test of `i < j`. What is printed?",
        body='''int a[6] = {1, 2, 3, 4, 5, 6};
int i = 0, j = 5;
while (i < j)
{
    int temp = a[i];
    a[i] = a[j];
    a[j] = temp;
    i++;
    j--;
}
for (int k = 0; k < 6; k++)
    cout << a[k];''',
        cols=["i", "j", "a", "i < j?"],
        trace_body='''int a[6] = {1, 2, 3, 4, 5, 6};
int i = 0, j = 5;
while (true)
{
    cout << i << "\\t" << j << "\\t";
    for (int k = 0; k < 6; k++) cout << a[k] << (k < 5 ? " " : "");
    cout << "\\t" << (i < j ? "true: swap" : "false: stop") << endl;
    if (!(i < j)) break;
    int temp = a[i]; a[i] = a[j]; a[j] = temp;
    i++; j--;
}
cout << "output\\t\\t\\t";
for (int k = 0; k < 6; k++) cout << a[k];
cout << endl;''',
        why="Each pass swaps the two ends and moves both indexes towards the middle. "
            "It stops when they cross, after 6 / 2 = 3 swaps.")

    # ------------------------------------------------------------------ count
    add(D, "count", "How many pair comparisons?", "Medium",
        q="This compares every pair of elements in an array of 6. How many times does the comparison run?",
        body='''const int N = 6;
for (int i = 0; i < N; i++)
    for (int j = i + 1; j < N; j++)
    {
        // compare a[i] with a[j]
    }''',
        count_body='''const int N = 6;
int runs = 0;
for (int i = 0; i < N; i++)
    for (int j = i + 1; j < N; j++)
        runs++;
cout << runs << endl;''',
        expect="15",
        why="For i = 0, 1, 2, 3, 4, 5 the inner loop runs 5, 4, 3, 2, 1, 0 times: 15 in total, "
            "which is N(N - 1)/2 = 6 x 5 / 2.")
