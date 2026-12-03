# -*- coding: utf-8 -*-
"""Lesson 27 - Backtracking. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "27_Backtracking"
LEGACY_DONE_KEY = ["cpp_done_30_Backtracking", "cpp_done_28_Backtracking"]
BRAND = "Lesson 27 · Backtracking"
FOOTER = ("Lesson 27 · C++17 backtracking. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Backtracking - choose, try, undo"
SUBTITLE = ("Lesson 27 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("skeleton", "1. Choose, try, undo", [
 ("p", "Lesson 18 built every order of `1..n` with the pattern **choose, try, undo**. Every "
       "backtracking program has the same skeleton:"),
 ("code", """void go(int k) {                     // k = how many choices are made
    if (k == n) {                        // a complete answer
        // check it, count it or print it
        return;
    }
    for (int x = 0; x < options; x++) {
        if (!allowed(k, x)) continue;    // breaks a rule: skip it
        choose(k, x);                    // choose
        go(k + 1);                       // try everything after it
        undo(k, x);                      // undo
    }
}"""),
 ("p", "`allowed`, `choose` and `undo` stand for the few lines each problem needs - the "
       "sections below fill them in."),
 ("p", "Think of it as walking a tree of choices. Each call is a node; each option is a branch. "
       "**Undo** brings you back to the node exactly as it was, so the next branch starts clean."),
]),

# ---------------------------------------------------------------- 2
("subset", "2. Take it or leave it", [
 ("p", "With two options per item - take or leave - the tree holds every **subset**: `2^n` of "
       "them. Fine for `n` up to about 20 (lesson 11). Every group of numbers with sum `s`:"),
 ("code", """int n, s, a[20];
vector<int> cur;

void go(int i, int sum) {
    if (i == n) {
        if (sum == s) {
            for (int x : cur) cout << x << ' ';
            cout << '\\n';
        }
        return;
    }
    cur.push_back(a[i]);             // take a[i]
    go(i + 1, sum + a[i]);
    cur.pop_back();                  // undo
    go(i + 1, sum);                  // leave a[i]
}"""),
 ("fig", "tree", {"tree": "0[1[3[6,3],1[4,1]],0[2[5,2],0[3,0]]]", "sx": 0.75, "sy": 0.9,
                  "hi": {"g": ["3#2", "3#3"], "d": ["0"]},
                  "elab": {"0-1": "take 1", "0-0#2": "leave 1"}},
  "`a = {1, 2, 3}` and `s = 3`. Each level decides one number: left takes it, right leaves it. A circle "
  "shows the sum so far; two leaves reach 3 (green): {1, 2} and {3}."),
 ("p", "Different subsets can give the **same** result - the same string after removing "
       "different characters, say. Put the results in a `set<string>` (lesson 08) and its "
       "`size()` counts the different ones."),
]),

# ---------------------------------------------------------------- 3
("grow", "3. Grow an answer piece by piece", [
 ("p", "Often an answer is built from the left, and a **beginning** that is already wrong can "
       "never become right. Then check every beginning and stop at once when it fails."),
 ("p", "Numbers where every beginning is prime - like `2399`: `2`, `23`, `239`, `2399` are all "
       "prime. Start from the one-digit primes and add a digit only while the number stays prime:"),
 ("code", """void grow(long long x) {             // x is prime, and so is every beginning of it
    cout << x << '\\n';
    for (int d = 1; d <= 9; d += 2) {      // an even last digit is never prime
        long long y = x * 10 + d;
        if (is_prime(y)) grow(y);          // only good beginnings go deeper
    }
}

// in main: grow(2); grow(3); grow(5); grow(7);"""),
 ("p", "Without the check, the tree would hold all numbers up to the length you want. With it, "
       "only a few dozen branches survive at each level."),
]),

# ---------------------------------------------------------------- 4
("board", "4. Placing pieces on a board", [
 ("p", "Place `n` queens on an `n x n` board so that no two attack each other. Put one queen in "
       "each row; the choice is its column. Three arrays remember which columns and diagonals "
       "are taken, so the check is instant:"),
 ("code", """int n, cnt = 0;
bool col[20], d1[40], d2[40];      // d1: r + c is the same, d2: r - c + n is the same

void place(int r) {
    if (r == n) { cnt++; return; }
    for (int c = 0; c < n; c++) {
        if (col[c] || d1[r + c] || d2[r - c + n]) continue;
        col[c] = d1[r + c] = d2[r - c + n] = true;      // choose
        place(r + 1);
        col[c] = d1[r + c] = d2[r - c + n] = false;     // undo
    }
}"""),
 ("fig", "grid", {"cells": [[""] * 4 for _ in range(4)], "rh": 0, "chh": 0, "cw": 36,
                  "lab": {(0, 1): "Q", (1, 3): "Q", (2, 0): "Q", (3, 2): "Q"},
                  "hi": {"a": [(0, 1), (1, 3), (2, 0), (3, 2)],
                         "d": [(r, c) for r in range(4) for c in range(4) if (r + c) % 2 == 1
                               and (r, c) not in ((0, 1), (1, 3), (2, 0), (3, 2))]}},
  "4 queens: one in each row, and no two share a column or a diagonal."),
 ("p", "On every square of a diagonal going down to the right, `r - c` is the same; on every "
       "square of the other diagonal, `r + c` is the same. Adding `n` keeps the index positive."),
 ("p", "The same mark, recurse, unmark pattern walks a knight or a word across a board: mark the "
       "square as used before going on, and free it when you come back."),
]),

