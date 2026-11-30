# -*- coding: utf-8 -*-
"""Lesson 49 - Contest craft. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "49_Contest_Craft"
LEGACY_DONE_KEY = "cpp_done_43_Contest_Craft"
BRAND = "Lesson 49 · Contest craft"
FOOTER = ("Lesson 49 · C++17 contest craft: testing and debugging. Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Contest craft - testing, debugging and partial points"
SUBTITLE = ("Lesson 49 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("limits", "1. Read the limits, then plan", [
 ("p", "Lesson 47 showed how the limits tell you the speed you need. Read them once more for a "
       "second message: many statements promise **partial points**."),
 ("code", """// "For 30% of the tests n <= 1000. For all tests n <= 200 000."
//   n <= 1000    -> an O(n^2) solution is fine:      30 points, almost sure
//   n <= 200 000 -> needs O(n log n) or O(n):        the other 70 points"""),
 ("p", "So before you write anything, plan two solutions: the simple one for the small tests, and "
       "the fast one for all of them. The simple one is not wasted - it is your safety net and, "
       "in section 3, your checker."),
]),

# ---------------------------------------------------------------- 2
("slow", "2. A slow solution you trust", [
 ("p", "Write the slow solution first, the most direct way the statement allows: try every pair, "
       "simulate every day, check every number (lesson 11). Make it so simple that you would bet "
       "on it being right. Send it - those points are now yours."),
 ("p", "Then you can even keep both in one program, choosing by the size of the input:"),
 ("code", """int main() {
    read_input();
    if (n <= 1000) cout << slow() << '\\n';    // sure for the small tests
    else cout << fast() << '\\n';              // the clever idea for the big ones
}"""),
 ("p", "If the fast idea turns out to be wrong, the small tests still pass."),
]),

# ---------------------------------------------------------------- 3
("stress", "3. Testing the fast one against the slow one", [
 ("p", "The samples in the statement are few and gentle. To really test the fast solution, make "
       "**hundreds of small random tests** and compare it with the slow one. `rand()` from "
       "`<cstdlib>` gives random numbers; `rand() % 10` is a random number from 0 to 9."),
 ("code", """// slow(n) and fast(n) both read the global array a[0..n-1]
int main() {
    srand(12345);                             // the same tests on every run
    for (int t = 1; t <= 1000; t++) {
        int n = rand() % 8 + 1;               // small: easy to check by hand
        for (int i = 0; i < n; i++) a[i] = rand() % 10;
        if (slow(n) != fast(n)) {
            cout << "test " << t << ": n = " << n << '\\n';
            for (int i = 0; i < n; i++) cout << a[i] << ' ';
            cout << "\\nslow " << slow(n) << ", fast " << fast(n) << '\\n';
            return 0;
        }
    }
    cout << "all equal\\n";
}"""),
 ("fig", "flow", {"steps": ["make a tiny\nrandom test", "run slow", "run fast", "same\nanswer?"], "k": {3: "y"},
                  "notes": {2: "compare"}, "back": [3, 0, "yes: try another test"]},
  "Stress testing. When the two answers differ, print the test: it is a tiny input that shows the bug."),
 ("p", "Keep the tests **small** - 5 to 8 numbers from 0 to 9. Bugs show up just as well, and a "
       "failing test that small can be checked on paper. This is called **stress testing**, and "
       "it finds most bugs before the judge does."),
]),

# ---------------------------------------------------------------- 4
("edges", "4. Edge cases that come back", [
 ("p", "The same few tests break solutions year after year. Check every one before sending:"),
 ("table", ["Test", "What breaks"], [
   ["`n = 1`, or the smallest values allowed", "loops that assume a neighbour, `a[i - 1]`"],
   ["all values equal", "\"strictly bigger\" against \"bigger or equal\""],
   ["the largest values allowed", "overflow - is `long long` needed?"],
   ["zero, negative numbers", "`%` of negatives, division by zero"],
   ["no answer exists", "the statement's \"print -1\" or \"NO\""],
   ["the exact output format", "spaces, new lines, capital letters, decimal places"],
 ]),
 ("p", "Statements with **cases** - \"if the water spills over...\", \"if the year is a leap "
       "year...\" - deserve one small test for each case, worked out by hand."),
]),

