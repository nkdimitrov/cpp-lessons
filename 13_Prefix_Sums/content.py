# -*- coding: utf-8 -*-
"""Lesson 13 - Prefix sums. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "13_Prefix_Sums"
LEGACY_DONE_KEY = "cpp_done_20_Prefix_Sums"
BRAND = "Lesson 13 · Prefix sums"
FOOTER = ("Lesson 13 · C++17 prefix sums. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Prefix sums - the sum of any piece in one step"
SUBTITLE = ("Lesson 13 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("prefix", "1. Sums of pieces, fast", [
 ("p", "Many problems ask for the sum of a piece `a[l] + ... + a[r]`, again and again. Adding it "
       "up each time costs up to `n` steps per question. With a **prefix sum** array, every "
       "question takes one step."),
 ("p", "Number the boxes from 1. `p[i]` is the sum of the first `i` numbers, and `p[0] = 0`:"),
 ("table", ["`i`", "0", "1", "2", "3", "4", "5"], [
   ["`a[i]`", "", "3", "1", "4", "1", "5"],
   ["`p[i]`", "0", "3", "4", "8", "9", "14"],
 ]),
 ("code", """long long p[100005];          // p[0] = 0, because it is global

for (int i = 1; i <= n; i++) p[i] = p[i - 1] + a[i];

// the sum of a[l..r]
long long s = p[r] - p[l - 1];"""),
 ("p", "Why it works: `p[r]` holds everything up to `r`, `p[l - 1]` everything before `l`. Take "
       "one from the other and exactly the piece `l..r` is left. In the table, the sum of places "
       "2 to 4 is `p[4] - p[1] = 9 - 3 = 6`, and indeed `1 + 4 + 1 = 6`."),
 ("fig", "cells", {"rows": [
     {"label": "a", "cells": [3, 1, 4, 1, 5], "idx": 1, "x": 1, "hi": {"a": [1, 2, 3]},
      "spans": [[1, 3, "1 + 4 + 1 = 6"]]},
     {"label": "p", "cells": [0, 3, 4, 8, 9, 14], "idx": 0, "hi": {"b": [1], "a": [4]},
      "note": "p[4] - p[1] = 9 - 3 = 6"}]},
  "The piece from place 2 to place 4 is everything up to place 4 (`p[4] = 9`) minus everything "
  "before place 2 (`p[1] = 3`)."),
 ("note", "Starting at 1 and keeping `p[0] = 0` means `l = 1` needs no special case."),
]),

# ---------------------------------------------------------------- 2
("balance", "2. Where the left equals the right", [
 ("p", "With the total `p[n]` known, the sum to the left of place `i` is `p[i - 1]` and the sum "
       "to the right is `p[n] - p[i]`. One pass finds the balance point:"),
 ("code", """for (int i = 1; i <= n; i++) {
    long long left = p[i - 1];
    long long right = p[n] - p[i];
    if (left == right) {
        cout << i << '\\n';
        break;
    }
}"""),
 ("p", "The same two lines answer \"split the row into two parts with the smallest "
       "difference\": cut after place `i`, compare `p[i]` with `p[n] - p[i]`."),
]),

# ---------------------------------------------------------------- 3
("count", "3. Counting with prefix sums", [
 ("p", "Prefix sums are not only for sums. Put 1 in the places you care about and 0 everywhere "
       "else - then the prefix sum **counts** them. How many `+` signs in `s[l..r]`?"),
 ("code", """string s;
cin >> s;
int n = s.size();
int pc[100005];         // pc[i] = how many + among the first i
pc[0] = 0;
for (int i = 1; i <= n; i++)
    pc[i] = pc[i - 1] + (s[i - 1] == '+' ? 1 : 0);   // s counts from 0

// how many + among places l..r (counting from 1)
int c = pc[r] - pc[l - 1];"""),
 ("p", "The same works for values: count each value in a box (lesson 05), then prefix-sum the "
       "boxes. `c[v]` becomes \"how many values are at most `v`\", and \"how many lie between "
       "`x` and `y`\" is `c[y] - c[x - 1]`."),
]),

# ---------------------------------------------------------------- 4
("diff", "4. Adding to a whole range", [
 ("p", "Now the opposite job: many times, add `v` to every box from `l` to `r`, and only at the "
       "end look at the boxes. Doing each addition box by box is slow. Instead, mark only the two "
       "ends in a **difference array**:"),
 ("code", """long long d[100005];

// add v to a[l..r]
d[l] += v;
d[r + 1] -= v;

// at the end: a prefix sum of d gives the boxes
long long cur = 0;
for (int i = 1; i <= n; i++) {
    cur += d[i];
    a[i] += cur;
}"""),
 ("p", "`+v` at `l` switches the addition on, `-v` after `r` switches it off, and the running "
       "sum carries it across the boxes in between."),
 ("fig", "cells", {"rows": [
     {"label": "d", "cells": [0, "+2", 0, 0, "-2", 0], "idx": 1, "hi": {"g": [1], "r": [4]}},
     {"label": "cur", "cells": [0, 2, 2, 2, 0, 0], "idx": 1, "hi": {"a": [1, 2, 3]}}]},
  "Adding 2 to places 2 to 4: `+2` at place 2 switches it on, `-2` at place 5 switches it off. "
  "The running sum `cur` carries the 2 across the boxes in between."),
 ("p", "With `v = 1` this counts **coverage**: after marking every segment, `cur` at place `i` "
       "says how many segments cover it."),
 ("note", "`d[r + 1]` may be `d[n + 1]`: make the array one box longer than you think."),
]),

# ---------------------------------------------------------------- 5
("rect", "5. Rectangles: prefix sums in two dimensions", [
 ("p", "In a table, `P[i][j]` is the sum of the rectangle from the corner `(1, 1)` to `(i, j)`. "
       "It is built from its neighbours: add the one above and the one to the left - the part "
       "they share is now counted twice, so take it away once:"),
 ("code", """long long P[1005][1005];

