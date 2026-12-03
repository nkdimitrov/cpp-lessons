# -*- coding: utf-8 -*-
"""Lesson 20 - Number theory I. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "20_Number_Theory_I"
LEGACY_DONE_KEY = ["cpp_done_23_Number_Theory_I", "cpp_done_25_Number_Theory_I"]
BRAND = "Lesson 20 · Divisors, primes and GCD"
FOOTER = ("Lesson 20 · C++17 number theory I. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Number theory I - divisors, primes and GCD"
SUBTITLE = ("Lesson 20 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("div", "1. Divisors", [
 ("p", "`d` **divides** `n` when `n % d == 0`. Divisors come in pairs: `d` and `n / d`. One of "
       "the two is at most the square root of `n`, so a loop up to the square root finds them "
       "all:"),
 ("code", """int cnt = 0;                         // how many divisors n has
for (long long d = 1; d * d <= n; d++) {
    if (n % d == 0) {
        cnt++;                       // d
        if (d != n / d) cnt++;       // and its partner n / d
    }
}"""),
 ("p", "For `n = 36` the pairs are 1-36, 2-18, 3-12, 4-9 and 6-6. The square 6 is its own "
       "partner, which is why `d != n / d` is checked."),
 ("fig", "cells", {"cells": [1, 2, 3, 4, 6, 9, 12, 18, 36], "gap": 6, "hi": {"b": [0, 1, 2, 3], "a": [4]},
                   "arcs": [[0, 8, "", "b-", "below"], [1, 7, "", "b-", "below"], [2, 6, "", "b-", "below"],
                            [3, 5, "", "b-", "below"]],
                   "spans": [[0, 4, "up to the square root, 6", "b", "above"]]},
  "The divisors of 36 pair up as `d` and `36 / d`. The smaller one of each pair (blue) is at most 6, "
  "so the loop can stop at the square root."),
 ("p", "The same loop solves \"write `x` as a product `p * q`\": every divisor `d` up to the "
       "square root gives the pair `d` and `x / d`."),
]),

# ---------------------------------------------------------------- 2
("prime", "2. Primes", [
 ("p", "A **prime** has exactly two divisors: 1 and itself. 2, 3, 5, 7, 11, ... To test one "
       "number, look for a divisor up to its square root:"),
 ("code", """bool is_prime(long long n) {
    if (n < 2) return false;
    for (long long d = 2; d * d <= n; d++)
        if (n % d == 0) return false;
    return true;
}"""),
 ("p", "One test costs up to `sqrt(n)` steps. For **all** the numbers up to `N` at once there is "
       "a much faster way, the sieve of Eratosthenes - it has a lesson of its own, lesson 21."),
]),

# ---------------------------------------------------------------- 3
("base", "3. Other bases", [
 ("p", "In base 10 the last digit of `n` is `n % 10`, and `n / 10` removes it. In base `b` the "
       "same is true with `b`. Digits above 9 are written as letters: `A` = 10, `B` = 11, ... "
       "up to `Z` = 35 in base 36."),
 ("code", """string to_base(long long n, int b) {
    if (n == 0) return "0";
    string s = "";
    while (n > 0) {
        int d = n % b;
        if (d < 10) s += char('0' + d);
        else s += char('A' + d - 10);
        n /= b;
    }
    reverse(s.begin(), s.end());     // the digits came out last first
    return s;
}
// to_base(10, 2) = "1010", to_base(255, 16) = "FF\""""),
 ("p", "Back to a number: start from 0 and, for every digit from the left, multiply by `b` and "
       "add the digit - `r = r * b + d`."),
]),

# ---------------------------------------------------------------- 4
("gcd", "4. gcd and lcm", [
 ("p", "The **greatest common divisor** `gcd(a, b)` is the largest number dividing both. Euclid's "
       "rule from lesson 18 also works as a loop, and C++17 has it ready in `<numeric>` as "
       "`gcd(a, b)`:"),
 ("code", """long long g(long long a, long long b) {
    while (b != 0) {
        long long r = a % b;
        a = b;
        b = r;
    }
    return a;
}"""),
 ("fig", "flow", {"steps": ["48, 18", "18, 12", "12, 6", "6, 0"], "k": {3: "g"},
                  "notes": {0: "48 % 18 = 12", 1: "18 % 12 = 6", 2: "12 % 6 = 0"}},
  "Euclid's rule on `a = 48, b = 18`: `(a, b)` becomes `(b, a % b)` until `b` is 0. Then `a = 6` is the gcd."),
 ("p", "The **least common multiple** - the first moment two cycles meet again - is "
       "`lcm(a, b) = a / gcd(a, b) * b`. Divide **first**: `a * b` may overflow even when the "
       "answer fits."),
 ("p", "For many numbers, combine them one by one: `L = lcm(L, a[i])`. Buses every 4, 6 and "
       "10 minutes leave together every `lcm(4, 6, 10) = 60` minutes."),
]),

