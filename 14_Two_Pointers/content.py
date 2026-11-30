# -*- coding: utf-8 -*-
"""Lesson 14 - Two pointers. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "14_Two_Pointers"
LEGACY_DONE_KEY = "cpp_done_21_Two_Pointers"
BRAND = "Lesson 14 · Two pointers"
FOOTER = ("Lesson 14 · C++17 two pointers. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Two pointers - two fingers that never go back"
SUBTITLE = ("Lesson 14 | Theory, cheat sheet and 4 practice problems "
            "from arena.olimpiici.com (3 from Group D, 1 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("ends", "1. From both ends of a sorted row", [
 ("p", "Is there a pair in a **sorted** array with sum `s`? Checking every pair takes `n * n / 2` "
       "steps. Put one finger `i` on the smallest number and one finger `j` on the largest:"),
 ("list", ["if `a[i] + a[j]` is too small, the only way to grow it is to move `i` right;",
           "if it is too big, move `j` left;",
           "if it is equal, you have found it."]),
 ("code", """sort(a, a + n);
int i = 0, j = n - 1;
bool found = false;
while (i < j) {
    int sum = a[i] + a[j];
    if (sum == s) { found = true; break; }
    if (sum < s) i++;
    else j--;
}"""),
 ("p", "Try it on `1 3 4 6 9` with `s = 13`. First `1 + 9 = 10`, too small, so `i` moves. Then "
       "`3 + 9 = 12`, still too small. Then `4 + 9 = 13` - found."),
 ("fig", "cells", {"rows": [
     {"label": "step 1", "cells": [1, 3, 4, 6, 9], "idx": 0, "hi": {"a": [0], "b": [4]}, "note": "1 + 9 = 10: too small, i moves"},
     {"label": "step 2", "cells": [1, 3, 4, 6, 9], "hi": {"d": [0], "a": [1], "b": [4]}, "note": "3 + 9 = 12: too small, i moves"},
     {"label": "step 3", "cells": [1, 3, 4, 6, 9], "hi": {"d": [0, 1], "a": [2], "b": [4]}, "note": "4 + 9 = 13: found"}],
   "rgap": 10},
  "`s = 13` on `1 3 4 6 9`. Finger `i` is orange, finger `j` is blue. A grey number can never be part of "
  "the answer again, so no finger ever moves back."),
 ("p", "Every step moves one finger one place towards the other, so there are at most `n` steps. "
       "That is the whole idea of **two pointers**: the fingers never move back, so the work is "
       "O(n) instead of O(n^2). The same loop finds the pair whose sum is **closest** to `s`: "
       "instead of stopping, keep the smallest `abs(a[i] + a[j] - s)` you have seen."),
]),

# ---------------------------------------------------------------- 2
("rows", "2. Two rows, one finger on each", [
 ("p", "Lesson 07 walked a sorted row of pans and a sorted row of lids side by side. That was "
       "already two pointers: one finger `i` in the first row, one finger `j` in the second."),
 ("p", "How many values are in both sorted rows? Look at the two numbers under the fingers. The "
       "smaller one cannot be in the other row any more - everything after it there is even "
       "bigger. So move the finger on the smaller number:"),
 ("code", """int i = 0, j = 0, common = 0;
while (i < n && j < m) {
    if (a[i] == b[j]) { common++; i++; j++; }
    else if (a[i] < b[j]) i++;       // a[i] is too small to be in b
    else j++;                        // b[j] is too small to be in a
}"""),
 ("p", "Merging two sorted rows into one sorted row works the same way: copy the smaller of the "
       "two front numbers and move that finger. When one row runs out, copy what is left of the "
       "other:"),
 ("code", """int i = 0, j = 0, k = 0;
