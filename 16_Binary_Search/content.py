# -*- coding: utf-8 -*-
"""Lesson 16 - Binary search. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "16_Binary_Search"
LEGACY_DONE_KEY = "cpp_done_22_Binary_Search"
BRAND = "Lesson 16 · Binary search"
FOOTER = ("Lesson 16 · C++17 binary search. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Binary search - halve it, and halve it again"
SUBTITLE = ("Lesson 16 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("guess", "1. Guess the number", [
 ("p", "I think of a number from 1 to 100. You guess, and I say \"bigger\" or \"smaller\". The "
       "best plan is to guess the **middle**: whatever I answer, half the numbers are gone."),
 ("table", ["Numbers left", "Guesses needed"], [
   ["100", "7"],
   ["1 000 000", "20"],
   ["10^18", "60"],
 ]),
 ("p", "Each guess halves what is left, so `n` numbers need only about `log2(n)` guesses. That is "
       "**binary search**. Lesson 09 used it through `lower_bound`; here you write the loop "
       "yourself, because then it can search for much more than a number in an array."),
]),

# ---------------------------------------------------------------- 2
("first", "2. The first \"yes\"", [
 ("p", "Binary search needs a yes/no question about a number `x` that answers \"no\" for small "
       "`x` and \"yes\" from some point on - and never \"no\" again:"),
 ("code", """// x:        1   2   3   4   5   6   7
// answer:   no  no  no  yes yes yes yes      <- find the first yes"""),
 ("fig", "cells", {"cells": ["no", "no", "no", "yes", "yes", "yes", "yes"], "idx": 1,
                   "hi": {"r": [0, 1, 2], "g": [3, 4, 5, 6]}, "ptrs": [[3, "the first yes", "g"]]},
  "The answers switch from no to yes once and never back. Binary search finds where they switch."),
 ("p", "Keep `lo` and `hi` so that the first yes is always somewhere in `lo..hi`. Look at the "
       "middle: on a yes, the answer is `mid` or to its left; on a no, it is to its right:"),
 ("code", """bool yes(long long x) {
    return x * (x + 1) / 2 >= S;           // is 1 + 2 + ... + x at least S?
}

long long lo = 1, hi = 2000000000;          // the answer is somewhere in lo..hi
while (lo < hi) {
    long long mid = (lo + hi) / 2;
    if (yes(mid)) hi = mid;                 // mid may be the answer: keep it
    else lo = mid + 1;                      // mid is a no: throw it away
}
// lo == hi == the smallest x with yes(x)"""),
 ("fig", "cells", {"cw": 26, "ch": 28, "rgap": 6, "rows": [
     {"cells": list(range(1, 17)), "idx": None, "hi": {"a": [7]}, "note": "mid = 8: no, so lo = 9"},
     {"cells": list(range(1, 17)), "hi": {"d": list(range(0, 8)), "a": [11]}, "note": "mid = 12: yes, so hi = 12"},
     {"cells": list(range(1, 17)), "hi": {"d": list(range(0, 8)) + list(range(12, 16)), "a": [9]},
      "note": "mid = 10: no, so lo = 11"},
     {"cells": list(range(1, 17)), "hi": {"d": list(range(0, 10)) + list(range(12, 16)), "a": [10]},
      "note": "mid = 11: yes, so hi = 11"},
     {"cells": list(range(1, 17)), "hi": {"d": list(range(0, 10)) + list(range(11, 16)), "g": [10]},
      "note": "lo = hi = 11: the answer"}]},
  "Looking for the first yes in 1 to 16 (it is 11). Every look at the middle (orange) throws away half "
  "of what is left (grey)."),
 ("p", "This is the only template you need. It cannot loop forever: `hi = mid` or "
       "`lo = mid + 1` always makes the range smaller."),
]),

# ---------------------------------------------------------------- 3
("sorted", "3. Searching sorted data by hand", [
 ("p", "In a sorted array, the question \"is `a[i] >= v`?\" is no, no, ..., yes, yes. The first "
       "yes is exactly what `lower_bound` finds:"),
 ("code", """int lo = 0, hi = n;                 // hi = n means "every value is smaller than v"
while (lo < hi) {
    int mid = (lo + hi) / 2;
    if (a[mid] >= v) hi = mid;
    else lo = mid + 1;
}
// lo = the first place with a[lo] >= v, or n if there is none"""),
 ("p", "Change `>=` to `>` and you get `upper_bound`. Writing it yourself is worth it when the "
       "array is not stored at all - for example when `a[i]` is worked out from a formula or "
       "from prefix sums (lesson 13)."),
 ("p", "Example: `n` boxes stand side by side, box `i` is `w[i]` wide. Which box is above the "
       "point `x`? The right edges `p[i] = w[1] + ... + w[i]` are sorted, so binary-search the "
       "first `p[i] >= x`."),
]),

