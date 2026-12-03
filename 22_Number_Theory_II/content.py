# -*- coding: utf-8 -*-
"""Lesson 22 - Number theory II. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "22_Number_Theory_II"
LEGACY_DONE_KEY = ["cpp_done_25_Number_Theory_II", "cpp_done_26_Number_Theory_II"]
BRAND = "Lesson 22 · Remainders and fast powers"
FOOTER = ("Lesson 22 · C++17 number theory II. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Number theory II - remainders, fast powers and cycles"
SUBTITLE = ("Lesson 22 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("rem", "1. Keep only the remainder", [
 ("p", "When a problem asks only for a **remainder** - the last digit, the last three digits, "
       "\"the answer modulo `m`\" - you never need the huge number itself. Two rules make that "
       "possible:"),
 ("code", """// (a + b) % m  is the same as  ((a % m) + (b % m)) % m
// (a * b) % m  is the same as  ((a % m) * (b % m)) % m"""),
 ("p", "So you may take `% m` after **every** step, and the numbers stay small. The last digit "
       "of `1 + 2^2 + 3^3 + ... + n^n`:"),
 ("code", """int total = 0;
for (int i = 1; i <= n; i++) {
    int p = 1;
    for (int j = 0; j < i; j++) p = p * (i % 10) % 10;   // i^i, last digit only
    total = (total + p) % 10;
}"""),
 ("p", "A number with 1000 digits does not fit in any type, but its remainder does: read it as "
       "a string and go digit by digit, `r = (r * 10 + d) % m`."),
 ("p", "Fractions too: to wait for an event every `720 / 11` minutes, count in **elevenths** of a "
       "minute - then everything is a whole number again, and `%` works."),
]),

# ---------------------------------------------------------------- 2
("neg", "2. Subtraction and negative numbers", [
 ("p", "In C++, `%` of a negative number is negative or zero: `-7 % 3` is `-1`, not `2`. After a "
       "subtraction, push the result back into `0 .. m - 1`:"),
 ("code", """long long x = (a - b) % m;      // may be negative
x = (x + m) % m;                 // now 0 <= x < m

// the same in one line, for any x:
long long r = ((x % m) + m) % m;"""),
 ("p", "This matters for times too: 20 minutes **before** 00:10 is `((10 - 20) % 1440 + 1440) % "
       "1440 = 1430`, that is 23:50."),
]),

# ---------------------------------------------------------------- 3
("pow", "3. Powers, fast", [
 ("p", "`a^k` with a loop takes `k` steps - too slow for `k = 10^18`. Halve the exponent instead: "
       "`a^10 = (a^5)^2` and `a^5 = a * a^4`. The loop version looks at `k` in binary:"),
 ("code", """long long power(long long a, long long k, long long m) {
    long long r = 1;
    a %= m;
    while (k > 0) {
        if (k % 2 == 1) r = r * a % m;   // this bit of k is 1: use the current a
        a = a * a % m;                   // a, a^2, a^4, a^8, ...
        k /= 2;
    }
    return r;
}
// power(3, 13, 100) = 3^13 % 100 = 1594323 % 100 = 23"""),
 ("fig", "cells", {"cw": 46, "rows": [
     {"label": "bit of 13", "cells": [1, 0, 1, 1], "hi": {"g": [0, 2, 3], "d": [1]}},
     {"label": "a", "cells": ["3", "3^2", "3^4", "3^8"], "hi": {"g": [0, 2, 3], "d": [1]}}]},
  "`13 = 1 + 4 + 8`, so `3^13 = 3 * 3^4 * 3^8`. Each step squares `a`; when the bit of `k` is 1, `a` is "
  "multiplied into `r`."),
 ("p", "Only about 60 steps for any `k` up to `10^18`. The values stay below `m`, so `r * a` "
       "and `a * a` fit in `long long` as long as `m` is at most about `3 * 10^9`."),
]),

# ---------------------------------------------------------------- 4
("cycle", "4. Remainders repeat", [
 ("p", "Look at the last digit of the powers of 2: 2, 4, 8, 6, 2, 4, 8, 6, ... It repeats every "
       "4 steps. So the last digit of `2^k` is the `(k - 1) % 4`-th entry of `{2, 4, 8, 6}`, "
       "counting from 0, for `k >= 1`."),
 ("fig", "ring", {"cells": [2, 4, 8, 6], "R": 46, "hi": {"a": [0]},
                  "arcs": [[0, 1, "b", "* 2"], [1, 2, "b", "* 2"], [2, 3, "b", "* 2"], [3, 0, "b", "* 2"]],
                  "center": "last\ndigit"},
  "The last digit of `2, 4, 8, 16, 32, ...`: doubling and keeping the last digit goes round "
  "2, 4, 8, 6 forever."),
 ("p", "Anything built step by step from remainders must repeat sooner or later, because there "
       "are only `m` remainders (lesson 10, section 4). Some useful cycles:"),
 ("table", ["Sequence", "Repeats every"], [
   ["last digit of `a^k`", "at most 4 steps"],
   ["digital root of `1, 2, 3, ...` (add the digits until one is left)", "9 steps: 1, 2, ..., 9"],
   ["Fibonacci numbers modulo `m`", "some period - find it by remembering pairs"],
 ]),
 ("p", "The digital root has a formula: for `n >= 1` it is `(n - 1) % 9 + 1`. So a sum of digital "
       "roots over `1..n` is `n / 9` full rounds of `1 + 2 + ... + 9 = 45`, plus a short tail."),
 ("p", "For Fibonacci modulo `m`, the state is the **pair** of the last two values. The pair "
       "`(0, 1)` always comes back; the step at which it does is the period, and `F(n) % m` "
       "equals `F(n % period) % m`."),
]),