while (i < n && j < m) {
    if (a[i] <= b[j]) { c[k] = a[i]; i++; }
    else              { c[k] = b[j]; j++; }
    k++;
}
while (i < n) { c[k] = a[i]; i++; k++; }
while (j < m) { c[k] = b[j]; j++; k++; }"""),
 ("fig", "cells", {"rows": [
     {"label": "a", "cells": [1, 4, 7], "k": "a"},
     {"label": "b", "cells": [2, 3, 8], "k": "b"},
     {"label": "c", "cells": [1, 2, 3, 4, 7, 8], "hi": {"a": [0, 3, 4], "b": [1, 2, 5]}}], "rgap": 10},
  "Merging: copy the smaller of the two front numbers into `c` and move that finger. "
  "Orange came from `a`, blue from `b`."),
 ("p", "If both rows go **down** instead of up, the idea is the same - only every `<` becomes `>`."),
]),

# ---------------------------------------------------------------- 3
("totals", "3. Rows of totals", [
 ("p", "If all the numbers are positive, the running total (lesson 13) only grows. So the row of "
       "totals is a **sorted** row, and the loops from sections 1 and 2 work on it."),
 ("p", "Two different rows of totals that must match - say, totals counted from the west and "
       "totals counted from the east - are two sorted rows. Walk them with the loop from section 2."),
 ("p", "Take some numbers from the start and some from the end, so that together they make "
       "exactly `S`. Let `pl[x]` be the sum of the first `x` numbers and `pr[y]` the sum of the "
       "last `y`. When `x` grows, `pl[x]` grows, so `y` can only come down - just like `j` in "
       "section 1:"),
 ("code", """long long pl[100001], pr[100001];

pl[0] = 0;
for (int x = 1; x <= n; x++) pl[x] = pl[x - 1] + a[x - 1];
pr[0] = 0;
for (int y = 1; y <= n; y++) pr[y] = pr[y - 1] + a[n - y];

int y = n, ways = 0;
for (int x = 0; x <= n; x++) {
    while (y > 0 && (x + y > n || pl[x] + pr[y] > S)) y--;
    if (pl[x] + pr[y] == S) ways++;  // x from the start, y from the end
}"""),
 ("p", "The check `x + y > n` stops the two pieces from taking the same number twice. What is "
       "left in the middle is one piece of the row - the next lesson slides pieces like that."),
]),

# ---------------------------------------------------------------- 4
("frontback", "4. Matching from the front and from the back", [
 ("p", "Two words that are almost the same - one has an extra letter, or one letter changed. "
       "Where is the difference? Put a finger at the front of both words and move it while the "
       "letters agree. Then do the same from the back:"),
 ("code", """int n = s.size(), m = t.size();
