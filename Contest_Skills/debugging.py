# -*- coding: utf-8 -*-
from dbgtrace import Trace

KEY = "debugging"
CODE = True
TITLE = "Debugging - finding the bug"
BRAND = "Contest skills · Debugging"
SUBTITLE = ("Verdicts, compiler messages, classic bugs, tracing and printing the state · "
            "interactive, no problems to solve · for Part VIII")
MORE = "More contest skills"
LINKS_TITLE = "Related lessons"
LINKS_INTRO = "Where these habits come up in the course:"
FOOTER = ("Interactive lesson for Part VIII. No problems to solve: read, try the boxes and answer the "
          "questions. Your answers are saved in this browser only.")

LEAD = ("Everybody writes bugs. Good programmers are not the ones who never make them, but the ones "
        "who find them fast. This page shows how: read what the judge and the compiler tell you, "
        "learn the faces of the classic bugs, and look inside a running program. Every snippet is "
        "real C++ that fits inside a `main`. Each section ends with questions: click the line with "
        "the bug, pick an answer, or type one and press **Check**.")

CODE_LESSONS = [
    ("02_Primitive_Types", "`int` against `long long`, and why `7 / 2` is 3"),
    ("47_Complexity_And_Limits", "why a slow idea gets **Time limit exceeded**"),
    ("49_Contest_Craft", "stress tests against a slow solution, edge cases and `assert`"),
]


def _digits():
    code = """int n = 4096, s = 0;
while (n > 0) {
    s += n % 10;
    n /= 10;
}
cout << s << '\\n';"""
    T = Trace()
    T.call("main")
    n, s = 4096, 0
    T.stop(1, n=n, s=s, note="the two variables get their start values")
    while True:
        if n > 0:
            T.stop(2, note="%d > 0? yes: go into the loop" % n)
        else:
            T.stop(2, note="%d > 0? no: leave the loop" % n)
            break
        d = n % 10
        s += d
        T.stop(3, s=s, note="add the last digit, %d" % d)
        n //= 10
        T.stop(4, n=n, note="drop the last digit")
    T.write(s, "\n")
    T.stop(6, note="print %d" % s)
    return T.spec(code, lite=True, cols=["n", "s"])


