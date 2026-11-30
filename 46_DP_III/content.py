# -*- coding: utf-8 -*-
"""Lesson 46 - Dynamic programming III. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "46_DP_III"
LEGACY_DONE_KEY = "cpp_done_32_DP_III"
BRAND = "Lesson 46 · Dynamic programming III"
FOOTER = ("Lesson 46 · C++17 dynamic programming with richer states. Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Dynamic programming III - choosing what to remember"
SUBTITLE = ("Lesson 46 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("flag", "1. Remember one more thing", [
 ("p", "Take numbers from a row so that no two neighbours are taken; make the sum as large as "
       "possible. Knowing only \"the best sum up to `i`\" is not enough - to decide about "
       "`a[i + 1]` you must also know whether `a[i]` was taken. So remember it: "
       "`dp[i][0]` (not taken) and `dp[i][1]` (taken)."),
 ("code", """long long dp[100005][2];
dp[0][0] = 0;
dp[0][1] = a[0];
for (int i = 1; i < n; i++) {
    dp[i][0] = max(dp[i - 1][0], dp[i - 1][1]);   // a[i] not taken: anything before
    dp[i][1] = dp[i - 1][0] + a[i];               // a[i] taken: a[i - 1] was not
}
cout << max(dp[n - 1][0], dp[n - 1][1]) << '\\n';"""),
 ("fig", "cells", {"rows": [
     {"label": "a", "cells": [5, 1, 1, 5], "idx": 0, "hi": {"g": [0, 3]}},
     {"label": "dp[i][0] not taken", "cells": [0, 5, 5, 6], "k": "b"},
     {"label": "dp[i][1] taken", "cells": [5, 1, 6, 10], "hi": {"a": [3]}}], "rgap": 30,
   "links": [[1, 2, 2, 3, "a"]]},
  "`a = 5 1 1 5`. \"Taken\" at `i` can only follow \"not taken\" at `i - 1` (arrow: `5 + 5 = 10`). "
  "The best is 10: the two 5s."),
 ("p", "The second index is a small **flag** about the last step. Rules like \"two doubles may "
       "not follow each other\" or \"after a multiplied number comes a plain one\" are handled "
       "the same way."),
]),

# ---------------------------------------------------------------- 2
("digits", "2. Counting numbers by their digits", [
 ("p", "How many numbers with exactly `L` digits have digit sum `S`? Build the numbers one digit "
       "at a time. All that matters about the digits so far is **how many** there are and "
       "**what they add up to**:"),
 ("code", """// dp[len][sum] = how many digit strings of length len have digit sum sum
long long dp[20][200];
for (int d = 1; d <= 9; d++) dp[1][d] = 1;       // the first digit is not 0
for (int len = 2; len <= L; len++)
    for (int sum = 0; sum <= S; sum++)
        for (int d = 0; d <= 9 && d <= sum; d++)
            dp[len][sum] += dp[len - 1][sum - d];
cout << dp[L][S] << '\\n';"""),
 ("p", "There may be `10^18` numbers, but only `L * S` table cells. The same shape counts "
       "sequences: \"`n` terms, each from 1 to `p`, adding up to `S`\" is `dp[terms][sum]`."),
]),

# ---------------------------------------------------------------- 3
("last", "3. When the rule looks at the last digit", [
 ("p", "In a **zigzag** number the digits go up, down, up, down... - like `1525` or `9180`. "
       "Whether the next digit is allowed depends on the last digit **and** on whether the last "
       "move was up or down. So both go into the state:"),
 ("code", """// dp[len][d][up] = zigzag numbers of length len ending in digit d,
//                  whose last move was up (1) or down (0)
long long dp[20][10][2];
for (int d = 1; d <= 9; d++) dp[1][d][0] = dp[1][d][1] = 1;   // the first move may go either way
for (int len = 2; len <= L; len++)
    for (int d = 0; d <= 9; d++)
        for (int e = 0; e <= 9; e++) {             // e = the digit before d
            if (e < d) dp[len][d][1] += dp[len - 1][e][0];   // up, after a down
            if (e > d) dp[len][d][0] += dp[len - 1][e][1];   // down, after an up
        }"""),
 ("p", "A one-digit start is stored as both \"after up\" and \"after down\", so the first move "
       "may go either way (for `L = 1`, simply count 1 to 9 once). The table has only "
       "`L * 10 * 2` cells."),
]),

# ---------------------------------------------------------------- 4
("interval", "4. Pieces of a string", [
 ("p", "Some questions are about a **piece** `s[l..r]`, and the piece's answer comes from smaller "
       "pieces inside it. The longest **palindromic subsequence** - the longest palindrome you get "
       "by crossing out letters:"),
 ("code", """int dp[1005][1005];                 // dp[l][r] for the piece s[l..r]
int n = s.size();
for (int l = 0; l < n; l++) dp[l][l] = 1;
for (int len = 2; len <= n; len++)
    for (int l = 0; l + len - 1 < n; l++) {
        int r = l + len - 1;
        if (s[l] == s[r]) dp[l][r] = dp[l + 1][r - 1] + 2;   // keep both ends
        else dp[l][r] = max(dp[l + 1][r], dp[l][r - 1]);     // drop one end
    }