# ---------------------------------------------------------------- 4
("answer", "4. Binary search on the answer", [
 ("p", "The strongest use: you cannot work out the answer directly, but for any guess `T` you "
       "**can check** whether it is enough. And if `T` is enough, every bigger `T` is enough too."),
 ("p", "`n` machines; machine `i` makes one item every `t[i]` minutes. What is the least time to "
       "make `m` items? Checking a time `T` is easy: machine `i` makes `T / t[i]` items."),
 ("code", """bool enough(long long T) {
    long long made = 0;
    for (int i = 0; i < n; i++) {
        made += T / t[i];
        if (made >= m) return true;         // stop early - no overflow
    }
    return false;
}

long long lo = 1, hi = 1000000000000000000LL;   // 10^18 is surely enough
while (lo < hi) {
    long long mid = lo + (hi - lo) / 2;
    if (enough(mid)) hi = mid;
    else lo = mid + 1;
}
cout << lo << '\\n';"""),
 ("p", "About 60 checks of `n` steps each - fast even for `n = 10^5`. Many problems that say "
       "\"the smallest possible largest ...\" or \"the least time so that ...\" are solved like "
       "this: guess, check greedily, halve."),
]),

# ---------------------------------------------------------------- 5
("edges", "5. Getting the edges right", [
 ("list", ["**Choose `lo` and `hi` so the answer is surely inside.** If unsure, make `hi` "
           "bigger - it costs only a few more steps.",
           "**Check the very end.** If even `hi` might be a \"no\", test it after the loop and "
           "print \"impossible\".",
           "**Avoid overflow.** With huge `lo` and `hi`, write `mid = lo + (hi - lo) / 2`, and "
           "stop adding inside the check as soon as you have enough.",
           "**For \"the last yes\"** (yes, yes, no, no), search for the first no and subtract 1."]),
 ("note", "If `lo = mid` appears in your loop, it can run forever when `hi = lo + 1`. Stick to "
          "`hi = mid` and `lo = mid + 1`."),
]),

]

CHEATSHEET = [
 ("When", "a yes/no question that is no, no, ..., yes, yes"),
 ("Template", "`while (lo < hi) { mid = (lo + hi) / 2; if (yes(mid)) hi = mid; else lo = mid + 1; }`"),
 ("Result", "`lo` - the first yes"),
 ("First `a[i] >= v` / `a[i] > v`", "the template with `a[mid] >= v` / `a[mid] > v` (like `lower_bound` / `upper_bound`)"),
 ("Nothing found", "`lo == n` in an array; or `yes(hi)` is false"),
 ("Least time, smallest maximum", "binary search on the answer with a greedy check"),
 ("Big ranges", "`long long`, `mid = lo + (hi - lo) / 2`"),
 ("Check with big sums", "return `true` as soon as the sum is enough"),
 ("The last yes", "find the first no, then subtract 1"),
 ("Number of steps", "about `log2(hi - lo)`: 60 for `10^18`"),
]

PITFALLS = [
 ("The question is not monotone.",
  "If the answers go no, yes, no, binary search jumps over the right place. Check that a yes "
  "can never be followed by a no."),
 ("`hi` too small.",
  "If the true answer is bigger than `hi`, the loop returns `hi` and looks correct. Make `hi` "
  "generous and test it."),
 ("An endless loop.",
  "`lo = mid` with `mid = (lo + hi) / 2` never moves when `hi = lo + 1`. Use `lo = mid + 1`."),
 ("Overflow in the check.",
  "Adding `T / t[i]` for a huge `T` passes `10^18` quickly. Stop as soon as the sum is enough."),
 ("Overflow in the middle.",
  "`lo + hi` can pass the `long long` limit near `10^18`. Write `lo + (hi - lo) / 2`."),
]

COMPLEXITY = [
 ["Binary search over a range of `R` values", "O(log R) checks"],
 ["In a sorted array of `n`", "O(log n)"],
 ["On the answer, with a check of O(n)", "O(n log R)"],
 ["Range up to `10^9` / `10^18`", "about 30 / 60 checks"],
 ["Trying every value instead", "O(R) checks - usually far too many"],
]

EXERCISE = {
    "title": "The whole square root",
    "call": "wholeSqrt",
    "text": [
        "Return the largest whole number `r` with `r * r <= n`; for `n = 20` that is 4. Search for "
        "the answer with binary search (sections 4 and 5): find the first `r` with `r * r > n`, then "
        "step back by one.",
        "The tests go up to `n = 2 000 000 000`, so `mid * mid` must be a `long long`.",
    ],
    "code": r"""int wholeSqrt(int n) {
    long long lo = 0, hi = 50000;
    // your code here

    return lo - 1;
}""",
    "tests": [
        (["20"], "4"),
        (["0"], "0"),
        (["1"], "1"),
        (["16"], "4"),
        (["99"], "9"),
        (["2000000000"], "44721"),
    ],
    "hint": "`while (lo < hi)`: take `mid = (lo + hi) / 2`. If `mid * mid > n`, the first yes is "
            "`mid` or to its left: `hi = mid;`. Otherwise `lo = mid + 1;`.",
    "solution": r"""int wholeSqrt(int n) {
    long long lo = 0, hi = 50000;
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (mid * mid > n) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    return lo - 1;
}""",
}
