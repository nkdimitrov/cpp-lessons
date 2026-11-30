# -*- coding: utf-8 -*-
"""Lesson 15 - Sliding windows. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "15_Sliding_Window"
LEGACY_DONE_KEY = "cpp_done_49_Sliding_Window"
BRAND = "Lesson 15 · Sliding windows"
FOOTER = ("Lesson 15 · C++17 sliding windows. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Sliding windows - a piece of the row that moves along"
SUBTITLE = ("Lesson 15 | Theory, cheat sheet and 5 practice problems "
            "from arena.olimpiici.com (3 from Group D, 2 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("fixed", "1. A window of fixed length", [
 ("p", "A **window** is the piece of the array between a left end `l` and a right end `r`. In "
       "lesson 03 the window had a fixed length `k`: the sum of every `k` boxes in a row."),
 ("p", "Adding up `k` boxes again for every window costs `n * k` steps. When the window moves one "
       "place right, only two boxes change: one comes in on the right, one leaves on the left."),
 ("code", """long long sum = 0;
for (int i = 0; i < k; i++) sum += a[i];   // the first window
long long best = sum;
for (int r = k; r < n; r++) {
    sum += a[r];          // a[r] comes in on the right
    sum -= a[r - k];      // a[r - k] leaves on the left
    best = max(best, sum);
}"""),
 ("p", "Each move costs two steps, not `k`, so all windows together cost O(n)."),
]),

# ---------------------------------------------------------------- 2
("grow", "2. A window that grows and shrinks", [
 ("p", "Now the length changes. The right end moves forward one place at a time, and the left "
       "end catches up when the window breaks a rule. Both ends only move forward - these are "
       "the two fingers of lesson 14."),
 ("p", "All numbers positive: how many pieces have sum exactly `s`?"),
 ("code", """long long sum = 0, cnt = 0;
int l = 0;
for (int r = 0; r < n; r++) {
    sum += a[r];                 // a[r] joins the window
    while (sum > s) {            // too big: drop numbers from the left
        sum -= a[l];
        l++;
    }
    if (sum == s) cnt++;
}"""),
 ("fig", "cells", {"cells": [2, 1, 3, 2, 1, 4], "idx": 0, "hi": {"d": [0], "a": [1, 2, 3]},
                   "ptrs": [[1, "l"], [3, "r", "b"]], "spans": [[1, 3, "sum = 6", "a", "above"]]},
  "`s = 6`. When `r` reached place 3, the sum was `2 + 1 + 3 + 2 = 8`, too big, so `l` moved on and "
  "dropped the 2 (grey). Both fingers only go forward."),
 ("p", "This only works because the numbers are positive: adding makes the sum bigger, "
       "dropping makes it smaller. With negative numbers that is no longer true, and you need "
       "prefix sums (lesson 13) instead."),
]),

# ---------------------------------------------------------------- 3
("repeat", "3. A window with a counting array inside", [
 ("p", "Put a counting array (lesson 05) inside the window. It says how many times each value is "
       "in the window **right now**. The longest piece with no value twice:"),
 ("code", """int cnt[1000001];                // values up to 10^6

int best = 0, l = 0;
for (int r = 0; r < n; r++) {
    cnt[a[r]]++;
    while (cnt[a[r]] > 1) {      // a[r] is now twice: shrink from the left
        cnt[a[l]]--;
        l++;
    }
    best = max(best, r - l + 1);
}"""),
 ("p", "The longest piece with **at most `k` different values**: keep a counter `diff` of the "
       "values whose `cnt` is above 0, and shrink while `diff > k`:"),
 ("code", """int diff = 0, best = 0, l = 0;
for (int r = 0; r < n; r++) {
    if (cnt[a[r]] == 0) diff++;  // a new value joins
    cnt[a[r]]++;
    while (diff > k) {
        cnt[a[l]]--;
        if (cnt[a[l]] == 0) diff--;  // that value has left completely
        l++;
    }
    best = max(best, r - l + 1);
}"""),
 ("p", "For values too big for an array, use a `map<int, int>` (lesson 08) instead of `cnt[]`."),
]),

# ---------------------------------------------------------------- 4
("countall", "4. Counting all good windows", [
 ("p", "If a window is good, every smaller window inside it is good too (no repeats, sum not too "
       "big...). Then for each right end `r`, the good windows ending at `r` are exactly those "
       "starting at `l, l + 1, ..., r` - that is `r - l + 1` of them:"),
 ("code", """long long total = 0;
// ... inside the loop of section 3, after shrinking:
total += r - l + 1;"""),
 ("p", "Another counting trick: write down the **places** of the special items. How many pieces "
       "of a 0/1 string hold exactly `k` zeros? Put the places of the zeros in `z[1..c]`, and add "
       "a pretend zero before the start, `z[0] = -1`, and one after the end, `z[c + 1] = n`. A "
       "piece holding the zeros number `i` to `i + k - 1` may start anywhere after the zero "
       "before them and end anywhere before the zero after them:"),
 ("code", """long long total = 0;