SECTIONS = [

("verdict", "1. What the judge tells you", [
 ("p", "When a solution fails, the judge does not just say \"wrong\". It gives a **verdict**, and "
       "each verdict points at a different kind of bug. Read it before you touch the code."),
 ("table", ["Verdict", "What happened", "Look for"], [
   ["Compilation error", "the code did not compile", "the compiler's first message (section 2)"],
   ["Wrong answer", "it ran and printed something, but not the right thing",
    "a classic bug (section 3), the output format, a wrong idea"],
   ["Time limit exceeded", "it did not finish in time",
    "a loop that never ends (section 6), or an idea that is too slow (lesson 47)"],
   ["Runtime error", "it crashed",
    "an index outside the array, dividing by zero, a big array inside `main` (section 6)"],
   ["Memory limit exceeded", "it used too much memory", "an array much bigger than it needs to be"],
 ]),
 ("p", "The **test number** helps too. Failing test 1, which is usually the example from the "
       "statement, means something simple: the format, a debug line left in, a missing new line. "
       "Passing 15 tests and failing the 16th usually means an edge case or a number that grew too big."),
 ("p", "For a wrong answer, compare your output with the expected one **character by character**, "
       "because that is what the judge does. This box does it for you:"),
 ("widget", "diff", "Change either side. The box finds the first character that is different. "
  "Fix `Yes` to `YES` and see what is left.", {"a": "YES\n3 7", "b": "Yes\n3 7 "}),
 ("mc", "Your program gives the right answers on your computer, but the judge says **Time limit "
        "exceeded** on test 9 of 10. What is most likely?",
  ["a missing space in the output", "the idea is too slow for the biggest tests",
   "the code does not compile on the judge", "`yes` instead of `YES`"], 1,
  "Your own tests were small and ran fast; test 9 is probably one of the biggest. Count the steps "
  "for the largest input (lesson 47). The other suspect is a loop that never ends."),
 ("mc", "Which of these bugs can give a **Runtime error**?",
  ["printing `yes` instead of `YES`", "dividing by a variable that is 0",
   "using `int` where `long long` was needed", "a loop that runs one time too few"], 1,
  "Dividing a whole number by 0 crashes the program. The other three run to the end and simply "
  "print a wrong answer."),
 ("q", "The expected line is `10 20 30` and yours is `10 20  30`, with two spaces before 30. At "
       "which character do they first differ? Type both lines into the box above to check.",
  7,
  "Count every character, spaces too: `1`, `0`, space, `2`, …",
  "`10 20 ` is the same six characters in both. The 7th is `3` in the expected line but a second "
  "space in yours: **7**."),
]),

("compiler", "2. Reading the compiler's messages", [
 ("p", "A compilation error is the friendliest bug: the compiler tells you where it is. A message "
       "from `g++` looks like this:"),
 ("code", """sol.cpp: In function 'int main()':
sol.cpp:8:13: error: 'sum' was not declared in this scope
    8 |     cout << sum << '\\n';
      |             ^~~"""),
 ("p", "Read it from the left: the file `sol.cpp`, **line 8**, column 13, and then what is wrong. "
       "Under it, `g++` copies the line and points at the spot with `^`."),
 ("p", "**Fix the first error first.** One missing `}` can cause twenty messages further down. Fix "
       "the top one, compile again, and most of the others disappear."),
 ("table", ["The message says", "It usually means"], [
   ["`expected ';' before ...`", "a `;` is missing at the end of the line it points at"],
   ["`'x' was not declared in this scope`",
    "a typo in the name, or `x` was declared inside `{ }` and is used outside them"],
   ["`expected '}' at end of input`", "a `{` was opened and never closed"],
   ["`no match for 'operator<<'` on a `cin` line", "`cin << x` instead of `cin >> x`"],
   ["`'vector' was not declared in this scope`", "a missing `#include <vector>` or `using namespace std;`"],
 ]),
 ("h3", "Warnings: allowed, but suspicious"),
 ("p", "Add `-Wall` when you compile, and `g++` also warns about code that is allowed but probably "
       "wrong. A warning does not stop the program from compiling, so it is easy to miss. Read "
       "them: these three catch real bugs."),
 ("code", "g++ -std=c++17 -Wall -O2 -o sol sol.cpp"),
 ("table", ["Warning", "The bug"], [
   ["`suggest parentheses around assignment used as truth value`", "`if (x = 0)` instead of `if (x == 0)`"],
   ["`'s' is used uninitialized`", "`int s;` and then `s += ...`, with no `= 0`"],
   ["`control reaches end of non-void function`", "a function that must `return` a value can end without one"],
 ]),
 ("bug", "This should print `1 + 2 + ... + n`. The compiler says `'sum' was not declared in this "
         "scope` on line 8. Which line has to change?",
  """int main() {
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++) {
        int sum = 0;
        sum += i;
    }
    cout << sum << '\\n';
}""", [5],
  "A variable lives only inside the `{ }` where it was declared. Where is `sum` declared?",
  "`sum` is declared on line 5, inside the loop's `{ }`, so line 8 cannot see it. Move "
  "`int sum = 0;` above the `for`. That also fixes a second bug: inside the loop, `sum` started "
  "again from 0 on every turn."),
 ("mc", "`g++` warns `suggest parentheses around assignment used as truth value` about the line "
        "`if (cnt = k)`. What is the bug?",
  ["`cnt` is not declared", "`=` copies `k` into `cnt`; comparing needs `==`",
   "the `if` needs `{ }`", "`k` must be a `long long`"], 1,
  "`cnt = k` puts the value of `k` into `cnt`, and the `if` is then true whenever `k` is not 0. "
  "To compare, write `if (cnt == k)`."),
 ("q", "You compile and get 14 error messages. The first is about line 6, the last about line 40. "
       "Which line do you look at first?",
  6,
  "One small mistake can confuse the compiler about everything after it.",
  "Line **6**. Fix the first error and compile again: most of the other 13 messages were caused by it."),
]),

("classic", "3. Classic bugs you can spot by eye", [
 ("p", "Most wrong answers come from the same few bugs, year after year. Learn their faces and you "
       "will spot them in seconds."),
 ("table", ["Bug", "Looks like", "Fix"], [
   ["overflow", "an `int` result that can pass 2 147 483 647", "`long long`, and `1LL *` in front of a product"],
   ["dividing whole numbers", "`(a + b) / 2` when the answer can be 3.5", "`(a + b) / 2.0`"],
   ["one step too far", "`i <= n` on an array with `n` boxes", "`i < n`"],
   ["a bad start value", "`int mx = 0;` when the numbers can be negative", "`int mx = a[0];`"],
   ["not starting again", "a counter set to 0 once, before all the test cases", "set it to 0 inside the loop over the tests"],
   ["a stray `;`", "`if (x > 0);` or `for (...);`", "delete the `;`: it ends the `if` or the loop at once"],
   ["`=` for `==`", "`if (x = 5)`", "`if (x == 5)`"],
 ]),
 ("p", "Each question below shows a short piece of code with **one** bug. Click the line where it is."),
 ("bug", "This should count the pairs among `n` people: `n * (n - 1) / 2`. For `n = 100 000` "
         "the answer is 4 999 950 000, but it prints `704982704`.",
  """int n;
cin >> n;                          // n is at most 100 000
int pairs = n * (n - 1) / 2;
cout << pairs << '\\n';""", [3],
  "How big is `100 000 × 99 999`? How much fits into an `int`?",
  "`n * (n - 1)` is almost 10 000 000 000, far more than an `int` can hold (about 2 000 000 000), "
  "so it **overflows** and turns into nonsense. Write `long long pairs = 1LL * n * (n - 1) / 2;`. "
  "The `1LL *` matters: in `long long pairs = n * (n - 1) / 2;` the product is still worked out "
  "as an `int`, and it overflows before it is stored."),
 ("bug", "This should print the warmest of `n` temperatures. In winter they are all below zero, and "
         "it prints `0`.",
  """int mx = 0;
for (int i = 0; i < n; i++) {
    if (t[i] > mx) mx = t[i];
}
cout << mx << '\\n';""", [1],
  "Which temperature is bigger than the start value when they are all negative?",
  "None of them is bigger than 0, so `mx` stays 0. Start from a real temperature instead: "
  "`int mx = t[0];`."),
 ("bug", "This should read five numbers and add them up. Sometimes it prints nonsense, sometimes "
         "it crashes.",
  """int a[5], s = 0;
for (int i = 0; i <= 5; i++) {
    cin >> a[i];
    s += a[i];
}""", [2],
  "List the values `i` takes. Which boxes does `a[5]` have?",
  "`i <= 5` runs for `i = 0, 1, 2, 3, 4, 5`: six times. `a[5]` would be a sixth box, but the "
  "array has only five, `a[0]` to `a[4]`. Write `i < 5`."),
 ("bug", "This should print `even` only for even numbers. It prints `even` for every number.",
  """int x;
cin >> x;
if (x % 2 == 0);
    cout << "even\\n";""", [3],
  "Look at the very end of each line.",
  "The `;` right after `if (...)` is an empty statement, so the `if` controls nothing. The `cout` "
  "is not part of it and always runs; the spaces in front of it do not matter to C++. Delete "
  "that `;`."),
 ("bug", "The input starts with the number of test cases `t`. For each test the program should "
         "count the even numbers among `n` numbers. The first answer is right, the next ones are "
         "too big.",
  """int t;
cin >> t;
int cnt = 0;
while (t--) {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        if (x % 2 == 0) cnt++;
    }
    cout << cnt << '\\n';
}""", [3],
  "When is `cnt` set back to 0?",
  "`cnt` is set to 0 only once, before all the tests, so each test adds on to the count of the "
  "tests before it. Move `int cnt = 0;` inside the `while`, before the `for`."),
 ("bug", "This should print the average of two whole numbers. For `3 4` it prints `3` instead "
         "of `3.5`.",
  """int a, b;
cin >> a >> b;
double avg = (a + b) / 2;
cout << avg << '\\n';""", [3],
  "What is `7 / 2` when both numbers are whole?",
  "`(a + b) / 2` divides two whole numbers, so the part after the point is dropped **before** the "
  "result goes into the `double`: `7 / 2` is 3. Divide by `2.0` instead: "
  "`double avg = (a + b) / 2.0;`."),
]),

("trace", "4. Tracing by hand", [
 ("p", "When you cannot see the bug, run the program yourself, on paper. Make a **trace table**: one "
       "column for each variable and one row for each line that runs. Write down the new value "
       "every time a variable changes."),
 ("p", "This piece of code adds up the digits of a number:"),
 ("widget", "dbg", "Press **Next line** and watch the trace table fill in. The yellow line is the "
  "one that has just run, and a value in colour has just changed.", _digits()),
 ("note", "Tracing feels slow, but a table of 15 rows takes three minutes and finds the bug for "
          "certain. Guessing can take an hour."),
 ("q", "What does this code print for `n = 4096`?",
  19,
  "Run the box to the end, or add the digits yourself.",
  "`6 + 9 + 0 + 4 = 19`."),
 ("q", "How many times does line 3 run?",
  4,
  "Once for each digit.",
  "**4** times, once for each digit of 4096."),
 ("q", "Line 2 runs more often than line 3. How many times does it run?",
  5,
  "The check `n > 0` also runs one last time, when the answer is no.",
  "Four times the answer to `n > 0` is yes. The fifth time `n` is 0, the answer is no, and the "
  "loop ends: **5**."),
 ("q", "Now trace it on paper for `n = 305`. What is `s` at the end?",
  8,
  "The digits come out from the right: 5, then 0, then 3.",
  "`s` goes 0, 5, 5, 8: the answer is **8**."),
]),

("print", "5. Let the program print its own trace", [
 ("p", "A loop that runs a thousand times is too long to trace on paper. Let the program write the "
       "trace for you: print the variables at every step, then read the printout next to your own "
       "working."),
 ("p", "Print to `cerr`, not to `cout`. Both appear on the screen, but `cerr` is a separate channel, "
       "so the printout does not mix with the answer. Label every value, so you know which is which."),
 ("p", "This code should find the longest run of equal numbers standing next to each other. For "
       "`5 5 3 3 3` the answer is 3, but it prints 2. The `cerr` line is the only thing added for "
       "debugging:"),
 ("code", """int best = 1, run = 1;
for (int i = 1; i < n; i++) {
    if (a[i] == a[i - 1]) run++;
    else run = 0;
    best = max(best, run);
    cerr << "i=" << i << " run=" << run << " best=" << best << '\\n';
}
cout << best << '\\n';"""),
 ("p", "And this is what appears on the screen for `5 5 3 3 3`. The last line is the answer from `cout`:"),
 ("code", """i=1 run=2 best=2
i=2 run=0 best=2
i=3 run=1 best=2
i=4 run=2 best=2
2"""),
 ("note", "Print only what you need, around the part you suspect. A printout of 10 000 lines hides "
          "the bug as well as the code did."),
 ("q", "Work out by hand what `run` should be at each step. At which `i` does the printout first "
       "go wrong?",
  2,
  "At `i = 2` a run of 3s has just started. How long is it?",
  "At `i = 2` the new run is one number long, so `run` should be 1, but the printout says 0. "
  "Everything after that is one too small."),
 ("bug", "Now click the line with the bug.",
  """int best = 1, run = 1;
for (int i = 1; i < n; i++) {
    if (a[i] == a[i - 1]) run++;
    else run = 0;
    best = max(best, run);
    cerr << "i=" << i << " run=" << run << " best=" << best << '\\n';
}
cout << best << '\\n';""", [4],
  "Which line sets `run` when a new run starts?",
  "A new run starts with the number itself, so it is already 1 long: `else run = 1;`."),
 ("mc", "The bug is fixed. What do you do with the `cerr` line before sending?",
  ["leave it in: it makes the program easier to read",
   "remove it: thousands of printed lines take time, and a print that ends up on `cout` spoils the answer",
   "change it to `cout`", "nothing: the compiler removes it"], 1,
  "`cerr` is not part of the answer, but printing still costs time, and one slip to `cout` makes "
  "every answer wrong. Remove debug prints before sending (lesson 49)."),
]),

("crash", "6. Crashes and loops that never end", [
 ("p", "A **Runtime error**, or a **Time limit exceeded** on a small test, has its own short list of "
       "suspects."),
 ("table", ["Suspect", "Looks like", "Fix"], [
   ["an index outside the array", "`a[i + 1]` when `i` is the last index; `a[n]`",
    "check the loop limits; `assert(i < n);`"],
   ["dividing by zero", "`s / cnt` when nothing was counted; `x % 0`", "check that `cnt > 0` first"],
   ["a big array inside `main`", "`int a[3000000];` inside `main`", "declare big arrays above `main`, as globals"],
   ["recursion with no way out", "a function that always calls itself again", "a base case (lesson 18)"],
   ["a loop with no way out", "`i++` forgotten, or done only sometimes", "make sure every turn moves towards the end"],
 ]),
 ("p", "Why can a big array not live inside `main`? The variables of a function sit in a small "
       "part of memory called the **stack**, often only a few megabytes. Global variables live "
       "elsewhere, where hundreds of megabytes are allowed."),
 ("note", "An index outside the array does not always crash. Often the program reads whatever "
          "happens to sit next to the array and quietly prints a wrong answer. That is why "
          "`assert(i >= 0 && i < n);` is worth writing: it stops the program at the moment the "
          "index goes wrong (lesson 49)."),
 ("bug", "This should count the even numbers among `a[0]` to `a[n - 1]`. On some tests it never "
         "finishes.",
  """int i = 0, cnt = 0;
while (i < n) {
    if (a[i] % 2 == 0) {
        cnt++;
        i++;
    }
}""", [5],
  "What happens to `i` when `a[i]` is odd?",
  "`i++` is inside the `if`, so `i` only moves on after an even number. At the first odd number "
  "`i` stops moving and the loop runs for ever. Move `i++` below the `}` of the `if`."),
 ("bug", "`n` can be up to 3 000 000. This crashes with a Runtime error even on the smallest test.",
  """#include <iostream>
using namespace std;

int main() {
    int a[3000000];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> a[i];""", [5],
  "Where does this array live, and how big is it?",
  "The array is declared inside `main`, so it sits on the small stack, and it needs 12 MB. Move "
  "`int a[3000000];` above `int main()`, as a global."),
 ("q", "An `int` takes 4 bytes. How many megabytes does `int a[3000000];` need? "
       "(1 MB = 1 000 000 bytes)",
  12,
  "Multiply the number of boxes by 4.",
  "`3 000 000 × 4 = 12 000 000` bytes, which is **12** MB."),
 ("mc", "`for (int i = 0; i < n; i++) if (a[i] > a[i + 1]) cnt++;` What goes wrong when `i = n - 1`?",
  ["nothing", "`a[i + 1]` is `a[n]`, one box past the end", "`i` becomes negative",
   "the loop never ends"], 1,
  "On the last turn `i + 1` is `n`, and `a[n]` is outside the array. Stop one turn earlier: "
  "`i + 1 < n`."),
]),

("plan", "7. A plan for every bug", [
 ("p", "When a solution fails, do not change things at random and send it again. Work through "
       "these steps in order:"),
 ("list", [
   "**Read the verdict and the test number** (section 1).",
   "**Read the statement again,** slowly. Many wrong answers are a misread sentence, not a bug.",
   "**Find a small test that fails.** Work out its answer by hand, or let a slow solution find "
   "one for you (lesson 49).",
   "**Shrink it** while it still fails, until only three or four numbers are left.",
   "**Look inside:** trace it by hand (section 4), print the state (section 5), or step through "
   "it with a debugger (the next page).",
   "**Fix it, then run every test again,** the old ones too: a fix can break something that worked.",
 ]),
 ("p", "The next page, **The VS Code debugger**, shows how to pause a program on any line and look "
       "at every variable without adding a single `cerr`."),
 ("mc", "Your solution fails test 7 of 20. What do you do first?",
  ["change every `int` to `long long` and send again",
   "read the verdict, read the statement again, then look for a small failing test",
   "write the whole program again from the start",
   "send the same code again: maybe the judge made a mistake"], 1,
  "Changing things at random wastes sends. The verdict and the statement come first; a small "
  "failing test then shows you the bug."),
 ("mc", "You found a failing test with 200 numbers. What next?",
  ["trace all 200 numbers by hand", "shrink it: remove numbers while it still fails",
   "give up on this problem", "print every variable for all 200 numbers"], 1,
  "A failing test of three numbers explains the bug; a test of 200 does not. Remove numbers one "
  "by one, checking that it still fails each time."),
]),

]
