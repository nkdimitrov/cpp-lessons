# -*- coding: utf-8 -*-
"""Lesson 48 - Ad hoc and constructive problems. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "48_Ad_Hoc_Constructive"
LEGACY_DONE_KEY = "cpp_done_42_Ad_Hoc_Constructive"
BRAND = "Lesson 48 · Ad hoc and constructive"
FOOTER = ("Lesson 48 · C++17 ad hoc and constructive problems. Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Ad hoc problems - when no algorithm fits"
SUBTITLE = ("Lesson 48 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("small", "1. Small cases first", [
 ("p", "Some problems have no named algorithm. The answer comes from noticing something about "
       "the problem itself - an **ad hoc** idea. The most reliable way to notice it: solve tiny "
       "cases, by hand or with a brute force (lesson 11), and **look at the table**."),
 ("p", "In how many ways can a `2 x n` strip be covered with `1 x 2` dominoes? Count small cases:"),
 ("table", ["`n`", "1", "2", "3", "4", "5", "6"], [
   ["ways", "1", "2", "3", "5", "8", "13"],
 ]),
 ("fig", "panels", {"arrow": False, "gap": 30, "panels": [
     ["grid", {"cells": [[""] * 3, [""] * 3], "cw": 30, "hi": {"a": [(0, 0), (1, 0)], "b": [(0, 1), (1, 1)],
                                                              "g": [(0, 2), (1, 2)]}}],
     ["grid", {"cells": [[""] * 3, [""] * 3], "cw": 30, "hi": {"a": [(0, 0), (1, 0)], "b": [(0, 1), (0, 2)],
                                                              "g": [(1, 1), (1, 2)]}}],
     ["grid", {"cells": [[""] * 3, [""] * 3], "cw": 30, "hi": {"b": [(0, 0), (0, 1)], "g": [(1, 0), (1, 1)],
                                                              "a": [(0, 2), (1, 2)]}}]]},
  "The 3 ways to cover a 2 by 3 strip (one colour per domino). The left end is either one upright "
  "domino, leaving 2 columns, or two lying ones, leaving 1 column."),
 ("p", "Each number is the sum of the two before it - Fibonacci again. Now the reason is easy to "
       "see: the left end is either one upright domino (and `n - 1` columns are left) or two "
       "lying ones (and `n - 2` are left)."),
 ("p", "Let the computer make the table: a brute force printing the answers for `n = 1..30` "
       "often shows the rule in seconds - \"exactly the multiples of 9\", \"`n / 2` rounded "
       "up\", \"powers of two\"."),
]),

# ---------------------------------------------------------------- 2
("inv", "2. What never changes", [
 ("p", "An **invariant** is something a move can never change. Find one, and you know at once "
       "which ends are impossible."),
 ("p", "Example: numbers on a board; a move picks two of them and adds 1 to one and subtracts 1 "
       "from the other. The **sum** never changes. So from `1, 2, 3` (sum 6) you can never reach "
       "`2, 2, 3` (sum 7) - no searching needed."),
 ("p", "An invariant can also be a size that keeps its value while its sign flips. If every "
       "move replaces each `b[i]` by `S - b[i]`, then each difference `b[i] - b[j]` just changes "
       "sign. After two moves everything is back where it was - only whether the number of moves "
       "is odd or even matters."),
]),

# ---------------------------------------------------------------- 3
("parity", "3. Odd and even", [
 ("p", "**Parity** - odd or even - is the most common invariant. Colour a chessboard: a knight "
       "always jumps to the other colour. So after an odd number of jumps it stands on the other "
       "colour, after an even number on the same one."),
 ("list", ["If each move changes something by exactly 1, after `k` moves its parity has changed "
           "`k` times: compare `k % 2`.",
           "A sum that each move changes by an even amount keeps its parity for ever.",
           "Huge `k` (like `10^18`) with a pattern of period 2: only `k % 2` matters."]),
 ("fig", "grid", {"cells": [[""] * 5 for _ in range(5)], "cw": 30, "lab": {(2, 2): "N"},
                  "hi": {"a": [(2, 2)], "b": [(0, 1), (0, 3), (1, 0), (1, 4), (3, 0), (3, 4), (4, 1), (4, 3)],
                         "w": [(r, c) for r in range(5) for c in range(5) if (r + c) % 2 == 1
                               and (r, c) not in ((0, 1), (0, 3), (1, 0), (1, 4), (3, 0), (3, 4), (4, 1), (4, 3))]}},
  "The board coloured like a chessboard. All 8 jumps of the knight (blue) land on squares of the other "
  "colour: every jump changes the colour."),
 ("code", """// every move replaces b by S - b: two moves undo each other
