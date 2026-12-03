# -*- coding: utf-8 -*-
"""Lesson 28 - Bitmasks. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "28_Bitmasks"
LEGACY_DONE_KEY = ["cpp_done_31_Bitmasks", "cpp_done_29_Bitmasks"]
BRAND = "Lesson 28 · Bitmasks"
FOOTER = ("Lesson 28 · C++17 bitmasks. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Bitmasks - a whole set of yes/no answers in one number"
SUBTITLE = ("Lesson 28 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("binary", "1. Numbers in binary", [
 ("p", "Inside the computer every number is written in **binary**, with only the digits 0 and 1 "
       "- the **bits**. Bit `i`, counting from the right and from 0, is worth `2^i`:"),
 ("table", ["Bit", "3", "2", "1", "0", "Value"], [
   ["13", "1", "1", "0", "1", "8 + 4 + 1 = 13"],
   ["6", "0", "1", "1", "0", "4 + 2 = 6"],
 ]),
 ("fig", "cells", {"cw": 44, "rows": [
     {"label": "worth", "cells": [8, 4, 2, 1], "idx": ["bit 3", "bit 2", "bit 1", "bit 0"], "k": "d"},
     {"label": "13", "cells": [1, 1, 0, 1], "hi": {"g": [0, 1, 3]}, "note": "8 + 4 + 1 = 13"}], "rgap": 6},
  "Bit `i` is worth `2^i`. 13 is `1101`: bits 3, 2 and 0 are set."),
 ("p", "`1 << i` is the number with only bit `i` set - that is `2^i`. So `1 << 3` is 8 and "
       "`1 << 10` is 1024. For `i` of 31 or more, write `1LL << i`."),
 ("p", "Turning a number into binary is the base conversion from lesson 20 with `b = 2`: the "
       "last bit is `x % 2`, and `x / 2` removes it."),
]),

# ---------------------------------------------------------------- 2
("ops", "2. The bit operators", [
 ("p", "These work on all bits at once, bit by bit:"),
 ("table", ["Operator", "Bit is 1 when", "`12 op 10` (`1100` and `1010`)"], [
   ["`a & b` - and", "both bits are 1", "`1000` = 8"],
   ["`a | b` - or", "at least one is 1", "`1110` = 14"],
   ["`a ^ b` - xor", "the bits differ", "`0110` = 6"],
   ["`a << k`", "shifted `k` places left: times `2^k`", "`12 << 1` = 24"],
   ["`a >> k`", "shifted `k` places right: divided by `2^k`", "`12 >> 2` = 3"],
 ]),
 ("fig", "cells", {"rgap": 6, "rows": [
     {"label": "12", "cells": [1, 1, 0, 0], "hi": {"b": [0, 1]}},
     {"label": "10", "cells": [1, 0, 1, 0], "hi": {"b": [0, 2]}},
     {"label": "12 & 10", "cells": [1, 0, 0, 0], "hi": {"g": [0]}, "note": "= 8: set in both"},
     {"label": "12 | 10", "cells": [1, 1, 1, 0], "hi": {"g": [0, 1, 2]}, "note": "= 14: set in either"},
     {"label": "12 ^ 10", "cells": [0, 1, 1, 0], "hi": {"g": [1, 2]}, "note": "= 6: the bits differ"}]},
  "The operators look at each column of bits on its own."),
 ("p", "With them you can read and change single bits:"),
 ("code", """bool on = (x >> i) & 1;        // is bit i set?
x = x | (1 << i);              // set bit i
x = x & ~(1 << i);             // clear bit i (~ flips every bit)
x = x ^ (1 << i);              // flip bit i
int c = __builtin_popcount(x); // how many bits are set (long long: __builtin_popcountll)"""),
 ("note", "Put brackets around bit operations: `x & 1 == 0` means `x & (1 == 0)`, because `==` "
          "is done before `&`."),
]),