# ---------------------------------------------------------------- 5
("prune", "5. Stop early when you cannot win", [
 ("p", "When you look for the **best** answer, a branch whose cost is already no better than "
       "the best answer found so far can be dropped:"),
 ("code", """int n, best = 1000000000;
int x[10], y[10];                    // points to visit, starting from point 0
bool used[10];

void tour(int last, int k, int cost) {
    if (cost >= best) return;        // cannot beat the best: stop here
    if (k == n) { best = cost; return; }
    for (int i = 1; i <= n; i++) {
        if (used[i]) continue;
        used[i] = true;
        tour(i, k + 1, cost + abs(x[i] - x[last]) + abs(y[i] - y[last]));
        used[i] = false;
    }
}
// tour(0, 0, 0) visits points 1..n in every order"""),
 ("p", "With up to 9 points there are `9! = 362 880` orders - few enough even without pruning. "
       "`next_permutation` from lesson 09 gives the same orders without recursion."),
]),

# ---------------------------------------------------------------- 6
("count", "6. Count instead of listing", [
 ("p", "If you only need **how many** answers there are, do not print them - count them in the "
       "base case. And if you know how many answers a whole branch holds, skip it with one "
       "addition instead of walking it."),
 ("p", "Example: the `k`-th order (from 0) of the letters `a`, `b`, `c`, `d`. Each first letter "
       "starts `3! = 6` orders, so the first letter is number `k / 6`; continue with `k % 6` and "
       "the remaining 3 letters, `2!` orders each."),
 ("code", """string letters = "abcd", r = "";
long long f[20];                     // f[i] = i!
f[0] = 1;
for (int i = 1; i < 20; i++) f[i] = f[i - 1] * i;

for (int left = letters.size(); left > 0; left--) {
    int i = k / f[left - 1];
    r += letters[i];
    letters.erase(i, 1);             // this letter is used
    k %= f[left - 1];
}
// k = 9 -> "bcda\""""),
]),

]

CHEATSHEET = [
 ("Skeleton", "base case; for each option: skip if bad, choose, `go(k + 1)`, undo"),
 ("Every subset", "take: `go(i + 1, ...)`; leave: `go(i + 1, ...)`"),
 ("Different results only", "collect them in a `set`, then `size()`"),
 ("Build from the left", "go deeper only while the beginning is still good"),
 ("Queens", "`col[c]`, `d1[r + c]`, `d2[r - c + n]`"),
 ("Walking a board", "mark the square, recurse, unmark it"),
 ("Looking for the best", "`if (cost >= best) return;`"),
 ("Every order of up to about 10", "backtracking with `used[]`, or `next_permutation`"),
 ("Only how many", "count in the base case; skip whole branches you can count"),
 ("Size check", "`2^n` subsets, `n!` orders - count them first"),
]

PITFALLS = [
 ("Forgetting to undo.",
  "A `used[x] = true` or a `push_back` with no matching undo leaks into every later branch."),
 ("Undoing in the wrong place.",
  "The undo must come right after the recursive call, before the next option is tried."),
 ("Checking only at the end.",
  "Building all `2^n` or `n!` answers and testing them at the end is often too slow. Check each "
  "beginning and stop early."),
 ("Pruning with `>` instead of `>=`.",
  "With `>`, branches as good as the best are still explored. Use `>=` when equal is no better."),
 ("Diagonal index out of range.",
  "`r - c` can be negative. Shift it by `n`, and make the array `2 * n` long."),
]

COMPLEXITY = [
 ["Every subset of `n`", "O(2^n) - up to about `n = 20`"],
 ["Every order of `n`", "O(n!) - up to about `n = 10`"],
 ["With early stops", "far fewer in practice; the worst case is the same"],
 ["One check with marking arrays", "O(1)"],
 ["The `k`-th order by counting", "O(n^2) - no listing at all"],
]

EXERCISE = {
    "title": "Queens on a board",
    "call": "queens",
    "text": [
        "Return in how many ways `n` queens fit on an `n x n` board so that no two attack each other: "
        "no two in the same row, column or diagonal. Place one queen in each row and go back when you "
        "are stuck (section 4).",
        "Only `place` is missing. The arrays remember which columns and diagonals are taken.",
    ],
    "code": r"""int n, ways;
bool col[20], d1[40], d2[40];

void place(int r) {
    // your code here
}

int queens(int size) {
    n = size;
    ways = 0;
    place(0);
    return ways;
}""",
    "tests": [
        (["4"], "2"),
        (["1"], "1"),
        (["2"], "0"),
        (["3"], "0"),
        (["6"], "4"),
        (["8"], "92"),
    ],
    "hint": "If `r == n`, every row has its queen: `ways++` and return. Otherwise try each column `c` "
            "whose `col[c]`, `d1[r + c]` and `d2[r - c + n]` are all free: mark the three, call "
            "`place(r + 1)`, then unmark them.",
    "solution": r"""int n, ways;
bool col[20], d1[40], d2[40];

void place(int r) {
    if (r == n) {
        ways++;
        return;
    }
    for (int c = 0; c < n; c++) {
        if (col[c] || d1[r + c] || d2[r - c + n]) {
            continue;
        }
        col[c] = d1[r + c] = d2[r - c + n] = true;
        place(r + 1);
        col[c] = d1[r + c] = d2[r - c + n] = false;
    }
}

int queens(int size) {
    n = size;
    ways = 0;
    place(0);
    return ways;
}""",
}
