# -*- coding: utf-8 -*-
"""Lesson 32 - Range questions. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "32_Fenwick_Segment_Trees"
LEGACY_DONE_KEY = "cpp_done_38_Fenwick_Segment_Trees"
BRAND = "Lesson 32 · Range questions"
FOOTER = ("Lesson 32 · C++17 sparse tables and Fenwick trees. Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Range questions - sparse tables and the Fenwick tree"
SUBTITLE = ("Lesson 32 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("why", "1. When prefix sums are not enough", [
 ("p", "Prefix sums (lesson 13) answer \"the sum of `a[l..r]`\" in one step. They have two "
       "weak spots:"),
 ("list", ["**Minimum and maximum.** A sum can be taken apart by subtraction; a minimum cannot. "
           "Knowing the smallest value up to `r` and up to `l - 1` does not tell you the smallest "
           "in `l..r`.",
           "**Changes.** If `a[i]` changes, every `p[j]` with `j >= i` changes too - up to `n` "
           "updates for one change."]),
 ("p", "This lesson gives one tool for each weak spot: the **sparse table** for the smallest (or "
       "largest) value in a range that never changes, and the **Fenwick tree** for sums that keep "
       "changing."),
]),

# ---------------------------------------------------------------- 2
("sparse", "2. The smallest in a range: the sparse table", [
 ("p", "Store the minimum of every piece whose length is a power of two: `mn[k][i]` is the "
       "smallest of `a[i .. i + 2^k - 1]`. A piece of length `2^k` is two pieces of length "
       "`2^(k-1)`, so the table fills itself:"),
 ("code", """const int N = 1000005, K = 20;     // 2^20 > 10^6
int mn[K][N], lg[N];

for (int i = 0; i < n; i++) mn[0][i] = a[i];
for (int k = 1; (1 << k) <= n; k++)
    for (int i = 0; i + (1 << k) <= n; i++)
        mn[k][i] = min(mn[k - 1][i], mn[k - 1][i + (1 << (k - 1))]);

lg[1] = 0;                          // lg[x] = the largest k with 2^k <= x
for (int x = 2; x <= n; x++) lg[x] = lg[x / 2] + 1;"""),
 ("p", "Any range `l..r` is covered by **two** power-of-two pieces that overlap - one starting at "
       "`l`, one ending at `r`. The overlap does not matter for a minimum:"),
 ("code", """int range_min(int l, int r) {
    int k = lg[r - l + 1];
    return min(mn[k][l], mn[k][r - (1 << k) + 1]);
}"""),
 ("fig", "cells", {"cells": [5, 2, 8, 6, 3, 7, 9, 4], "idx": 0, "hi": {"b": [1, 2], "y": [3, 4], "a": [5, 6]},
                   "spans": [[1, 4, "mn[2][1]: places 1-4", "b", "above"], [3, 6, "mn[2][3]: places 3-6", "a"]]},
  "The range 1 to 6 has length 6, so `k = 2` and each piece has length 4. One piece starts at 1, the other "
  "ends at 6. They overlap (yellow), which does not change a minimum."),
 ("p", "The same table with `max` answers \"the tallest house between `l` and `r`\". Building "
       "costs `n log n`; every question after that is one step."),
]),

# ---------------------------------------------------------------- 3
("brackets", "3. Brackets: the balance and its lowest point", [
 ("p", "Give `(` the value `+1` and `)` the value `-1`. The prefix sums `b[i]` are the "
       "**balance** after `i` characters (lesson 20 checked brackets with a stack; this is the "
       "same idea with numbers)."),
 ("p", "The piece `s[l..r]` (counting from 1) is a correct bracket sequence exactly when:"),
 ("list", ["it ends where it started: `b[r] == b[l - 1]`;",
           "it never goes below its start: the smallest `b[i]` for `i` in `l..r` is at least "
           "`b[l - 1]`."]),
 ("p", "The first test is prefix sums; the second is a range minimum - section 2. Each question "
       "is then answered in one step."),
 ("fig", "line", {"series": [{"pts": [0, 1, 2, 1, 2, 3, 2, 1, 0, 1, 0], "k": "b", "hi": {"a": [3, 7]}}],
                  "x": ["", "(", "(", ")", "(", "(", ")", ")", ")", "(", ")"], "dx": 30, "h": 90,
                  "marks": [[3, "l - 1"], [7, "r"]]},
  "The balance of `(()(()))()`. The piece from place 4 to place 7, `(())`, starts and ends at height 1 "
  "and never goes below it, so it is a correct bracket sequence."),
]),

# ---------------------------------------------------------------- 4
("fenwick", "4. Sums that change: the Fenwick tree", [
 ("p", "A **Fenwick tree** (or binary indexed tree) stores partial sums so that both \"add `v` to "
       "`a[i]`\" and \"the sum of `a[1..i]`\" take about `log n` steps. Learn it as a recipe - "
       "it is short:"),
 ("code", """long long t[100005];               // indices 1..n
