# -*- coding: utf-8 -*-
"""Lesson 11 - Brute force. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "11_Brute_Force"
LEGACY_DONE_KEY = "cpp_done_18_Brute_Force"
BRAND = "Lesson 11 · Brute force"
FOOTER = ("Lesson 11 · C++17 brute force. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Brute force - try every possibility"
SUBTITLE = ("Lesson 11 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("count", "1. Count first, then try", [
 ("p", "**Brute force** means: list every possible answer and check each one. It is the first "
       "idea to try, because it is simple and it is always right. The only question is whether "
       "it is fast enough."),
 ("p", "So before you write a single loop, count the possibilities. The rule of thumb: a "
       "computer does about `10^8` simple steps in one second."),
 ("table", ["What you try", "How many", "Fine up to about"], [
   ["every number `1..n`", "`n`", "`n` = 100 million"],
   ["every pair of numbers", "about `n * n / 2`", "`n` = 10 000"],
   ["every triple of numbers", "about `n * n * n / 6`", "`n` = 500"],
   ["every time on a clock `00:00..23:59`", "1440", "always"],
   ["every group chosen from `n` things", "`2^n`", "`n` = 25"],
 ]),
 ("p", "If the count fits, write the brute force and stop thinking. If it does not, the count "
       "tells you how much faster you need to be."),
]),

# ---------------------------------------------------------------- 2
("pairs", "2. Pairs and triples", [
 ("p", "To look at every pair once, start the second loop one place after the first. Then "
       "`(1, 2)` is checked, but `(2, 1)` and `(1, 1)` are not:"),
 ("code", """// how many pairs i < j have a[i] + a[j] == s?
int cnt = 0;
for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
        if (a[i] + a[j] == s) cnt++;"""),
 ("fig", "grid", {"cells": [["", "", "", "", ""]] * 5, "rh": 0, "chh": 0, "cw": 30,
                  "hi": {"a": [(i, j) for i in range(5) for j in range(5) if j > i],
                         "d": [(i, j) for i in range(5) for j in range(5) if j <= i]}},
  "Rows are `i`, columns are `j`. With `j` starting at `i + 1`, the loops visit only the orange boxes: "
  "every pair once, `5 * 4 / 2 = 10` pairs."),
 ("p", "Triples work the same way, with a third loop starting after the second:"),
 ("code", """for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
        for (int k = j + 1; k < n; k++)
            if (a[i] + a[j] + a[k] == s) cnt++;"""),
 ("p", "When the order does not matter and the values may repeat - for example three numbers "
       "with `a <= b <= c` - let each loop start at the value of the loop before it: "
       "`for (int b = a; ...)`."),
]),

# ---------------------------------------------------------------- 3
("answers", "3. Try every answer", [
 ("p", "Sometimes it is not the input that is small, but the set of possible **answers**. A time "
       "of day has only 1440 values, a four-digit year only 9000. Walk through all of them and "
       "keep the ones that pass the test."),
 ("p", "Example: the first time after `h:m` whose four digits read the same backwards, like "
       "`12:21`. Count minutes from midnight, and wrap round with `%` (lesson 02):"),
 ("code", """int h, m;
cin >> h >> m;
int now = h * 60 + m;
for (int step = 1; step <= 1440; step++) {
    int t = (now + step) % 1440;          // minutes since midnight
    int hh = t / 60, mm = t % 60;
    if (hh / 10 == mm % 10 && hh % 10 == mm / 10) {
        cout << hh / 10 << hh % 10 << ':' << mm / 10 << mm % 10 << '\\n';
        break;
    }
}"""),
 ("p", "Write the test as a small function, such as `bool good(int year)`. The loop stays short, "
       "and you can test the function on its own."),
]),

# ---------------------------------------------------------------- 4
("fewer", "4. One loop fewer", [
 ("p", "If the last number is fixed by the others, do not loop over it - **work it out**. To find "
       "`a + b + c + d = x` with `a <= b <= c <= d`, three loops are enough, because "
       "`d = x - a - b - c`:"),
 ("code", """long long cnt = 0;
