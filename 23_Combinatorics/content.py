# -*- coding: utf-8 -*-
"""Lesson 23 - Combinatorics. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "23_Combinatorics"
LEGACY_DONE_KEY = ["cpp_done_26_Combinatorics", "cpp_done_27_Combinatorics"]
BRAND = "Lesson 23 · Combinatorics"
FOOTER = ("Lesson 23 · C++17 combinatorics. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Combinatorics - counting without listing"
SUBTITLE = ("Lesson 23 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("mult", "1. Choices multiply", [
 ("p", "3 shirts and 4 pairs of trousers make `3 * 4 = 12` outfits: for each shirt, any of the "
       "trousers. When you make several choices one after another, and they do not affect each "
       "other, **multiply** the numbers of options. That is the **product rule**."),
 ("fig", "grid", {"cells": [["A1", "A2", "A3", "A4"], ["B1", "B2", "B3", "B4"], ["C1", "C2", "C3", "C4"]],
                  "cw": 40, "hi": {"a": [(1, 2)]}},
  "Shirts A, B, C and trousers 1 to 4. Each row is one shirt and each column one pair of trousers, so "
  "there are `3 * 4 = 12` outfits; B3 is one of them."),
 ("list", ["a PIN of 4 digits: `10 * 10 * 10 * 10 = 10 000`;",
           "a code `A?B?` where each `?` is a digit: `10 * 10 = 100`;",
           "a palindrome with 5 digits: the first 3 decide it, and the first is not 0: "
           "`9 * 10 * 10 = 900`."]),
 ("p", "When the choices are \"this **or** that\" and cannot both happen, **add** them - the "
       "**sum rule**. Palindromes with 4 or 5 digits: `90 + 900 = 990`."),
]),

# ---------------------------------------------------------------- 2
("order", "2. Orders and pairs", [
 ("p", "In how many orders can `n` different things stand in a row? `n` choices for the first "
       "place, `n - 1` for the second, ... - that is `n! = 1 * 2 * ... * n`."),
 ("p", "Choosing an **unordered** pair from `n` things: `n * (n - 1)` ordered pairs, but each "
       "pair was counted twice (`ab` and `ba`), so `n * (n - 1) / 2`."),
 ("p", "If some things must stay **together**, glue them into one block and count orders of the "
       "blocks. `A`, `B`, `C`, `D` with `A` and `B` side by side in this order: the block `AB` "
       "and `C`, `D` - 3 things, `3! = 6` orders."),
 ("p", "If some things are **equal**, swapping them changes nothing. The letters of `AAB` give "
       "only `3! / 2! = 3` different words: `AAB`, `ABA`, `BAA`."),
]),

# ---------------------------------------------------------------- 3
("pascal", "3. Choosing k of n: Pascal's triangle", [
 ("p", "`C(n, k)` - read \"n choose k\" - is the number of ways to choose `k` things from `n`, "
       "when the order does not matter. Think of the last thing: either it is chosen, and `k - 1` "
       "more come from the other `n - 1`; or it is not, and all `k` come from the other `n - 1`:"),
 ("code", """long long C[61][61];

for (int n = 0; n <= 60; n++) {
    C[n][0] = 1;
    for (int k = 1; k <= n; k++)
        C[n][k] = C[n - 1][k - 1] + C[n - 1][k];
}
// C[5][2] = 10, C[60][30] is about 1.2 * 10^17 - still fits"""),
 ("table", ["`n`", "row of `C(n, k)`"], [
   ["0", "1"],
   ["1", "1 1"],
   ["2", "1 2 1"],
   ["3", "1 3 3 1"],
   ["4", "1 4 6 4 1"],
 ]),
 ("fig", "cells", {"rgap": 8, "rows": [
     {"cells": [1], "x": 2.5}, {"cells": [1, 1], "x": 2}, {"cells": [1, 2, 1], "x": 1.5},
     {"cells": [1, 3, 3, 1], "x": 1}, {"cells": [1, 4, 6, 4, 1], "x": 0.5, "hi": {"a": [1, 2]}},
     {"cells": [1, 5, 10, 10, 5, 1], "x": 0, "hi": {"g": [2]}}], "gap": 6},
  "Pascal's triangle: every number is the sum of the two above it. `C(5, 2) = 4 + 6 = 10`."),
 ("p", "Every number is the sum of the two above it - that is Pascal's triangle. Beyond about "
       "`n = 66` the middle values pass `long long`; then you need the remainder (lesson 22) or "
       "big numbers (lesson 19)."),
]),

# ---------------------------------------------------------------- 4
("cases", "4. Count by cases, or count the opposite", [
 ("p", "When things are of different kinds, count each kind with its own formula and add. "
       "A big `n x n x n` cube is painted outside and cut into unit cubes. How many have paint "
       "on three, two, one and no faces?"),
 ("table", ["Where", "Painted faces", "How many"], [
   ["corners", "3", "8"],
   ["edges, without the corners", "2", "`12 * (n - 2)`"],
   ["faces, without the edges", "1", "`6 * (n - 2)^2`"],
   ["inside", "0", "`(n - 2)^3`"],
 ]),
 ("p", "Check: the four counts must add up to `n^3`. For `n = 3`: `8 + 12 + 6 + 1 = 27`."),
 ("p", "Sometimes the **opposite** is easier. \"At least one 7 among four digits\" = all codes "
       "minus codes with no 7 = `10^4 - 9^4 = 3439`."),
]),

