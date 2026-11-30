# -*- coding: utf-8 -*-
"""Lesson 44 - Dynamic programming II. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "44_DP_II"
LEGACY_DONE_KEY = "cpp_done_31_DP_II"
BRAND = "Lesson 44 · Dynamic programming II"
FOOTER = ("Lesson 44 · C++17 dynamic programming in two dimensions. Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Dynamic programming II - tables with two indices"
SUBTITLE = ("Lesson 44 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("paths", "1. Counting paths in a grid", [
 ("p", "A robot walks from the top-left cell of a grid to the bottom-right, only right or down. "
       "How many paths are there? A cell is entered either from above or from the left:"),
 ("code", """// dp[i][j] = number of paths from (1, 1) to (i, j); '#' cells are blocked
long long dp[105][105];
dp[1][1] = 1;
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++) {
        if (g[i][j] == '#') { dp[i][j] = 0; continue; }
        if (i == 1 && j == 1) continue;
        dp[i][j] = dp[i - 1][j] + dp[i][j - 1];   // row 0 and column 0 are 0
    }"""),
 ("fig", "grid", {"cells": [[1, 1, 1, 1, 1], [1, "#", 1, 2, 3], [1, 1, 2, 4, 7], [1, 2, 4, 8, 15]], "cw": 34,
                  "fill": {"#": "w"}, "hi": {"a": [(3, 4)], "b": [(2, 4), (3, 3)]},
                  "arrows": [[2, 4, 3, 4, "b"], [3, 3, 3, 4, "b"]]},
  "Each cell holds the number of paths that reach it: the cell above plus the cell to the left. The "
  "blocked cell has none. `7 + 8 = 15` paths reach the corner."),
 ("p", "The recipe from lesson 43 is the same; only `dp` now has two indices. Row by row, left "
       "to right, the cell above and the cell to the left are always ready."),
]),

# ---------------------------------------------------------------- 2
("best", "2. The best path in a grid", [
 ("p", "Now each cell holds a value and we want the path with the **largest** sum. Change `+` "
       "of counts into `max` of sums:"),
 ("code", """// moving right or down: dp[i][j] = a[i][j] + max(dp[i - 1][j], dp[i][j - 1])"""),
 ("p", "The moves decide which cells a value comes from - and so the order of filling. If the "
       "robot goes from the left column to the right one and may step to the row above, the same "
       "row or the row below, fill **column by column**:"),
 ("code", """// dp[i][j] = best sum of a path from column 1 to the cell (i, j)
const long long NEG = -1000000000000000000LL;
for (int i = 0; i <= n + 1; i++)
    for (int j = 0; j <= m; j++) dp[i][j] = NEG;     // outside the grid: impossible
for (int i = 1; i <= n; i++) dp[i][1] = a[i][1];
for (int j = 2; j <= m; j++)
    for (int i = 1; i <= n; i++)
        dp[i][j] = a[i][j] + max(dp[i - 1][j - 1], max(dp[i][j - 1], dp[i + 1][j - 1]));
// the answer: the largest dp[i][m]"""),
 ("p", "The border rows `0` and `n + 1` hold a hugely negative value, so a path never comes "
       "from outside the grid."),
]),

# ---------------------------------------------------------------- 3
("steps", "3. Steps and places", [
 ("p", "How many walks of exactly `k` steps (up, down, left, right) start at `(1, 1)` and end at "
       "`(i, j)`? The place alone is not enough to describe the situation - the number of steps "
       "taken matters too. So the table gets that as an index: `dp[t][i][j]`."),
 ("code", """int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
long long dp[21][25][25];          // steps up to 20, grid up to 23 x 23 with a border

dp[0][1][1] = 1;
for (int t = 1; t <= k; t++)
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            for (int d = 0; d < 4; d++)
                dp[t][i][j] += dp[t - 1][i + dr[d]][j + dc[d]];   // border cells stay 0"""),
 ("p", "Step `t` only reads step `t - 1`. When memory is tight, keep just two layers and swap "
       "them - the answer is the same."),
]),

# ---------------------------------------------------------------- 4
("lcs", "4. Two strings", [
 ("p", "The longest **common subsequence** of two strings: the longest word you get from both by "
       "crossing out letters. `dp[i][j]` is the answer for the first `i` letters of `s` and the "
       "first `j` letters of `t`:"),
 ("code", """int dp[1005][1005];
int n = s.size(), m = t.size();
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++) {
        if (s[i - 1] == t[j - 1]) dp[i][j] = dp[i - 1][j - 1] + 1;   // both last letters kept
        else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);              // drop one of them
    }
// "ABCBDAB" and "BDCABA": dp[n][m] = 4 (for example "BCBA")"""),
 ("fig", "grid", {"cells": [["", "", "a", "c", "b"], ["", 0, 0, 0, 0], ["a", 0, 1, 1, 1], ["b", 0, 1, 1, 2],
                            ["c", 0, 1, 2, 2]], "cw": 32,
                  "hi": {"d": [(0, c) for c in range(5)] + [(r, 0) for r in range(1, 5)],
                         "g": [(2, 2), (3, 4), (4, 3)], "a": [(4, 4)]}},
  "`dp[i][j]` for `s = abc` (down) and `t = acb` (across). Where the letters are equal (green), take the "
  "cell up-left plus 1; elsewhere the larger of the cell above and the cell to the left. The answer is 2."),
 ("p", "Many two-sequence questions use the same table with a different rule: how many ways to "
       "find a word as a subsequence of a text (add instead of `max`), or how close two words "
       "are."),
]),

