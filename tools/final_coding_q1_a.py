"""Coding Q1 bank, versions 1-5: search and sort an array with two required functions.
Check with:  python3 tools/build_final.py --check final_coding_q1_a
"""


def register(add):
    # ---------------------------------------------------------------- version 1
    add("coding-q1", "exam", "Marathon Times", "Medium",
        marks=50,
        functions=["void sortFastestFirst(int list[], int n)",
                   "int lastIndexOf(const int list[], int n, int key)"],
        task='''Sort and search the finishing times (in minutes) of the runners of a marathon.

**Input**

- Ask "Enter number of runners (1 to 6): ". If it is not from 1 to 6, display "Invalid number of runners." and end.
- Otherwise ask "Enter the times: " and read one integer (120 to 400 minutes) for each runner, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the times into an array in `main`. The functions do not read input or display anything; `main` does that.
- `sortFastestFirst` sorts the first n elements from the lowest to the highest time. Write your own **insertion sort**; no library sort.
- `lastIndexOf` returns the index of the **last** element equal to key, or -1 if there is none.
- Report 1: sort and display "Sorted:" followed by the times, each one after a space.
- Report 2: ask "Enter time: ", search the times **in the order they were typed** and display "Last runner with this time: position p." where p is the index + 1, or "Time not found." if no runner has that time.
''',
        tests=[
            ("Test 1: 0 runners.", "Easy", 3, [0]),
            ("Test 2: report 2, the time appears twice.", "Easy", 14, [5, 240, 198, 240, 215, 260, 2, 240]),
            ("Test 3: report 2, time not found.", "Easy", 11, [3, 180, 200, 220, 2, 199]),
            ("Test 4: report 1, equal times.", "Hard", 17, [6, 230, 210, 230, 195, 210, 250, 1]),
        ],
        expect=["Invalid number of runners.", "Last runner with this time: position 3.",
                "Time not found.", "Sorted: 195 210 210 230 230 250"],
        full='''// Marathon Times: sorts the finishing times of up to 6 runners,
// or finds the last runner who finished with a given time.
#include <iostream>
using namespace std;

// Sorts the first n times from lowest to highest (insertion sort).
void sortFastestFirst(int list[], int n)
{
    for (int i = 1; i < n; i++)
    {
        int value = list[i];                   // time to insert into the sorted part
        int j = i - 1;                         // walks left through the sorted part
        while (j >= 0 && list[j] > value)
        {
            list[j + 1] = list[j];             // shift a larger time one place right
            j--;
        }
        list[j + 1] = value;
    }
}

// Returns the index of the last element equal to key, or -1 if there is none.
int lastIndexOf(const int list[], int n, int key)
{
    for (int i = n - 1; i >= 0; i--)           // search from the end
        if (list[i] == key)
            return i;
    return -1;
}

int main()
{
    int n;                                     // number of runners
    cout << "Enter number of runners (1 to 6): ";
    cin >> n;
    if (n < 1 || n > 6)                        // check the size first
    {
        cout << "Invalid number of runners." << endl;
        return 0;
    }
    int times[6];                              // finishing time of each runner
    cout << "Enter the times: ";
    for (int i = 0; i < n; i++)                // read the times
        cin >> times[i];
    int report;                                // 1 = sorted list, 2 = search
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        sortFastestFirst(times, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << times[i];
        cout << endl;
    }
    else                                       // report 2: search the unsorted times
    {
        int key;                               // time typed by the user
        cout << "Enter time: ";
        cin >> key;
        int pos = lastIndexOf(times, n, key);  // index of the last match, or -1
        if (pos == -1)
            cout << "Time not found." << endl;
        else
            cout << "Last runner with this time: position " << pos + 1 << "." << endl;
    }
    return 0;
}
''',
        why="Inserting shifts larger times right, so equal times stay together. lastIndexOf searches from the end and "
            "returns an index; main adds 1 to turn it into a position.")

    # ---------------------------------------------------------------- version 2
    add("coding-q1", "exam", "Room Temperatures", "Easy",
        marks=50,
        functions=["void bubbleSortDescending(int list[], int n)",
                   "int countEqual(const int list[], int n, int key)"],
        task='''Sort the temperatures measured in the rooms of a building, or count the rooms at a given temperature.

**Input**

- Ask "Enter number of rooms (1 to 9): ". If it is not from 1 to 9, display "Invalid number of rooms." and end.
- Otherwise ask "Enter the temperatures: " and read one integer (10 to 35 degrees) for each room, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the temperatures into an array in `main`. The functions do not read input or display anything; `main` does that.
- `bubbleSortDescending` sorts the first n elements from the highest to the lowest. Write your own **bubble sort**; no library sort.
- `countEqual` returns how many of the first n elements are equal to key.
- Report 1: sort and display "Sorted:" followed by the temperatures, each one after a space.
- Report 2: ask "Enter temperature: " and display "Rooms at this temperature: c", or "No room at this temperature." when the count is 0.
''',
        tests=[
            ("Test 1: 10 rooms.", "Easy", 3, [10]),
            ("Test 2: report 2, three rooms match.", "Easy", 14, [6, 21, 23, 21, 19, 25, 21, 2, 21]),
            ("Test 3: report 2, no room matches.", "Easy", 11, [4, 20, 22, 24, 18, 2, 23]),
            ("Test 4: report 1, data already in ascending order.", "Hard", 17, [5, 18, 19, 19, 22, 26, 1]),
        ],
        expect=["Invalid number of rooms.", "Rooms at this temperature: 3",
                "No room at this temperature.", "Sorted: 26 22 19 19 18"],
        full='''// Room Temperatures: sorts the temperatures of up to 9 rooms from hottest to coldest,
// or counts the rooms at a given temperature.
#include <iostream>
using namespace std;

// Sorts the first n values from highest to lowest (bubble sort).
void bubbleSortDescending(int list[], int n)
{
    for (int pass = 0; pass < n - 1; pass++)
        for (int j = 0; j < n - 1 - pass; j++)
            if (list[j] < list[j + 1])         // neighbours in the wrong order
            {
                int temp = list[j];            // swap them
                list[j] = list[j + 1];
                list[j + 1] = temp;
            }
}

// Returns how many of the first n values are equal to key.
int countEqual(const int list[], int n, int key)
{
    int count = 0;                             // rooms with this temperature
    for (int i = 0; i < n; i++)
        if (list[i] == key)
            count++;
    return count;
}

int main()
{
    int n;                                     // number of rooms
    cout << "Enter number of rooms (1 to 9): ";
    cin >> n;
    if (n < 1 || n > 9)                        // check the size first
    {
        cout << "Invalid number of rooms." << endl;
        return 0;
    }
    int temp[9];                               // temperature of each room
    cout << "Enter the temperatures: ";
    for (int i = 0; i < n; i++)                // read the temperatures
        cin >> temp[i];
    int report;                                // 1 = sorted list, 2 = count
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        bubbleSortDescending(temp, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << temp[i];
        cout << endl;
    }
    else                                       // report 2: count the matches
    {
        int key;                               // temperature typed by the user
        cout << "Enter temperature: ";
        cin >> key;
        int count = countEqual(temp, n, key);  // rooms at that temperature
        if (count == 0)
            cout << "No room at this temperature." << endl;
        else
            cout << "Rooms at this temperature: " << count << endl;
    }
    return 0;
}
''',
        why="Each bubble-sort pass swaps neighbours that are in the wrong order, so the smallest value sinks to the end. "
            "The count is returned as a number; main decides which message to print.")

    # ---------------------------------------------------------------- version 3
    add("coding-q1", "exam", "Club Member Ages", "Medium",
        marks=50,
        functions=["void sortAges(int list[], int n)",
                   "int firstAbove(const int list[], int n, int key)"],
        task='''Sort the ages of the members of a club, or find the first member older than a given age.

**Input**

- Ask "Enter number of members (1 to 8): ". If it is not from 1 to 8, display "Invalid number of members." and end.
- Otherwise ask "Enter the ages: " and read one integer (16 to 90) for each member, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the ages into an array in `main`. The functions do not read input or display anything; `main` does that.
- `sortAges` sorts the first n elements from the youngest to the oldest. Write your own **selection sort**; no library sort.
- `firstAbove` returns the index of the first element **strictly greater** than key, or -1 if there is none.
- Report 1: sort and display "Sorted:" followed by the ages, each one after a space.
- Report 2: ask "Enter age: ", search the ages **in the order they were typed** and display "First older member at position p." where p is the index + 1, or "No member is older." if there is none.
''',
        tests=[
            ("Test 1: -2 members.", "Easy", 3, [-2]),
            ("Test 2: report 2, an older member exists.", "Easy", 14, [5, 19, 34, 27, 41, 22, 2, 35]),
            ("Test 3: report 2, nobody is older.", "Easy", 11, [4, 18, 25, 33, 29, 2, 40]),
            ("Test 4: report 1, ages in reverse order with a repeat.", "Hard", 17, [6, 60, 52, 45, 45, 30, 21, 1]),
        ],
        expect=["Invalid number of members.", "First older member at position 4.",
                "No member is older.", "Sorted: 21 30 45 45 52 60"],
        full='''// Club Member Ages: sorts the ages of up to 8 club members,
// or finds the first member older than a given age.
#include <iostream>
using namespace std;

// Sorts the first n ages from youngest to oldest (selection sort).
void sortAges(int list[], int n)
{
    for (int i = 0; i < n - 1; i++)
    {
        int small = i;                         // index of the youngest age found so far
        for (int j = i + 1; j < n; j++)
            if (list[j] < list[small])
                small = j;
        int temp = list[i];                    // swap it into position i
        list[i] = list[small];
        list[small] = temp;
    }
}

// Returns the index of the first age greater than key, or -1 if there is none.
int firstAbove(const int list[], int n, int key)
{
    for (int i = 0; i < n; i++)
        if (list[i] > key)
            return i;
    return -1;
}

int main()
{
    int n;                                     // number of members
    cout << "Enter number of members (1 to 8): ";
    cin >> n;
    if (n < 1 || n > 8)                        // check the size first
    {
        cout << "Invalid number of members." << endl;
        return 0;
    }
    int ages[8];                               // age of each member
    cout << "Enter the ages: ";
    for (int i = 0; i < n; i++)                // read the ages
        cin >> ages[i];
    int report;                                // 1 = sorted list, 2 = search
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        sortAges(ages, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << ages[i];
        cout << endl;
    }
    else                                       // report 2: search the unsorted ages
    {
        int key;                               // age typed by the user
        cout << "Enter age: ";
        cin >> key;
        int pos = firstAbove(ages, n, key);    // index of the first older member, or -1
        if (pos == -1)
            cout << "No member is older." << endl;
        else
            cout << "First older member at position " << pos + 1 << "." << endl;
    }
    return 0;
}
''',
        why="Selection sort picks the youngest remaining age and swaps it into place, even when the data starts in reverse. "
            "firstAbove uses > (not >=) and stops at the first match: 19, 34, 27, 41 gives index 3, position 4.")

    # ---------------------------------------------------------------- version 4
    add("coding-q1", "exam", "Goals per Match", "Medium",
        marks=50,
        functions=["void sortMostGoalsFirst(int list[], int n)",
                   "bool contains(const int list[], int n, int key)"],
        task='''Sort the goals a team scored in each match of a season, or check whether a match had a given score.

**Input**

- Ask "Enter number of matches (1 to 10): ". If it is not from 1 to 10, display "Invalid number of matches." and end.
- Otherwise ask "Enter the goals: " and read one integer (0 to 9) for each match, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the goals into an array in `main`. The functions do not read input or display anything; `main` does that.
- `sortMostGoalsFirst` sorts the first n elements from the highest to the lowest. Write your own **insertion sort**; no library sort.
- `contains` returns true if one of the first n elements is equal to key, false otherwise.
- Report 1: sort and display "Sorted:" followed by the goals, each one after a space.
- Report 2: ask "Enter goals: " and display "A match with g goals was played." or "No match with g goals." where g is the number typed.
''',
        tests=[
            ("Test 1: 11 matches.", "Easy", 3, [11]),
            ("Test 2: report 2, the score was played.", "Easy", 14, [7, 2, 0, 3, 1, 4, 0, 2, 2, 4]),
            ("Test 3: report 2, the score was not played.", "Easy", 11, [5, 1, 0, 2, 1, 3, 2, 5]),
            ("Test 4: report 1, many equal values.", "Hard", 17, [8, 1, 3, 0, 3, 1, 5, 0, 2, 1]),
        ],
        expect=["Invalid number of matches.", "A match with 4 goals was played.",
                "No match with 5 goals.", "Sorted: 5 3 3 2 1 1 0 0"],
        full='''// Goals per Match: sorts the goals of up to 10 matches from most to fewest,
// or checks whether a match ended with a given number of goals.
#include <iostream>
using namespace std;

// Sorts the first n values from highest to lowest (insertion sort).
void sortMostGoalsFirst(int list[], int n)
{
    for (int i = 1; i < n; i++)
    {
        int value = list[i];                   // goals to insert into the sorted part
        int j = i - 1;                         // walks left through the sorted part
        while (j >= 0 && list[j] < value)
        {
            list[j + 1] = list[j];             // shift a smaller value one place right
            j--;
        }
        list[j + 1] = value;
    }
}

// Returns true if one of the first n values is equal to key.
bool contains(const int list[], int n, int key)
{
    for (int i = 0; i < n; i++)
        if (list[i] == key)
            return true;                       // found: no need to look further
    return false;
}

int main()
{
    int n;                                     // number of matches
    cout << "Enter number of matches (1 to 10): ";
    cin >> n;
    if (n < 1 || n > 10)                       // check the size first
    {
        cout << "Invalid number of matches." << endl;
        return 0;
    }
    int goals[10];                             // goals scored in each match
    cout << "Enter the goals: ";
    for (int i = 0; i < n; i++)                // read the goals
        cin >> goals[i];
    int report;                                // 1 = sorted list, 2 = search
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        sortMostGoalsFirst(goals, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << goals[i];
        cout << endl;
    }
    else                                       // report 2: search for the score
    {
        int key;                               // goals typed by the user
        cout << "Enter goals: ";
        cin >> key;
        if (contains(goals, n, key))
            cout << "A match with " << key << " goals was played." << endl;
        else
            cout << "No match with " << key << " goals." << endl;
    }
    return 0;
}
''',
        why="For a descending insertion sort the shift test is list[j] < value; equal values are not shifted, so the loop stops. "
            "contains returns false only after the whole loop, never inside it.")

    # ---------------------------------------------------------------- version 5
    add("coding-q1", "exam", "Book Page Counts", "Hard",
        marks=50,
        functions=["void bubbleSortAscending(int list[], int n)",
                   "int countBetween(const int list[], int n, int low, int high)"],
        task='''Sort the page counts of the books on a shelf, or count the books whose length is in a range.

**Input**

- Ask "Enter number of books (1 to 7): ". If it is not from 1 to 7, display "Invalid number of books." and end.
- Otherwise ask "Enter the page counts: " and read one integer (20 to 1500) for each book, then ask "Choose report (1 to 2): ". Assume the report is valid.

**What your program must do**

- Read the page counts into an array in `main`. The functions do not read input or display anything; `main` does that.
- `bubbleSortAscending` sorts the first n elements from the lowest to the highest. Write your own **bubble sort**; no library sort.
- `countBetween` returns how many of the first n elements are from low to high (both included).
- Report 1: sort and display "Sorted:" followed by the page counts, each one after a space.
- Report 2: ask "Enter lowest and highest pages: ", read two integers and display "Books in range: c", or "No book in this range." when the count is 0.
''',
        tests=[
            ("Test 1: 8 books.", "Easy", 3, [8]),
            ("Test 2: report 2, some books in range.", "Easy", 14, [6, 320, 150, 410, 275, 98, 300, 2, 200, 350]),
            ("Test 3: report 2, no book in range.", "Easy", 11, [3, 120, 450, 90, 2, 200, 400]),
            ("Test 4: report 1, already sorted with equal values.", "Hard", 17, [7, 100, 150, 150, 220, 300, 300, 512, 1]),
        ],
        expect=["Invalid number of books.", "Books in range: 3",
                "No book in this range.", "Sorted: 100 150 150 220 300 300 512"],
        full='''// Book Page Counts: sorts the page counts of up to 7 books,
// or counts the books whose page count is in a range.
#include <iostream>
using namespace std;

// Sorts the first n values from lowest to highest (bubble sort).
void bubbleSortAscending(int list[], int n)
{
    for (int pass = 0; pass < n - 1; pass++)
        for (int j = 0; j < n - 1 - pass; j++)
            if (list[j] > list[j + 1])         // neighbours in the wrong order
            {
                int temp = list[j];            // swap them
                list[j] = list[j + 1];
                list[j + 1] = temp;
            }
}

// Returns how many of the first n values are from low to high (both included).
int countBetween(const int list[], int n, int low, int high)
{
    int count = 0;                             // books in the range
    for (int i = 0; i < n; i++)
        if (list[i] >= low && list[i] <= high)
            count++;
    return count;
}

int main()
{
    int n;                                     // number of books
    cout << "Enter number of books (1 to 7): ";
    cin >> n;
    if (n < 1 || n > 7)                        // check the size first
    {
        cout << "Invalid number of books." << endl;
        return 0;
    }
    int pages[7];                              // page count of each book
    cout << "Enter the page counts: ";
    for (int i = 0; i < n; i++)                // read the page counts
        cin >> pages[i];
    int report;                                // 1 = sorted list, 2 = count in a range
    cout << "Choose report (1 to 2): ";
    cin >> report;
    if (report == 1)                           // report 1: sort and display
    {
        bubbleSortAscending(pages, n);
        cout << "Sorted:";
        for (int i = 0; i < n; i++)
            cout << " " << pages[i];
        cout << endl;
    }
    else                                       // report 2: count the books in the range
    {
        int low, high;                         // range typed by the user
        cout << "Enter lowest and highest pages: ";
        cin >> low >> high;
        int count = countBetween(pages, n, low, high);   // books in the range
        if (count == 0)
            cout << "No book in this range." << endl;
        else
            cout << "Books in range: " << count << endl;
    }
    return 0;
}
''',
        why="Both ends are included, so the test is >= low && <= high (320, 275 and 300 are in 200..350). "
            "On sorted data bubble sort makes no swaps, and equal neighbours are never swapped because the test is >.")