# ---------------------------------------------------------------- 5
("share", "5. Sharing out", [
 ("p", "In how many ways can `N` sweets be shared among 3 children so that each gets at least "
       "one? Put the sweets in a row. There are `N - 1` gaps between them; choose 2 gaps to cut:"),
 ("code", """// o o | o o o | o      N = 6: cuts after the 2nd and the 5th sweet -> 2 + 3 + 1

long long ways = (long long)(N - 1) * (N - 2) / 2;   // C(N - 1, 2)"""),
 ("fig", "cells", {"cells": ["", "", "~|", "", "", "", "~|", ""], "k": "y", "gap": 4, "cw": 28, "ch": 28,
                   "spans": [[0, 1, "2"], [3, 5, "3"], [7, 7, "1"]]},
  "6 sweets for 3 children: choose 2 of the 5 gaps between the sweets and cut there. These cuts give 2 + 3 + 1."),
 ("p", "In general, `N` into `k` positive parts in order: `C(N - 1, k - 1)`. If a part may be "
       "zero, give everybody one extra sweet first: `C(N + k - 1, k - 1)`."),
]),

# ---------------------------------------------------------------- 6
("kth", "6. The k-th one in the list", [
 ("p", "List all codes `?A?` where the first `?` is one of 3 letters and the last is one of 4 "
       "digits, in order. Which is number `I` (counting from 0)? It works like reading an "
       "odometer whose wheels have different sizes: the **last** position changes fastest."),
 ("code", """// size[j] = options at position j, chosen[j] = which option (0-based)
for (int j = m - 1; j >= 0; j--) {
    chosen[j] = I % size[j];
    I /= size[j];
}"""),
 ("p", "With sizes `3, 4` and `I = 7`: the last position gets `7 % 4 = 3`, then `I = 1`, and the "
       "first gets `1 % 3 = 1`. So it is option 1 at the first `?` and option 3 at the last."),
]),

]

CHEATSHEET = [
 ("Independent choices", "multiply the numbers of options"),
 ("This or that, never both", "add"),
 ("Orders of `n` different things", "`n!`"),
 ("Unordered pairs", "`n * (n - 1) / 2`"),
 ("Must stay together", "glue into one block, then count orders"),
 ("Equal things", "divide by the orders of the equal ones: `3! / 2!`"),
 ("`C(n, k)`", "`C[n][k] = C[n-1][k-1] + C[n-1][k]`, `C[n][0] = 1`"),
 ("`N` into `k` positive parts", "`C(N - 1, k - 1)`"),
 ("At least one", "all minus none"),
 ("The `I`-th code", "from the last position: `I % size`, then `I /= size`"),
]

PITFALLS = [
 ("Counting each pair twice.",
  "Ordered pairs are `n * (n - 1)`; unordered pairs are half of that."),
 ("Leading zeros.",
  "A 5-digit number cannot start with 0: 9 options for the first digit, not 10."),
 ("Overflow.",
  "`20!` is the largest factorial in `long long`. For bigger answers, use a remainder or big "
  "numbers."),
 ("Multiplying choices that depend on each other.",
  "\"Two different digits\" is `10 * 9`, not `10 * 10`. The second choice lost one option."),
 ("Forgetting to check by brute force.",
  "Count small cases by listing them (lesson 11) and compare with your formula."),
]

COMPLEXITY = [
 ["A product or a formula", "O(1) or O(number of factors)"],
 ["Pascal's triangle up to `n`", "O(n^2) time and memory"],
 ["`n!` by a loop", "O(n)"],
 ["The `I`-th code with `m` positions", "O(m)"],
 ["Listing everything instead", "as many steps as there are things to count"],
]

EXERCISE = {
    "title": "Choose k of n",
    "call": "choose",
    "text": [
        "Return `C(n, k)`: the number of ways to choose `k` things out of `n`. Build Pascal's "
        "triangle with `C[i][j] = C[i - 1][j - 1] + C[i - 1][j]` (section 3). `n` is at most 60, so "
        "the numbers need `long long`.",
    ],
    "code": r"""long long C[61][61];

long long choose(int n, int k) {
    // your code here

    return C[n][k];
}""",
    "tests": [
        (["5", "2"], "10"),
        (["10", "0"], "1"),
        (["4", "4"], "1"),
        (["6", "3"], "20"),
        (["30", "15"], "155117520"),
        (["60", "30"], "118264581564861424"),
    ],
    "hint": "For every row `i` from 0 to `n`: `C[i][0] = 1`, and for `j` from 1 to `i`: `C[i][j] = "
            "C[i - 1][j - 1] + C[i - 1][j];`.",
    "solution": r"""long long C[61][61];

long long choose(int n, int k) {
    for (int i = 0; i <= n; i++) {
        C[i][0] = 1;
        for (int j = 1; j <= i; j++) {
            C[i][j] = C[i - 1][j - 1] + C[i - 1][j];
        }
    }
    return C[n][k];
}""",
}
