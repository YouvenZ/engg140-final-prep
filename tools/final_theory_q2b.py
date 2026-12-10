"""Bank for theory Q2(b): 10 versions of "read one integer (ask again while invalid), then split it with / and %"."""


def register(add):
    # ---------------------------------------------------------------- 1
    add("theory-q2b", "exam", "Flour in kilograms", "Easy",
        functions=[],
        task="""A bakery scale shows the weight of flour in **grams**. Write a complete C++ program that reads the weight in grams
(ask again while it is 0 or negative) and prints it as kilograms and grams. For 2350 it prints `2 kg 350 g`.
*Hint:* 1 kg = 1000 g, so use / 1000 for the kilograms and % 1000 for the grams left.""",
        tests=[("Example 1", "Easy", 10, [2350]), ("Example 2: invalid first.", "Medium", 15, [-40, 0, 5007])],
        expect=["2 kg 350 g", "5 kg 7 g"],
        full="""// Flour in kilograms: reads a weight in grams and prints it as kg and g.
#include <iostream>
using namespace std;

int main()
{
    int grams;                             // weight typed by the user
    cout << "Enter grams: ";
    cin >> grams;
    while (grams <= 0)                     // ask again while invalid
    {
        cout << "Enter grams: ";
        cin >> grams;
    }
    int kg = grams / 1000;                 // whole kilograms
    int rest = grams % 1000;               // grams left over
    cout << kg << " kg " << rest << " g" << endl;
    return 0;
}
""",
        why="Int division by 1000 drops the remainder, and % 1000 gives exactly that remainder. The while loop keeps asking until the weight is positive.")

    # ---------------------------------------------------------------- 2
    add("theory-q2b", "exam", "Holiday in weeks", "Medium",
        functions=[],
        task="""A travel agency books holidays of **1 to 365 days**. Write a complete C++ program that reads the length of a holiday
in days (ask again while it is not from 1 to 365) and prints it in weeks and days. For 45 it prints `6 weeks and 3 days`.
*Hint:* the loop condition must catch both ends: `days < 1 || days > 365`.""",
        tests=[("Example 1", "Easy", 10, [45]), ("Example 2: invalid first.", "Medium", 15, [400, 0, 30])],
        expect=["6 weeks and 3 days", "4 weeks and 2 days"],
        full="""// Holiday in weeks: reads a number of days (1 to 365) and prints weeks and days.
#include <iostream>
using namespace std;

int main()
{
    int days;                              // holiday length typed by the user
    cout << "Enter days (1 to 365): ";
    cin >> days;
    while (days < 1 || days > 365)         // ask again while out of range
    {
        cout << "Enter days (1 to 365): ";
        cin >> days;
    }
    int weeks = days / 7;                  // full weeks
    int left = days % 7;                   // days after the full weeks
    cout << weeks << " weeks and " << left << " days" << endl;
    return 0;
}
""",
        why="A range check needs || between the two wrong cases: a value is invalid if it is too small OR too big. Then / 7 and % 7 split the days.")

    # ---------------------------------------------------------------- 3
    add("theory-q2b", "exam", "Change in coins", "Hard",
        functions=[],
        task="""A vending machine gives change in **fils** (1 AED = 100 fils). Write a complete C++ program that reads an amount
from 1 to 999 fils (ask again while it is out of range) and prints how many whole dirhams, 50-fils coins and 25-fils coins it gives,
and the fils left. For 385 it prints `3 AED, 1 x 50 fils, 1 x 25 fils, 10 fils`.
*Hint:* after each step keep only the remainder (`amount % 100`, then `% 50`, then `% 25`).""",
        tests=[("Example 1", "Easy", 10, [385]), ("Example 2: invalid first.", "Medium", 15, [-1, 1000, 270])],
        expect=["3 AED, 1 x 50 fils, 1 x 25 fils, 10 fils", "2 AED, 1 x 50 fils, 0 x 25 fils, 20 fils"],
        full="""// Change in coins: reads an amount in fils and splits it into AED, 50 and 25 fils coins.
#include <iostream>
using namespace std;

int main()
{
    int fils;                              // amount typed by the user
    cout << "Enter fils (1 to 999): ";
    cin >> fils;
    while (fils < 1 || fils > 999)         // ask again while out of range
    {
        cout << "Enter fils (1 to 999): ";
        cin >> fils;
    }
    int aed = fils / 100;                  // whole dirhams
    fils = fils % 100;                     // fils left after the dirhams
    int c50 = fils / 50;                   // 50-fils coins
    fils = fils % 50;
    int c25 = fils / 25;                   // 25-fils coins
    fils = fils % 25;                      // fils still left
    cout << aed << " AED, " << c50 << " x 50 fils, " << c25 << " x 25 fils, " << fils << " fils" << endl;
    return 0;
}
""",
        why="Each / takes the biggest coin as many times as it fits, and each % keeps what is left for the next coin. For 270: 2 AED, 70 left, one 50, 20 left, no 25.")

    # ---------------------------------------------------------------- 4
    add("theory-q2b", "exam", "Server uptime", "Medium",
        functions=[],
        task="""A server reports how long it has been running in **minutes**. Write a complete C++ program that reads the uptime in
minutes (ask again while it is negative) and prints it as days, hours and minutes. For 3000 it prints `2 d 2 h 0 min`.
*Hint:* one day has 24 * 60 = 1440 minutes; split the days off first, then split the rest into hours and minutes.""",
        tests=[("Example 1", "Easy", 10, [3000]), ("Example 2: invalid first.", "Medium", 15, [-10, 1505])],
        expect=["2 d 2 h 0 min", "1 d 1 h 5 min"],
        full="""// Server uptime: reads a time in minutes and prints days, hours and minutes.
#include <iostream>
using namespace std;

int main()
{
    int minutes;                           // uptime typed by the user
    cout << "Enter minutes: ";
    cin >> minutes;
    while (minutes < 0)                    // ask again while negative
    {
        cout << "Enter minutes: ";
        cin >> minutes;
    }
    int d = minutes / 1440;                // full days
    int rest = minutes % 1440;             // minutes after the full days
    int h = rest / 60;                     // full hours
    int m = rest % 60;                     // minutes left
    cout << d << " d " << h << " h " << m << " min" << endl;
    return 0;
}
""",
        why="3000 / 1440 = 2 days with 120 minutes left, which is 2 h 0 min. Zero is valid here, so the loop only rejects negative values.")

    # ---------------------------------------------------------------- 5
    add("theory-q2b", "exam", "Egg boxes", "Easy",
        functions=[],
        task="""A farm packs eggs in **boxes of 12**. Write a complete C++ program that reads the number of eggs collected,
from 1 to 500 (ask again while it is out of range), and prints the number of full boxes and the loose eggs.
For 100 it prints `8 full boxes, 4 loose eggs`.
*Hint:* / 12 gives the full boxes and % 12 the eggs that do not fill a box.""",
        tests=[("Example 1", "Easy", 10, [100]), ("Example 2: invalid first.", "Medium", 15, [0, 600, 36])],
        expect=["8 full boxes, 4 loose eggs", "3 full boxes, 0 loose eggs"],
        full="""// Egg boxes: reads a number of eggs and prints full boxes of 12 and loose eggs.
#include <iostream>
using namespace std;

int main()
{
    int eggs;                              // eggs typed by the user
    cout << "Enter eggs (1 to 500): ";
    cin >> eggs;
    while (eggs < 1 || eggs > 500)         // ask again while out of range
    {
        cout << "Enter eggs (1 to 500): ";
        cin >> eggs;
    }
    int boxes = eggs / 12;                 // full boxes
    int loose = eggs % 12;                 // eggs left over
    cout << boxes << " full boxes, " << loose << " loose eggs" << endl;
    return 0;
}
""",
        why="100 = 8 * 12 + 4, so / gives 8 and % gives 4. With 36 the remainder is 0: all eggs fit in boxes.")

    # ---------------------------------------------------------------- 6
    add("theory-q2b", "exam", "Century of a year", "Hard",
        functions=[],
        task="""Write a complete C++ program that reads a **4-digit year** (ask again while it is not from 1000 to 9999) and prints
its century and its last two digits. The 21st century runs from 2001 to 2100, so 1900 is still in century 19.
For 2026 it prints `Century 21, last two digits 26`.
*Hint:* the century is (year + 99) / 100 with int division (this rounds up); the last two digits are year % 100.""",
        tests=[("Example 1", "Easy", 10, [2026]), ("Example 2: invalid first.", "Hard", 15, [999, 12345, 1900])],
        expect=["Century 21, last two digits 26", "Century 19, last two digits 0"],
        full="""// Century of a year: reads a 4-digit year and prints its century and last two digits.
#include <iostream>
using namespace std;

int main()
{
    int year;                              // year typed by the user
    cout << "Enter a year (1000 to 9999): ";
    cin >> year;
    while (year < 1000 || year > 9999)     // ask again while not 4 digits
    {
        cout << "Enter a year (1000 to 9999): ";
        cin >> year;
    }
    int century = (year + 99) / 100;       // century, rounded up
    int last = year % 100;                 // last two digits
    cout << "Century " << century << ", last two digits " << last << endl;
    return 0;
}
""",
        why="year / 100 + 1 would give 20 for 1900, which is wrong; adding 99 before the division rounds up only when there is a remainder. 1900 % 100 is 0.")

    # ---------------------------------------------------------------- 7
    add("theory-q2b", "exam", "Laps of the track", "Medium",
        functions=[],
        task="""A running track is **400 m** long. Write a complete C++ program that reads the distance a runner covered in metres
(ask again while it is 0 or negative) and prints the number of full laps and the metres of the last unfinished lap.
For 3000 it prints `7 laps and 200 m`.
*Hint:* / 400 gives the full laps and % 400 the metres left.""",
        tests=[("Example 1", "Easy", 10, [3000]), ("Example 2: invalid first.", "Medium", 15, [-5, 0, 1600])],
        expect=["7 laps and 200 m", "4 laps and 0 m"],
        full="""// Laps of the track: reads a distance in metres and prints full 400 m laps and metres left.
#include <iostream>
using namespace std;

int main()
{
    int metres;                            // distance typed by the user
    cout << "Enter metres: ";
    cin >> metres;
    while (metres <= 0)                    // ask again while invalid
    {
        cout << "Enter metres: ";
        cin >> metres;
    }
    int laps = metres / 400;               // full laps
    int left = metres % 400;               // metres of the last lap
    cout << laps << " laps and " << left << " m" << endl;
    return 0;
}
""",
        why="7 * 400 = 2800, so 3000 m is 7 laps with 200 m left. Both 0 and -5 are rejected by the condition metres <= 0.")

    # ---------------------------------------------------------------- 8
    add("theory-q2b", "exam", "Buses for a school trip", "Medium",
        functions=[],
        task="""A school trip uses buses with **45 seats**. Write a complete C++ program that reads the number of people,
from 1 to 1000 (ask again while it is out of range), and prints how many buses are needed and how many seats stay empty.
For 100 it prints `3 buses, 35 empty seats`.
*Hint:* a bus that is only partly full still counts, so round up: (people + 44) / 45. Empty seats = buses * 45 - people.""",
        tests=[("Example 1", "Easy", 10, [100]), ("Example 2: invalid first.", "Medium", 15, [0, 1200, 90])],
        expect=["3 buses, 35 empty seats", "2 buses, 0 empty seats"],
        full="""// Buses for a school trip: reads a number of people and prints buses of 45 seats and empty seats.
#include <iostream>
using namespace std;

int main()
{
    int people;                            // number of people typed by the user
    cout << "Enter people (1 to 1000): ";
    cin >> people;
    while (people < 1 || people > 1000)    // ask again while out of range
    {
        cout << "Enter people (1 to 1000): ";
        cin >> people;
    }
    int buses = (people + 44) / 45;        // buses needed (rounded up)
    int empty = buses * 45 - people;       // seats nobody uses
    cout << buses << " buses, " << empty << " empty seats" << endl;
    return 0;
}
""",
        why="100 / 45 is only 2, which leaves 10 people behind; adding 44 first makes it 3. 3 buses hold 135, so 35 seats are empty.")

    # ---------------------------------------------------------------- 9
    add("theory-q2b", "exam", "Digits of a code", "Hard",
        functions=[],
        task="""A ticket code is a positive whole number. Write a complete C++ program that reads the code (ask again while it is
0 or negative) and prints how many digits it has and the sum of its digits. For 4096 it prints `4 digits, sum 19`.
*Hint:* in a while loop, n % 10 is the last digit and n / 10 removes it; stop when n becomes 0.""",
        tests=[("Example 1", "Easy", 10, [4096]), ("Example 2: invalid first.", "Hard", 15, [-27, 0, 70500])],
        expect=["4 digits, sum 19", "5 digits, sum 12"],
        full="""// Digits of a code: reads a positive number and prints its number of digits and their sum.
#include <iostream>
using namespace std;

int main()
{
    int n;                                 // code typed by the user
    cout << "Enter code: ";
    cin >> n;
    while (n <= 0)                         // ask again while invalid
    {
        cout << "Enter code: ";
        cin >> n;
    }
    int count = 0, sum = 0;                // number of digits and their sum
    while (n > 0)                          // take the digits off one by one
    {
        sum += n % 10;                     // add the last digit
        count++;
        n = n / 10;                        // remove the last digit
    }
    cout << count << " digits, sum " << sum << endl;
    return 0;
}
""",
        why="Each pass adds the last digit and removes it, so the loop runs once per digit. The zeros in 70500 count as digits but add nothing: 7 + 5 = 12.")

    # ---------------------------------------------------------------- 10
    add("theory-q2b", "exam", "Double-sided printing", "Easy",
        functions=[],
        task="""A printer prints **double-sided**: each sheet holds 2 pages. Write a complete C++ program that reads the number of
pages, from 1 to 500 (ask again while it is out of range), and prints the sheets needed and the number of blank sides.
For 37 it prints `19 sheets, blank sides: 1`.
*Hint:* sheets = (pages + 1) / 2 rounds up; an odd number of pages leaves pages % 2 = 1 blank side.""",
        tests=[("Example 1", "Easy", 10, [37]), ("Example 2: invalid first.", "Medium", 15, [0, -3, 120])],
        expect=["19 sheets, blank sides: 1", "60 sheets, blank sides: 0"],
        full="""// Double-sided printing: reads a number of pages and prints sheets needed and blank sides.
#include <iostream>
using namespace std;

int main()
{
    int pages;                             // pages typed by the user
    cout << "Enter pages (1 to 500): ";
    cin >> pages;
    while (pages < 1 || pages > 500)       // ask again while out of range
    {
        cout << "Enter pages (1 to 500): ";
        cin >> pages;
    }
    int sheets = (pages + 1) / 2;          // sheets needed (rounded up)
    int blank = pages % 2;                 // 1 if the last back side is empty
    cout << sheets << " sheets, blank sides: " << blank << endl;
    return 0;
}
""",
        why="37 pages need 18 full sheets plus one more for page 37, whose back stays blank. Adding 1 before / 2 rounds up only for odd page counts.")
