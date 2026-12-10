"""Extra set: 2D arrays (int m[3][4]) and vector<vector<int>>."""


def register(add):
    D = "09-2d-arrays"

    # ------------------------------------------------------------------ predict
    add(D, "predict", "Row by row: reading a 2D array", "Easy",
        q="What does this print?",
        body='''int m[2][3] = {{1, 2, 3}, {4, 5, 6}};
for (int r = 0; r < 2; r++)
{
    for (int c = 0; c < 3; c++)
        cout << m[r][c];
    cout << endl;
}
cout << m[1][2] - m[0][1] << endl;
int z[2][3] = {{7}, {8, 9}};
cout << z[0][1] << " " << z[1][1] << endl;''',
        expect="123\n456\n4\n0 9",
        why="`m[r][c]` is row r, column c; the outer loop picks the row, the inner loop walks along it (row-major order). "
            "Missing values in a brace list are filled with 0, so z[0][1] is 0.")

    add(D, "predict", "Row sums and a column sum", "Medium",
        q="What does this print?",
        body='''vector<vector<int>> m = {{2, 4, 1}, {3, 0, 5}};
int rows = m.size(), cols = m[0].size();
cout << rows << " " << cols << endl;
for (int r = 0; r < rows; r++)
{
    int s = 0;                  // reset for each row
    for (int c = 0; c < cols; c++)
        s += m[r][c];
    cout << "row " << r << ": " << s << endl;
}
int col = 0;
for (int r = 0; r < rows; r++)
    col += m[r][2];
cout << "col 2: " << col << endl;''',
        expect="2 3\nrow 0: 7\nrow 1: 8\ncol 2: 6",
        why="`m.size()` is the number of rows and `m[0].size()` the length of a row. "
            "A row sum keeps r fixed and moves c; a column sum keeps c fixed (2) and moves r: 1 + 5 = 6.")

    add(D, "predict", "The two diagonals", "Medium",
        q="What does this print?",
        body='''int m[4][4];
for (int i = 0; i < 4; i++)
    for (int j = 0; j < 4; j++)
        m[i][j] = i * j;
int d1 = 0, d2 = 0;
for (int i = 0; i < 4; i++)
{
    d1 += m[i][i];          // main diagonal
    d2 += m[i][3 - i];      // other diagonal
}
cout << m[2][3] << " " << d1 << " " << d2 << endl;''',
        expect="6 14 4",
        why="The main diagonal is where row = column: 0 + 1 + 4 + 9 = 14. "
            "The other diagonal uses column 3 - i: 0x3 + 1x2 + 2x1 + 3x0 = 4.")

    add(D, "predict", "Transpose twice by accident", "Hard",
        q="The goal is to transpose m (rows become columns). What does it print?",
        body='''int m[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
        swap(m[i][j], m[j][i]);
for (int i = 0; i < 3; i++)
{
    for (int j = 0; j < 3; j++)
        cout << m[i][j];
    cout << endl;
}''',
        expect="123\n456\n789",
        why="Each pair is swapped twice: once at (i, j) and again at (j, i), so the grid is back where it started. "
            "To transpose in place, only swap the cells above the diagonal: start the inner loop at `j = i + 1`.")

    # -------------------------------------------------------------------- trace
    add(D, "trace", "Trace the largest value in a grid", "Medium",
        q="Trace r, c, the cell and `best` after each inner step. What is printed?",
        body='''int m[2][3] = {{4, 9, 2}, {7, 1, 8}};
int best = m[0][0];
for (int r = 0; r < 2; r++)
    for (int c = 0; c < 3; c++)
        if (m[r][c] > best)
            best = m[r][c];
cout << best << endl;''',
        cols=["r", "c", "m[r][c]", "best"],
        trace_body='''int m[2][3] = {{4, 9, 2}, {7, 1, 8}};
int best = m[0][0];
for (int r = 0; r < 2; r++)
    for (int c = 0; c < 3; c++)
    {
        if (m[r][c] > best) best = m[r][c];
        cout << r << "\\t" << c << "\\t" << m[r][c];
        cout << "\\t" << best << endl;
    }
cout << "output\\t\\t\\t" << best << endl;''',
        why="Nested loops visit all 6 cells in row-major order. `best` only changes when a bigger value is found (9 in row 0), "
            "so 7 and 8 in row 1 do not replace it.")

    # -------------------------------------------------------------------- count
    add(D, "count", "Cells above the diagonal", "Medium",
        q="For a 5 x 5 grid, how many times does `count++` run?",
        body='''int count = 0;
for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++)
        count++;''',
        count_body='''int count = 0;
for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++)
        count++;
cout << count << endl;''',
        expect="10",
        why="Row i visits columns i + 1 to 4: 4 + 3 + 2 + 1 + 0 = 10 cells, exactly the cells above the main diagonal "
            "(25 cells - 5 on the diagonal, divided by 2).")

    # ---------------------------------------------------------------------- bug
    add(D, "bug", "Row sums come out as column sums", "Medium",
        q="This should print the sum of each row: 6, 15, 24. It prints 12, 15, 18. Fix it.",
        body='''int m[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
for (int i = 0; i < 3; i++)
{
    int sum = 0;
    for (int j = 0; j < 3; j++)
        sum += m[j][i];
    cout << sum << endl;
}''',
        fixed='''int m[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
for (int i = 0; i < 3; i++)
{
    int sum = 0;
    for (int j = 0; j < 3; j++)
        sum += m[i][j];          // row first, then column
    cout << sum << endl;
}''',
        buggy_out="12\n15\n18", expect="6\n15\n24",
        why="The first index is always the **row**. `m[j][i]` keeps the column fixed and moves down, so it adds columns. "
            "Write `m[i][j]` so i (the outer loop) chooses the row.")

    add(D, "bug", "The grid has the wrong shape", "Hard",
        q="We want 3 rows of 4 columns, each cell = r + c. The program may crash or print garbage. Fix it.",
        body='''vector<vector<int>> g(4, vector<int>(3, 0));
for (int r = 0; r < 3; r++)
    for (int c = 0; c < 4; c++)
        g[r][c] = r + c;
for (int r = 0; r < 3; r++)
{
    for (int c = 0; c < 4; c++)
        cout << g[r][c];
    cout << endl;
}''',
        fixed='''vector<vector<int>> g(3, vector<int>(4, 0)); // 3 rows of 4
for (int r = 0; r < 3; r++)
    for (int c = 0; c < 4; c++)
        g[r][c] = r + c;
for (int r = 0; r < 3; r++)
{
    for (int c = 0; c < 4; c++)
        cout << g[r][c];
    cout << endl;
}''',
        buggy_out=None, expect="0123\n1234\n2345",
        why="`vector<vector<int>> g(R, vector<int>(C))` makes R rows of C columns. Here each row only has 3 cells, "
            "so `g[r][3]` is outside the row (undefined behaviour).")

    # -------------------------------------------------------------------- write
    add(D, "write", "Largest value in each row", "Easy",
        task="Read 12 whole numbers into `int m[3][4]` (row by row), then display the largest value of each row.",
        runs=[["3 8 1 5 2 2 9 4 7 0 6 6"], ["-1 -5 -3 -2 10 20 30 40 0 0 0 0"]],
        full='''#include <iostream>
using namespace std;

int main()
{
    int m[3][4];
    cout << "Enter 12 numbers: ";
    for (int r = 0; r < 3; r++)
        for (int c = 0; c < 4; c++)
            cin >> m[r][c];
    for (int r = 0; r < 3; r++)
    {
        int best = m[r][0];          // first cell
        for (int c = 1; c < 4; c++)
            if (m[r][c] > best)
                best = m[r][c];
        cout << "Row " << r << " max: " << best << endl;
    }
    return 0;
}
''')

    add(D, "write", "Multiplication table with setw", "Medium",
        task="Read n (1 to 9). Fill an n x n `vector<vector<int>>` with (row+1) x (col+1), "
             "then print it as a table where each number takes 4 characters (`setw(4)`).",
        runs=[[4], [6]],
        full='''#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;

int main()
{
    int n;
    cout << "Enter n: ";
    cin >> n;
    vector<vector<int>> t(n, vector<int>(n)); // n x n
    for (int r = 0; r < n; r++)
        for (int c = 0; c < n; c++)
            t[r][c] = (r + 1) * (c + 1);
    for (int r = 0; r < n; r++)
    {
        for (int c = 0; c < n; c++)
            cout << setw(4) << t[r][c];  // 4 wide
        cout << endl;                        // end of the row
    }
    return 0;
}
''')

    add(D, "write", "Tic-tac-toe: who wins?", "Hard",
        task="Read a 3 x 3 board of characters (X, O or - for empty) into `char b[3][3]`. "
             'Display "X wins", "O wins" or "No winner" (check rows, columns and both diagonals).',
        runs=[["X O - O X - - O X"], ["X O X X O O O X X"], ["O O O X X - - - X"]],
        full='''#include <iostream>
using namespace std;

// true if the three cells are the same and not empty
bool same(char x, char y, char z)
{
    return x != '-' && x == y && y == z;
}

int main()
{
    char b[3][3];
    cout << "Enter the board: ";
    for (int r = 0; r < 3; r++)
        for (int c = 0; c < 3; c++)
            cin >> b[r][c];
    char win = '-';                          // nobody yet
    for (int i = 0; i < 3; i++)
    {
        if (same(b[i][0], b[i][1], b[i][2])) win = b[i][0];
        if (same(b[0][i], b[1][i], b[2][i])) win = b[0][i];
    }
    if (same(b[0][0], b[1][1], b[2][2]) ||
        same(b[0][2], b[1][1], b[2][0])) win = b[1][1];
    if (win == '-') cout << "No winner" << endl;
    else cout << win << " wins" << endl;
    return 0;
}
''')
