"""Theory Q2(a) bank: exact output of a short program, lines (i)-(v).
Check with:  python3 tools/build_final.py --check final_theory_q2a
"""

Q = "Write the exact output of this program, one line for each comment (i) to (v)."


def register(add):
    # ---------------------------------------------------------------- 1
    add("theory-q2a", "predict", "Grams, labels and stock", "Medium",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int grams = 2750;                      // a mass in grams
    cout << grams / 1000 << " kg " << grams % 1000 << " g" << endl;   // (i)

    string label = "TEA-0815";
    cout << label.length() << " " << label.substr(4, 2) << " " << label[2] << endl;   // (ii)

    int stock = 90, days = 0;
    while (stock >= 25) { stock -= 25; days++; }
    cout << days << " " << stock << endl;  // (iii)

    int pack = 5;
    do { pack *= 3; } while (pack < 40);
    cout << pack << endl;                  // (iv)

    bool alert = (stock < 20) || (days == 2) && (pack > 50);
    cout << alert << endl;                 // (v)
    return 0;
}
""",
        expect="2 kg 750 g\n8 08 A\n3 15\n45\n1",
        why="(i) / gives whole kg, % the grams left. (ii) substr(4, 2) takes 2 characters from index 4; label[2] is the 3rd character. "
            "(iii) 90, 65, 40, 15: three steps. (iv) 15 then 45, which stops the loop. (v) && is done first, but stock < 20 is already true, so true || ... = 1.")

    # ---------------------------------------------------------------- 2
    add("theory-q2a", "predict", "Weeks, dates and a loan", "Easy",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int days = 100;                        // a number of days
    cout << days / 7 << " weeks " << days % 7 << " days" << endl;   // (i)

    string date = "2026-12-10";
    cout << date.length() << " " << date.substr(5, 2) << " " << date[9] << endl;   // (ii)

    int balance = 500, months = 0;
    while (balance > 0) { balance -= 120; months++; }
    cout << months << " " << balance << endl;   // (iii)

    int n = 7;
    do { n -= 10; } while (n > 0);
    cout << n << endl;                     // (iv)

    bool late = (months > 4) && (balance < 0) || (n == 0);
    cout << late << endl;                  // (v)
    return 0;
}
""",
        expect="14 weeks 2 days\n10 12 0\n5 -100\n-3\n1",
        why="(i) 14 * 7 = 98, so 2 days remain. (ii) the date has 10 characters; substr(5, 2) is the month; date[9] is the last digit. "
            "(iii) 500, 380, 260, 140, 20, -100: the loop only stops once balance is no longer > 0. (iv) the body runs once: -3 is not > 0. "
            "(v) true && true = true, then true || false = 1.")

    # ---------------------------------------------------------------- 3
    add("theory-q2a", "predict", "Eggs, hens and crates", "Medium",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int eggs = 87;                         // eggs collected today
    cout << eggs / 12 << " boxes, " << eggs % 12 << " left" << endl;   // (i)

    string farm = "Green Valley";
    cout << farm.length() << " " << farm.find(' ') << " " << farm.substr(6) << endl;   // (ii)

    int hens = 1, weeks = 0;
    while (hens < 30) { hens = hens * 2 + 1; weeks++; }
    cout << weeks << " " << hens << endl;  // (iii)

    int crates = 0, total = 0;
    do { crates++; total += 18; } while (total < 50);
    cout << crates << " " << total << endl;   // (iv)

    bool full = !(crates == 3) || (total > 50) && (weeks < 4);
    cout << full << endl;                  // (v)
    return 0;
}
""",
        expect="7 boxes, 3 left\n12 5 Valley\n4 31\n3 54\n0",
        why="(i) 7 * 12 = 84, so 3 eggs are left. (ii) the space counts as a character; find(' ') gives its index 5; substr(6) runs to the end. "
            "(iii) 3, 7, 15, 31 in 4 steps. (iv) 18, 36, 54. (v) !(true) is false; && first: true && false = false; false || false = 0.")

    # ---------------------------------------------------------------- 4
    add("theory-q2a", "predict", "Metres, roads and laps", "Medium",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int lengthCm = 1508;                   // a length in centimetres
    cout << lengthCm / 100 << " m " << lengthCm % 100 << " cm" << endl;   // (i)

    string road = "E11-NORTH";
    cout << road.length() << " " << road.substr(1, 2) << " " << road[road.length() - 1] << endl;   // (ii)

    int km = 0, laps = 0;
    while (km + 4 <= 15) { km += 4; laps++; }
    cout << laps << " " << km << endl;     // (iii)

    int speed = 120;
    do { speed -= 25; } while (speed > 60);
    cout << speed << endl;                 // (iv)

    bool slow = (speed < 50) && (laps > 3) || (km % 4 == 0);
    cout << slow << endl;                  // (v)
    return 0;
}
""",
        expect="15 m 8 cm\n9 11 H\n3 12\n45\n1",
        why="(i) 1508 % 100 is 8 (printed as 8, not 08). (ii) road[length() - 1] is the last character. "
            "(iii) km becomes 4, 8, 12; 12 + 4 = 16 > 15 stops it. (iv) 95, 70, 45. "
            "(v) && is done before ||: true && false = false; then false || (12 % 4 == 0) = 1.")

    # ---------------------------------------------------------------- 5
    add("theory-q2a", "predict", "Film night", "Medium",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int minutes = 135;                     // length of the film
    cout << minutes / 60 << "h" << minutes % 60 << endl;   // (i)

    string title = "STAR*WALK";
    cout << title.find('*') << " " << title.substr(5) << " " << title[0] << title[8] << endl;   // (ii)

    int tickets = 23, groups = 0;
    while (tickets >= 6) { tickets -= 6; groups++; }
    cout << groups << " " << tickets << endl;   // (iii)

    int t = 1;
    do { t = t * 10; } while (t <= 100);
    cout << t << endl;                     // (iv)

    bool sold = (groups == 4) || (tickets < 6) && (t > 999);
    cout << sold << endl;                  // (v)
    return 0;
}
""",
        expect="2h15\n4 WALK SK\n3 5\n1000\n1",
        why="(i) 2 hours and 15 minutes, with no spaces printed. (ii) '*' is at index 4; title[0] and title[8] are printed with nothing between them. "
            "(iii) 23, 17, 11, 5. (iv) 10, 100 (still <= 100), 1000. (v) && first: true && true = true; false || true = 1.")

    # ---------------------------------------------------------------- 6
    add("theory-q2a", "predict", "Pages of a book", "Medium",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int pages = 365;                       // pages in the book
    cout << pages / 30 << " " << pages % 30 << endl;   // (i)

    string isbn = "978-1-23";
    cout << isbn.length() << " " << isbn.substr(4, 1) << isbn.substr(6) << " " << isbn[3] << endl;   // (ii)

    int left = 365, nights = 0;
    while (left > 40) { left = left / 2; nights++; }
    cout << nights << " " << left << endl; // (iii)

    int read = 0, day = 0;
    do { day++; read += day * 10; } while (read < 50);
    cout << day << " " << read << endl;    // (iv)

    bool done = (read >= 60) && (day != 3) || !(left > 20);
    cout << done << endl;                  // (v)
    return 0;
}
""",
        expect="12 5\n8 123 -\n4 22\n3 60\n0",
        why="(i) 12 * 30 = 360, remainder 5. (ii) \"1\" and \"23\" are printed side by side; isbn[3] is the first '-'. "
            "(iii) int division: 182, 91, 45, 22. (iv) read grows by 10, 20, 30: 10, 30, 60. "
            "(v) true && false = false; !(22 > 20) = false; false || false = 0.")

    # ---------------------------------------------------------------- 7
    add("theory-q2a", "predict", "Bottles, emails and Fibonacci", "Hard",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int ml = 2680;                         // water in millilitres
    cout << ml / 1000 << " " << ml % 1000 / 250 << " " << ml % 1000 % 250 << endl;   // (i)

    string email = "lab7@engg.ae";
    int at = email.find('@');
    cout << email.length() << " " << at << " " << email.substr(at + 1) << " " << email[at - 1] << endl;   // (ii)

    int a = 1, b = 1, count = 0;
    while (b < 20) { int c = a + b; a = b; b = c; count++; }
    cout << count << " " << b << endl;     // (iii)

    int x = 50;
    do { x = x - x / 3; } while (x > 20);
    cout << x << endl;                     // (iv)

    bool r = !(x > 15) || (count == 6) && (a + b == 34);
    cout << r << endl;                     // (v)
    return 0;
}
""",
        expect="2 2 180\n12 4 engg.ae 7\n6 21\n16\n1",
        why="(i) / and % have the same precedence, left to right: 680 / 250 = 2 and 680 % 250 = 180. (ii) '@' is at index 4; email[3] is '7'. "
            "(iii) b goes 2, 3, 5, 8, 13, 21 in 6 steps. (iv) 50 - 16 = 34, 34 - 11 = 23, 23 - 7 = 16. "
            "(v) !(true) = false; && first: true && (13 + 21 == 34) = true; false || true = 1.")

    # ---------------------------------------------------------------- 8
    add("theory-q2a", "predict", "Bus timetable", "Medium",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int toMinutes(int h, int m) { return h * 60 + m; }

int main()
{
    int trip = toMinutes(9, 5) - toMinutes(7, 50);   // trip length in minutes
    cout << trip / 60 << ":" << trip % 60 << endl;   // (i)

    string route = "R12 Airport";
    cout << route.substr(0, 3) << " " << route.length() << " " << route[4] << " " << route.find("port") << endl;   // (ii)

    int stops = 0, time = 0;
    while (time < 30) { time += 7; stops++; }
    cout << stops << " " << time << endl;  // (iii)

    int fuel = 12;
    do { fuel -= 5; } while (fuel > 5);
    cout << fuel << endl;                  // (iv)

    bool onTime = (trip <= 70) || (stops == 5) && (fuel != 2);
    cout << onTime << endl;                // (v)
    return 0;
}
""",
        expect="1:15\nR12 11 A 7\n5 35\n2\n0",
        why="(i) 545 - 470 = 75 minutes = 1 h 15 min. (ii) find(\"port\") gives the index where \"port\" starts, 7. "
            "(iii) 7, 14, 21, 28, 35. (iv) 7, then 2. (v) false || (true && false) = 0.")

    # ---------------------------------------------------------------- 9
    add("theory-q2a", "predict", "Bytes and files", "Hard",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int bytes = 5000;                      // size of a file
    cout << bytes / 1024 << " KB " << bytes % 1024 << " B" << endl;   // (i)

    string file = "report.final.txt";
    int dot = file.find('.');
    cout << file.length() << " " << dot << " " << file.substr(dot + 1, 5) << " " << file[file.length() - 2] << endl;   // (ii)

    int size = 3, copies = 0;
    while (size < 100) { size *= 2; copies++; }
    cout << copies << " " << size << endl; // (iii)

    int files = 0;
    do { files += 4; } while (files % 3 != 0);
    cout << files << endl;                 // (iv)

    bool keep = (size > 200) && (copies < 10) || (files / 5 == 2);
    cout << keep << endl;                  // (v)
    return 0;
}
""",
        expect="4 KB 904 B\n16 6 final x\n6 192\n12\n1",
        why="(i) 4 * 1024 = 4096, so 904 bytes remain. (ii) find gives the FIRST '.', index 6; file[14] is 'x'. "
            "(iii) 6, 12, 24, 48, 96, 192. (iv) 4, 8, 12: stops at the first multiple of 3. "
            "(v) false && ... = false; 12 / 5 is 2 (int division), so false || true = 1.")

    # ---------------------------------------------------------------- 10
    add("theory-q2a", "predict", "Groups and marks", "Easy",
        q=Q,
        full="""#include <iostream>
#include <string>
using namespace std;

int main()
{
    int students = 53;                     // students in the class
    cout << students / 4 << " groups of 4, " << students % 4 << " extra" << endl;   // (i)

    string course = "ENGG140";
    cout << course.substr(0, 4) << " " << course.substr(4) << " " << course.length() << " " << course[6] << endl;   // (ii)

    int sum = 0;
    for (int i = 1; i <= 9; i += 2) sum += i;
    cout << sum << endl;                   // (iii)

    int mark = 95, tries = 0;
    do { mark -= 8; tries++; } while (mark >= 80);
    cout << tries << " " << mark << endl;  // (iv)

    bool pass = (mark >= 80) || (tries == 2) && (sum > 25);
    cout << pass << endl;                  // (v)
    return 0;
}
""",
        expect="13 groups of 4, 1 extra\nENGG 140 7 0\n25\n2 79\n0",
        why="(i) 13 * 4 = 52, 1 extra. (ii) substr(4) runs to the end; course[6] is the last character '0'. "
            "(iii) 1 + 3 + 5 + 7 + 9 = 25. (iv) 87, then 79 ends the loop. (v) false || (true && false) = 0, since 25 > 25 is false.")