long long k, b, S;
cin >> k >> b >> S;
if (k % 2 == 0) cout << b << '\\n';         // as at the start
else cout << S - b << '\\n';                // as after one move"""),
]),

# ---------------------------------------------------------------- 4
("local", "4. A small rule instead of a big check", [
 ("p", "Some properties of a whole array or grid are true exactly when a **small local rule** "
       "holds everywhere. Then you check the rule instead of every path or every piece:"),
 ("list", ["an array is sorted exactly when every neighbour pair is in order;",
           "in a grid where you go right or down, two paths that differ only at one corner go "
           "round a `2 x 2` block in two ways: right-then-down or down-then-right. Any path can "
           "be turned into any other by switching one corner at a time. So if the two ways "
           "round **every** block give the same value, **all** paths give the same value."]),
 ("fig", "grid", {"cells": [["A", "B"], ["C", "D"]], "cw": 60,
                  "hi": {"a": [(0, 1)], "b": [(1, 0)]},
                  "arrows": [[0, 0, 0, 1, "a", -14], [0, 1, 1, 1, "a", -14], [0, 0, 1, 0, "b", 14],
                             [1, 0, 1, 1, "b", 14]]},
  "The two ways round one block: A, B, D (orange) or A, C, D (blue). They differ only in "
  "B = `a[i][j + 1]` and C = `a[i + 1][j]`."),
 ("p", "So write out, for the rule of your problem, what each way round one block adds. If a "
       "path's value is simply the sum of its cells, the two ways differ only in "
       "`a[i][j + 1]` and `a[i + 1][j]` - all paths are equal exactly when those two are equal "
       "in every block. Other rules give other block conditions; work them out on paper."),
]),

# ---------------------------------------------------------------- 5
("pigeon", "5. The worst case: pigeonholes", [
 ("p", "Put 5 pigeons into 4 holes and some hole gets two. This **pigeonhole principle** answers "
       "\"how many must you take to be **sure**\"-questions: imagine the unluckiest picks, then "
       "add one."),
 ("fig", "cells", {"label": "pigeons in hole", "cells": [2, 1, 1, 1], "idx": ["hole 1", "hole 2", "hole 3", "hole 4"],
                   "cw": 54, "hi": {"a": [0]}, "note": "5 pigeons"},
  "5 pigeons in 4 holes: however they sit, some hole gets at least two."),
 ("p", "Socks in 3 colours in a dark drawer: to be sure of a pair, take 4. The unluckiest first "
       "3 are all different; the 4th must match one of them."),
 ("p", "A related trick for votes: if one value appears **more than half** the time, pair each "
       "vote with a different one and cancel both. The majority value always survives. One "
       "candidate and a counter do this with no array at all:"),
 ("code", """int cand = 0, cnt = 0;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    if (cnt == 0) { cand = x; cnt = 1; }
    else if (x == cand) cnt++;
    else cnt--;                    // x and one cand cancel
}
// if some value is more than half, it is cand"""),
]),