# ---------------------------------------------------------------- 5
("big", "5. \"Print the answer modulo 10^9 + 7\"", [
 ("p", "When the true answer is astronomically large, the statement asks for its remainder "
       "modulo a fixed number, often `1 000 000 007`. Rules of thumb:"),
 ("list", ["store everything in `long long`;",
           "take `% MOD` after every `+` and every `*`;",
           "two values below `10^9 + 7` multiply to less than `1.1 * 10^18` - that fits;",
           "after a `-`, add `MOD` before taking `%` again (section 2)."]),
 ("code", """const long long MOD = 1000000007;
long long ways = 1;
for (int i = 1; i <= n; i++)
    ways = ways * i % MOD;        // n! modulo 10^9 + 7"""),
 ("note", "Division does not work like this: `(a / b) % m` is not `(a % m) / (b % m)`. Avoid "
          "dividing, or divide while the numbers are still exact."),
]),

]

CHEATSHEET = [
 ("Sum, remainder only", "`s = (s + x) % m` after every step"),
 ("Product, remainder only", "`p = p * x % m` after every step, in `long long`"),
 ("Remainder of a huge number as a string", "`r = (r * 10 + d) % m` digit by digit"),
 ("Always `0..m-1`", "`((x % m) + m) % m`"),
 ("Fast power", "`while (k) { if (k % 2) r = r * a % m; a = a * a % m; k /= 2; }`"),
 ("Last digit of `a^k`", "repeats with period at most 4"),
 ("Digital root of `n`", "`(n - 1) % 9 + 1`"),
 ("Fibonacci modulo `m`", "find the period of the pairs, then use `n % period`"),
 ("Answer modulo `10^9 + 7`", "`long long`, `% MOD` after every `+` and `*`"),
 ("Division", "not with remainders - divide only exact numbers"),
]

PITFALLS = [
 ("Taking `%` only at the end.",
  "By then the number has already overflowed. Take `%` after every step."),
 ("A negative remainder.",
  "`(a - b) % m` can be negative in C++. Add `m` and take `%` again."),
 ("`int` in a product.",
  "`a * b % m` with `int` overflows long before `m`. Use `long long` for both."),
 ("Dividing remainders.",
  "`(a / b) % m` is not `(a % m) / (b % m)`. Keep divisions out of the remainder world."),
 ("A cycle that does not start at the beginning.",
  "Some sequences enter a cycle only after a few steps. Remember the step when each state was "
  "first seen, as in lesson 10."),
]

COMPLEXITY = [
 ["`+`, `*`, `%` on `long long`", "O(1)"],
 ["Remainder of a number with `d` digits", "O(d)"],
 ["Fast power `a^k % m`", "O(log k) - about 60 steps"],
 ["The same power with a plain loop", "O(k)"],
 ["Finding a period among `m` remainders", "O(m) - or O(m^2) for pairs in the worst case"],
]

EXERCISE = {
    "title": "A fast power",
    "call": "powMod",
    "text": [
        "Return `a` to the power `k`, modulo `m`: the remainder when `a^k` is divided by `m`. `k` can "
        "be as big as `10^18`, so multiplying `k` times is far too slow. Square and halve instead "
        "(section 3).",
    ],
    "code": r"""long long powMod(long long a, long long k, long long m) {
    long long result = 1 % m;
    a %= m;
    // your code here

    return result;
}""",
    "tests": [
        (["2", "10", "1000"], "24"),
        (["3", "0", "7"], "1"),
        (["5", "3", "13"], "8"),
        (["2", "1000000000", "1000000007"], "140625001"),
        (["10", "1000000000000000000", "1000000007"], "2401"),
        (["7", "1", "1"], "0"),
    ],
    "hint": "`while (k > 0)`: if `k` is odd, `result = result * a % m;`. Then `a = a * a % m;` and `k "
            "/= 2;`.",
    "solution": r"""long long powMod(long long a, long long k, long long m) {
    long long result = 1 % m;
    a %= m;
    while (k > 0) {
        if (k % 2 == 1) {
            result = result * a % m;
        }
        a = a * a % m;
        k /= 2;
    }
    return result;
}""",
}
