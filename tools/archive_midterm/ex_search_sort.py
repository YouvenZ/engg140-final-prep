"""Final-exam set: searching and sorting (linear search, binary search, bubble, selection, insertion, std::sort)."""


def register(add):
    D = "10-search-sort"

    # ------------------------------------------------------------------ predict
    add(D, "predict", "Linear search returns the first index", "Easy",
        q="What does this print?",
        full='''#include <iostream>
#include <vector>
using namespace std;

int find(vector<int> v, int target)
{
    for (int i = 0; i < (int)v.size(); i++)
        if (v[i] == target)
            return i;
    return -1;
}

int main()
{
    vector<int> v = {7, 3, 9, 3, 5};
    cout << find(v, 3) << " " << find(v, 5) << " "
         << find(v, 8) << endl;
    return 0;
}
''',
        expect="1 4 -1",
        why="`return i` stops at the **first** match, so 3 is found at index 1, not 3. "
            "-1 is returned only after every element was checked without a match.")

    add(D, "predict", "Bubble sort with early exit", "Medium",
        q="How many passes and how many comparisons does this bubble sort make?",
        body='''vector<int> v = {1, 2, 4, 3, 5};
int n = 5, passes = 0, comps = 0;
bool swapped = true;
for (int p = 0; p < n - 1 && swapped; p++)
{
    swapped = false;
    passes++;
    for (int j = 0; j < n - 1 - p; j++)
    {
        comps++;
        if (v[j] > v[j + 1])
            { swap(v[j], v[j + 1]); swapped = true; }
    }
}
cout << passes << " " << comps << endl;''',
        expect="2 7",
        why="Pass 1 makes 4 comparisons and swaps 4 and 3; pass 2 makes 3 comparisons and no swap, so the loop stops. "
            "Without the `swapped` test it would do 4 passes and 4 + 3 + 2 + 1 = 10 comparisons.")

    add(D, "predict", "Insertion sort, one value at a time", "Hard",
        q="What does this print?",
        body='''vector<int> v = {4, 1, 3, 2};
for (int i = 1; i < 4; i++)
{
    int key = v[i];
    int j = i - 1;
    while (j >= 0 && v[j] > key)
    {
        v[j + 1] = v[j];
        j--;
    }
    v[j + 1] = key;
    for (int k = 0; k < 4; k++)
        cout << v[k] << " ";
    cout << endl;
}''',
        expect="1 4 3 2 \n1 3 4 2 \n1 2 3 4 ",
        why="Like sorting cards in your hand: each `key` is taken out, bigger values on its left shift one place right, "
            "and the key drops into the gap. After step i, the first i + 1 values are sorted.")

    # ------------------------------------------------------------------ write
    add(D, "write", "Find the position of a value", "Easy",
        task="Read 5 whole numbers into a vector, then a value to find. Write a function `linearSearch` that returns "
             "the index of the first match, or -1. Display the result.",
        runs=[["4 8 15 16 23", 15], ["4 8 15 16 23", 7]],
        full='''#include <iostream>
#include <vector>
using namespace std;

int linearSearch(vector<int> v, int target)
{
    for (int i = 0; i < (int)v.size(); i++)
        if (v[i] == target)
            return i;              // first match: stop
    return -1;                 // none matched
}

int main()
{
    vector<int> v(5);
    cout << "Enter 5 numbers: ";
    for (int i = 0; i < 5; i++)
        cin >> v[i];
    int target;
    cout << "Value to find: ";
    cin >> target;
    int pos = linearSearch(v, target);
    if (pos == -1)
        cout << "Not found" << endl;
    else
        cout << "Found at index " << pos << endl;
    return 0;
}
''')

    add(D, "write", "Sort the marks with std::sort", "Easy",
        task="Read an odd number n, then n marks. Use `sort` from `<algorithm>` to put them in increasing order, "
             "display them, then the lowest, the highest and the median (the middle value).",
        runs=[[5, "72 95 64 88 70"], [3, "50 90 10"]],
        full='''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main()
{
    int n;
    cout << "How many marks (odd)? ";
    cin >> n;
    vector<int> marks(n);
    cout << "Enter the marks: ";
    for (int i = 0; i < n; i++)
        cin >> marks[i];
    sort(marks.begin(), marks.end());   // smallest first
    cout << "Sorted:";
    for (int i = 0; i < n; i++)
        cout << " " << marks[i];
    cout << endl;
    cout << "Lowest " << marks[0] << endl;
    cout << "Highest " << marks[n - 1] << endl;
    cout << "Median " << marks[n / 2] << endl; // middle
    return 0;
}
''')

    add(D, "write", "Bubble sort that counts swaps", "Medium",
        task="Read 6 whole numbers into a vector. Sort them with bubble sort (swap neighbours that are in the wrong order), "
             "then display the sorted values and the total number of swaps.",
        runs=[["5 1 4 2 8 3"], ["6 5 4 3 2 1"], ["1 2 3 4 5 6"]],
        full='''#include <iostream>
#include <vector>
using namespace std;

int main()
{
    vector<int> v(6);
    cout << "Enter 6 numbers: ";
    for (int i = 0; i < 6; i++)
        cin >> v[i];
    int swaps = 0;
    for (int pass = 0; pass < 5; pass++) // n - 1 passes
        for (int j = 0; j < 5 - pass; j++) // end is sorted
            if (v[j] > v[j + 1])
            {
                int temp = v[j];     // swap the pair
                v[j] = v[j + 1];
                v[j + 1] = temp;
                swaps++;
            }
    cout << "Sorted:";
    for (int i = 0; i < 6; i++)
        cout << " " << v[i];
    cout << endl << "Swaps: " << swaps << endl;
    return 0;
}
''',
        note="A reversed list needs the most swaps (6 x 5 / 2 = 15); a sorted one needs none.")

    # ------------------------------------------------------------------ bug
    add(D, "bug", "Binary search that never stops", "Hard",
        q="This should print 6 (the index of 40), but it runs for ever. What is wrong? Fix it.",
        body='''vector<int> v = {3, 8, 12, 19, 25, 31, 40};
int target = 40;
int low = 0, high = 6, found = -1;
while (low <= high && found == -1)
{
    int mid = (low + high) / 2;
    if (v[mid] == target)
        found = mid;
    else if (v[mid] < target)
        low = mid;
    else
        high = mid;
}
cout << found << endl;''',
        fixed='''vector<int> v = {3, 8, 12, 19, 25, 31, 40};
int target = 40;
int low = 0, high = 6, found = -1;
while (low <= high && found == -1)
{
    int mid = (low + high) / 2;
    if (v[mid] == target)
        found = mid;
    else if (v[mid] < target)
        low = mid + 1;          // mid is not it: skip it
    else
        high = mid - 1;
}
cout << found << endl;''',
        buggy_out=None, expect="6",
        why="With low = 5 and high = 6, mid is 5 again and again, so `low = mid` changes nothing. "
            "mid was already checked, so the next range must leave it out: `mid + 1` and `mid - 1`.")

    add(D, "bug", "Selection sort picks the wrong minimum", "Medium",
        q="This selection sort should print 1 3 4 5 but prints 4 1 3 5. Find the bug and fix it.",
        body='''vector<int> v = {5, 3, 1, 4};
for (int i = 0; i < 3; i++)
{
    int minIdx = i;
    for (int j = i + 1; j < 4; j++)
        if (v[j] < v[i])
            minIdx = j;
    swap(v[i], v[minIdx]);
}
for (int i = 0; i < 4; i++)
    cout << v[i] << " ";
cout << endl;''',
        fixed='''vector<int> v = {5, 3, 1, 4};
for (int i = 0; i < 3; i++)
{
    int minIdx = i;
    for (int j = i + 1; j < 4; j++)
        if (v[j] < v[minIdx])   // smallest so far
            minIdx = j;
    swap(v[i], v[minIdx]);
}
for (int i = 0; i < 4; i++)
    cout << v[i] << " ";
cout << endl;''',
        buggy_out="4 1 3 5 ", expect="1 3 4 5 ",
        why="Comparing with `v[i]` keeps the **last** value smaller than v[i], not the smallest one. "
            "Each value must be compared with the smallest found so far, `v[minIdx]`.")

    # ------------------------------------------------------------------ trace
    add(D, "trace", "Trace a binary search", "Medium",
        q="Trace `low`, `high`, `mid` and `v[mid]` at each step. What is printed?",
        body='''vector<int> v = {2, 5, 8, 12, 16, 23, 38, 56, 72};
int target = 23, low = 0, high = 8, pos = -1;
while (low <= high && pos == -1)
{
    int mid = (low + high) / 2;
    if (v[mid] == target)
        pos = mid;
    else if (v[mid] < target)
        low = mid + 1;
    else
        high = mid - 1;
}
cout << pos << endl;''',
        cols=["step", "low", "high", "mid", "v[mid]"],
        trace_body='''vector<int> v = {2, 5, 8, 12, 16, 23, 38, 56, 72};
int target = 23, low = 0, high = 8, pos = -1, step = 1;
while (low <= high && pos == -1)
{
    int mid = (low + high) / 2;
    cout << step++ << "\\t" << low << "\\t" << high << "\\t";
    cout << mid << "\\t" << v[mid];
    if (v[mid] == target) { pos = mid; cout << ": found"; }
    else if (v[mid] < target) { low = mid + 1; cout << " < 23: go right"; }
    else { high = mid - 1; cout << " > 23: go left"; }
    cout << endl;
}
cout << "output\\t\\t\\t\\t" << pos << endl;''',
        why="Each step looks at the middle and throws away the half that cannot hold 23. "
            "Only 3 comparisons for 9 values; a linear search would need 6.")

    add(D, "trace", "Trace bubble sort pass by pass", "Medium",
        q="Trace the vector after each pass, and the number of swaps in that pass.",
        body='''vector<int> v = {6, 2, 5, 1, 4};
for (int pass = 1; pass <= 4; pass++)
    for (int j = 0; j < 5 - pass; j++)
        if (v[j] > v[j + 1])
            swap(v[j], v[j + 1]);''',
        cols=["pass", "comparisons", "swaps", "v after the pass"],
        trace_body='''vector<int> v = {6, 2, 5, 1, 4};
for (int pass = 1; pass <= 4; pass++)
{
    int s = 0;
    for (int j = 0; j < 5 - pass; j++)
        if (v[j] > v[j + 1]) { swap(v[j], v[j + 1]); s++; }
    cout << pass << "\\t" << 5 - pass << "\\t" << s << "\\t";
    for (int k = 0; k < 5; k++) cout << v[k] << (k < 4 ? " " : "");
    cout << endl;
}''',
        why="After each pass the largest remaining value has bubbled to the end, so the next pass compares one pair less. "
            "Pass 4 makes no swap: an early-exit version could have stopped there.")

    add(D, "trace", "Trace selection sort", "Medium",
        q="For each i, give the index and value of the smallest element from i to the end, and the vector after the swap.",
        body='''vector<int> v = {29, 10, 14, 37, 13};
for (int i = 0; i < 4; i++)
{
    int minIdx = i;
    for (int j = i + 1; j < 5; j++)
        if (v[j] < v[minIdx])
            minIdx = j;
    swap(v[i], v[minIdx]);
}''',
        cols=["i", "minIdx", "v[minIdx]", "v after the swap"],
        trace_body='''vector<int> v = {29, 10, 14, 37, 13};
for (int i = 0; i < 4; i++)
{
    int minIdx = i;
    for (int j = i + 1; j < 5; j++)
        if (v[j] < v[minIdx]) minIdx = j;
    cout << i << "\\t" << minIdx << "\\t" << v[minIdx] << "\\t";
    swap(v[i], v[minIdx]);
    for (int k = 0; k < 5; k++) cout << v[k] << (k < 4 ? " " : "");
    cout << endl;
}''',
        why="Selection sort makes at most one swap per i: the smallest remaining value goes to position i. "
            "At i = 2 the minimum is already in place, so it swaps 14 with itself.")

    # ------------------------------------------------------------------ concept
    add(D, "concept", "Why binary search needs sorted data", "Medium",
        q="(a) Why does binary search only work on **sorted** data? "
          "(b) At most how many comparisons does it need to search 1000 sorted values? And a linear search?",
        answer="(a) Each step compares the target with the middle value and throws away one half. "
               "That is only safe if every value on the left is smaller and every value on the right is bigger. "
               "(b) About **10**: 1000, 500, 250, 125, 62, 31, 15, 7, 3, 1 (2^10 = 1024 >= 1000). "
               "A linear search may need all **1000**.",
        why="Binary search halves the range each step, so its steps grow like log2(n). "
            "Sorting first costs time, so it pays off when you search the same data many times.")