// dp[0][n - 1]: for "character" it is 5 ("carac")"""),
 ("fig", "grid", {"cells": [[1, 1, 1, 3], [None, 1, 1, 1], [None, None, 1, 1], [None, None, None, 1]],
                  "rh": 0, "chh": 0, "cw": 34,
                  "hi": {"g": [(0, 0), (1, 1), (2, 2), (3, 3)], "b": [(0, 1), (1, 2), (2, 3)],
                         "y": [(0, 2), (1, 3)], "a": [(0, 3)]}},
  "`dp[l][r]` (row `l`, column `r`) for `s = abca`, filled by length: 1 letter (green), 2 (blue), 3 "
  "(yellow), then all 4. `s[0] == s[3]`, so `dp[0][3] = dp[1][2] + 2 = 3`."),
 ("p", "Fill by **length**: short pieces first, because every piece reads pieces one or two "
       "letters shorter. The number of letters to cross out to get a palindrome is "
       "`n - dp[0][n - 1]`."),
]),

# ---------------------------------------------------------------- 5
("state", "5. Choosing the state", [
 ("p", "The real skill in DP is the question: **what do I need to know about the past to make "
       "the next choice?** Put exactly that into the indices - nothing less, or the rule cannot be "
       "written; nothing more, or the table gets too big."),
 ("table", ["Problem", "What must be remembered", "State"], [
   ["no two neighbours taken", "position, was the last one taken", "`dp[i][0/1]`"],
   ["numbers with digit sum `S`", "length, sum so far", "`dp[len][sum]`"],
   ["zigzag numbers", "length, last digit, last direction", "`dp[len][d][up]`"],
   ["palindromic subsequence", "where the piece starts and ends", "`dp[l][r]`"],
   ["walks of `k` steps on a grid", "steps taken, current cell", "`dp[t][i][j]`"],
 ]),
 ("p", "Then count the cells: the product of the index ranges must fit in memory, and cells x "
       "work per cell must fit in the time limit."),
]),

]

CHEATSHEET = [
 ("Key question", "what must I know about the past to choose the next step?"),
 ("A rule about the last step", "add a flag: `dp[i][0/1]`"),
 ("No two neighbours", "`dp[i][0] = max(both before)`, `dp[i][1] = dp[i-1][0] + a[i]`"),
 ("Numbers with digit sum `S`", "`dp[len][sum] += dp[len-1][sum-d]`, first digit 1..9"),
 ("Sequences adding up to `S`", "`dp[terms][sum]`"),
 ("Rule about neighbouring digits", "put the last digit (and direction) in the state"),
 ("A piece of a string", "`dp[l][r]`, fill by length"),
 ("Palindromic subsequence", "equal ends: `dp[l+1][r-1] + 2`, else `max(dp[l+1][r], dp[l][r-1])`"),
 ("Table size", "product of the index ranges"),
 ("Time", "cells x work per cell"),
]

PITFALLS = [
 ("Too little in the state.",
  "If the rule needs \"was the last one taken?\" and the state does not have it, no formula will "
  "work. Add the flag."),
 ("Too much in the state.",
  "Remembering the whole past makes the table explode. Keep only what the next choice needs."),
 ("Filling `dp[l][r]` row by row.",
  "A piece reads shorter pieces, which may not be filled yet. Loop over the length first."),
 ("Leading zeros.",
  "When counting numbers, the first digit runs from 1, the others from 0."),
 ("Overflow in counts.",
  "Counts of numbers or sequences grow fast. Use `long long`, or the remainder the statement "
  "asks for (lesson 25)."),
]

COMPLEXITY = [
 ["`dp[i][0/1]` over `n` items", "O(n)"],
 ["Digit counting, length `L`, sum up to `S`", "O(L * S * 10)"],
 ["Zigzag numbers of length `L`", "O(L * 10 * 10)"],
 ["`dp[l][r]` over a string of length `n`", "O(n^2) time and memory"],
 ["Any DP", "number of cells x work per cell"],
]

EXERCISE = {
    "title": "No two neighbours",
    "call": "bestNoNeighbours",
    "text": [
        "Pick some numbers from `a` so that no two picked numbers stand next to each other, and make "
        "their sum as big as possible. Return that sum; all the numbers are positive.",
        "Remember one more thing for every place (section 1): the best sum if you take `a[i]`, and "
        "the best if you skip it.",
    ],
    "code": r"""int bestNoNeighbours(vector<int> a) {
    int n = a.size();
    vector<int> take(n), skip(n);
    // your code here

    return max(take[n - 1], skip[n - 1]);
}""",
    "tests": [
        (["{1, 2, 3, 1}"], "4"),
        (["{2, 7, 9, 3, 1}"], "12"),
        (["{5}"], "5"),
        (["{4, 1, 1, 4}"], "8"),
        (["{3, 2, 5, 10, 7}"], "15"),
    ],
    "hint": "Start with `take[0] = a[0];` and `skip[0] = 0;`. Then for `i` from 1: `take[i] = skip[i "
            "- 1] + a[i];` and `skip[i] = max(take[i - 1], skip[i - 1]);`.",
    "solution": r"""int bestNoNeighbours(vector<int> a) {
    int n = a.size();
    vector<int> take(n), skip(n);
    take[0] = a[0];
    skip[0] = 0;
    for (int i = 1; i < n; i++) {
        take[i] = skip[i - 1] + a[i];
        skip[i] = max(take[i - 1], skip[i - 1]);
    }
    return max(take[n - 1], skip[n - 1]);
}""",
}