for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++)
        P[i][j] = a[i][j] + P[i - 1][j] + P[i][j - 1] - P[i - 1][j - 1];"""),
 ("p", "The sum of any rectangle with corners `(r1, c1)` and `(r2, c2)` then takes four lookups:"),
 ("code", """long long s = P[r2][c2] - P[r1 - 1][c2] - P[r2][c1 - 1] + P[r1 - 1][c1 - 1];"""),
 ("fig", "grid", {"cells": ["yybbbb", "yybbbb", "bbgggg", "bbgggg", "bbgggg"], "text": False, "cw": 30,
                  "fill": {"y": "y", "b": "b", "g": "g"}, "rh": 1, "chh": 1,
                  "rects": [[0, 0, 4, 5, "a"]]},
  "`P[r2][c2]` is the whole orange frame. Take away the strip above and the strip on the left (blue and "
  "yellow); the yellow corner went twice, so add it back once. The green rectangle is left."),
 ("p", "Two strips were taken away, and the small corner where they overlap was taken away "
       "twice - so it is added back once."),
 ("p", "Mark taken cells with 1 and free cells with 0, and \"is this `u x w` rectangle "
       "completely free?\" becomes \"is its sum 0?\" - one step for each place."),
]),

]

CHEATSHEET = [
 ("Build", "`p[0] = 0; p[i] = p[i - 1] + a[i];` with `a` counted from 1"),
 ("Sum of `a[l..r]`", "`p[r] - p[l - 1]`"),
 ("Left / right of place `i`", "`p[i - 1]` / `p[n] - p[i]`"),
 ("How many with a property in `l..r`", "prefix sum of 1s and 0s, then the same subtraction"),
 ("How many values between `x` and `y`", "count boxes, prefix-sum them, `c[y] - c[x - 1]`"),
 ("Add `v` to `a[l..r]` many times", "`d[l] += v; d[r + 1] -= v;` then one running sum"),
 ("How many segments cover each place", "difference array with `v = 1`"),
 ("2D build", "`P[i][j] = a[i][j] + P[i-1][j] + P[i][j-1] - P[i-1][j-1]`"),
 ("2D rectangle sum", "`P[r2][c2] - P[r1-1][c2] - P[r2][c1-1] + P[r1-1][c1-1]`"),
 ("Is a rectangle empty?", "taken = 1, free = 0, then: is its sum 0?"),
]

PITFALLS = [
 ("Starting at 0 and then reading `p[-1]`.",
  "With `l = 0`, `p[l - 1]` is outside the array. Count from 1 and keep `p[0] = 0`."),
 ("Overflow.",
  "A sum of `10^5` numbers up to `10^9` needs `long long`, even when every single number fits "
  "in `int`."),
 ("`p[r] - p[l]` instead of `p[r] - p[l - 1]`.",
  "That forgets `a[l]`. Check with the piece from 1 to 1: it must give `a[1]`."),
 ("The difference array is one box too short.",
  "`d[r + 1]` with `r = n` writes to `d[n + 1]`. Declare a little more than `n + 1`."),
 ("A wrong sign in the 2D formula.",
  "Two minus signs and one plus. Test it on a 2 x 2 table by hand before you trust it."),
]

COMPLEXITY = [
 ["Building `p`", "O(n)"],
 ["The sum of any piece, after building", "O(1)"],
 ["`q` questions about pieces", "O(n + q) instead of O(n * q)"],
 ["`q` range additions with a difference array", "O(q + n)"],
 ["Building `P` for an `n x m` table / one rectangle sum", "O(n * m) / O(1)"],
]

EXERCISE = {
    "title": "The balance point",
    "call": "balancePoint",
    "text": [
        "Return the first place `i` where the sum of the numbers to the left of `a[i]` equals the sum "
        "of the numbers to its right. `a[i]` itself is on neither side, and an empty side has sum 0. "
        "Return `-1` if there is no such place (section 2).",
    ],
    "code": r"""int balancePoint(vector<int> a) {
    int n = a.size();
    // your code here

    return -1;
}""",
    "tests": [
        (["{1, 7, 3, 6, 5, 6}"], "3"),
        (["{1, 2, 3}"], "-1"),
        (["{2, 1, -1}"], "0"),
        (["{5}"], "0"),
        (["{1, 2, 1}"], "1"),
        (["{0, 0, 0}"], "0"),
    ],
    "hint": "Add up `total` first. Then walk `i` from 0, with `left` = the sum before `i`. The right "
            "side is `total - left - a[i]`. Add `a[i]` to `left` after the check.",
    "solution": r"""int balancePoint(vector<int> a) {
    int n = a.size();
    long long total = 0;
    for (int i = 0; i < n; i++) {
        total += a[i];
    }
    long long left = 0;
    for (int i = 0; i < n; i++) {
        if (left == total - left - a[i]) {
            return i;
        }
        left += a[i];
    }
    return -1;
}""",
}