for (int a = 1; a <= x; a++)
    for (int b = a; a + b <= x; b++)
        for (int c = b; a + b + c <= x; c++) {
            int d = x - a - b - c;
            if (d >= c) cnt++;            // keep the order a <= b <= c <= d
        }"""),
 ("p", "For `x = 1500` four loops would make about `5 * 10^12` steps - hopeless. Three loops "
       "with the early stops in their conditions make about `10^8` - fast enough."),
]),

# ---------------------------------------------------------------- 5
("stop", "5. Stop early", [
 ("p", "A brute force gets much faster when it skips what cannot work:"),
 ("list", ["**`break` when you have the answer.** If you only need the first good value, stop "
           "at the first one.",
           "**Let the loop condition stop you.** In `for (int b = a; a + b <= x; b++)` the loop "
           "ends as soon as the sum is too big, instead of running to `x` and testing inside.",
           "**Stop at the square root.** Divisors and sums of two squares only need `i * i <= n`."]),
 ("code", """// is n a sum of two squares i*i + j*j?
bool two_squares(long long n) {
    for (long long i = 0; i * i <= n; i++) {
        long long r = n - i * i;
        long long j = sqrt((double)r);
        while (j * j > r) j--;            // fix rounding of sqrt
        while ((j + 1) * (j + 1) <= r) j++;
        if (j * j == r) return true;
    }
    return false;
}"""),
]),

# ---------------------------------------------------------------- 6
("oracle", "6. A slow answer you can trust", [
 ("p", "Even when brute force is too slow for the full limits, write it. It earns the points of "
       "the small tests, and it gives you correct answers to check a faster idea against."),
 ("p", "Run both on many small inputs. Where they disagree, the fast one has a bug - and you "
       "have a small input that shows it. Lesson 49 turns this into a habit."),
 ("note", "Many statements say \"for 40% of the tests `n <= 100`\". That sentence is an "
          "invitation to send the brute force first."),
]),

]

CHEATSHEET = [
 ("First question", "how many possibilities? About `10^8` simple steps fit in one second"),
 ("Every pair once", "`for (i = 0; i < n; i++) for (j = i + 1; j < n; j++)`"),
 ("Every triple once", "a third loop with `k = j + 1`"),
 ("Order does not matter, values may repeat", "start each loop at the value before: `b = a`"),
 ("Every time of day", "minutes `0..1439`, `h = t / 60`, `m = t % 60`"),
 ("The last number is fixed", "work it out instead of looping: `d = x - a - b - c`"),
 ("Stop when the sum is too big", "put it in the loop condition: `a + b <= x`"),
 ("Divisors, squares", "loop while `i * i <= n`"),
 ("The test", "a small `bool good(...)` function"),
 ("Too slow for all tests?", "send it anyway for the small ones, and use it to check"),
]

PITFALLS = [
 ("Not counting before coding.",
  "Three loops to `n = 10 000` is `10^12` steps. Count first; then decide."),
 ("Each pair counted twice.",
  "With both loops from 0, `(1, 2)` and `(2, 1)` are both counted, and `(1, 1)` too. Start the "
  "inner loop at `i + 1`."),
 ("Overflow in the count.",
  "The number of pairs or triples quickly passes two billion. Count in `long long`."),
 ("Rounding in `sqrt`.",
  "`sqrt(25)` can come out as `4.9999`, which becomes 4. Correct it with the two `while` loops, "
  "or test `i * i <= n` instead."),
 ("Forgetting to wrap round midnight.",
  "After `23:59` comes `00:00`. Work in minutes and use `% 1440`."),
]

COMPLEXITY = [
 ["Every pair of `n` values", "O(n^2)"],
 ["Every triple of `n` values", "O(n^3)"],
 ["Every time of day", "O(1440) - a constant"],
 ["Loop to the square root of `n`", "O(sqrt n)"],
 ["Working out the last number instead of looping", "one loop fewer: divides the time by `n`"],
]

EXERCISE = {
    "title": "Pairs with a given sum",
    "call": "countPairs",
    "text": [
        "Return how many pairs of places `i < j` have `v[i] + v[j] == s`. Try every pair once "
        "(section 2).",
    ],
    "code": r"""int countPairs(vector<int> v, int s) {
    int n = v.size();
    int pairs = 0;
    // your code here

    return pairs;
}""",
    "tests": [
        (["{1, 2, 3, 4, 5}", "6"], "2"),
        (["{3, 3, 3}", "6"], "3"),
        (["{1}", "2"], "0"),
        (["{0, 0, 0, 0}", "0"], "6"),
        (["{5, -5, 10, -10}", "0"], "2"),
    ],
    "hint": "Two loops: `i` from 0, and `j` from `i + 1`. Then every pair is counted once, and no "
            "number is paired with itself.",
    "solution": r"""int countPairs(vector<int> v, int s) {
    int n = v.size();
    int pairs = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (v[i] + v[j] == s) {
                pairs++;
            }
        }
    }
    return pairs;
}""",
}