int n;

void add(int i, long long v) {     // a[i] += v
    for (; i <= n; i += i & -i) t[i] += v;
}

long long sum(int i) {             // a[1] + ... + a[i]
    long long s = 0;
    for (; i > 0; i -= i & -i) s += t[i];
    return s;
}

// the sum of a[l..r]: sum(r) - sum(l - 1)"""),
 ("p", "`i & -i` is the lowest set bit of `i` (lesson 31). Box `t[i]` holds the sum of the last "
       "`i & -i` values up to `i`: `t[6]` holds `a[5] + a[6]`, `t[8]` holds `a[1..8]`. Adding "
       "walks up through every box that contains `a[i]`; summing walks down through boxes that "
       "together cover `1..i`."),
 ("fig", "cells", {"label": "a", "cells": [""] * 8, "idx": 1, "k": "d", "ch": 26,
                   "spans": [[0, 0, "t[1]", "d"], [2, 2, "t[3]", "d"], [4, 4, "t[5]", "d"], [6, 6, "t[7]", "d"],
                             [0, 1, "t[2]", "d", "below", 1], [4, 5, "t[6]", "a", "below", 1],
                             [0, 3, "t[4]", "b", "below", 2], [0, 7, "t[8]", "d", "below", 3]]},
  "Which places each box `t[i]` adds up. `sum(6)` needs only two boxes: `t[6]` (places 5-6, orange) and "
  "`t[4]` (places 1-4, blue)."),
]),

# ---------------------------------------------------------------- 5
("inv", "5. How many bigger ones came before?", [
 ("p", "An **inversion** is a pair `i < j` with `a[i] > a[j]` - two items in the wrong order. "
       "Count them with a Fenwick tree over the **values**: walk from left to right; before adding "
       "`a[j]`, ask how many values already seen are bigger than it."),
 ("code", """// values are 1..n (a permutation, or ranks after sorting)
long long inv = 0;
for (int j = 0; j < n; j++) {
    inv += j - sum(a[j]);          // seen so far minus those <= a[j]
    add(a[j], 1);                  // a[j] is now seen
}"""),
 ("p", "If the values are large, replace each by its **rank**: sort a copy, and the rank of `x` "
       "is its place in the sorted copy (found with `lower_bound`, lesson 09), plus 1."),
 ("table", ["Question", "Changes?", "Tool"], [
   ["range sum", "no", "prefix sums"],
   ["range minimum / maximum", "no", "sparse table"],
   ["range sum", "yes", "Fenwick tree"],
   ["range minimum with changes", "yes", "a segment tree - a later step"],
 ]),
]),

]