# ---------------------------------------------------------------- 5
("debug", "5. Finding the bug", [
 ("list", ["**Shrink the failing test.** Remove numbers one by one while it still fails. A test "
           "of three numbers explains the bug; a test of a thousand does not.",
           "**Print the state.** Show the variables after every step and compare with what you "
           "worked out by hand. Print to `cerr` - it shows on the screen but is not part of the "
           "answer. Remove the prints before sending all the same.",
           "**Check your beliefs with `assert`.** `assert(x >= 0);` (from `<cassert>`) stops the "
           "program at once if `x` is ever negative - right where the trouble starts.",
           "**Explain the code aloud,** line by line, to a friend or to a rubber duck. Saying "
           "\"and here `i` goes up to `n`\" is often when you hear the mistake."]),
 ("code", """cerr << "i = " << i << " sum = " << sum << '\\n';   // debug only
assert(lo <= hi);                                    // stop if this is ever false"""),
]),

# ---------------------------------------------------------------- 6
("time", "6. Using the time", [
 ("list", ["Read every problem first and start with the one you understand best.",
           "Send a correct slow solution early on each problem you can - partial points add up.",
           "Stuck for 20 minutes with no new idea? Move on, and come back later with fresh eyes.",
           "In the last 15 minutes write no new ideas: check the output format, the limits, "
           "`long long`, and make sure the best version of every problem is sent."]),
 ("note", "A problem with 100 points for a fast solution and 40 for a slow one is worth starting "
          "with the slow one - 40 sure points beat 0 uncertain ones."),
]),

]

CHEATSHEET = [
 ("Partial points", "\"for 30% of the tests `n <= 1000`\" - plan a slow and a fast solution"),
 ("Slow first", "the most direct solution; send it"),
 ("Both in one program", "`if (n <= 1000) slow(); else fast();`"),
 ("Random numbers", "`srand(seed); rand() % k` gives `0..k-1`"),
 ("Stress test", "hundreds of tiny random tests: `slow() != fast()` -> print the test"),
 ("Edge cases", "`n = 1`, all equal, largest values, zero, no answer, format"),
 ("Debug prints", "`cerr << ...` - and remove them before sending"),
 ("Check a belief", "`assert(condition);` from `<cassert>`"),
 ("Failing test", "shrink it until it is tiny"),
 ("Stuck", "move on after about 20 minutes; come back later"),
]

PITFALLS = [
 ("Only testing the samples.",
  "They are chosen to explain the statement, not to catch bugs. Stress test with random small "
  "inputs."),
 ("Never sending the slow solution.",
  "Waiting for the perfect idea can leave a problem at 0 points."),
 ("Debug output left in.",
  "An extra line on `cout` makes every answer wrong. Use `cerr`, and remove it anyway."),
 ("Random tests that are too big.",
  "A failing test with 1000 numbers tells you little. Keep them tiny."),
 ("Forgetting the format.",
  "A missing space, a missing new line or `yes` instead of `YES` can cost every point."),
]

COMPLEXITY = [
 ["Slow solution", "whatever the small tests allow - often O(n^2) or O(2^n)"],
 ["Fast solution", "what the full limits need (lesson 47)"],
 ["One stress-test round", "slow + fast on a tiny input: instant"],
 ["A thousand rounds", "well under a second"],
 ["Shrinking a failing test by hand", "a few minutes - and the bug is usually obvious"],
]

EXERCISE = {
    "title": "The second largest",
    "call": "secondLargest",
    "text": [
        "All the values in `a` are between 0 and 1000. Return the second largest **different** value, "
        "or `-1` if there is none. The tests are the edge cases of section 4: one number, all equal, "
        "the largest value twice.",
    ],
    "code": r"""int secondLargest(vector<int> a) {
    int first = -1, second = -1;
    // your code here

    return second;
}""",
    "tests": [
        (["{4, 9, 2}"], "4"),
        (["{5}"], "-1"),
        (["{7, 7, 7}"], "-1"),
        (["{9, 9, 3}"], "3"),
        (["{0, 1}"], "0"),
        (["{2, 8, 8, 5, 1}"], "5"),
    ],
    "hint": "For each `x`: if `x > first`, the old largest moves down: `second = first; first = x;`. "
            "Otherwise, if `x != first && x > second`, then `second = x;`.",
    "solution": r"""int secondLargest(vector<int> a) {
    int first = -1, second = -1;
    for (int x : a) {
        if (x > first) {
            second = first;
            first = x;
        } else if (x != first && x > second) {
            second = x;
        }
    }
    return second;
}""",
}
