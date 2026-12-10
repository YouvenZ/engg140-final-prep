"""Coding Q1 bank, versions 6-10 (search and sort an array with required functions).
Check with:  python3 tools/build_final.py --check final_coding_q1_b
"""


def register(add):
    # ---------------------------------------------------------------- version 6
    add("coding-q1", "exam", "Fuel Prices", "Medium",
        marks=50,
        functions=["void sortAscending(int list[], int n)",
                   "int lastPosition(const int list[], int n, int key)"],
        task='''Sort the fuel prices of several petrol stations, or find where a price was last seen.

**Input**

- Ask "Enter number of stations (1 to 6): ". If it is not from 1 to 6, display "Invalid number of stations." and end.
- Otherwise ask "Enter the prices in fils: " and read one integer for each station, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the prices into an array in `main`. The functions do not read input or display anything; `main` does that.
- `sortAscending` sorts the first n elements from the lowest to the highest using **selection sort** (your own code; no library sort).
- `lastPosition` returns the index of the **last** element equal to key, or -1 if key is not in the list.
- Report 1: sort and display "Sorted:" followed by the prices, each one after a space.
- Report 2: ask "Enter price: ". Search the prices **in the order they were typed** (do not sort). Display "Last seen at position p." where p is the index + 1, or "Price not found." if it is absent.
''',
        tests=[
            ("Test 1: 7 stations.", "Easy", 3, [7]),
            ("Test 2: report 2, price appears twice.", "Easy", 14, [5, 285, 290, 285, 301, 279, 2, 285]),
            ("Test 3: report 2, price not found.", "Easy", 11, [3, 300, 310, 295, 2, 305]),
            ("Test 4: report 1, equal values.", "Hard", 17, [6, 290, 285, 301, 285, 290, 279, 1]),
        ],
        expect=["Invalid number of stations.", "Last seen at position 3.", "Price not found.",
                "Sorted: 279 285 285 290 290 301"],
        full='''// Fuel Prices: sorts the fuel prices of up to 6 stations or finds where a price was last seen.
#include <iostream>
using namespace std;

// Sorts the first n values from lowest to highest (selection sort).
void sortAscending(int list[], int n)
{
    for (int i = 0; i < n - 1; i++)
    {
        int smallest = i;                      // index of the smallest value found so far
        for (int j = i + 1; j < n; j++)
            if (list[j] < list[smallest])
                smallest = j;
        int temp = list[i];                    // swap it into position i
        list[i] = list[smallest];
        list[smallest] = temp;
    }
}

// Returns the index of the last value equal to key, or -1 if there is none.
int lastPosition(const int list[], int n, int key)
{
    for (int i = n - 1; i >= 0; i--)           // search from the end
        if (list[i] == key)
            return i;
    return -1;
}

int main()
{
    int n;                                     // number of stations
    cout << "Enter number of stations (1 to 6): ";
    cin >> n;
    if (n < 1 || n > 6)                        // reject an invalid count
    {
        cout << "Invalid number of stations." << endl;
        return 0;
    }
    int price[6];                              // price of each station in fils
    cout << "Enter the prices in fils: ";
    for (int i = 0; i < n; i++)
        cin >> price[i];
    int report;                                // 1 = sorted list, 2 = search
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        sortAscending(price, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << price[i];
        cout << endl;
    }
    else                                       // report 2: search the unsorted prices
    {
        int key;                               // price to look for
        cout << "Enter price: ";
        cin >> key;
        int pos = lastPosition(price, n, key); // index of the last match, or -1
        if (pos == -1)
            cout << "Price not found." << endl;
        else
            cout << "Last seen at position " << pos + 1 << "." << endl;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 7
    add("coding-q1", "exam", "Exam Durations", "Hard",
        marks=50,
        functions=["void bubbleSort(int list[], int n)",
                   "int binarySearch(const int list[], int n, int key)"],
        task='''Sort the durations of several exams, or look for one duration with binary search.

**Input**

- Ask "Enter number of exams (1 to 10): ". If it is not from 1 to 10, display "Invalid number of exams." and end.
- Otherwise ask "Enter the durations in minutes: " and read one integer for each exam, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the durations into an array in `main`. The functions do not read input or display anything; `main` does that.
- `bubbleSort` sorts the first n elements from the lowest to the highest using **bubble sort** (your own code; no library sort).
- `binarySearch` assumes the list is sorted from lowest to highest and returns the index of an element equal to key, or -1 if key is absent. Use binary search (low, high, middle), not a linear search.
- Report 1: sort and display "Sorted:" followed by the durations, each one after a space.
- Report 2: ask "Enter duration: ". **First sort** the durations with `bubbleSort`, then call `binarySearch`. Display "Found at position p." where p is the index + 1 **in the sorted list**, or "Duration not found." if it is absent.
''',
        tests=[
            ("Test 1: 0 exams.", "Easy", 3, [0]),
            ("Test 2: report 2, found.", "Easy", 14, [5, 120, 90, 150, 60, 180, 2, 150]),
            ("Test 3: report 2, not found.", "Easy", 11, [4, 90, 45, 120, 75, 2, 100]),
            ("Test 4: report 1, equal values.", "Hard", 17, [6, 90, 60, 120, 60, 90, 30, 1]),
        ],
        expect=["Invalid number of exams.", "Found at position 4.", "Duration not found.",
                "Sorted: 30 60 60 90 90 120"],
        full='''// Exam Durations: sorts up to 10 exam durations or finds one duration with binary search.
#include <iostream>
using namespace std;

// Sorts the first n values from lowest to highest (bubble sort).
void bubbleSort(int list[], int n)
{
    for (int pass = 0; pass < n - 1; pass++)   // each pass moves the largest remaining value to the end
        for (int j = 0; j < n - 1 - pass; j++)
            if (list[j] > list[j + 1])         // neighbours in the wrong order: swap them
            {
                int temp = list[j];
                list[j] = list[j + 1];
                list[j + 1] = temp;
            }
}

// Returns the index of key in a list sorted ascending, or -1 if it is absent (binary search).
int binarySearch(const int list[], int n, int key)
{
    int low = 0, high = n - 1;                 // part of the list still to search
    while (low <= high)
    {
        int middle = (low + high) / 2;         // index halfway between low and high
        if (list[middle] == key)
            return middle;
        else if (list[middle] < key)
            low = middle + 1;                  // key can only be on the right
        else
            high = middle - 1;                 // key can only be on the left
    }
    return -1;
}

int main()
{
    int n;                                     // number of exams
    cout << "Enter number of exams (1 to 10): ";
    cin >> n;
    if (n < 1 || n > 10)                       // reject an invalid count
    {
        cout << "Invalid number of exams." << endl;
        return 0;
    }
    int minutes[10];                           // duration of each exam in minutes
    cout << "Enter the durations in minutes: ";
    for (int i = 0; i < n; i++)
        cin >> minutes[i];
    int report;                                // 1 = sorted list, 2 = search
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        bubbleSort(minutes, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << minutes[i];
        cout << endl;
    }
    else                                       // report 2: sort, then binary search
    {
        int key;                               // duration to look for
        cout << "Enter duration: ";
        cin >> key;
        bubbleSort(minutes, n);                // binary search needs a sorted list
        int pos = binarySearch(minutes, n, key);
        if (pos == -1)
            cout << "Duration not found." << endl;
        else
            cout << "Found at position " << pos + 1 << "." << endl;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 8
    add("coding-q1", "exam", "Plant Heights", "Medium",
        marks=50,
        functions=["void insertionSort(int list[], int n)",
                   "int countInRange(const int list[], int n, int low, int high)"],
        task='''Sort the heights of the plants in a greenhouse, or count the plants whose height is in a range.

**Input**

- Ask "Enter number of plants (1 to 9): ". If it is not from 1 to 9, display "Invalid number of plants." and end.
- Otherwise ask "Enter the heights in cm: " and read one integer for each plant, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the heights into an array in `main`. The functions do not read input or display anything; `main` does that.
- `insertionSort` sorts the first n elements from the lowest to the highest using **insertion sort** (your own code; no library sort).
- `countInRange` returns how many of the first n elements are from low to high, **both included**.
- Report 1: sort and display "Sorted:" followed by the heights, each one after a space.
- Report 2: ask "Enter lowest and highest height: " and read two integers (assume lowest <= highest). Display "Plants in range: " and the count.
''',
        tests=[
            ("Test 1: 12 plants.", "Easy", 3, [12]),
            ("Test 2: report 2, three in range.", "Easy", 14, [6, 14, 30, 22, 9, 25, 18, 2, 15, 25]),
            ("Test 3: report 2, none in range.", "Easy", 11, [4, 40, 52, 47, 61, 2, 10, 30]),
            ("Test 4: report 1, equal values.", "Hard", 17, [5, 22, 15, 22, 8, 15, 1]),
        ],
        expect=["Invalid number of plants.", "Plants in range: 3", "Plants in range: 0",
                "Sorted: 8 15 15 22 22"],
        full='''// Plant Heights: sorts the heights of up to 9 plants or counts the plants in a height range.
#include <iostream>
using namespace std;

// Sorts the first n values from lowest to highest (insertion sort).
void insertionSort(int list[], int n)
{
    for (int i = 1; i < n; i++)
    {
        int value = list[i];                   // value to insert into the sorted left part
        int j = i - 1;
        while (j >= 0 && list[j] > value)      // shift larger values one place right
        {
            list[j + 1] = list[j];
            j--;
        }
        list[j + 1] = value;
    }
}

// Returns how many of the first n values are from low to high (both included).
int countInRange(const int list[], int n, int low, int high)
{
    int count = 0;                             // plants inside the range
    for (int i = 0; i < n; i++)
        if (list[i] >= low && list[i] <= high)
            count++;
    return count;
}

int main()
{
    int n;                                     // number of plants
    cout << "Enter number of plants (1 to 9): ";
    cin >> n;
    if (n < 1 || n > 9)                        // reject an invalid count
    {
        cout << "Invalid number of plants." << endl;
        return 0;
    }
    int height[9];                             // height of each plant in cm
    cout << "Enter the heights in cm: ";
    for (int i = 0; i < n; i++)
        cin >> height[i];
    int report;                                // 1 = sorted list, 2 = count in range
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        insertionSort(height, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << height[i];
        cout << endl;
    }
    else                                       // report 2: count the heights in the range
    {
        int low, high;                         // range typed by the user
        cout << "Enter lowest and highest height: ";
        cin >> low >> high;
        cout << "Plants in range: " << countInRange(height, n, low, high) << endl;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 9
    add("coding-q1", "exam", "Delivery Times", "Medium",
        marks=50,
        functions=["void sortDescending(int list[], int n)",
                   "int firstAbove(const int list[], int n, int limit)"],
        task='''Sort the delivery times of a courier, or find the first delivery that was late.

**Input**

- Ask "Enter number of deliveries (1 to 8): ". If it is not from 1 to 8, display "Invalid number of deliveries." and end.
- Otherwise ask "Enter the times in minutes: " and read one integer for each delivery, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the times into an array in `main`. The functions do not read input or display anything; `main` does that.
- `sortDescending` sorts the first n elements from the **highest to the lowest** using **insertion sort** (your own code; no library sort).
- `firstAbove` returns the index of the **first** element strictly greater than limit, or -1 if there is none.
- Report 1: sort and display "Sorted:" followed by the times, each one after a space.
- Report 2: ask "Enter time limit: ". Search the times **in the order they were typed** (do not sort). Display "First late delivery at position p." where p is the index + 1, or "All deliveries on time." if no time is above the limit.
''',
        tests=[
            ("Test 1: -2 deliveries.", "Easy", 3, [-2]),
            ("Test 2: report 2, a late delivery.", "Easy", 14, [5, 25, 40, 35, 55, 30, 2, 45]),
            ("Test 3: report 2, none late (time equal to the limit).", "Easy", 11, [3, 20, 30, 28, 2, 30]),
            ("Test 4: report 1, equal values.", "Hard", 17, [7, 30, 45, 30, 20, 45, 50, 20, 1]),
        ],
        expect=["Invalid number of deliveries.", "First late delivery at position 4.", "All deliveries on time.",
                "Sorted: 50 45 45 30 30 20 20"],
        full='''// Delivery Times: sorts up to 8 delivery times or finds the first delivery above a time limit.
#include <iostream>
using namespace std;

// Sorts the first n values from highest to lowest (insertion sort).
void sortDescending(int list[], int n)
{
    for (int i = 1; i < n; i++)
    {
        int value = list[i];                   // value to insert into the sorted left part
        int j = i - 1;
        while (j >= 0 && list[j] < value)      // shift smaller values one place right
        {
            list[j + 1] = list[j];
            j--;
        }
        list[j + 1] = value;
    }
}

// Returns the index of the first value greater than limit, or -1 if there is none.
int firstAbove(const int list[], int n, int limit)
{
    for (int i = 0; i < n; i++)
        if (list[i] > limit)
            return i;
    return -1;
}

int main()
{
    int n;                                     // number of deliveries
    cout << "Enter number of deliveries (1 to 8): ";
    cin >> n;
    if (n < 1 || n > 8)                        // reject an invalid count
    {
        cout << "Invalid number of deliveries." << endl;
        return 0;
    }
    int times[8];                              // time of each delivery in minutes
    cout << "Enter the times in minutes: ";
    for (int i = 0; i < n; i++)
        cin >> times[i];
    int report;                                // 1 = sorted list, 2 = first late delivery
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        sortDescending(times, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << times[i];
        cout << endl;
    }
    else                                       // report 2: search the unsorted times
    {
        int limit;                             // latest acceptable time
        cout << "Enter time limit: ";
        cin >> limit;
        int pos = firstAbove(times, n, limit); // index of the first late delivery, or -1
        if (pos == -1)
            cout << "All deliveries on time." << endl;
        else
            cout << "First late delivery at position " << pos + 1 << "." << endl;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 10
    add("coding-q1", "exam", "Weekly Steps", "Easy",
        marks=50,
        functions=["void bubbleSortDescending(int list[], int n)",
                   "bool allAbove(const int list[], int n, int goal)"],
        task='''Sort the weekly step counts of a walker (in thousands of steps), or check that every week beat a goal.

**Input**

- Ask "Enter number of weeks (1 to 10): ". If it is not from 1 to 10, display "Invalid number of weeks." and end.
- Otherwise ask "Enter the steps in thousands: " and read one integer for each week, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the values into an array in `main`. The functions do not read input or display anything; `main` does that.
- `bubbleSortDescending` sorts the first n elements from the **highest to the lowest** using **bubble sort** (your own code; no library sort).
- `allAbove` returns true if **every one** of the first n elements is strictly greater than goal, and false otherwise.
- Report 1: sort and display "Sorted:" followed by the values, each one after a space.
- Report 2: ask "Enter goal: ". Display "Every week was above the goal." or "Not every week was above the goal."
''',
        tests=[
            ("Test 1: 11 weeks.", "Easy", 3, [11]),
            ("Test 2: report 2, every week above.", "Easy", 14, [4, 52, 61, 48, 70, 2, 45]),
            ("Test 3: report 2, one week below.", "Easy", 11, [5, 52, 61, 40, 70, 55, 2, 45]),
            ("Test 4: report 1, equal values.", "Hard", 17, [6, 48, 63, 48, 55, 63, 39, 1]),
        ],
        expect=["Invalid number of weeks.", "Every week was above the goal.", "Not every week was above the goal.",
                "Sorted: 63 63 55 48 48 39"],
        full='''// Weekly Steps: sorts up to 10 weekly step counts or checks that every week beat a goal.
#include <iostream>
using namespace std;

// Sorts the first n values from highest to lowest (bubble sort).
void bubbleSortDescending(int list[], int n)
{
    for (int pass = 0; pass < n - 1; pass++)   // each pass moves the smallest remaining value to the end
        for (int j = 0; j < n - 1 - pass; j++)
            if (list[j] < list[j + 1])         // neighbours in the wrong order: swap them
            {
                int temp = list[j];
                list[j] = list[j + 1];
                list[j + 1] = temp;
            }
}

// Returns true if every one of the first n values is greater than goal.
bool allAbove(const int list[], int n, int goal)
{
    for (int i = 0; i < n; i++)
        if (list[i] <= goal)                   // one week not above the goal is enough
            return false;
    return true;
}

int main()
{
    int n;                                     // number of weeks
    cout << "Enter number of weeks (1 to 10): ";
    cin >> n;
    if (n < 1 || n > 10)                       // reject an invalid count
    {
        cout << "Invalid number of weeks." << endl;
        return 0;
    }
    int steps[10];                             // steps of each week in thousands
    cout << "Enter the steps in thousands: ";
    for (int i = 0; i < n; i++)
        cin >> steps[i];
    int report;                                // 1 = sorted list, 2 = goal check
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        bubbleSortDescending(steps, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << steps[i];
        cout << endl;
    }
    else                                       // report 2: check the goal
    {
        int goal;                              // goal typed by the user
        cout << "Enter goal: ";
        cin >> goal;
        if (allAbove(steps, n, goal))
            cout << "Every week was above the goal." << endl;
        else
            cout << "Not every week was above the goal." << endl;
    }
    return 0;
}
''')