# ---------------------------------------------------------------- 6
("build", "6. Build it instead of searching", [
 ("p", "A **constructive** problem asks you to produce any answer that works - a list of moves, a "
       "number, an arrangement. Searching all possibilities is hopeless; instead find a simple "
       "**rule** that always builds a correct answer."),
 ("list", ["Sort an array by swapping neighbours: bubble sort (lesson 07) **is** such a rule - "
           "print each swap it makes.",
           "The smallest number with digit sum `S`: put as many 9s as possible at the end, and "
           "what is left in front.",
           "Two arrays to make equal by moves: fix the first place, then the second, ... and "
           "never touch a fixed place again."]),
 ("code", """// print the neighbour swaps that sort a[0..n-1]
for (int i = 0; i < n; i++)
    for (int j = 0; j + 1 < n - i; j++)
        if (a[j] > a[j + 1]) {
            swap(a[j], a[j + 1]);
            cout << j + 1 << ' ' << j + 2 << '\\n';   // places counted from 1
        }"""),
 ("p", "Check a construction with a small program that **verifies** the answer - applies the "
       "moves and tests the result. A wrong construction is found at once."),
]),

]

CHEATSHEET = [
 ("No algorithm fits", "solve tiny cases, print a table, look for the rule"),
 ("Brute force as a microscope", "answers for `n = 1..30`, then guess and test the formula"),
 ("Invariant", "something no move can change; different value = impossible"),
 ("Sum invariant", "moves that add to one and subtract from another keep the sum"),
 ("Parity", "a move that changes by 1 flips odd/even: compare `k % 2`"),
 ("Moves that undo each other", "only `k % 2` matters"),
 ("Whole-grid property", "look for a rule on every `2 x 2` block or neighbour pair"),
 ("To be sure", "pigeonhole: the unluckiest picks, plus one"),
 ("Majority with no memory", "a candidate and a counter that cancel pairs"),
 ("Constructive", "a simple rule that always works, plus a checker"),
]

PITFALLS = [
 ("Guessing a pattern too early.",
  "Five values fit many rules. Print thirty, and test the formula against the brute force."),
 ("Proving nothing at all.",
  "A short reason - an invariant, a parity - turns a guess into a certainty. Look for one."),
 ("Forgetting the edge cases of a formula.",
  "`n = 0`, `n = 1`, the smallest and the largest input often break a pattern."),
 ("Searching where a construction is needed.",
  "If the answer is \"any valid list of moves\", trying all lists is hopeless. Find a rule."),
 ("Not checking the construction.",
  "Write a checker that applies your moves and tests the result."),
]

COMPLEXITY = [
 ["Brute force on tiny cases", "anything - it only runs at home"],
 ["A formula found from the table", "usually O(1)"],
 ["Checking a local rule on an `n x m` grid", "O(n * m)"],
 ["Majority vote", "O(n) time, O(1) memory"],
 ["Bubble-sort construction", "O(n^2) swaps at most"],
]

EXERCISE = {
    "title": "The majority",
    "call": "majority",
    "text": [
        "More than half of the numbers in `a` are equal. Return that number, using only a candidate "
        "and a counter in one pass (section 5): two different numbers cancel each other out, and the "
        "majority always survives.",
    ],
    "code": r"""int majority(vector<int> a) {
    int candidate = 0, count = 0;
    // your code here

    return candidate;
}""",
    "tests": [
        (["{3, 3, 4}"], "3"),
        (["{7}"], "7"),
        (["{1, 2, 1, 2, 1}"], "1"),
        (["{5, 5, 5, 2, 2}"], "5"),
        (["{9, 8, 9, 8, 9, 8, 9}"], "9"),
    ],
    "hint": "For each `x`: if `count == 0`, make `x` the new candidate. Then `count++` if `x == "
            "candidate`, and `count--` otherwise.",
    "solution": r"""int majority(vector<int> a) {
    int candidate = 0, count = 0;
    for (int x : a) {
        if (count == 0) {
            candidate = x;
        }
        if (x == candidate) {
            count++;
        } else {
            count--;
        }
    }
    return candidate;
}""",
}
