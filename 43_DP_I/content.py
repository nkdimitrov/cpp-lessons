# -*- coding: utf-8 -*-
"""Lesson 43 - Dynamic programming I. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "43_DP_I"
LEGACY_DONE_KEY = "cpp_done_30_DP_I"
BRAND = "Lesson 43 · Dynamic programming I"
FOOTER = ("Lesson 43 · C++17 dynamic programming in one dimension. Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Dynamic programming I - build the answer from smaller answers"
SUBTITLE = ("Lesson 43 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("table", "1. From remembering to a table", [
 ("p", "How many ways are there to climb `n` stairs, one or two steps at a time? The last step "
       "came either from stair `n - 1` or from stair `n - 2`, so:"),
 ("code", """// ways[i] = ways[i - 1] + ways[i - 2]
long long ways[100];
ways[0] = 1;                     // standing at the bottom: one way
ways[1] = 1;
for (int i = 2; i <= n; i++)
    ways[i] = ways[i - 1] + ways[i - 2];
cout << ways[n] << '\\n';         // n = 4: 5 ways"""),
 ("fig", "cells", {"label": "ways", "cells": [1, 1, 2, 3, 5, 8, 13], "idx": 0, "hi": {"a": [5], "b": [3, 4]},
                   "arcs": [[4, 5, "", "b"], [3, 5, "", "b"]], "note": "8 = 5 + 3"},
  "`ways[5] = ways[4] + ways[3] = 5 + 3 = 8`. Each value is built from the two before it, which are "
  "already in the table."),
 ("p", "In lesson 18 the same rule was a recursion that remembered its answers. Here we fill the "
       "array **from the small end**, so every value we need is already there. That is "
       "**dynamic programming**, or **DP**: answer small questions first and build the big "
       "answer out of them."),
]),

# ---------------------------------------------------------------- 2
("recipe", "2. The recipe", [
 ("p", "Every DP solution answers three questions. Write the answers down before you code:"),
 ("table", ["Question", "Stairs"], [
   ["What does `dp[i]` mean, in words?", "the number of ways to reach stair `i`"],
   ["How is `dp[i]` built from smaller ones?", "`dp[i - 1] + dp[i - 2]`"],
   ["Where does it start?", "`dp[0] = 1`, `dp[1] = 1`"],
 ]),
 ("p", "Then fill the table in an order where everything on the right-hand side is already "
       "known - for one index, usually from left to right - and the answer is one cell, often "
       "the last."),
 ("p", "The sentence for `dp[i]` is the hard part. If you cannot say it in words, the rule will "
       "not come either."),
]),

# ---------------------------------------------------------------- 3
("best", "3. The best way along a row", [
 ("p", "DP also finds the **best** way, not just the number of ways. A frog jumps along stones "
       "with heights `h[1..n]`, one or two stones at a time; a jump costs the difference in "
       "height. The cheapest way from stone 1 to stone `n`:"),
 ("code", """// dp[i] = the cheapest way to reach stone i
dp[1] = 0;
dp[2] = abs(h[2] - h[1]);
for (int i = 3; i <= n; i++)
    dp[i] = min(dp[i - 1] + abs(h[i] - h[i - 1]),
                dp[i - 2] + abs(h[i] - h[i - 2]));"""),
 ("fig", "cells", {"rows": [
     {"label": "h", "cells": [10, 30, 40, 20], "idx": 1, "hi": {"g": [0, 1, 3]},
      "arcs": [[0, 1, "20", "g"], [1, 3, "10", "g"]]},
     {"label": "dp", "cells": [0, 20, 30, 30], "hi": {"a": [3]}}]},
  "Stones of heights 10, 30, 40, 20. `dp` is the cheapest cost to reach each stone. The best way is "
  "1 -> 2 -> 4, costing `20 + 10 = 30`."),
 ("p", "To print the **path**, not only its cost, remember where the best came from: "
       "`from[i] = i - 1` or `i - 2`. At the end, walk back from `n` with `i = from[i]` and print "
       "the stones backwards."),
 ("p", "Why not greedy (lesson 17)? The cheaper next jump can lead to a stone from which every "
       "jump is expensive. DP compares all ways at once, without listing them."),
]),

# ---------------------------------------------------------------- 4
("kadane", "4. The best piece", [
 ("p", "The piece of an array with the largest sum. Let `cur` be the best sum of a piece that "
       "**ends exactly here**. Either the piece is just `a[i]`, or it is the best piece ending at "
       "`i - 1` with `a[i]` added:"),
 ("code", """long long cur = a[0], best = a[0];
int start = 0, bs = 0, be = 0;            // where the current and the best piece are
for (int i = 1; i < n; i++) {
    if (cur < 0) { cur = a[i]; start = i; }   // a negative beginning only hurts
    else cur += a[i];
    if (cur > best) { best = cur; bs = start; be = i; }
}"""),
 ("fig", "cells", {"rows": [
     {"label": "a", "cells": [-2, 3, -1, 4, -6, 2], "idx": 0, "hi": {"g": [1, 2, 3]},
      "spans": [[1, 3, "the best piece: 3 - 1 + 4 = 6", "g", "above"]]},
     {"label": "cur", "cells": [-2, 3, 2, 6, 0, 2], "hi": {"a": [3]}}]},
  "`cur` is the best sum of a piece that ends exactly at `i`: either `a[i]` alone or `cur + a[i]`. "
  "Its largest value, 6, is the answer."),
 ("p", "One pass, O(n). With `>` in the last line, the first best piece is kept when there are "
       "several - check which one the statement wants."),
]),

