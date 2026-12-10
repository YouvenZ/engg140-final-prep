"""Bonus essay bank for the final-exam practice site: 10 versions of the +10 essay question.
Check with:  python3 tools/build_final.py --check final_bonus
"""


def register(add):
    # ---------------------------------------------------------------- 1. debugging
    add("bonus", "essay", "Debugging is twice as hard", "Medium",
        statement="“Debugging is twice as hard as writing the code in the first place. So if you write the code as cleverly as you can, you are not smart enough to debug it.”",
        points=["explain what debugging is and why finding a fault usually takes longer than typing the code;",
                "describe a step-by-step method for locating a fault (trace table, printing variables, testing a small input);",
                "explain why some faults give no error message at all, with an example;",
                "say how writing code in small, tested pieces makes debugging easier;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""Debugging means finding out why a program that runs gives the wrong result, and it is harder than writing
because we must find one wrong line among many lines we already believe are right. The hardest faults are the ones the
compiler cannot see: `double average = total / count;` compiles without a warning, yet when `total` and `count` are both
`int` the division drops the decimal part, so 7 / 2 gives 3 instead of 3.5. A good method is to choose a small input whose
answer I know, for example three numbers, and then follow the program with a trace table, writing the value of every
variable after each line. The first row where my table and the program disagree shows me where the fault is, so I do not
have to guess. When the code is long, I add temporary lines such as `cout << "i = " << i << " sum = " << sum << endl;` inside
the loop and compare them with my table. In the loops lab my sum of 1 to 10 printed 45 instead of 55, and the trace showed
that the loop stopped at `i < 10`, an off-by-one error that a correct `i <= 10` fixed. In the arrays lab my maximum was
always 0 for negative temperatures, because I had started `max` at 0 instead of at the first element. Both bugs took
longer to find than to write, which is exactly the point of the statement. Clever code, such as packing three operations
into one line, makes this worse, because there is no place to stop and check a value. Writing small functions and testing
each one before moving on keeps every search short. So I agree with the statement: code should be written simply enough
that I can still debug it on a bad day.""",
        marking=["Explains what debugging is and why it is harder than writing (2)",
                 "A clear method to locate a fault: small input, trace table, printed values (2)",
                 "A fault the compiler cannot catch, with an example (2)",
                 "Small tested pieces / simple code make debugging easier (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 2. comments and names
    add("bonus", "essay", "Code is read by humans", "Easy",
        statement="“Programs must be written for people to read, and only incidentally for machines to execute.”",
        points=["explain who reads a program after it is written (you later, a teammate, a marker) and why that matters;",
                "explain what good variable and function names add, with a before/after example;",
                "say what a useful comment explains (purpose, meaning of a variable, a step of main) and what it should not repeat;",
                "explain how readable code helps when you trace, test or fix a program;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""The compiler does not care whether a variable is called `x` or `totalMinutes`, but every person who opens the
file does, and that includes me one week later, my lab partner and the person marking my exam. A line such as
`int t = a * 60 + b;` is correct but tells the reader nothing, while `int totalMinutes = hours * 60 + minutes;` explains itself
and makes a wrong formula easy to spot. Good comments say why something is done or what a value means, for example a header
that states the purpose of the program, or `// number of scores above the class average` next to a counter. A bad comment
just repeats the code, like `i++; // add one to i`, and it becomes harmful when the code changes but the comment does not.
In the functions lab I wrote a function called `calc` and two days later I could not remember whether it returned the area
or the perimeter, so I renamed it `rectangleArea` and the confusion disappeared. In the arrays lab my partner found my
off-by-one error in seconds because my loop variable was called `index` and the comment said the array had `n` elements
numbered 0 to n - 1. Readable code also makes tracing faster, since each column of the trace table has a name that means
something. When I test a function called `countNegative`, I immediately know which expected output to write before running it.
This is why the exam gives marks for a purpose header, variable comments and comments on the steps of `main`. So I agree that
a program is written mainly for people: the machine only needs it to be correct, but people need it to be understandable.""",
        marking=["Identifies the human readers of code and why they matter (2)",
                 "Meaningful names with a before/after example (2)",
                 "What a good comment explains vs a useless comment (2)",
                 "Links readability to tracing, testing or fixing (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 3. design before coding
    add("bonus", "essay", "Think first, type later", "Medium",
        statement="“Hours of coding can save you minutes of planning: an algorithm should be designed on paper before a single line of C++ is typed.”",
        points=["explain what an algorithm is and why it is independent of the programming language;",
                "explain what pseudocode and flowcharts add before coding, with an example of a loop or decision;",
                "explain how you can check a design by tracing it by hand on a small input;",
                "say when planning on paper may be unnecessary, and why it is still useful for loops and arrays;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""An algorithm is a finite list of precise steps that solves a problem, and it is the same whether it is
later written in C++, Python or plain English. If I start typing C++ straight away, I have to think about the problem and
about semicolons, types and brackets at the same time, and the problem usually loses. Pseudocode lets me write
`FOR each score: IF score > max THEN SET max = score` without worrying about syntax, and a flowchart makes the shape of a
loop visible: where the decision diamond is, which arrow goes back, and where the loop ends. Before coding, I can trace the
pseudocode on a small list such as 4, 9, 2 and check that `max` becomes 4, then 9, then stays 9. In the searching lab I
wrote the binary search loop directly in C++ and it ran forever on some inputs, because I had set `low = mid` instead of
`low = mid + 1`; tracing my design on paper with five elements would have shown that `low` stopped moving. In the loops lab
I drew a flowchart for "ask again while the input is negative", which showed me that the question must be inside the loop
and not only before it. Both errors are cheap to fix on paper and expensive to fix after an hour of compiling and guessing.
For a two-line program, such as printing the sum of two numbers, a written plan may be unnecessary. As soon as there is a
loop, an array or a nested decision, the minutes spent on the design are repaid many times. So I agree with the statement:
planning first turns coding into translation rather than trial and error.""",
        marking=["Defines an algorithm as language-independent steps (2)",
                 "What pseudocode / flowcharts add, with an example (2)",
                 "Checking a design by hand-tracing a small input (2)",
                 "Balanced view: when planning matters most (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 4. efficiency
    add("bonus", "essay", "Fast enough is not enough", "Hard",
        statement="“Computers are so fast today that it no longer matters how efficient a program is: if it gives the right answer, it is good.”",
        points=["explain how the work of an algorithm is measured by counting basic steps as the input size n grows;",
                "compare linear search and binary search, with the number of checks for a large list;",
                "explain why nested loops grow much faster than single loops, with a count;",
                "say when efficiency really does not matter, and when it does;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""A correct program can still be a poor program, because the time it takes depends on how many steps it
performs as the input grows, not only on the speed of the computer. We measure this by counting basic steps, such as
comparisons, for an input of size n. Linear search checks the elements one by one, so in a list of 1,000,000 names it may
need 1,000,000 comparisons, while binary search on a sorted list halves the range each time and needs only about 20. A
nested loop such as `for (int i = 0; i < n; i++) for (int j = 0; j < n; j++)` does n times n steps, so 100 elements give
10,000 steps but 100,000 elements give ten billion, and no fast computer hides that. In the sorting lab my selection sort
was instant on 8 scores, yet when I tried it on 50,000 random numbers it took several seconds, while `std::sort` finished
at once. In the loops lab I first checked whether n was prime by trying every divisor up to n, and later learned that
stopping at the square root of n gives the same answer with far fewer steps. Efficiency does not matter for a program
that reads five numbers once, and in that case the simplest correct code is the best choice. It matters whenever the data
can grow, such as a phone contacts list, a bank's transactions or a search engine. A faster computer makes every step
quicker, but a better algorithm removes steps, and for large n that gain is far bigger. So I disagree with the statement:
correctness comes first, but efficiency decides whether a correct program is still usable when the data grows.""",
        marking=["Work measured by counting steps as n grows (2)",
                 "Linear vs binary search with numbers (2)",
                 "Nested loops grow as n × n, with a count (2)",
                 "When efficiency matters and when it does not (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 5. edge cases
    add("bonus", "essay", "Bugs live at the edges", "Medium",
        statement="“A program that works for the typical input has only passed the easy test: the bugs live at the edges.”",
        points=["explain what an edge (boundary) case is, with examples such as 0, 1, the largest allowed value, an empty or one-element list;",
                "explain why off-by-one errors show up only at boundaries;",
                "explain how invalid input (negative, out of range) should be tested and handled;",
                "describe how you would choose a small set of test cases with expected outputs for one function;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""Typical inputs, such as five scores between 50 and 90, travel through the middle of the program, where most
code is right; the faults hide at the boundaries, where a loop starts, stops or is skipped. An edge case is an input at
the limit of what is allowed, such as n = 1, n = 0, the largest allowed value, an empty list, or a list whose values are
all equal. Off-by-one errors are the classic example: a loop written `for (int i = 1; i < n; i++)` gives a plausible answer
for many inputs, yet it silently skips the first element, so it fails as soon as the important value sits at position 0.
Invalid input is another edge: if the program asks for a number of students from 1 to 8, I must test 0, 9 and -3 and check
that it prints the error message instead of reading a garbage array size. For a function like `int countAbove(const int
list[], int n, int limit)` I would choose a normal list, a list where no value is above the limit (expected 0), a list where
every value is above it (expected n), a value exactly equal to the limit, and n = 1, and I would write each expected output
before running. In the arrays lab my maximum function failed only when all temperatures were negative, because `max` started
at 0. In the strings lab my code to find the last character used `s[s.length()]`, which worked on my test word by luck but
is outside the string, and the empty string made it obvious. Neither fault appeared with the typical inputs I tried
first, which is why the edges deserve their own tests. Testing the edges takes only a few extra minutes but catches
most of the faults that typical inputs never reach. So I agree with the statement: passing the typical case is the
beginning of testing, not the end.""",
        marking=["Defines edge/boundary cases with examples (2)",
                 "Off-by-one errors appear at boundaries, with code (2)",
                 "Testing and handling invalid input (2)",
                 "A planned test set with expected outputs (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 6. functions
    add("bonus", "essay", "One function, one job", "Medium",
        statement="“Putting everything in main is faster to write: splitting a program into functions only makes it longer.”",
        points=["explain what a function with parameters and a return value is, and what “one function, one job” means;",
                "explain why a function that does no input/output is easier to test, with an example call and expected result;",
                "explain how functions allow code to be reused instead of copied;",
                "say honestly when a single main is acceptable and when it becomes a problem;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""A function is a named block of code that receives values through its parameters and gives back a result
with `return`, and the best functions do exactly one job that their name describes. A program written entirely in `main`
may be a few lines shorter, but every part of it depends on every other part, so a mistake anywhere means reading
everything. When `int factorial(int n)` only computes and does not read or print, I can test it directly: `factorial(0)`
should be 1, `factorial(1)` should be 1 and `factorial(5)` should be 120, and I can check those values before the rest of
the program even exists. This is why the exam asks that the required functions do no input or output and leave the
`cin` and `cout` work to `main`. Functions also stop copy-and-paste: if I need the average of two arrays, calling
`average(list, n)` twice is better than two copies of the same loop, because a bug fixed in the function is fixed
everywhere. In the functions lab I first wrote the temperature conversion three times inside `main`, and when I found the
wrong formula `(f - 32) * 5 / 9` with integer division I had to fix it in three places and missed one. In the sorting lab
I wrote `sortAscending` once and then reused it for both the scores and the ages, and I could test it alone on the list
5, 2, 2, 9. For a program of ten lines a single `main` is perfectly acceptable. Once the program has several tasks, a menu or
repeated calculations, functions make it shorter overall, easier to read and much easier to test. So I disagree with the
statement: functions cost a few lines but save far more time than they cost.""",
        marking=["Explains parameters, return value and one job per function (2)",
                 "Pure functions are testable, with a call and expected result (2)",
                 "Reuse instead of copy-and-paste (2)",
                 "Balanced view of when main alone is acceptable (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 7. compiler messages
    add("bonus", "essay", "Read the red text", "Easy",
        statement="“Compiler errors and warnings are not obstacles; they are the cheapest help a programmer will ever get.”",
        points=["explain the difference between a compile error, a warning and a run-time/logic error;",
                "explain how to read an error message (file, line number, first error first);",
                "give an example of a warning (such as = in a condition or an unused/uninitialised variable) that points to a real bug;",
                "say which faults the compiler can never report, and what you do about them;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""A compile error stops the program from being built at all, a warning means the code is legal but probably
not what I meant, and a logic error is a program that runs and prints a wrong answer without any message. An error
message gives the file name, the line number and a description, and the right habit is to fix the first error first,
because one missing semicolon or brace can cause ten confusing errors further down. Warnings deserve the same attention: with
`-Wall`, writing `if (grade = 90)` gives a warning about an assignment used as a condition, and that warning points to a
real bug, because the condition is always true and every student gets 90. Another useful warning is "variable may be used
uninitialized" for `int total; total += score;`, where the total starts with whatever value was in memory. In the
selection lab I ignored that `=` warning because the program compiled, and I spent twenty minutes wondering why every
grade printed "A". In the loops lab the error "expected ';' before '}'" pointed to line 14, but the missing semicolon was
at the end of line 13, which taught me to look at the line before as well. The compiler can never report a wrong formula,
such as `average = total / count` with two integers, or a loop that stops one step too early. For those faults I need test
cases with expected outputs and a trace table. Every message the compiler gives me costs a few seconds to read, while the
same fault found later costs much more. So I agree: compiler messages are free help, and they should be read, not just
deleted by trial and error.""",
        marking=["Distinguishes compile errors, warnings and logic errors (2)",
                 "How to read a message: line number, first error first (2)",
                 "A warning that reveals a real bug, with code (2)",
                 "Faults the compiler cannot catch and how to find them (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 8. AI and honesty
    add("bonus", "essay", "Your name on the code", "Medium",
        statement="“If an AI assistant wrote the code and the code works, it does not matter whether I understand it.”",
        points=["explain why you are responsible for every line you submit, whoever or whatever wrote it;",
                "explain academic honesty: what is fair use of an AI assistant in a course and what is not;",
                "explain how you would check that you understand AI-written code (explain each line, trace it, predict the output);",
                "give an example of AI-written code that looks right but is wrong or unsuitable for the task;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""When I submit a program, my name is on it, so I am responsible for every line, whether I typed it, copied
it or asked an AI assistant to write it. In a course, the purpose of a lab is to learn to solve the problem, so handing in
code I cannot explain is not honest, even if it works, and it leaves me unable to pass an exam written on paper. Fair use
means asking the assistant to explain an error message or a concept, then writing and testing the code myself and saying
that I used help when the rules require it. To check that I really understand a piece of code, I should be able to explain
each line, trace it with a small input in a table, and predict the exact output before I run it. AI code can look perfect
and still be wrong: an assistant once gave me `double avg = sum / n;` with `int sum` and `int n`, which truncates 7 / 2 to 3,
and a loop `for (int i = 0; i <= n; i++)` that reads one element past the end of the array. It can also be correct but
unsuitable, for example using `std::sort` when the lab asked me to write my own selection sort, which would lose the marks.
In the sorting lab I traced the AI's insertion sort on the list 4, 1, 3 and only then understood why the inner loop moves
elements to the right. In the strings lab I asked the assistant why `substr(3, 2)` gave "45", and its explanation was useful
because I then wrote my own code and checked it. Understanding the code is what lets me fix it when the test fails or the
task changes slightly. So I disagree with the statement: working code I cannot explain is not my work and not my skill.""",
        marking=["Responsibility for every submitted line (2)",
                 "Fair vs unfair use, academic honesty (2)",
                 "Checking understanding: explain, trace, predict (2)",
                 "AI code that looks right but is wrong or unsuitable, with code (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 9. tests vs proof
    add("bonus", "essay", "Tests show bugs, not their absence", "Hard",
        statement="“Testing can show the presence of bugs, but never their absence.”",
        points=["explain what a test case is and why a failing test is useful information;",
                "explain why even many passing tests cannot cover every possible input, with an example;",
                "explain how reasoning about the code (loop start, condition, end; a trace table) adds confidence that tests alone do not give;",
                "say how to choose tests so they are most likely to reveal a bug;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""A test case is an input with an expected output worked out by hand, and when the program's output differs,
the test has proved that a bug exists and usually hints where it is. A passing test proves much less, because it only shows
that the program is right for that one input. A function that reads an `int` has billions of possible inputs, and a sorting
function has endlessly many lists, so no one can run them all. For example, a function `isLeapYear` that only checks
`year % 4 == 0` passes the tests 2024 and 2023, yet it is wrong for 1900, which is not a leap year. To gain confidence
beyond the tests, I reason about the code itself: where the loop starts, what its condition is, what changes each time and
why it must end, and a trace table on a small input checks that reasoning step by step. Tests should be chosen to break the
program, not to please it: boundaries such as 0, 1 and n, equal values, invalid input, and the special cases in the problem
statement. In the searching lab my linear search passed every test where the key was present, and only the test with a
missing key showed that it returned the last index instead of -1. In the loops lab my sum of the digits of a number passed
for 123 and 45 but returned 0 for 0 itself, which I only noticed because I tested the smallest input. Both bugs were there
all along while the earlier tests passed. So I agree with the statement: tests are necessary and good at finding bugs, but
careful reasoning about the code is what makes me believe there are none left.""",
        marking=["Defines a test case; a failing test proves a bug (2)",
                 "Passing tests cannot cover all inputs, with an example (2)",
                 "Reasoning and trace tables add confidence (2)",
                 "Choosing tests to break the program (2)",
                 "Two concrete examples, continuous prose (2)"])

    # ---------------------------------------------------------------- 10. simple vs clever
    add("bonus", "essay", "Simple beats clever", "Medium",
        statement="“The shortest, cleverest solution is the best one: a good programmer fits the whole idea into one line.”",
        points=["explain what “clever” code is (packed expressions, tricks, unclear shortcuts) and what simple code is;",
                "explain how clever code hides bugs, for example operator precedence or a side effect inside a condition;",
                "explain why simple code is easier to trace, test and change;",
                "say when a short solution is also the clearest, so shorter is not always worse;",
                "give two concrete examples from two different labs, or your own examples."],
        model="""Clever code packs several ideas into one line or relies on a trick that the reader must decode, while simple
code takes one clear step per line, with names that say what each value means. A one-line condition such as
`bool ok = a > 0 || b > 0 && c > 0;` looks neat, but `&&` is evaluated before `||`, so it means `a > 0 || (b > 0 && c > 0)`,
which is not what most readers expect. Tricks such as `if (count++ > max)` hide a change of a variable inside a test, so a
trace table has to track two things at once and errors slip through. Simple code is easier to trace because every row of
the table matches one line, easier to test because each step can be checked, and easier to change when the task changes.
In the selection lab I wrote the grade in one long nested `?:` expression; it compiled, but I could not see why 80 printed
"C" until I rewrote it as an `if ... else if` chain and found that I had compared with `> 80` instead of `>= 80`. In the
strings lab I tried to reverse a word with a single loop that swapped from both ends, and an off-by-one made it swap the
middle letters twice; a simple loop that built a new string from the last index down to 0 worked first time. Shorter is not
always worse: `total += price;` is both shorter and clearer than `total = total + price;`, and a standard name like `swap`
explains itself. Likewise, a well-named function such as `linearSearch(list, n, key)` is one short line in `main`
and still perfectly clear. The goal is not the fewest characters but the fewest surprises for the reader. So I disagree with the
statement: the best solution is the one that is correct and that someone else can understand at first reading.""",
        marking=["Contrasts clever and simple code (2)",
                 "How clever code hides bugs, with code (precedence or side effect) (2)",
                 "Simple code is easier to trace, test and change (2)",
                 "Balanced: short can also be clear (2)",
                 "Two concrete examples, continuous prose (2)"])