CHEATSHEET = [
 ("Prefix sums fail when", "you need a minimum, or values change"),
 ("Sparse table", "`mn[k][i] = min(mn[k-1][i], mn[k-1][i + 2^(k-1)])`"),
 ("`lg[x]`", "`lg[1] = 0; lg[x] = lg[x / 2] + 1`"),
 ("Range minimum", "`k = lg[len]`, `min(mn[k][l], mn[k][r - 2^k + 1])`"),
 ("Correct bracket piece", "`b[r] == b[l-1]` and `min b[l..r] >= b[l-1]`"),
 ("Fenwick add", "`for (; i <= n; i += i & -i) t[i] += v;`"),
 ("Fenwick prefix sum", "`for (; i > 0; i -= i & -i) s += t[i];`"),
 ("Range sum with changes", "`sum(r) - sum(l - 1)`"),
 ("Inversions", "left to right: `inv += seen - sum(a[j])`, then `add(a[j], 1)`"),
 ("Large values", "replace by ranks: sort a copy, `lower_bound`"),
]

PITFALLS = [
 ("Fenwick from index 0.",
  "`0 & -0` is 0, so `add(0, v)` never stops. Count from 1."),
 ("A sparse table too big.",
  "`20 * 10^6` `int`s is 80 MB. Check the memory limit; use `K` just big enough."),
 ("`1 << k` with the wrong `k`.",
  "The two pieces must each be at most the range length. Use `k = lg[r - l + 1]`."),
 ("Overflow in counts.",
  "There can be `n * (n - 1) / 2` inversions. Use `long long`."),
 ("Changing a value in a sparse table.",
  "It is built once. If values change, it needs a different tool."),
]

COMPLEXITY = [
 ["Sparse table: build / one question", "O(n log n) / O(1)"],
 ["Fenwick: one `add` / one `sum`", "O(log n)"],
 ["Range sum with a Fenwick tree", "O(log n)"],
 ["Counting inversions", "O(n log n)"],
 ["Prefix sums rebuilt after every change", "O(n) per change - too slow"],
]

EXERCISE = {
    "title": "How many bigger ones came before?",
    "call": "inversions",
    "text": [
        "`a` holds the numbers 1 to `n` in some order. For every place, count the numbers **before** "
        "it that are **bigger**, and return the total (section 5).",
        "The Fenwick tree is ready: `add(x, 1)` records that you have met `x`, and `sum(x)` says how "
        "many of the numbers met so far are at most `x`.",
    ],
    "code": r"""int t[100005];
int n;

void add(int i, int v) {
    for (; i <= n; i += i & -i) {
        t[i] += v;
    }
}

int sum(int i) {
    int s = 0;
    for (; i > 0; i -= i & -i) {
        s += t[i];
    }
    return s;
}

long long inversions(vector<int> a) {
    n = a.size();
    for (int i = 0; i <= n; i++) {
        t[i] = 0;
    }
    long long total = 0;
    // your code here

    return total;
}""",
    "tests": [
        (["{3, 1, 2}"], "2"),
        (["{1, 2, 3}"], "0"),
        (["{3, 2, 1}"], "3"),
        (["{2, 4, 1, 3, 5}"], "3"),
        (["{1}"], "0"),
        (["{5, 4, 3, 2, 1}"], "10"),
    ],
    "hint": "Walk `j` from 0. Before place `j` you have met `j` numbers, and `sum(a[j])` of them are "
            "not bigger, so `total += j - sum(a[j]);`. Then `add(a[j], 1);`.",
    "solution": r"""int t[100005];
int n;

void add(int i, int v) {
    for (; i <= n; i += i & -i) {
        t[i] += v;
    }
}

int sum(int i) {
    int s = 0;
    for (; i > 0; i -= i & -i) {
        s += t[i];
    }
    return s;
}

long long inversions(vector<int> a) {
    n = a.size();
    for (int i = 0; i <= n; i++) {
        t[i] = 0;
    }
    long long total = 0;
    for (int j = 0; j < n; j++) {
        total += j - sum(a[j]);
        add(a[j], 1);
    }
    return total;
}""",
}