# ---------------------------------------------------------------- 3
("set", "3. A set in one number", [
 ("p", "Number `n` things from 0 to `n - 1`. A **mask** is a number whose bit `i` says whether "
       "thing `i` is in the set. With `n = 4`, the mask `1010` (10) is the set `{1, 3}`."),
 ("fig", "cells", {"label": "mask 10", "cells": [1, 0, 1, 0], "idx": ["thing 3", "thing 2", "thing 1", "thing 0"],
                   "cw": 54, "hi": {"g": [0, 2]}, "note": "= the set {1, 3}"},
  "The mask 10 is `1010` in binary. Bits 1 and 3 are set, so things 1 and 3 are in the set."),
 ("p", "The masks `0, 1, ..., 2^n - 1` are exactly all the subsets - so one plain loop visits "
       "every subset, without recursion:"),
 ("code", """for (int mask = 0; mask < (1 << n); mask++) {
    int sum = 0;
    for (int i = 0; i < n; i++)
        if ((mask >> i) & 1) sum += a[i];
    if (sum == s) cnt++;
}"""),
 ("p", "This does the same job as \"take it or leave it\" in lesson 27. A mask is handy when you "
       "also want to store a set, compare two sets (`&`), or join them (`|`)."),
]),

# ---------------------------------------------------------------- 4
("pictures", "4. Pictures as masks: seven segments", [
 ("p", "A digital clock draws each digit with 7 lamps, called segments, numbered 0 to 6. Each "
       "digit is a mask of the lamps it uses:"),
 ("code", """//    0
//  5   1
//    6
//  4   2
//    3
int seg[10] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F};
// 8 uses all 7 lamps: 0x7F = 1111111; 1 uses lamps 1 and 2: 0x06 = 0000110"""),
 ("fig", "panels", {"arrow": False, "gap": 40, "panels": [
     ["seg7", {"digits": "8", "lab": "num", "size": 30}, "lamps 0 to 6"],
     ["seg7", {"digits": "0123456789", "size": 22}, "the ten digits"]]},
  "Each digit lights some of the 7 lamps. The digit 1 uses only lamps 1 and 2, so its mask is `0000110`."),
 ("p", "Now questions about digits become one line each:"),
 ("table", ["Question", "Code"], [
   ["How many lamps does digit `d` use?", "`__builtin_popcount(seg[d])`"],
   ["How many lamps differ between `a` and `b`?", "`__builtin_popcount(seg[a] ^ seg[b])`"],
   ["Could the lit lamps `L` be part of digit `d`?", "`(L & seg[d]) == L`"],
   ["Lamps of `d` that are off in `L`", "`seg[d] & ~L`"],
 ]),
 ("p", "`0x3F` is a way of writing 63 in base 16: each hex digit is four bits, which makes masks "
       "easy to read. Writing the decimal value works just as well."),
]),

# ---------------------------------------------------------------- 5
("xor", "5. XOR: pairs cancel", [
 ("p", "XOR has three friendly rules: `x ^ x = 0`, `x ^ 0 = x`, and the order does not matter. "
       "So if every number appears twice except one, XOR them all - the pairs cancel and the "
       "lonely one is left:"),
 ("code", """long long r = 0;
for (int i = 0; i < n; i++) {
    long long x;
    cin >> x;
    r ^= x;
}
cout << r << '\\n';                 // the number that appears an odd number of times"""),
 ("fig", "cells", {"cells": [5, 3, 7, 3, 5], "gap": 8, "hi": {"d": [0, 1, 3, 4], "g": [2]},
                   "arcs": [[0, 4, "5 ^ 5 = 0", "d-"], [1, 3, "3 ^ 3 = 0", "d-", "below"]], "note": "7 is left"},
  "XOR of `5 3 7 3 5`: the two 5s cancel, the two 3s cancel, and the lonely 7 is what remains."),
 ("p", "This needs no array at all - useful when the memory limit is tiny."),
]),

