# -*- coding: utf-8 -*-
"""Lesson 17 - Greedy. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "17_Greedy"
LEGACY_DONE_KEY = "cpp_done_23_Greedy"
BRAND = "Lesson 17 · Greedy"
FOOTER = ("Lesson 17 · C++17 greedy algorithms. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Greedy - take the best step now, and check that it is right"
SUBTITLE = ("Lesson 17 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("idea", "1. Take the best step now", [
 ("p", "A **greedy** solution builds the answer one step at a time, and at every step it takes "
       "whatever looks best **right now** - without ever going back."),
 ("p", "Paying `s` with the fewest coins of 1, 2, 5, 10, 20 and 50: take the largest coin that "
       "still fits, again and again."),
 ("code", """int coins[6] = {50, 20, 10, 5, 2, 1};
int s, used = 0;
cin >> s;
for (int i = 0; i < 6; i++) {
    used += s / coins[i];        // as many of this coin as fit
    s = s % coins[i];            // what is left to pay
}
cout << used << '\\n';"""),
 ("fig", "cells", {"cells": [50, 20, 5, 2, 1], "k": "y", "gap": 8, "note": "= 78 with 5 coins"},
  "Paying 78: each time, take the largest coin that still fits."),
 ("p", "Greedy solutions are short and fast. Their danger is that they can be **wrong** while "
       "looking right - section 5 shows how to catch that."),
]),

# ---------------------------------------------------------------- 2
("sort", "2. Sort, then take", [
 ("p", "The most common greedy shape: sort (lesson 07), then walk through and take what you "
       "can. With `b` levs, buy as many items as possible: the cheapest first."),
 ("code", """sort(price, price + n);
int cnt = 0;
for (int i = 0; i < n; i++) {
    if (price[i] > b) break;     // the rest are even dearer
    b -= price[i];
    cnt++;
}"""),
 ("p", "Why is it right? Take any set of `k` items you can afford. Swap each one for a cheaper "
       "item you skipped: you pay less and still have `k` items. So the `k` cheapest are always "
       "at least as good."),
 ("p", "That reasoning - \"swapping the best answer's choice for the greedy one never makes it "
       "worse\" - is the usual way to convince yourself that a greedy idea is correct."),
]),

# ---------------------------------------------------------------- 3
("digits", "3. The biggest and the smallest number", [
 ("p", "A number with more digits is bigger. With the same number of digits, the first digit "
       "decides, then the second... So to build the **largest** number from some digits, put the "
       "largest digit first: sort them from large to small."),
 ("code", """string d = "30715";
sort(d.begin(), d.end(), greater<char>());   // "75310" - the largest
sort(d.begin(), d.end());                    // "01357"
// the smallest: no leading zero - swap the first non-zero digit to the front
int i = 0;
while (d[i] == '0') i++;
swap(d[0], d[i]);                            // "10357\""""),
 ("p", "The smallest number whose digits multiply to `k`: use as **few** digits as possible, so "
       "take the biggest factors first - divide by 9 while you can, then by 8, ..., down to 2. "
       "Then print the digits from small to large."),
 ("code", """string r = "";
for (int f = 9; f >= 2; f--)
    while (k % f == 0) {
        r += char('0' + f);
        k /= f;
    }
reverse(r.begin(), r.end());                 // k = 360 -> "589"
// if k > 1 is left, it has a prime factor above 7: no answer"""),
]),

# ---------------------------------------------------------------- 4
("far", "4. As far as you can, every time", [
 ("p", "Stones lie at places `x[0] < x[1] < ...`, and a jump is at most `d` long. The fewest "
       "jumps from the first stone to the last: from where you stand, always jump to the "
       "**farthest** stone you can reach."),
 ("code", """int pos = 0, jumps = 0;            // standing on stone 0
while (pos < n - 1) {
    int nxt = pos;
    while (nxt + 1 < n && x[nxt + 1] - x[pos] <= d) nxt++;
    if (nxt == pos) { cout << -1 << '\\n'; return 0; }   // stuck
    pos = nxt;
    jumps++;
}
cout << jumps << '\\n';"""),
 ("fig", "cells", {"cw": 24, "ch": 24, "gap": 4,
                   "cells": ["" if p in (0, 2, 3, 6, 7, 9, 12) else None for p in range(13)], "idx": 0, "k": "b",
                   "hi": {"g": [0, 12]},
                   "arcs": [[0, 3, "", "a"], [3, 7, "", "a"], [7, 9, "", "a"], [9, 12, "", "a"]]},
  "Stones at 0, 2, 3, 6, 7, 9 and 12, jumps of at most 4. Jumping to the farthest stone each time "
  "needs 4 jumps."),
 ("p", "Why: landing farther never hurts - every stone reachable from a nearer landing place "
       "is also reachable from the farther one, or already behind you."),
]),

