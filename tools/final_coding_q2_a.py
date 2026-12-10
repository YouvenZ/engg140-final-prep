"""Coding Q2 bank, first half (versions 1-5): a tool menu with a switch in main and three int functions."""


def register(add):
    # ---------------------------------------------------------------- version 1
    add("coding-q2", "exam", "Square Tools", "Medium",
        marks=50,
        functions=["int sumOfSquares(int n)",
                   "int power2(int n)",
                   "int countPairsDiv3(int n)"],
        task='''Write a small calculator with three tools that work on a whole number n.

**Input**

- Ask "Enter tool (1 to 3): ". If it is not 1, 2 or 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` in `main` to call the function of the chosen tool. The functions do not read input or display anything; `main` does that.
- `sumOfSquares` returns 1² + 2² + ... + n². Tool 1 displays "Sum of squares: " and the result.
- `power2` returns 2 to the power n, computed with a loop (no `pow`). Tool 2 displays "2 to the power n: " and the result.
- `countPairsDiv3` returns how many pairs (i, j) with 1 <= i < j <= n have a sum i + j that is divisible by 3. Use two nested `for` loops. Tool 3 displays "Pairs: " and the count.
''',
        tests=[  # (label, level, marks, inputs typed by the user: one list per run)
            ("Test 1: tool 4.", "Easy", 3, [4]),
            ("Test 2: tool 1, n = 5.", "Easy", 12, [1, 5]),
            ("Test 3: tool 2, n = 7.", "Easy", 12, [2, 7]),
            ("Test 4: tool 3, n = 6.", "Hard", 18, [3, 6]),
        ],
        # 1+4+9+16+25 = 55; 2^7 = 128; n = 6: (1,2) (1,5) (2,4) (3,6) (4,5) = 5 pairs
        expect=["Invalid tool.", "Sum of squares: 55", "2 to the power n: 128", "Pairs: 5"],
        full='''// Square Tools: reads a tool number and n, then shows a sum of squares, a power of 2 or a pair count.
#include <iostream>
using namespace std;

// Returns 1*1 + 2*2 + ... + n*n.
int sumOfSquares(int n)
{
    int sum = 0;                               // running total of the squares
    for (int i = 1; i <= n; i++)
        sum += i * i;
    return sum;
}

// Returns 2 to the power n by multiplying by 2, n times.
int power2(int n)
{
    int result = 1;                            // 2 to the power 0
    for (int i = 1; i <= n; i++)
        result *= 2;
    return result;
}

// Returns how many pairs 1 <= i < j <= n have (i + j) divisible by 3.
int countPairsDiv3(int n)
{
    int count = 0;                             // pairs found so far
    for (int i = 1; i <= n; i++)
        for (int j = i + 1; j <= n; j++)       // j starts after i, so i < j
            if ((i + j) % 3 == 0)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Enter tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // reject an unknown tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // the number the tool works on
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // call the chosen tool and show its result
    {
    case 1:
        cout << "Sum of squares: " << sumOfSquares(n) << endl;
        break;
    case 2:
        cout << "2 to the power n: " << power2(n) << endl;
        break;
    case 3:
        cout << "Pairs: " << countPairsDiv3(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 2
    add("coding-q2", "exam", "Odd Number Tools", "Medium",
        marks=50,
        functions=["int sumOdd(int n)",
                   "int doubleFactorial(int n)",
                   "int countSmallProducts(int n)"],
        task='''Write a program that offers three tools based on odd numbers and products.

**Input**

- Ask "Enter tool (1 to 3): ". If it is not 1, 2 or 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` in `main` to call the function of the chosen tool. The functions do not read input or display anything; `main` does that.
- `sumOdd` returns the sum of the odd numbers from 1 to n (for n = 6: 1 + 3 + 5 = 9). Tool 1 displays "Sum of odd numbers: " and the result.
- `doubleFactorial` returns n × (n − 2) × (n − 4) × ... down to 2 or 1 (for n = 6: 6 × 4 × 2 = 48). Tool 2 displays "Double factorial: " and the result.
- `countSmallProducts` returns how many pairs (i, j) with 1 <= i < j <= n have a product i × j that is at most n. Use two nested `for` loops. Tool 3 displays "Small products: " and the count.
''',
        tests=[
            ("Test 1: tool 0.", "Easy", 3, [0]),
            ("Test 2: tool 1, n = 9.", "Easy", 12, [1, 9]),
            ("Test 3: tool 2, n = 7.", "Easy", 12, [2, 7]),
            ("Test 4: tool 3, n = 8.", "Hard", 18, [3, 8]),
        ],
        # 1+3+5+7+9 = 25; 7*5*3*1 = 105; n = 8: i = 1 gives j = 2..8 (7 pairs), i = 2 gives j = 3, 4 (2 pairs) -> 9
        expect=["Invalid tool.", "Sum of odd numbers: 25", "Double factorial: 105", "Small products: 9"],
        full='''// Odd Number Tools: reads a tool number and n, then shows a sum of odd numbers,
// a double factorial or a count of pairs with a small product.
#include <iostream>
using namespace std;

// Returns the sum of the odd numbers from 1 to n.
int sumOdd(int n)
{
    int sum = 0;                               // running total
    for (int k = 1; k <= n; k += 2)            // 1, 3, 5, ... only odd numbers
        sum += k;
    return sum;
}

// Returns n * (n - 2) * (n - 4) * ... down to 2 or 1.
int doubleFactorial(int n)
{
    int product = 1;                           // running product
    for (int k = n; k >= 1; k -= 2)
        product *= k;
    return product;
}

// Returns how many pairs 1 <= i < j <= n have i * j <= n.
int countSmallProducts(int n)
{
    int count = 0;                             // pairs found so far
    for (int i = 1; i <= n; i++)
        for (int j = i + 1; j <= n; j++)       // only pairs with i < j
            if (i * j <= n)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Enter tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // stop on an unknown tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // input of the tool
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // run the chosen tool and display the answer
    {
    case 1:
        cout << "Sum of odd numbers: " << sumOdd(n) << endl;
        break;
    case 2:
        cout << "Double factorial: " << doubleFactorial(n) << endl;
        break;
    case 3:
        cout << "Small products: " << countSmallProducts(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 3
    add("coding-q2", "exam", "Divisor Tools", "Hard",
        marks=50,
        functions=["int countDivisors(int n)",
                   "int stepsToOne(int n)",
                   "int countDividingPairs(int n)"],
        task='''Write a program with three tools about dividing whole numbers.

**Input**

- Ask "Enter tool (1 to 3): ". If it is not 1, 2 or 3, display "Unknown tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` in `main` to call the function of the chosen tool. The functions do not read input or display anything; `main` does that.
- `countDivisors` returns how many numbers from 1 to n divide n exactly (for n = 6: 1, 2, 3, 6, so 4). Tool 1 displays "Divisors: " and the result.
- `stepsToOne` repeats this rule until the number becomes 1 and returns how many steps it took: if the number is even, divide it by 2; otherwise replace it by 3 × number + 1 (for n = 4: 4, 2, 1, so 2 steps). Tool 2 displays "Steps to 1: " and the result.
- `countDividingPairs` returns how many pairs (i, j) with 1 <= i < j <= n are such that i divides j exactly (j % i == 0). Use two nested `for` loops. Tool 3 displays "Dividing pairs: " and the count.
''',
        tests=[
            ("Test 1: tool 7.", "Easy", 3, [7]),
            ("Test 2: tool 1, n = 8.", "Easy", 12, [1, 8]),
            ("Test 3: tool 2, n = 6.", "Easy", 12, [2, 6]),
            ("Test 4: tool 3, n = 7.", "Hard", 18, [3, 7]),
        ],
        # 8: 1 2 4 8 -> 4; 6 3 10 5 16 8 4 2 1 -> 8 steps; n = 7: i = 1 (6 pairs), i = 2 (4, 6), i = 3 (6) -> 9
        expect=["Unknown tool.", "Divisors: 4", "Steps to 1: 8", "Dividing pairs: 9"],
        full='''// Divisor Tools: reads a tool number and n, then counts divisors, counts the steps
// of the "halve or 3x+1" rule, or counts pairs where one number divides the other.
#include <iostream>
using namespace std;

// Returns how many numbers from 1 to n divide n exactly.
int countDivisors(int n)
{
    int count = 0;                             // divisors found so far
    for (int d = 1; d <= n; d++)
        if (n % d == 0)
            count++;
    return count;
}

// Returns how many steps the rule needs to bring n down to 1.
int stepsToOne(int n)
{
    int steps = 0;                             // steps done so far
    while (n != 1)
    {
        if (n % 2 == 0)
            n = n / 2;                         // even: halve it
        else
            n = 3 * n + 1;                     // odd: 3n + 1
        steps++;
    }
    return steps;
}

// Returns how many pairs 1 <= i < j <= n have j divisible by i.
int countDividingPairs(int n)
{
    int count = 0;                             // pairs found so far
    for (int i = 1; i <= n; i++)
        for (int j = i + 1; j <= n; j++)       // j > i
            if (j % i == 0)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Enter tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // only 1, 2 and 3 exist
    {
        cout << "Unknown tool." << endl;
        return 0;
    }
    int n;                                     // number used by the tool
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // call the chosen tool and show the result
    {
    case 1:
        cout << "Divisors: " << countDivisors(n) << endl;
        break;
    case 2:
        cout << "Steps to 1: " << stepsToOne(n) << endl;
        break;
    case 3:
        cout << "Dividing pairs: " << countDividingPairs(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 4
    add("coding-q2", "exam", "Sequence Tools", "Medium",
        marks=50,
        functions=["int sumOfCubes(int n)",
                   "int fibonacci(int n)",
                   "int countOddSumCells(int n)"],
        task='''Write a program with three tools that work with number sequences.

**Input**

- Ask "Enter tool (1 to 3): ". If it is not 1, 2 or 3, display "Invalid tool." and end.
- Otherwise ask "Enter n (1 to 9): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` in `main` to call the function of the chosen tool. The functions do not read input or display anything; `main` does that.
- `sumOfCubes` returns 1³ + 2³ + ... + n³. Tool 1 displays "Sum of cubes: " and the result.
- `fibonacci` returns the n-th term of 1, 1, 2, 3, 5, 8, ... (each term is the sum of the two before it), computed with a loop. Tool 2 displays "Term: " and the result.
- `countOddSumCells` looks at every cell (i, j) of an n by n grid, with 1 <= i <= n and 1 <= j <= n, and returns how many cells have an odd sum i + j. Use two nested `for` loops. Tool 3 displays "Odd cells: " and the count.
''',
        tests=[
            ("Test 1: tool -1.", "Easy", 3, [-1]),
            ("Test 2: tool 1, n = 4.", "Easy", 12, [1, 4]),
            ("Test 3: tool 2, n = 9.", "Easy", 12, [2, 9]),
            ("Test 4: tool 3, n = 7.", "Hard", 18, [3, 7]),
        ],
        # 1+8+27+64 = 100; 1 1 2 3 5 8 13 21 34 -> 34; n = 7: 4 odd and 3 even values, odd sum = odd+even in either order: 4*3*2 = 24
        expect=["Invalid tool.", "Sum of cubes: 100", "Term: 34", "Odd cells: 24"],
        full='''// Sequence Tools: reads a tool number and n, then shows a sum of cubes, a Fibonacci term
// or the number of grid cells with an odd sum.
#include <iostream>
using namespace std;

// Returns 1*1*1 + 2*2*2 + ... + n*n*n.
int sumOfCubes(int n)
{
    int sum = 0;                               // running total of the cubes
    for (int i = 1; i <= n; i++)
        sum += i * i * i;
    return sum;
}

// Returns the n-th term of 1, 1, 2, 3, 5, 8, ...
int fibonacci(int n)
{
    int previous = 0, current = 1;             // two last terms (term 0 and term 1)
    for (int k = 2; k <= n; k++)
    {
        int next = previous + current;         // the new term
        previous = current;
        current = next;
    }
    return current;
}

// Returns how many cells (i, j) of an n by n grid have an odd sum i + j.
int countOddSumCells(int n)
{
    int count = 0;                             // odd cells found so far
    for (int i = 1; i <= n; i++)               // every row
        for (int j = 1; j <= n; j++)           // every column
            if ((i + j) % 2 == 1)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Enter tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // reject an unknown tool
    {
        cout << "Invalid tool." << endl;
        return 0;
    }
    int n;                                     // size or position used by the tool
    cout << "Enter n (1 to 9): ";
    cin >> n;
    switch (tool)                              // run the chosen tool and display the answer
    {
    case 1:
        cout << "Sum of cubes: " << sumOfCubes(n) << endl;
        break;
    case 2:
        cout << "Term: " << fibonacci(n) << endl;
        break;
    case 3:
        cout << "Odd cells: " << countOddSumCells(n) << endl;
        break;
    }
    return 0;
}
''')

    # ---------------------------------------------------------------- version 5
    add("coding-q2", "exam", "Counting Tools", "Easy",
        marks=50,
        functions=["int sumMultiplesOf3(int n)",
                   "int alternatingSum(int n)",
                   "int countCellsAbove(int n)"],
        task='''Write a program with three counting tools.

**Input**

- Ask "Choose a tool (1 to 3): ". If it is not 1, 2 or 3, display "Invalid tool number." and end.
- Otherwise ask "Enter n (1 to 8): " and read n. Assume n is valid.

**What your program must do**

- Use a `switch` in `main` to call the function of the chosen tool. The functions do not read input or display anything; `main` does that.
- `sumMultiplesOf3` returns the sum of the multiples of 3 from 1 to 10 × n (for n = 1: 3 + 6 + 9 = 18). Tool 1 displays "Sum of multiples: " and the result.
- `alternatingSum` returns 1 − 2 + 3 − 4 + ... ± n (odd numbers are added, even numbers are subtracted). Tool 2 displays "Alternating sum: " and the result.
- `countCellsAbove` looks at every cell (i, j) of an n by n grid, with 1 <= i <= n and 1 <= j <= n, and returns how many cells have i + j > n. Use two nested `for` loops. Tool 3 displays "Cells above: " and the count.
''',
        tests=[
            ("Test 1: tool 5.", "Easy", 3, [5]),
            ("Test 2: tool 1, n = 4.", "Easy", 12, [1, 4]),
            ("Test 3: tool 2, n = 8.", "Easy", 12, [2, 8]),
            ("Test 4: tool 3, n = 6.", "Hard", 18, [3, 6]),
        ],
        # 3+6+...+39 = 3*(1+...+13) = 273; (1-2)+(3-4)+(5-6)+(7-8) = -4; n = 6: row i has i cells -> 1+2+...+6 = 21
        expect=["Invalid tool number.", "Sum of multiples: 273", "Alternating sum: -4", "Cells above: 21"],
        full='''// Counting Tools: reads a tool number and n, then shows a sum of multiples of 3,
// an alternating sum or the number of grid cells with i + j > n.
#include <iostream>
using namespace std;

// Returns the sum of the multiples of 3 from 1 to 10 * n.
int sumMultiplesOf3(int n)
{
    int sum = 0;                               // running total
    for (int k = 3; k <= 10 * n; k += 3)       // 3, 6, 9, ... up to 10n
        sum += k;
    return sum;
}

// Returns 1 - 2 + 3 - 4 + ... with n terms.
int alternatingSum(int n)
{
    int sum = 0;                               // running total
    for (int k = 1; k <= n; k++)
        if (k % 2 == 1)
            sum += k;                          // odd: add
        else
            sum -= k;                          // even: subtract
    return sum;
}

// Returns how many cells (i, j) of an n by n grid have i + j > n.
int countCellsAbove(int n)
{
    int count = 0;                             // cells found so far
    for (int i = 1; i <= n; i++)               // every row
        for (int j = 1; j <= n; j++)           // every column
            if (i + j > n)
                count++;
    return count;
}

int main()
{
    int tool;                                  // tool chosen by the user
    cout << "Choose a tool (1 to 3): ";
    cin >> tool;
    if (tool < 1 || tool > 3)                  // stop on an unknown tool
    {
        cout << "Invalid tool number." << endl;
        return 0;
    }
    int n;                                     // number used by the tool
    cout << "Enter n (1 to 8): ";
    cin >> n;
    switch (tool)                              // call the chosen tool and show its result
    {
    case 1:
        cout << "Sum of multiples: " << sumMultiplesOf3(n) << endl;
        break;
    case 2:
        cout << "Alternating sum: " << alternatingSum(n) << endl;
        break;
    case 3:
        cout << "Cells above: " << countCellsAbove(n) << endl;
        break;
    }
    return 0;
}
''')