# ---------------------------------------------------------------- 6
("bitset", "6. bitset: a long row of yes/no", [
 ("p", "A `bool` takes a whole byte. A `bitset` (`#include <bitset>`) packs **8 answers into "
       "each byte**. A hundred million flags take 12.5 MB instead of 100 MB:"),
 ("code", """bitset<100000001> seen;            // global: all 0 at the start

seen[x] = 1;                       // mark x
if (seen[x]) cout << "yes\\n";      // test x
cout << seen.count() << '\\n';      // how many are marked"""),
 ("p", "Use it like a `bool` array (lesson 05) whenever the values are large and the memory "
       "limit is tight - for example to find the smallest value that never appears."),
]),

]

CHEATSHEET = [
 ("`2^i`", "`1 << i`, or `1LL << i` for `i >= 31`"),
 ("Is bit `i` set?", "`(x >> i) & 1`"),
 ("Set / clear / flip bit `i`", "`x | (1 << i)` / `x & ~(1 << i)` / `x ^ (1 << i)`"),
 ("Count the set bits", "`__builtin_popcount(x)`, `__builtin_popcountll(x)`"),
 ("Every subset of `n` things", "`for (mask = 0; mask < (1 << n); mask++)`"),
 ("Is thing `i` in the subset?", "`(mask >> i) & 1`"),
 ("Bits that differ", "`a ^ b`"),
 ("`L` is part of `M`", "`(L & M) == L`"),
 ("The odd one out", "XOR of everything"),
 ("Many flags, little memory", "`bitset<N> b;` - `b[x] = 1`, `b[x]`, `b.count()`"),
]

PITFALLS = [
 ("Missing brackets.",
  "`x & 1 == 0` is `x & (1 == 0)`. Write `(x & 1) == 0`."),
 ("`1 << 40`.",
  "`1` is an `int`, so the shift overflows. Write `1LL << 40`."),
 ("Too many subsets.",
  "`2^n` is a million for `n = 20` and a billion for `n = 30`. Count before looping."),
 ("`__builtin_popcount` on a `long long`.",
  "It only looks at 32 bits. Use `__builtin_popcountll`."),
 ("Mixing up bit 0.",
  "Bit 0 is the **rightmost** bit, worth 1. Decide which thing is bit 0 and stick to it."),
]

COMPLEXITY = [
 ["`&`, `|`, `^`, `<<`, `>>`, popcount", "O(1)"],
 ["Every subset of `n` things", "O(2^n), or O(2^n * n) when each subset is read bit by bit"],
 ["XOR of `n` numbers", "O(n) time, O(1) memory"],
 ["`bitset` of `N` flags", "`N / 8` bytes"],
 ["`seen.count()`", "O(N / 64) - very fast"],
]

EXERCISE = {
    "title": "The best buy under a budget",
    "call": "bestUnder",
    "text": [
        "You may buy any group of the items, each at most once. Return the largest total price that "
        "is not above `budget`. There are at most 15 items, so try every group as a bitmask (section "
        "3).",
    ],
    "code": r"""int bestUnder(vector<int> prices, int budget) {
    int n = prices.size();
    int best = 0;
    // your code here

    return best;
}""",
    "tests": [
        (["{3, 5, 9}", "8"], "8"),
        (["{4}", "3"], "0"),
        (["{1, 2, 4, 8}", "11"], "11"),
        (["{6, 6, 6}", "13"], "12"),
        (["{7, 3, 2, 9}", "100"], "21"),
        (["{3, 5, 9}", "10"], "9"),
    ],
    "hint": "`for (int mask = 0; mask < (1 << n); mask++)`: add up `prices[i]` for every `i` with "
            "`(mask >> i) & 1`. If that sum fits the budget, keep the biggest.",
    "solution": r"""int bestUnder(vector<int> prices, int budget) {
    int n = prices.size();
    int best = 0;
    for (int mask = 0; mask < (1 << n); mask++) {
        int sum = 0;
        for (int i = 0; i < n; i++) {
            if ((mask >> i) & 1) {
                sum += prices[i];
            }
        }
        if (sum <= budget) {
            best = max(best, sum);
        }
    }
    return best;
}""",
}