int f = 0;                     // letters that agree at the front
while (f < n && f < m && s[f] == t[f]) f++;
int b = 0;                     // letters that agree at the back
while (b < n && b < m && s[n - 1 - b] == t[m - 1 - b]) b++;"""),
 ("p", "Example: `s = \"abc\"` and `t = \"abbc\"` (one extra letter). From the front, `ab` agrees, "
       "so `f = 2`. From the back, `bc` agrees, so `b = 2`. The extra letter is somewhere between "
       "place `m - 1 - b = 1` and place `f = 2` of `t` - and removing either `b` gives `abc`."),
 ("p", "Each finger walks at most once along the word, so this is O(n)."),
 ("fig", "cells", {"rows": [
     {"label": "s", "cells": ["a", "b", "c"],
      "spans": [[0, 1, "front: f = 2", "g", "above"], [1, 2, "back: b = 2", "b"]]},
     {"label": "t", "cells": ["a", "b", "b", "c"], "hi": {"y": [1, 2]},
      "spans": [[0, 1, "front: f = 2", "g", "above"], [2, 3, "back: b = 2", "b"]]}]},
  "The fingers from the front and from the back stop where the words differ. The extra letter of `t` "
  "lies between them (yellow)."),
]),

# ---------------------------------------------------------------- 5
("why", "5. When two pointers work", [
 ("p", "Ask one question: once a finger has moved past a place, can that place still be part of "
       "an answer? If the answer is never, two pointers work."),
 ("table", ["Works", "Does not work"], [
   ["a sorted row and a pair sum", "an unsorted row - sort it first, if the places do not matter"],
   ["two sorted rows: common values, merging", "rows in no order"],
   ["totals of positive numbers", "totals with negative numbers - they can go down again"],
 ]),
 ("p", "Two pointers turn two nested loops into one walk. Each finger moves at most `n` times, so "
       "the walk is O(n)."),
]),

]

CHEATSHEET = [
 ("Pair with sum `s` in a sorted row", "`i = 0`, `j = n - 1`; too small `i++`, too big `j--`"),
 ("Never pair a number with itself", "`while (i < j)`"),
 ("Closest pair sum", "same loop, keep the smallest `abs(a[i] + a[j] - s)`"),
 ("Two sorted rows", "one finger on each; move the finger on the smaller number"),
 ("Common values", "equal: count and move both; otherwise move the smaller"),
 ("Merge two sorted rows", "copy the smaller front number, then copy what is left"),
 ("Rows that go down", "flip every `<` and `>`"),
 ("Totals of positive numbers", "a sorted row - every loop above works on it"),
 ("A piece from the start and one from the end", "`x` goes up, `y` only comes down; keep `x + y <= n`"),
 ("Agree from the front / back", "`s[f] == t[f]` / `s[n - 1 - b] == t[m - 1 - b]`"),
]

PITFALLS = [
 ("Two pointers on unsorted data.",
  "From both ends only works on a sorted row. Sort first - but only if the original places do "
  "not matter."),
 ("Pairing a number with itself.",
  "`while (i <= j)` lets `i == j`, and `a[i] + a[i]` is counted as a pair. Use `while (i < j)`."),
 ("Forgetting what is left after a merge.",
  "The main loop stops when one row runs out. Without the two extra loops, the end of the other "
  "row is lost."),
 ("Totals in `int`.",
  "`10^5` numbers up to `10^9` add up to `10^14`. Keep totals in `long long`."),
 ("Off by one from the back.",
  "The last letter is `s[n - 1]`, not `s[n]`. From the back, compare `s[n - 1 - b]`, and stop "
  "before `b` reaches the length."),
]

COMPLEXITY = [
 ["Pair with sum `s`, sorted row", "O(n), plus O(n log n) to sort"],
 ["Two sorted rows: common values or merge", "O(n + m)"],
 ["Rows of totals: build and walk", "O(n)"],
 ["Agree from the front and the back", "O(n)"],
 ["Every pair instead", "O(n^2)"],
]

EXERCISE = {
    "title": "A pair with sum s",
    "call": "hasPairSum",
    "text": [
        "`a` is sorted from small to large. Return `true` if the numbers in two different places add "
        "up to `s`. Put one finger at each end and move them towards each other (section 1).",
    ],
    "code": r"""bool hasPairSum(vector<int> a, int s) {
    int i = 0;
    int j = a.size() - 1;
    // your code here

    return false;
}""",
    "tests": [
        (["{1, 2, 4, 7, 11}", "9"], "true"),
        (["{1, 2, 4, 7, 11}", "10"], "false"),
        (["{5}", "10"], "false"),
        (["{3, 3}", "6"], "true"),
        (["{-3, 0, 2, 5}", "-1"], "true"),
        (["{1, 2, 3}", "100"], "false"),
    ],
    "hint": "`while (i < j)`: if `a[i] + a[j] == s` you are done. If the sum is too small, `i++`; if "
            "it is too big, `j--`.",
    "solution": r"""bool hasPairSum(vector<int> a, int s) {
    int i = 0;
    int j = a.size() - 1;
    while (i < j) {
        int sum = a[i] + a[j];
        if (sum == s) {
            return true;
        }
        if (sum < s) {
            i++;
        } else {
            j--;
        }
    }
    return false;
}""",
}
