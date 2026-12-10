"""Theory Q3 bank (design an algorithm: pseudocode, flowchart, trace). 10 versions.
Check with:  python3 tools/build_final.py --check final_theory_q3
"""


def register(add):
    # ---------------------------------------------------------------- 1. reverse in place
    add("theory-q3", "design", "Reverse a list in place", "Easy",
        problem="""A list `A[0..n-1]` of numbers is given. The task is to **reverse** it in place, without a second list.
The idea uses two indices:

- `low` starts at the first index and `high` at the last index;
- while `low` is before `high`, swap `A[low]` and `A[high]`, then move `low` one step right and `high` one step left;
- when the two indices meet or cross, the list is reversed.""",
        part_a="Write this algorithm in pseudocode and draw its flowchart. It must output the reversed list.",
        part_b="Trace it on A = 3, 8, 5, 0, 2, 9, 4: list low, high, A[low], A[high] (before the swap) and the decision at each check of the loop.",
        pseudocode="""INPUT n, A[0..n-1]
SET low = 0
SET high = n - 1
WHILE low < high
    SET temp = A[low]
    SET A[low] = A[high]
    SET A[high] = temp
    SET low = low + 1
    SET high = high - 1
ENDWHILE
OUTPUT A""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A/]
  I --> Z["low = 0, high = n - 1"]
  Z --> C{"low < high?"}
  C -- yes --> W["swap A[low] and A[high]"]
  W --> M["low = low + 1, high = high - 1"]
  M --> C
  C -- no --> O[/Output A/]
  O --> E([End])""",
        cols=["low", "high", "A[low]", "A[high]", "decision"],
        trace_body="""int A[] = {3, 8, 5, 0, 2, 9, 4}, n = 7, low = 0, high = n - 1;
while (true)
{
    if (!(low < high))
    {
        cout << low << "\\t" << high << "\\t" << A[low] << "\\t" << A[high] << "\\t" << "low < high is false: stop" << endl;
        break;
    }
    cout << low << "\\t" << high << "\\t" << A[low] << "\\t" << A[high] << "\\t" << "swap, low + 1, high - 1" << endl;
    int temp = A[low];
    A[low] = A[high];
    A[high] = temp;
    low++;
    high--;
}
cout << "output\\t";
for (int i = 0; i < n; i++)
    cout << A[i] << (i < n - 1 ? " " : "");
cout << endl;""",
        expect_output="4 9 2 0 5 8 3",
        why="Each swap fixes two positions, so the loop runs only n / 2 times. With an odd n the middle element (0 here) never moves.")

    # ---------------------------------------------------------------- 2. palindrome
    add("theory-q3", "design", "Is the word a palindrome?", "Medium",
        problem="""A word is stored letter by letter in a list `W[0..n-1]`. The task is to decide whether it is a
**palindrome** (it reads the same from both ends, like LEVEL). The idea uses two indices:

- `left` starts at the first letter and `right` at the last letter;
- while `left < right`, compare `W[left]` and `W[right]`: if they differ, the word is not a palindrome and the algorithm stops;
- otherwise move `left` one step right and `right` one step left.""",
        part_a='Write this algorithm in pseudocode and draw its flowchart. It must output "palindrome" or "not a palindrome".',
        part_b="Trace it on W = R, E, W, A, R, D, E, R: list left, right, W[left], W[right] and the decision at each comparison.",
        pseudocode="""INPUT n, W[0..n-1]
SET left = 0
SET right = n - 1
WHILE left < right
    IF W[left] != W[right] THEN
        OUTPUT "not a palindrome"
        STOP
    ENDIF
    SET left = left + 1
    SET right = right - 1
ENDWHILE
OUTPUT "palindrome\"""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, W/]
  I --> Z["left = 0, right = n - 1"]
  Z --> C{"left < right?"}
  C -- no --> O1[/Output palindrome/]
  C -- yes --> D{"W[left] != W[right]?"}
  D -- yes --> O2[/Output not a palindrome/]
  D -- no --> M["left = left + 1, right = right - 1"]
  M --> C
  O1 --> E([End])
  O2 --> E""",
        cols=["left", "right", "W[left]", "W[right]", "decision"],
        trace_body="""char W[] = {'R', 'E', 'W', 'A', 'R', 'D', 'E', 'R'};
int n = 8, left = 0, right = n - 1;
bool pal = true;
while (left < right)
{
    bool differ = W[left] != W[right];
    cout << left << "\\t" << right << "\\t" << W[left] << "\\t" << W[right] << "\\t" << (differ ? "different: stop" : "same, move inwards") << endl;
    if (differ) { pal = false; break; }
    left++;
    right--;
}
cout << "output\\t" << (pal ? "palindrome" : "not a palindrome") << endl;""",
        expect_output="not a palindrome",
        why="The first two pairs match (R/R, E/E), but W and D differ, so the algorithm stops after 3 comparisons. "
            "A palindrome needs every pair to match, so one mismatch is enough to answer.")

    # ---------------------------------------------------------------- 3. binary search (absent key)
    add("theory-q3", "design", "Binary search for a code", "Medium",
        problem="""A list `A[0..n-1]` of product codes is sorted in **ascending** order. The task is to find the index of a
code `key`, or report that it is not there. The idea (binary search):

- keep two indices `low` and `high` that mark the part of the list still to search (at first, the whole list);
- look at the middle index `mid = (low + high) / 2` (whole division);
- if `A[mid]` is the key, stop; if `A[mid]` is smaller than the key, search the right half (`low = mid + 1`); otherwise search the left half (`high = mid - 1`);
- if `low` passes `high`, the key is not in the list.""",
        part_a='Write this algorithm in pseudocode and draw its flowchart. It must output "found at mid" or "not found".',
        part_b="Trace it on A = 2, 5, 8, 12, 16, 23, 38, 56, 72, 91 with key = 40: list low, high, mid, A[mid] and the decision at each step.",
        pseudocode="""INPUT n, A[0..n-1], key
SET low = 0
SET high = n - 1
WHILE low <= high
    SET mid = (low + high) / 2
    IF A[mid] == key THEN
        OUTPUT "found at ", mid
        STOP
    ELSE IF A[mid] < key THEN
        SET low = mid + 1
    ELSE
        SET high = mid - 1
    ENDIF
ENDWHILE
OUTPUT "not found\"""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A, key/]
  I --> Z["low = 0, high = n - 1"]
  Z --> C{"low <= high?"}
  C -- no --> O1[/Output not found/]
  C -- yes --> M["mid = (low + high) / 2"]
  M --> D1{"A[mid] == key?"}
  D1 -- yes --> O2[/Output found at mid/]
  D1 -- no --> D2{"A[mid] < key?"}
  D2 -- yes --> L["low = mid + 1"]
  D2 -- no --> H["high = mid - 1"]
  L --> C
  H --> C
  O1 --> E([End])
  O2 --> E""",
        cols=["low", "high", "mid", "A[mid]", "decision"],
        trace_body="""int A[] = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91}, n = 10, key = 40, low = 0, high = n - 1;
bool found = false;
while (low <= high)
{
    int mid = (low + high) / 2;
    cout << low << "\\t" << high << "\\t" << mid << "\\t" << A[mid] << "\\t";
    if (A[mid] == key) { cout << "equal: stop" << endl; found = true; cout << "output\\tfound at " << mid << endl; break; }
    else if (A[mid] < key) { cout << "smaller: low = " << mid + 1 << endl; low = mid + 1; }
    else { cout << "larger: high = " << mid - 1 << endl; high = mid - 1; }
}
if (!found) cout << "output\\tnot found" << endl;""",
        expect_output="not found",
        why="Each step halves the part still to search: 10, 5, 2, 1, then low = 7 > high = 6 and the loop ends. "
            "40 lies between 38 and 56, so it is not in the list.")

    # ---------------------------------------------------------------- 4. mountain
    add("theory-q3", "design", "Is the list a mountain?", "Hard",
        problem="""A list `A[0..n-1]` (n at least 3) of altitudes along a hiking path is given. It is a **mountain** if it
strictly increases up to a peak and then strictly decreases to the end, with the peak not at either end. The idea uses one index `i`:

- climb: starting at 0, move `i` right while `A[i] < A[i+1]`;
- if `i` is still 0 or already n - 1, the peak is at an end: not a mountain;
- descend: move `i` right while `A[i] > A[i+1]`;
- it is a mountain only if the descent reaches the last index n - 1.""",
        part_a='Write this algorithm in pseudocode and draw its flowchart. It must output "mountain" or "not a mountain".',
        part_b="Trace it on A = 2, 5, 9, 7, 7, 3: list i, A[i], A[i+1], the phase (climb or descend) and the decision at each comparison.",
        pseudocode="""INPUT n, A[0..n-1]
SET i = 0
WHILE i < n - 1 AND A[i] < A[i + 1]
    SET i = i + 1
ENDWHILE
IF i == 0 OR i == n - 1 THEN
    OUTPUT "not a mountain"
    STOP
ENDIF
WHILE i < n - 1 AND A[i] > A[i + 1]
    SET i = i + 1
ENDWHILE
IF i == n - 1 THEN
    OUTPUT "mountain"
ELSE
    OUTPUT "not a mountain"
ENDIF""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A/]
  I --> Z["i = 0"]
  Z --> C1{"i < n-1 and A[i] < A[i+1]?"}
  C1 -- yes --> U["i = i + 1"]
  U --> C1
  C1 -- no --> P{"i == 0 or i == n-1?"}
  P -- yes --> O2[/Output not a mountain/]
  P -- no --> C2{"i < n-1 and A[i] > A[i+1]?"}
  C2 -- yes --> V["i = i + 1"]
  V --> C2
  C2 -- no --> F{"i == n-1?"}
  F -- yes --> O1[/Output mountain/]
  F -- no --> O2
  O1 --> E([End])
  O2 --> E""",
        cols=["phase", "i", "A[i]", "A[i+1]", "decision"],
        trace_body="""int A[] = {2, 5, 9, 7, 7, 3}, n = 6, i = 0;
while (i < n - 1)
{
    bool up = A[i] < A[i + 1];
    cout << "climb\\t" << i << "\\t" << A[i] << "\\t" << A[i + 1] << "\\t" << (up ? "going up, i = i + 1" : "not up: peak at i") << endl;
    if (!up) break;
    i++;
}
if (i == 0 || i == n - 1) cout << "output\\tnot a mountain" << endl;
else
{
    while (i < n - 1)
    {
        bool down = A[i] > A[i + 1];
        cout << "descend\\t" << i << "\\t" << A[i] << "\\t" << A[i + 1] << "\\t" << (down ? "going down, i = i + 1" : "not down: stop") << endl;
        if (!down) break;
        i++;
    }
    cout << "output\\t" << (i == n - 1 ? "mountain" : "not a mountain") << endl;
}""",
        expect_output="not a mountain",
        why="The climb stops at the peak 9 (i = 2), which is not at an end. The descent stops at i = 3 because 7 > 7 is false "
            "(a flat part is not allowed), and i = 3 is not the last index 5.")

    # ---------------------------------------------------------------- 5. count in a range (sorted)
    add("theory-q3", "design", "Count the values in a range", "Medium",
        problem="""A list `A[0..n-1]` of exam scores is sorted in **ascending** order. The task is to count how many scores
lie in the range `L` to `R` (both included). Because the list is sorted, the algorithm can stop early:

- go through the list from index 0;
- skip a score smaller than `L`; count a score from `L` to `R`;
- as soon as a score is greater than `R`, stop: every later score is greater too.""",
        part_a="Write this algorithm in pseudocode and draw its flowchart. It must output the count.",
        part_b="Trace it on A = 1, 4, 6, 6, 9, 13, 15 with L = 5 and R = 12: list i, A[i], the decision and count after each step.",
        pseudocode="""INPUT n, A[0..n-1], L, R
SET count = 0
SET i = 0
WHILE i < n AND A[i] <= R
    IF A[i] >= L THEN
        SET count = count + 1
    ENDIF
    SET i = i + 1
ENDWHILE
OUTPUT count""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A, L, R/]
  I --> Z["count = 0, i = 0"]
  Z --> C{"i < n and A[i] <= R?"}
  C -- no --> O[/Output count/]
  C -- yes --> D{"A[i] >= L?"}
  D -- yes --> K["count = count + 1"]
  D -- no --> N["i = i + 1"]
  K --> N
  N --> C
  O --> E([End])""",
        cols=["i", "A[i]", "decision", "count"],
        trace_body="""int A[] = {1, 4, 6, 6, 9, 13, 15}, n = 7, L = 5, R = 12, count = 0, i = 0;
while (i < n)
{
    if (A[i] > R) { cout << i << "\\t" << A[i] << "\\t" << "greater than R: stop" << "\\t" << count << endl; break; }
    if (A[i] >= L) { count++; cout << i << "\\t" << A[i] << "\\t" << "in range: count" << "\\t" << count << endl; }
    else cout << i << "\\t" << A[i] << "\\t" << "below L: skip" << "\\t" << count << endl;
    i++;
}
cout << "output\\t" << count << endl;""",
        expect_output="3",
        why="6, 6 and 9 are in the range; equal values each count. The loop stops at 13 and never looks at 15, which saves work on a long list.")

    # ---------------------------------------------------------------- 6. common values of two sorted lists
    add("theory-q3", "design", "Common values of two sorted lists", "Hard",
        problem="""Two lists `A[0..n-1]` and `B[0..m-1]` of student IDs are each sorted in **ascending** order, with no
repeated value inside a list. The task is to count the IDs that appear in **both** lists, in one pass. The idea uses an index `i` in A and an index `j` in B:

- while both indices are inside their lists, compare `A[i]` and `B[j]`;
- if they are equal, count one common value and move both indices;
- otherwise move only the index of the smaller value (it cannot match anything later in the other list).""",
        part_a="Write this algorithm in pseudocode and draw its flowchart. It must output the number of common values.",
        part_b="Trace it on A = 2, 5, 8, 11, 14 and B = 3, 5, 9, 11, 20: list i, j, A[i], B[j], the decision and the count at each step.",
        pseudocode="""INPUT n, A[0..n-1], m, B[0..m-1]
SET i = 0
SET j = 0
SET count = 0
WHILE i < n AND j < m
    IF A[i] == B[j] THEN
        SET count = count + 1
        SET i = i + 1
        SET j = j + 1
    ELSE IF A[i] < B[j] THEN
        SET i = i + 1
    ELSE
        SET j = j + 1
    ENDIF
ENDWHILE
OUTPUT count""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A, m, B/]
  I --> Z["i = 0, j = 0, count = 0"]
  Z --> C{"i < n and j < m?"}
  C -- no --> O[/Output count/]
  C -- yes --> D1{"A[i] == B[j]?"}
  D1 -- yes --> K["count = count + 1, i = i + 1, j = j + 1"]
  D1 -- no --> D2{"A[i] < B[j]?"}
  D2 -- yes --> Pi["i = i + 1"]
  D2 -- no --> Pj["j = j + 1"]
  K --> C
  Pi --> C
  Pj --> C
  O --> E([End])""",
        cols=["i", "j", "A[i]", "B[j]", "decision", "count"],
        trace_body="""int A[] = {2, 5, 8, 11, 14}, B[] = {3, 5, 9, 11, 20};
int n = 5, m = 5, i = 0, j = 0, count = 0;
while (i < n && j < m)
{
    cout << i << "\\t" << j << "\\t" << A[i] << "\\t" << B[j] << "\\t";
    if (A[i] == B[j]) { count++; i++; j++; cout << "equal: count, i + 1, j + 1"; }
    else if (A[i] < B[j]) { i++; cout << "A smaller: i + 1"; }
    else { j++; cout << "B smaller: j + 1"; }
    cout << "\\t" << count << endl;
}
cout << "output\\t" << count << endl;""",
        expect_output="2",
        why="The common IDs are 5 and 11. When i reaches 5 the loop ends, even though 20 in B was never matched. "
            "The two lists are read only once (at most n + m steps), instead of comparing every pair (n x m).")

    # ---------------------------------------------------------------- 7. count distinct in a sorted list
    add("theory-q3", "design", "Count the different values", "Easy",
        problem="""A list `A[0..n-1]` (n at least 1) of ticket numbers is sorted in **ascending** order, so equal values sit
next to each other. The task is to count how many **different** values it contains. The idea:

- the first element is always a new value, so the count starts at 1;
- go through the list from index 1 and compare each element with the one just before it;
- if it is different from the previous element, it is a new value: add 1 to the count.""",
        part_a="Write this algorithm in pseudocode and draw its flowchart. It must output the number of different values.",
        part_b="Trace it on A = 4, 4, 6, 9, 9, 9, 12: list i, A[i-1], A[i], the decision and the count at each step.",
        pseudocode="""INPUT n, A[0..n-1]
SET count = 1
SET i = 1
WHILE i < n
    IF A[i] != A[i - 1] THEN
        SET count = count + 1
    ENDIF
    SET i = i + 1
ENDWHILE
OUTPUT count""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A/]
  I --> Z["count = 1, i = 1"]
  Z --> C{"i < n?"}
  C -- no --> O[/Output count/]
  C -- yes --> D{"A[i] != A[i-1]?"}
  D -- yes --> K["count = count + 1"]
  D -- no --> N["i = i + 1"]
  K --> N
  N --> C
  O --> E([End])""",
        cols=["i", "A[i-1]", "A[i]", "decision", "count"],
        trace_body="""int A[] = {4, 4, 6, 9, 9, 9, 12}, n = 7, count = 1;
for (int i = 1; i < n; i++)
{
    bool fresh = A[i] != A[i - 1];
    if (fresh) count++;
    cout << i << "\\t" << A[i - 1] << "\\t" << A[i] << "\\t" << (fresh ? "different: new value" : "same: skip") << "\\t" << count << endl;
}
cout << "output\\t" << count << endl;""",
        expect_output="4",
        why="The different values are 4, 6, 9 and 12. This works only because the list is sorted: in an unsorted list equal values may be far apart.")

    # ---------------------------------------------------------------- 8. one bubble pass
    add("theory-q3", "design", "One pass of bubble sort", "Medium",
        problem="""A list `A[0..n-1]` of numbers is given. The task is to do **one pass** of bubble sort and count the swaps.
The idea:

- go through the neighbouring pairs `A[i]`, `A[i+1]` for i = 0 to n - 2, from left to right;
- if `A[i] > A[i+1]`, swap the two elements and add 1 to the number of swaps;
- after the pass, the largest element has moved to the last position.""",
        part_a="Write this algorithm in pseudocode and draw its flowchart. It must output the number of swaps and the list after the pass.",
        part_b="Trace it on A = 6, 2, 9, 4, 4, 1: list i, A[i] and A[i+1] (before any swap), the decision and the number of swaps at each step.",
        pseudocode="""INPUT n, A[0..n-1]
SET swaps = 0
SET i = 0
WHILE i < n - 1
    IF A[i] > A[i + 1] THEN
        SET temp = A[i]
        SET A[i] = A[i + 1]
        SET A[i + 1] = temp
        SET swaps = swaps + 1
    ENDIF
    SET i = i + 1
ENDWHILE
OUTPUT swaps, A""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A/]
  I --> Z["swaps = 0, i = 0"]
  Z --> C{"i < n - 1?"}
  C -- no --> O[/Output swaps, A/]
  C -- yes --> D{"A[i] > A[i+1]?"}
  D -- yes --> W["swap A[i] and A[i+1], swaps = swaps + 1"]
  D -- no --> N["i = i + 1"]
  W --> N
  N --> C
  O --> E([End])""",
        cols=["i", "A[i]", "A[i+1]", "decision", "swaps"],
        trace_body="""int A[] = {6, 2, 9, 4, 4, 1}, n = 6, swaps = 0;
for (int i = 0; i < n - 1; i++)
{
    cout << i << "\\t" << A[i] << "\\t" << A[i + 1] << "\\t";
    if (A[i] > A[i + 1])
    {
        int temp = A[i];
        A[i] = A[i + 1];
        A[i + 1] = temp;
        swaps++;
        cout << "greater: swap";
    }
    else cout << "in order: no swap";
    cout << "\\t" << swaps << endl;
}
cout << "output\\t" << swaps << " swaps: ";
for (int i = 0; i < n; i++)
    cout << A[i] << (i < n - 1 ? " " : "");
cout << endl;""",
        expect_output="4 swaps: 2 6 4 4 1 9",
        why="9 is carried to the end by three swaps in a row. One pass is not enough to sort: 1 has only moved one place left, so more passes are needed.")

    # ---------------------------------------------------------------- 9. minimum and its position
    add("theory-q3", "design", "The cheapest offer", "Easy",
        problem="""A list `P[0..n-1]` (n at least 1) holds the prices offered by n shops. The task is to find the **lowest
price** and the index of the **first** shop that offers it (this is the step selection sort repeats). The idea:

- assume the first price is the lowest: remember its value `min` and its index `pos`;
- go through the other prices; when a price is strictly lower than `min`, remember it and its index;
- at the end, output `min` and `pos`.""",
        part_a='Write this algorithm in pseudocode and draw its flowchart. It must output "min at pos".',
        part_b="Trace it on P = 15, 8, 12, 3, 9, 3, 20: list i, P[i], the decision, min and pos at each step.",
        pseudocode="""INPUT n, P[0..n-1]
SET min = P[0]
SET pos = 0
SET i = 1
WHILE i < n
    IF P[i] < min THEN
        SET min = P[i]
        SET pos = i
    ENDIF
    SET i = i + 1
ENDWHILE
OUTPUT min, " at ", pos""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, P/]
  I --> Z["min = P[0], pos = 0, i = 1"]
  Z --> C{"i < n?"}
  C -- no --> O[/Output min at pos/]
  C -- yes --> D{"P[i] < min?"}
  D -- yes --> K["min = P[i], pos = i"]
  D -- no --> N["i = i + 1"]
  K --> N
  N --> C
  O --> E([End])""",
        cols=["i", "P[i]", "decision", "min", "pos"],
        trace_body="""int P[] = {15, 8, 12, 3, 9, 3, 20}, n = 7, minv = P[0], pos = 0;
for (int i = 1; i < n; i++)
{
    bool lower = P[i] < minv;
    if (lower) { minv = P[i]; pos = i; }
    cout << i << "\\t" << P[i] << "\\t" << (lower ? "lower: new min" : "not lower: keep") << "\\t" << minv << "\\t" << pos << endl;
}
cout << "output\\t" << minv << " at " << pos << endl;""",
        expect_output="3 at 3",
        why="The second 3 (index 5) is not strictly lower than 3, so the first position is kept. Using <= instead of < would give the last position, 5.")

    # ---------------------------------------------------------------- 10. pair with difference D
    add("theory-q3", "design", "Two values that differ by D", "Hard",
        problem="""A list `A[0..n-1]` is sorted in **ascending** order and a number `D > 0` is given. The task is to decide whether
two elements differ by exactly `D` (A[j] - A[i] = D with i < j). The idea uses two indices that both move **right**:

- start with `i = 0` and `j = 1`;
- while `j < n`, compute `diff = A[j] - A[i]`;
- if `diff` equals D, output the two indices and stop; if `diff` is smaller than D, move `j` right (to make it bigger); otherwise move `i` right (to make it smaller);
- if `j` reaches n, no such pair exists.""",
        part_a='Write this algorithm in pseudocode and draw its flowchart. It must output "i and j" for the pair found, or "no pair".',
        part_b="Trace it on A = 1, 4, 6, 9, 15, 17 with D = 11: list i, j, A[i], A[j], diff and the decision at each step.",
        pseudocode="""INPUT n, A[0..n-1], D
SET i = 0
SET j = 1
WHILE j < n
    SET diff = A[j] - A[i]
    IF diff == D THEN
        OUTPUT i, " and ", j
        STOP
    ELSE IF diff < D THEN
        SET j = j + 1
    ELSE
        SET i = i + 1
    ENDIF
ENDWHILE
OUTPUT "no pair\"""",
        flow="""flowchart TD
  S([Start]) --> I[/Input n, A, D/]
  I --> Z["i = 0, j = 1"]
  Z --> C{"j < n?"}
  C -- no --> O1[/Output no pair/]
  C -- yes --> F["diff = A[j] - A[i]"]
  F --> D1{"diff == D?"}
  D1 -- yes --> O2[/Output i and j/]
  D1 -- no --> D2{"diff < D?"}
  D2 -- yes --> J["j = j + 1"]
  D2 -- no --> K["i = i + 1"]
  J --> C
  K --> C
  O1 --> E([End])
  O2 --> E""",
        cols=["i", "j", "A[i]", "A[j]", "diff", "decision"],
        trace_body="""int A[] = {1, 4, 6, 9, 15, 17}, n = 6, D = 11, i = 0, j = 1;
bool found = false;
while (j < n)
{
    int diff = A[j] - A[i];
    cout << i << "\\t" << j << "\\t" << A[i] << "\\t" << A[j] << "\\t" << diff << "\\t";
    if (diff == D) { cout << "equal to D: stop" << endl; found = true; break; }
    else if (diff < D) { cout << "too small: j + 1" << endl; j++; }
    else { cout << "too big: i + 1" << endl; i++; }
}
if (found) cout << "output\\t" << i << " and " << j << endl;
else cout << "output\\tno pair" << endl;""",
        expect_output="1 and 4",
        why="A[4] - A[1] = 15 - 4 = 11. Moving j makes the difference bigger and moving i makes it smaller, "
            "so each index only goes right and the search takes at most about 2n steps, not n x n.")