for (int i = 1; i + k - 1 <= c; i++) {
    long long left  = z[i] - z[i - 1];          // places where the piece may start
    long long right = z[i + k] - z[i + k - 1];  // places where the piece may end
    total += left * right;
}"""),
 ("fig", "cells", {"cells": ["1", "0", "1", "1", "0", "1"], "idx": 0, "hi": {"a": [1], "d": [4]},
                   "spans": [[0, 1, "may start: 2 places", "g", "above"], [1, 3, "may end: 3 places", "b"]]},
  "Pieces of `101101` holding only the zero at place 1: they start at place 0 or 1 and end at place 1, 2 "
  "or 3, so there are `2 * 3 = 6` of them."),
 ("p", "Example: `101101` and `k = 1`. The zeros are at places 1 and 4, so `z = -1, 1, 4, 6`. "
       "The first zero gives `2 * 3 = 6` pieces, the second `3 * 2 = 6`: 12 in all. If `k` can "
       "be 0, count the runs of ones instead: a run of `L` ones holds `L * (L + 1) / 2` pieces."),
]),

# ---------------------------------------------------------------- 5
("mistakes", "5. A window that allows k mistakes", [
 ("p", "The longest piece where all numbers are equal, if you may change at most `k` of them. "
       "Fix the value `v` the piece should end up as. Then a window is good while it holds at "
       "most `k` numbers that are not `v` - count those **bad** numbers instead of a sum."),
 ("p", "You do not know `v` in advance, but when the values are small (say 1 to 30) you can try "
       "every one, with a fresh window each time:"),
 ("code", """int best = 0;
for (int v = 1; v <= 30; v++) {      // try every value as the target
    int bad = 0, l = 0;
    for (int r = 0; r < n; r++) {
        if (a[r] != v) bad++;
        while (bad > k) {
            if (a[l] != v) bad--;
            l++;
        }
        best = max(best, r - l + 1);
    }
}"""),
 ("p", "That is 30 windows of O(n) each - still fast for `n` up to `10^6`."),
]),

# ---------------------------------------------------------------- 6
("why", "6. When a window works", [
 ("p", "A window works when shrinking a good window always leaves a good window, and growing a "
       "bad window always leaves a bad window. Then the left end never needs to go back:"),
 ("table", ["Works", "Does not work"], [
   ["positive numbers and a sum limit", "negative numbers - the sum can grow again; use prefix sums"],
   ["\"no repeats\", \"at most `k` different\", \"at most `k` bad\"", "\"exactly `k` different\" directly - count \"at most `k`\" minus \"at most `k - 1`\""],
   ["one block of neighbouring boxes", "a choice of boxes with gaps between them"],
 ]),
]),

]

CHEATSHEET = [
 ("Window of fixed length `k`", "add `a[r]`, subtract `a[r - k]`"),
 ("Window loop", "`for (r = 0; r < n; r++) { add a[r]; while (broken) { remove a[l]; l++; } }`"),
 ("Window length", "`r - l + 1`"),
 ("Sum window", "only with positive numbers"),
 ("No repeats", "`cnt[a[r]]++`, shrink while `cnt[a[r]] > 1`"),
 ("At most `k` different", "`diff` counts values with `cnt > 0`; shrink while `diff > k`"),
 ("Big values in the window", "`map<int, int>` instead of `cnt[]`"),
 ("Count all good windows", "add `r - l + 1` for every `r`"),
 ("Exactly `k` zeros", "places of the zeros; (choices on the left) x (choices on the right)"),
 ("At most `k` mistakes", "count the bad numbers; try every target value"),
 ("Exactly `k` of something", "at most `k` minus at most `k - 1`"),
]

PITFALLS = [
 ("Using a sum window with negative numbers.",
  "The window may need to grow again after shrinking, and the answer is missed. Use prefix sums "
  "instead."),
 ("Forgetting to take the left value out.",
  "When `l` moves, the window loses `a[l]`: subtract it from the sum, or `cnt[a[l]]--`, before "
  "`l++`."),
 ("Dropping the wrong box in a fixed window.",
  "After `a[r]` comes in, the window is `r - k + 1 ... r`, so the box that left is `a[r - k]`, "
  "not `a[r - k + 1]`."),
 ("Counting windows in `int`.",
  "There are up to `n * (n + 1) / 2` windows - about `5 * 10^9` for `n = 10^5`. Use `long long`."),
 ("Resetting the counting array for every left end.",
  "That makes it O(n^2) again. The array follows the window; it is never cleared."),
 ("Not starting again for each target value.",
  "In section 5, `bad` and `l` must go back to 0 for every new `v`. Declare them inside the "
  "`v` loop."),
]

COMPLEXITY = [
 ["Every window of fixed length `k`", "O(n), instead of O(n * k)"],
 ["A growing and shrinking window", "O(n) - each end moves at most `n` times"],
 ["Window with a counting array inside", "O(n)"],
 ["Window with a `map` inside", "O(n log n)"],
 ["One window for each of `V` target values", "O(V * n)"],
 ["Every piece instead", "O(n^2)"],
]

EXERCISE = {
    "title": "The best window",
    "call": "bestWindow",
    "text": [
        "Return the largest sum of `k` neighbouring numbers in `a`; `k` is between 1 and the size of "
        "`a`. Slide a window of length `k`: add the number that comes in and subtract the one that "
        "leaves (section 1).",
    ],
    "code": r"""int bestWindow(vector<int> a, int k) {
    int n = a.size();
    int sum = 0;
    // your code here

    return sum;
}""",
    "tests": [
        (["{1, 3, 2, 6, 1}", "2"], "8"),
        (["{5}", "1"], "5"),
        (["{-1, -2, -3}", "2"], "-3"),
        (["{4, 4, 4, 4}", "4"], "16"),
        (["{2, 9, 1, 1, 8, 2}", "3"], "12"),
    ],
    "hint": "Add up the first `k` numbers and call that `best`. Then for `r` from `k` to `n - 1`: "
            "`sum += a[r] - a[r - k];` and keep the larger of `best` and `sum`. Do not start `best` "
            "at 0: the numbers can be negative.",
    "solution": r"""int bestWindow(vector<int> a, int k) {
    int n = a.size();
    int sum = 0;
    for (int i = 0; i < k; i++) {
        sum += a[i];
    }
    int best = sum;
    for (int r = k; r < n; r++) {
        sum += a[r] - a[r - k];
        best = max(best, sum);
    }
    return best;
}""",
}
