"""Coding Q2 bank, versions 6-10 (tool menus with a switch in main, one nested-loop tool).
Check with:  python3 tools/build_final.py --check final_coding_q2_b
"""


def register(add):
    # ---------------------------------------------------------------- v6
    add("coding-q2", "exam", "Power Tools", "Medium",
        marks=50,
        functions=["int sumCubes(int n)",
                   "int largestPowerOfTwo(int n)",
                   "int countEvenProductPairs(int n)"],
        task='''Write a menu program with three number tools.

**Input**

- Ask "Choose a tool (1 to 3): ". If it is not from 1 to 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` on the tool number in `main`. The functions do not read input or display anything; `main` does that.
- Tool 1: `sumCubes` returns 1×1×1 + 2×2×2 + ... + n×n×n (use a loop). Display "Sum of cubes: " and the result.
- Tool 2: `largestPowerOfTwo` returns the largest power of 2 (1, 2, 4, 8, ...) that is less than or equal to n × 100 (use a loop that doubles). Display "Largest power of 2: " and the result.
- Tool 3: `countEvenProductPairs` returns how many pairs (i, j) with 1 <= i < j <= n have an even product i × j. Use two nested `for` loops. Display "Even product pairs: " and the result.
''',
        tests=[
            ("Test 1: tool 4.", "Easy", 3, [4]),
            ("Test 2: tool 1, n = 4.", "Easy", 12, [1, 4]),
            ("Test 3: tool 2, n = 5.", "Easy", 12, [2, 5]),
            ("Test 4: tool 3, n = 6.", "Hard", 18, [3, 6]),
        ],
        # 1+8+27+64 = 100; largest power of 2 <= 500 is 256; 15 pairs minus 3 odd*odd pairs = 12
        expect=["Invalid tool.", "Sum of cubes: 100", "Largest power of 2: 256", "Even product pairs: 12"],
        full='''// Power Tools: sum of cubes, largest power of 2 up to n*100, or pairs with an even product.
#include <iostream>
using namespace std;

// Returns 1^3 + 2^3 + ... + n^3.
int sumCubes(int n)
{
    int sum = 0;                               // running total of the cubes
    for (int k = 1; k <= n; k++)
        sum += k * k * k;
    return sum;
}

// Returns the largest power of 2 that is <= n * 100.
int largestPowerOfTwo(int n)
{
    int power = 1;                             // current power of 2
    while (power * 2 <= n * 100)
        power *= 2;
    return power;
}

// Returns how many pairs i < j (1..n) have an even product i * j.
int countEvenProductPairs(int n)
{
    int count = 0;                             // pairs found so far
    for (int i = 1; i <= n; i++)
        for (int j = i + 1; j <= n; j++)
            if ((i * j) % 2 == 0)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Choose a tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // reject an invalid tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // the number the tool works on
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // run the chosen tool and display its result
    {
    case 1:
        cout << "Sum of cubes: " << sumCubes(n) << endl;
        break;
    case 2:
        cout << "Largest power of 2: " << largestPowerOfTwo(n) << endl;
        break;
    case 3:
        cout << "Even product pairs: " << countEvenProductPairs(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- v7
    add("coding-q2", "exam", "Multiples and Gaps", "Easy",
        marks=50,
        functions=["int sumEven(int n)",
                   "int countMultiples(int n)",
                   "int countFarPairs(int n)"],
        task='''Write a menu program with three counting tools.

**Input**

- Ask "Select tool (1 to 3): ". If it is not from 1 to 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` on the tool number in `main`. The functions do not read input or display anything; `main` does that.
- Tool 1: `sumEven` returns the sum of the first n even numbers, 2 + 4 + ... + 2n (use a loop). Display "Sum of evens: " and the result.
- Tool 2: `countMultiples` returns how many numbers from 1 to 100 are multiples of n (use a loop). Display "Multiples up to 100: " and the result.
- Tool 3: `countFarPairs` returns how many pairs (i, j) with 1 <= i < j <= n are at least 3 apart (j - i >= 3). Use two nested `for` loops. Display "Far pairs: " and the result.
''',
        tests=[
            ("Test 1: tool 0.", "Easy", 3, [0]),
            ("Test 2: tool 1, n = 5.", "Easy", 12, [1, 5]),
            ("Test 3: tool 2, n = 7.", "Easy", 12, [2, 7]),
            ("Test 4: tool 3, n = 7.", "Hard", 18, [3, 7]),
        ],
        # 2+4+6+8+10 = 30; 7,14,...,98 = 14 numbers; gaps 3,4,5,6 give 4+3+2+1 = 10 pairs
        expect=["Invalid tool.", "Sum of evens: 30", "Multiples up to 100: 14", "Far pairs: 10"],
        full='''// Counting Tools: sum of the first n even numbers, multiples of n up to 100, or pairs at least 3 apart.
#include <iostream>
using namespace std;

// Returns 2 + 4 + ... + 2n.
int sumEven(int n)
{
    int sum = 0;                               // running total
    for (int k = 1; k <= n; k++)
        sum += 2 * k;
    return sum;
}

// Returns how many numbers from 1 to 100 are multiples of n.
int countMultiples(int n)
{
    int count = 0;                             // multiples found so far
    for (int x = 1; x <= 100; x++)
        if (x % n == 0)
            count++;
    return count;
}

// Returns how many pairs i < j (1..n) have j - i >= 3.
int countFarPairs(int n)
{
    int count = 0;                             // pairs found so far
    for (int i = 1; i <= n; i++)
        for (int j = i + 1; j <= n; j++)
            if (j - i >= 3)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Select tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // reject an invalid tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // the number the tool works on
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // run the chosen tool and display its result
    {
    case 1:
        cout << "Sum of evens: " << sumEven(n) << endl;
        break;
    case 2:
        cout << "Multiples up to 100: " << countMultiples(n) << endl;
        break;
    case 3:
        cout << "Far pairs: " << countFarPairs(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- v8
    add("coding-q2", "exam", "Series, Time and Grid", "Medium",
        marks=50,
        functions=["int sumSeries(int n)",
                   "int minutesInWeeks(int n)",
                   "int countGridPoints(int n)"],
        task='''Write a menu program with three integer tools.

**Input**

- Ask "Choose a tool (1 to 3): ". If it is not from 1 to 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` on the tool number in `main`. The functions do not read input or display anything; `main` does that.
- Tool 1: `sumSeries` returns 1×2 + 2×3 + 3×4 + ... + n×(n+1) (use a loop). Display "Series: " and the result.
- Tool 2: `minutesInWeeks` returns the number of minutes in n weeks. Use a loop that adds the minutes of one week (7 days of 24 hours of 60 minutes) n times. Display "Minutes: " and the result.
- Tool 3: `countGridPoints` returns how many grid points (i, j), with i and j each from 1 to n, satisfy i + j <= n. Use two nested `for` loops. Display "Grid points: " and the result.
''',
        tests=[
            ("Test 1: tool 7.", "Easy", 3, [7]),
            ("Test 2: tool 1, n = 4.", "Easy", 12, [1, 4]),
            ("Test 3: tool 2, n = 3.", "Easy", 12, [2, 3]),
            ("Test 4: tool 3, n = 6.", "Hard", 18, [3, 6]),
        ],
        # 2+6+12+20 = 40; 3 * 10080 = 30240; rows i = 1..5 give 5+4+3+2+1 = 15
        expect=["Invalid tool.", "Series: 40", "Minutes: 30240", "Grid points: 15"],
        full='''// Series, Time and Grid: a product series, minutes in n weeks, or grid points with i + j <= n.
#include <iostream>
using namespace std;

// Returns 1*2 + 2*3 + ... + n*(n+1).
int sumSeries(int n)
{
    int sum = 0;                               // running total of the terms
    for (int k = 1; k <= n; k++)
        sum += k * (k + 1);
    return sum;
}

// Returns the number of minutes in n weeks, adding one week at a time.
int minutesInWeeks(int n)
{
    int minutes = 0;                           // minutes counted so far
    for (int week = 1; week <= n; week++)
        minutes += 7 * 24 * 60;
    return minutes;
}

// Returns how many points (i, j) with 1 <= i, j <= n have i + j <= n.
int countGridPoints(int n)
{
    int count = 0;                             // points found so far
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++)
            if (i + j <= n)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Choose a tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // reject an invalid tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // the number the tool works on
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // run the chosen tool and display its result
    {
    case 1:
        cout << "Series: " << sumSeries(n) << endl;
        break;
    case 2:
        cout << "Minutes: " << minutesInWeeks(n) << endl;
        break;
    case 3:
        cout << "Grid points: " << countGridPoints(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- v9
    add("coding-q2", "exam", "Square and Odd Tools", "Hard",
        marks=50,
        functions=["int squareOfSumMinusSumOfSquares(int n)",
                   "int productOfOdds(int n)",
                   "int countPairsMultipleOf4(int n)"],
        task='''Write a menu program with three number tools.

**Input**

- Ask "Choose a tool (1 to 3): ". If it is not from 1 to 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` on the tool number in `main`. The functions do not read input or display anything; `main` does that.
- Tool 1: `squareOfSumMinusSumOfSquares` returns (1 + 2 + ... + n)×(1 + 2 + ... + n) minus (1×1 + 2×2 + ... + n×n). Compute both sums in a loop. Display "Difference: " and the result.
- Tool 2: `productOfOdds` returns the product of all odd numbers from 1 to n (1 × 3 × 5 × ...). Display "Product of odds: " and the result.
- Tool 3: `countPairsMultipleOf4` returns how many pairs (i, j) with 1 <= i < j <= n have a sum i + j that is a multiple of 4. Use two nested `for` loops. Display "Pairs: " and the result.
''',
        tests=[
            ("Test 1: tool -1.", "Easy", 3, [-1]),
            ("Test 2: tool 1, n = 5.", "Easy", 12, [1, 5]),
            ("Test 3: tool 2, n = 8.", "Easy", 12, [2, 8]),
            ("Test 4: tool 3, n = 9.", "Hard", 18, [3, 9]),
        ],
        # 15*15 - 55 = 170; 1*3*5*7 = 105; sums 4: (1,3); 8: (1,7)(2,6)(3,5); 12: (3,9)(4,8)(5,7); 16: (7,9) -> 8
        expect=["Invalid tool.", "Difference: 170", "Product of odds: 105", "Pairs: 8"],
        full='''// Square and Odd Tools: square of sum minus sum of squares, product of odd numbers, or pairs summing to a multiple of 4.
#include <iostream>
using namespace std;

// Returns (1 + ... + n)^2 - (1^2 + ... + n^2).
int squareOfSumMinusSumOfSquares(int n)
{
    int sum = 0;                               // 1 + 2 + ... + n
    int squares = 0;                           // 1*1 + 2*2 + ... + n*n
    for (int k = 1; k <= n; k++)
    {
        sum += k;
        squares += k * k;
    }
    return sum * sum - squares;
}

// Returns 1 * 3 * 5 * ... for the odd numbers up to n.
int productOfOdds(int n)
{
    int product = 1;                           // running product
    for (int k = 1; k <= n; k += 2)
        product *= k;
    return product;
}

// Returns how many pairs i < j (1..n) have i + j divisible by 4.
int countPairsMultipleOf4(int n)
{
    int count = 0;                             // pairs found so far
    for (int i = 1; i <= n; i++)
        for (int j = i + 1; j <= n; j++)
            if ((i + j) % 4 == 0)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Choose a tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // reject an invalid tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // the number the tool works on
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // run the chosen tool and display its result
    {
    case 1:
        cout << "Difference: " << squareOfSumMinusSumOfSquares(n) << endl;
        break;
    case 2:
        cout << "Product of odds: " << productOfOdds(n) << endl;
        break;
    case 3:
        cout << "Pairs: " << countPairsMultipleOf4(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- v10
    add("coding-q2", "exam", "Pattern Tools", "Medium",
        marks=50,
        functions=["int countStars(int n)",
                   "int rowSum(int n)",
                   "int countOddPairs(int n)"],
        task='''Write a menu program with three tools about number patterns.

**Input**

- Ask "Choose a tool (1 to 3): ". If it is not from 1 to 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` on the tool number in `main`. The functions do not read input or display anything; `main` does that.
- Tool 1: a pyramid has n rows and row r has 2r - 1 stars (1, 3, 5, ...). `countStars` returns the total number of stars, counting them one by one with two nested loops (do not draw them). Display "Stars: " and the result.
- Tool 2: row n of the times table is n×1, n×2, ..., n×n. `rowSum` returns the sum of that row (use a loop). Display "Row sum: " and the result.
- Tool 3: `countOddPairs` returns how many pairs (i, j) with 1 <= i < j <= n have both i and j odd. Use two nested `for` loops. Display "Odd pairs: " and the result.
''',
        tests=[
            ("Test 1: tool 5.", "Easy", 3, [5]),
            ("Test 2: tool 1, n = 5.", "Easy", 12, [1, 5]),
            ("Test 3: tool 2, n = 4.", "Easy", 12, [2, 4]),
            ("Test 4: tool 3, n = 9.", "Hard", 18, [3, 9]),
        ],
        # 1+3+5+7+9 = 25; 4+8+12+16 = 40; odd numbers 1,3,5,7,9 give 4+3+2+1 = 10 pairs
        expect=["Invalid tool.", "Stars: 25", "Row sum: 40", "Odd pairs: 10"],
        full='''// Pattern Tools: stars in a pyramid, sum of a times-table row, or pairs of odd numbers.
#include <iostream>
using namespace std;

// Returns the stars in a pyramid of n rows (row r has 2r - 1 stars).
int countStars(int n)
{
    int stars = 0;                             // stars counted so far
    for (int r = 1; r <= n; r++)
        for (int s = 1; s <= 2 * r - 1; s++)
            stars++;
    return stars;
}

// Returns n*1 + n*2 + ... + n*n.
int rowSum(int n)
{
    int sum = 0;                               // running total of the row
    for (int k = 1; k <= n; k++)
        sum += n * k;
    return sum;
}

// Returns how many pairs i < j (1..n) have both i and j odd.
int countOddPairs(int n)
{
    int count = 0;                             // pairs found so far
    for (int i = 1; i <= n; i++)
        for (int j = i + 1; j <= n; j++)
            if (i % 2 == 1 && j % 2 == 1)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Choose a tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // reject an invalid tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // the number the tool works on
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // run the chosen tool and display its result
    {
    case 1:
        cout << "Stars: " << countStars(n) << endl;
        break;
    case 2:
        cout << "Row sum: " << rowSum(n) << endl;
        break;
    case 3:
        cout << "Odd pairs: " << countOddPairs(n) << endl;
        break;
    }
    return 0;
}
''')