# ---------------------------------------------------------------- 5
("factor", "5. Breaking a number into primes", [
 ("p", "Every number is a product of primes in exactly one way: `360 = 2^3 * 3^2 * 5`. Divide "
       "out each factor while you can; what is left at the end, if more than 1, is one last "
       "prime:"),
 ("code", """for (long long p = 2; p * p <= n; p++) {
    int e = 0;
    while (n % p == 0) { n /= p; e++; }
    if (e > 0) cout << p << '^' << e << ' ';
}
if (n > 1) cout << n << "^1";"""),
 ("fig", "tree", {"tree": "360[2,180[2,90[2,45[3,15[3,5]]]]]", "sx": 0.9, "sy": 0.8, "r": 17,
                  "hi": {"g": ["2", "2#2", "2#3", "3", "3#2", "5"]}},
  "Dividing out the primes of 360 one at a time: `360 = 2 * 2 * 2 * 3 * 3 * 5 = 2^3 * 3^2 * 5`."),
 ("p", "The factorisation tells you a lot. A divisor of `360` takes 2 zero to three times, 3 "
       "zero to two times and 5 zero or one time - so `360` has `(3 + 1) * (2 + 1) * (1 + 1) = 24` "
       "divisors."),
 ("p", "For a product of many numbers, factorise each one and **add** the exponents in an array "
       "`e[p]`. You never need to compute the huge product itself."),
]),

]

CHEATSHEET = [
 ("Does `d` divide `n`?", "`n % d == 0`"),
 ("All divisors", "`for (d = 1; d * d <= n; d++)`, take `d` and `n / d`"),
 ("Is `n` prime?", "no divisor from 2 while `d * d <= n`"),
 ("`n` in base `b`", "digits `n % b`, then `n /= b`, then reverse"),
 ("Base `b` to a number", "`r = r * b + d` for each digit from the left"),
 ("gcd", "`while (b) { r = a % b; a = b; b = r; }` or `gcd(a, b)` from `<numeric>`"),
 ("lcm", "`a / gcd(a, b) * b` - divide first"),
 ("Factorise", "divide by `p` while you can, up to `p * p <= n`; a leftover `> 1` is prime"),
 ("Number of divisors", "product of `(e + 1)` over the prime exponents"),
]

PITFALLS = [
 ("Counting the square root twice.",
  "For `n = 36`, `d = 6` and `n / d = 6` are the same divisor. Check `d != n / d`."),
 ("`1` called prime.",
  "1 has only one divisor. `is_prime` must return `false` for every `n < 2`."),
 ("`d * d` overflowing.",
  "For `n` near `10^18`, `d` near `10^9` makes `d * d` too big for `int`. Use `long long d`."),
 ("`a * b / gcd` overflowing.",
  "Write `a / gcd(a, b) * b`. The division is exact, so nothing is lost."),
 ("Forgetting the last prime factor.",
  "After the loop, `n` may still be a prime bigger than the square root (like 7 in `28`). Check "
  "`n > 1`."),
]

COMPLEXITY = [
 ["All divisors of `n`, or a prime test", "O(sqrt n)"],
 ["A prime test for every number up to `N`", "O(N sqrt N) - too slow for big `N`; lesson 21 sieves instead"],
 ["Converting to base `b`", "O(number of digits)"],
 ["gcd(a, b)", "O(log) - very few steps"],
 ["Factorising `n` by trial division", "O(sqrt n)"],
]

EXERCISE = {
    "title": "Count the divisors",
    "call": "countDivisors",
    "text": [
        "Return how many divisors `n` has, 1 and `n` included. Go only while `d * d <= n` and count "
        "`d` and `n / d` together (section 1). The tests go up to `n = 1 000 000 000`, where a loop "
        "up to `n` is too slow.",
    ],
    "code": r"""int countDivisors(int n) {
    int count = 0;
    // your code here

    return count;
}""",
    "tests": [
        (["12"], "6"),
        (["1"], "1"),
        (["36"], "9"),
        (["13"], "2"),
        (["1000000000"], "100"),
        (["735134400"], "1344"),
    ],
    "hint": "`for (int d = 1; d * d <= n; d++)`: when `n % d == 0`, count 2 for the pair `d` and `n / "
            "d`, but only 1 if `d * d == n`.",
    "solution": r"""int countDivisors(int n) {
    int count = 0;
    for (int d = 1; d * d <= n; d++) {
        if (n % d == 0) {
            if (d * d == n) {
                count += 1;
            } else {
                count += 2;
            }
        }
    }
    return count;
}""",
}