# ---------------------------------------------------------------- 5
("wrong", "5. Is it right? Try to break it", [
 ("p", "Before you code a greedy idea, spend two minutes trying to **break** it with a tiny "
       "example. Coins 1, 3 and 4, and the sum 6:"),
 ("table", ["Method", "Coins", "How many"], [
   ["greedy: the largest that fits", "4 + 1 + 1", "3"],
   ["best", "3 + 3", "2"],
 ]),
 ("fig", "cells", {"gap": 8, "rgap": 10, "rows": [
     {"label": "greedy", "cells": [4, 1, 1], "k": "r", "note": "3 coins"},
     {"label": "best", "cells": [3, 3], "k": "g", "note": "2 coins"}]},
  "Coins 1, 3 and 4, paying 6. Taking the 4 first looks best but leads to 3 coins; 3 + 3 needs only 2."),
 ("p", "The largest-coin rule works for 1, 2, 5, 10, 20, 50, but not for 1, 3, 4. One small "
       "counterexample is enough to throw an idea away - then try a different greedy rule, or "
       "dynamic programming (lesson 43)."),
 ("p", "A good habit: write the greedy and a brute force (lesson 11), and compare them on many "
       "small inputs."),
]),

]

CHEATSHEET = [
 ("Greedy", "the best-looking step now, never go back"),
 ("Fewest coins (normal coins)", "the largest coin that fits, again and again"),
 ("Most items for a budget", "sort, take the cheapest first"),
 ("Largest number from digits", "sort the digits from large to small"),
 ("Smallest number from digits", "sort small to large, then move the first non-zero digit to the front"),
 ("Fewest digits with product `k`", "divide by 9, 8, ..., 2; print the digits from small to large"),
 ("Fewest jumps", "always jump to the farthest place you can reach"),
 ("Why it is right", "swapping the best answer's choice for the greedy one is never worse"),
 ("Before coding", "look for a tiny counterexample"),
 ("Not sure?", "compare with a brute force on small inputs"),
]

PITFALLS = [
 ("Trusting a greedy rule without testing it.",
  "Coins 1, 3, 4 and the sum 6 break \"the largest coin first\". Try small cases by hand."),
 ("Sorting by the wrong thing.",
  "\"The cheapest first\" and \"the one that ends first\" can give different answers. Ask which "
  "order the swapping argument needs."),
 ("A leading zero.",
  "Sorting the digits `0, 1, 3` from small to large gives `013`, which is not a three-digit "
  "number. Move the first non-zero digit to the front."),
 ("Getting stuck.",
  "If no step is possible (a gap longer than `d`), the loop must stop and report it, not run "
  "forever."),
 ("Forgetting what is left over.",
  "After dividing `k` by 9, ..., 2, a remainder above 1 means there is no answer."),
]

COMPLEXITY = [
 ["Fewest coins with `c` coin values", "O(c)"],
 ["Sort, then take", "O(n log n)"],
 ["Largest / smallest number from `d` digits", "O(d log d)"],
 ["Farthest jump each time", "O(n) - each stone is passed once"],
 ["Brute force to check a greedy idea", "exponential - only for tiny tests"],
]

EXERCISE = {
    "title": "Fewest coins",
    "call": "fewestCoins",
    "text": [
        "A shop has coins worth 1, 2, 5, 10, 20, 50, 100 and 200. Return the fewest coins that make "
        "exactly `s`. Take the largest coin that fits, again and again (section 1).",
    ],
    "code": r"""int fewestCoins(int s) {
    int coins[8] = {200, 100, 50, 20, 10, 5, 2, 1};
    int count = 0;
    // your code here

    return count;
}""",
    "tests": [
        (["7"], "2"),
        (["0"], "0"),
        (["388"], "8"),
        (["99"], "6"),
        (["1000"], "5"),
        (["3"], "2"),
    ],
    "hint": "Go through the coins from the largest. While a coin fits (`coins[i] <= s`), take it: `s "
            "-= coins[i]; count++;`.",
    "solution": r"""int fewestCoins(int s) {
    int coins[8] = {200, 100, 50, 20, 10, 5, 2, 1};
    int count = 0;
    for (int i = 0; i < 8; i++) {
        while (coins[i] <= s) {
            s -= coins[i];
            count++;
        }
    }
    return count;
}""",
}