# ---------------------------------------------------------------- 5
("subset", "5. Which sums can be made", [
 ("p", "Items with weights `w[0..n-1]`, each used **at most once**. Which totals can be made? "
       "The real table is `can[i][x]`: \"with the first `i` items, can the total be `x`?\". Item "
       "`i` is either left out, or put in on top of `x - w[i]`."),
 ("p", "Row `i` only reads row `i - 1`, so one row is enough - if `x` goes **downwards**:"),
 ("code", """bool can[100001];
can[0] = true;                      // the empty choice
for (int i = 0; i < n; i++)
    for (int x = S; x >= w[i]; x--)
        if (can[x - w[i]]) can[x] = true;"""),
 ("fig", "cells", {"cw": 28, "ch": 28, "rgap": 6, "rows": [
     {"label": "start", "cells": list(range(11)), "hi": {"g": [0], "d": list(range(1, 11))}},
     {"label": "+ item 2", "cells": list(range(11)), "hi": {"g": [0, 2], "d": [1, 3, 4, 5, 6, 7, 8, 9, 10]}},
     {"label": "+ item 3", "cells": list(range(11)), "hi": {"g": [0, 2, 3, 5], "d": [1, 4, 6, 7, 8, 9, 10]}},
     {"label": "+ item 5", "cells": list(range(11)),
      "hi": {"g": [0, 2, 3, 5, 7, 8, 10], "d": [1, 4, 6, 9]}}]},
  "Totals that can be made (green) from the weights 2, 3 and 5, each used at most once, after each item."),
 ("p", "Going down, `can[x - w[i]]` is still the value from **before** item `i`, so the item is "
       "used once. Going up would let it be used again and again - which is the coin problem of "
       "lesson 43."),
 ("p", "Two classic uses: split the items into two groups as equal as possible (the reachable "
       "sum closest to half), and \"can a load of exactly `T` be made?\"."),
]),

]

CHEATSHEET = [
 ("Paths right / down", "`dp[i][j] = dp[i-1][j] + dp[i][j-1]`, blocked cells 0"),
 ("Best path right / down", "`a[i][j] + max(dp[i-1][j], dp[i][j-1])`"),
 ("Moves from the left column", "fill column by column; border rows hugely negative"),
 ("Fill order", "the cells on the right-hand side must be ready"),
 ("Walks of `k` steps", "`dp[t][i][j]` from `dp[t-1][neighbours]`"),
 ("Memory", "if layer `t` only reads `t - 1`, keep two layers"),
 ("Longest common subsequence", "equal letters: `dp[i-1][j-1] + 1`, else `max(dp[i-1][j], dp[i][j-1])`"),
 ("Prefixes", "`dp[i][j]` uses `s[i - 1]` and `t[j - 1]`"),
 ("Which sums, each item once", "items outside, `x` going **down**, `can[x] |= can[x - w]`"),
 ("Closest to half", "the largest reachable `x <= total / 2`"),
]

PITFALLS = [
 ("Reading outside the grid.",
  "`dp[i - 1][j]` with `i = 0` is out of range. Start at 1 and keep a border of zeros (or of "
  "hugely negative values for `max`)."),
 ("The wrong fill order.",
  "If moves go up and down between columns, filling row by row reads cells that are not ready. "
  "Fill along the direction of the moves."),
 ("Off by one with strings.",
  "`dp[i][j]` is about the first `i` letters, and the `i`-th letter is `s[i - 1]`."),
 ("Subset sums going up.",
  "With `x` going up, an item can be used many times. For \"at most once\", go down."),
 ("A table too big for memory.",
  "`long long dp[5000][5000]` is 200 MB. Keep only the rows you need."),
]

COMPLEXITY = [
 ["Grid of `n x m`", "O(n * m)"],
 ["Walks of `k` steps on an `n x m` grid", "O(k * n * m)"],
 ["Longest common subsequence", "O(n * m) time, O(n * m) memory (or two rows)"],
 ["Which sums, `n` items, totals up to `S`", "O(n * S) time, O(S) memory"],
 ["Memory with two layers / rows", "O(one layer)"],
]

EXERCISE = {
    "title": "Paths through a grid",
    "call": "countPaths",
    "text": [
        "`g` is a grid of free cells `'.'` and blocked cells `'#'`. A robot starts in the top-left "
        "cell and moves only right or down, never into a blocked cell. Return in how many ways it can "
        "reach the bottom-right cell (section 1).",
    ],
    "code": r"""long long countPaths(vector<string> g) {
    int n = g.size();
    int m = g[0].size();
    vector<vector<long long>> dp(n, vector<long long>(m, 0));
    // your code here

    return dp[n - 1][m - 1];
}""",
    "tests": [
        (['{"..", ".."}'], "2"),
        (['{"...", "...", "..."}'], "6"),
        (['{".#", ".."}'], "1"),
        (['{".#", "#."}'], "0"),
        (['{"....", ".#..", "...."}'], "4"),
        (['{"#."}'], "0"),
    ],
    "hint": "`dp[i][j]` is the number of ways to reach `(i, j)`. A blocked cell stays 0. The start "
            "gets 1 if it is free; every other free cell adds the cell above (when `i > 0`) and the "
            "cell to the left (when `j > 0`).",
    "solution": r"""long long countPaths(vector<string> g) {
    int n = g.size();
    int m = g[0].size();
    vector<vector<long long>> dp(n, vector<long long>(m, 0));
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (g[i][j] == '#') {
                continue;
            }
            if (i == 0 && j == 0) {
                dp[i][j] = 1;
            }
            if (i > 0) {
                dp[i][j] += dp[i - 1][j];
            }
            if (j > 0) {
                dp[i][j] += dp[i][j - 1];
            }
        }
    }
    return dp[n - 1][m - 1];
}""",
}