# ---------------------------------------------------------------- 5
("coins", "5. Coins: the fewest, and how many ways", [
 ("p", "Coins of values `c[0..k-1]`, as many of each as you like. The fewest coins that make "
       "exactly `s`: the last coin was some `c[j]`, and before it you made `s - c[j]` as well as "
       "possible:"),
 ("code", """const int INF = 1000000000;
int dp[100001];                    // dp[x] = fewest coins for exactly x, INF = impossible
dp[0] = 0;
for (int x = 1; x <= s; x++) {
    dp[x] = INF;
    for (int j = 0; j < k; j++)
        if (c[j] <= x && dp[x - c[j]] != INF)
            dp[x] = min(dp[x], dp[x - c[j]] + 1);
}"""),
 ("fig", "cells", {"label": "dp", "cells": [0, 1, 2, 1, 1, 2, 2], "idx": 0, "hi": {"a": [6], "b": [3]},
                   "arcs": [[3, 6, "+ coin 3", "b"]]},
  "Coins 1, 3, 4. `dp[x]` is the fewest coins that make `x`. `dp[6] = dp[3] + 1 = 2`: the last coin is a 3."),
 ("p", "This is right where greedy was wrong: with coins 1, 3, 4 it gives 2 coins for 6. For "
       "the **most** coins, start with `-INF` and take `max`."),
 ("p", "The number of ways to make `s`, when the order of the coins does not matter: loop over "
       "the coins **outside**, so each coin value is used in one fixed order:"),
 ("code", """long long ways[100001];
ways[0] = 1;
for (int j = 0; j < k; j++)
    for (int x = c[j]; x <= s; x++)
        ways[x] += ways[x - c[j]];"""),
]),

]

CHEATSHEET = [
 ("DP in one line", "answer small questions first, build bigger answers from them"),
 ("Three questions", "what `dp[i]` means, how it is built, where it starts"),
 ("Order", "fill so that the right-hand side is always ready"),
 ("Stairs", "`dp[i] = dp[i - 1] + dp[i - 2]`, `dp[0] = dp[1] = 1`"),
 ("Cheapest path along a row", "`dp[i] = min(dp[i-1] + cost, dp[i-2] + cost)`"),
 ("Print the path", "`from[i]`, then walk back from the end"),
 ("Best piece", "`cur = max(a[i], cur + a[i]); best = max(best, cur);`"),
 ("Fewest coins for exactly `s`", "`dp[x] = min(dp[x - c] + 1)`, `INF` for impossible"),
 ("Ways to pay `s`, order does not matter", "coins outside, `ways[x] += ways[x - c]`"),
 ("Most instead of fewest", "start with `-INF`, use `max`"),
]

PITFALLS = [
 ("No meaning for `dp[i]`.",
  "Without one clear sentence, the rule comes out wrong. Write the sentence first."),
 ("Using a cell before it is filled.",
  "`dp[i]` from `dp[i + 1]` while filling left to right reads a 0. Fill in an order that works."),
 ("Wrong starting values.",
  "`ways[0] = 1` (one way to make 0: take nothing) - with 0 there, every count stays 0."),
 ("Impossible amounts.",
  "Without `INF`, an impossible amount looks like \"0 coins\". Mark it, and skip it in `min`."),
 ("Counting orders by mistake.",
  "With the amounts outside and the coins inside, `1 + 2` and `2 + 1` are counted as different "
  "ways. Put the coins outside."),
]

COMPLEXITY = [
 ["Stairs, frog, best piece", "O(n)"],
 ["Fewest coins / ways, `k` coin values, amount `s`", "O(s * k)"],
 ["Memory for a table of `n`", "O(n)"],
 ["Walking back to print the path", "O(n)"],
 ["Trying every way instead", "exponential"],
]

EXERCISE = {
    "title": "Climbing the stairs",
    "call": "climb",
    "text": [
        "You climb a staircase of `n` steps, one or two steps at a time. Return in how many different "
        "ways you can reach the top. Fill a table from the bottom: `dp[i] = dp[i - 1] + dp[i - 2]` "
        "(sections 1 and 2). Plain recursion is far too slow for `n = 80`.",
    ],
    "code": r"""long long climb(int n) {
    vector<long long> dp(n + 1);
    dp[0] = 1;
    // your code here

    return dp[n];
}""",
    "tests": [
        (["3"], "3"),
        (["1"], "1"),
        (["2"], "2"),
        (["10"], "89"),
        (["80"], "37889062373143906"),
    ],
    "hint": "Set `dp[1] = 1`. Then for `i` from 2 to `n`: `dp[i] = dp[i - 1] + dp[i - 2];`, because "
            "the last move was either one step or two.",
    "solution": r"""long long climb(int n) {
    vector<long long> dp(n + 1);
    dp[0] = 1;
    dp[1] = 1;
    for (int i = 2; i <= n; i++) {
        dp[i] = dp[i - 1] + dp[i - 2];
    }
    return dp[n];
}""",
}
