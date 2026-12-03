# -*- coding: utf-8 -*-
"""Lesson 21 - The sieve of Eratosthenes. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "21_Sieve"
LEGACY_DONE_KEY = ["cpp_done_24_Sieve", "cpp_done_50_Sieve"]
BRAND = "Lesson 21 · The sieve"
FOOTER = ("Lesson 21 · C++17 the sieve of Eratosthenes. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 The sieve of Eratosthenes - all the primes at once"
SUBTITLE = ("Lesson 21 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("cross", "1. Crossing out multiples", [
 ("p", "Lesson 20 tested one number by looking for a divisor up to its square root. Doing that "
       "for every number up to `10^7` takes more than a billion steps - far too slow."),
 ("p", "The Greek mathematician Eratosthenes had a better idea. Write down all the numbers from "
       "2 to `N`. The first number that is not crossed out is a prime. Cross out all its "
       "multiples, then move on to the next number that is still standing."),
 ("p", "Up to 30: 2 is prime, so cross out 4, 6, 8, ..., 30. 3 is prime, so cross out 6, 9, "
       "12, ..., 30. 4 is crossed out - skip it. 5 is prime, so cross out 10, 15, 20, 25, 30. "
       "What is left is every prime up to 30: 2 3 5 7 11 13 17 19 23 29."),
 ("fig", "grid", {"cells": [[r * 10 + c + 1 for c in range(10)] for r in range(3)], "cw": 32,
                  "hi": {"g": [((p - 1) // 10, (p - 1) % 10) for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)],
                         "d": [(0, 0)],
                         "dx": [((x - 1) // 10, (x - 1) % 10) for x in range(4, 31)
                                if x not in (5, 7, 11, 13, 17, 19, 23, 29)]}},
  "The sieve up to 30. The multiples of 2, 3 and 5 are crossed out. The numbers still standing (green) "
  "are the primes."),
 ("code", """const int N = 1000000;
bool comp[N + 1];                    // comp[x] = true: x is crossed out

int main() {
    comp[0] = comp[1] = true;        // 0 and 1 are not prime
    for (int p = 2; p <= N; p++)
        if (!comp[p])                // never crossed out: p is prime
            for (int m = 2 * p; m <= N; m += p)
                comp[m] = true;
}"""),
 ("p", "Why `comp` (\"composite\") and not `prime`? An array outside `main` starts full of "
       "`false` (lesson 03), so \"not crossed out yet\" costs nothing to set up."),
]),

# ---------------------------------------------------------------- 2
("fast", "2. Making it fast", [
 ("p", "Two small changes make the sieve much faster:"),
 ("list", ["**Start crossing at `p * p`.** The smaller multiples `2 * p`, `3 * p`, ... were "
           "already crossed out by 2, 3, ... For 5, crossing starts at 25.",
           "**Stop when `p * p > N`.** A number up to `N` that is not prime has a divisor no "
           "bigger than its square root, so it is already crossed out."]),
 ("code", """comp[0] = comp[1] = true;
for (int p = 2; p * p <= N; p++)
    if (!comp[p])
        for (int m = p * p; m <= N; m += p)
            comp[m] = true;"""),
 ("fig", "cells", {"cells": [10, 15, 20, 25, 30, 35, 40, 45, 50], "gap": 6, "hi": {"dx": [0, 1, 2], "a": [3]},
                   "ptrs": [[3, "5 * 5"]], "spans": [[0, 2, "crossed out by 2 or 3", "d", "above"]]},
  "The multiples of 5. Those below `5 * 5` were already crossed out by a smaller prime, so the crossing "
  "can start at 25."),
 ("p", "How much work is that? 2 crosses out about `N / 2` numbers, 3 about `N / 3`, 5 about "
       "`N / 5`, and so on over the primes. All together it is only a few times `N` - a sieve up "
       "to `10^7` runs well under a second, and `bool comp[10000001]` takes 10 MB."),
 ("p", "After the sieve, \"is `x` prime?\" is one step: `!comp[x]`."),
]),

# ---------------------------------------------------------------- 3
("count", "3. Counting primes", [
 ("p", "\"How many primes are there between `a` and `b`?\", asked many times. Add a prefix count "
       "(lesson 13): `pc[x]` is the number of primes from 1 to `x`."),
 ("code", """int pc[N + 1];                       // pc[x]: primes from 1 to x

pc[0] = 0;
for (int x = 1; x <= N; x++)
    pc[x] = pc[x - 1] + (comp[x] ? 0 : 1);

cout << pc[b] - pc[a - 1] << '\\n';   // primes in a..b, for a >= 1"""),
 ("p", "Up to 10 there are 4 primes (2, 3, 5, 7) and up to 20 there are 8, so between 11 and 20 "
       "there are `pc[20] - pc[10] = 4`: 11, 13, 17 and 19."),
]),

# ---------------------------------------------------------------- 4
("list", "4. A list of the primes", [
 ("p", "Often you need the primes themselves, one after another. After sieving, collect them in "
       "a vector:"),
 ("code", """vector<int> pr;
for (int x = 2; x <= N; x++)
    if (!comp[x]) pr.push_back(x);
// pr = 2, 3, 5, 7, 11, ... - 78498 primes up to 10^6"""),
 ("p", "The loop goes all the way to `N`, not just to the square root: the primes above the "
       "square root are never visited by the sieve's outer loop, but they are still primes."),
 ("p", "The list is sorted, so earlier tools work on it. Can `n` be written as the sum of two "
       "primes? Put a finger at each end of the list (lesson 14). Does the prime `p` have a "
       "multiple between `a` and `b`? The first multiple that is at least `a` is "
       "`(a + p - 1) / p * p` (rounding up, lesson 02) - check whether it is at most `b`."),
]),

# ---------------------------------------------------------------- 5
("more", "5. Sieving more than yes or no", [
 ("p", "The same double loop - for every `d`, visit its multiples - fills other tables for every "
       "number at once. Every `d` divides `d, 2d, 3d, ...`, so give each of them one point, or "
       "add `d` to their sum:"),
 ("code", """int cnt[N + 1];                      // cnt[x]: how many divisors x has
int sum[N + 1];                      // sum[x]: the sum of the divisors of x

for (int d = 1; d <= N; d++)
    for (int m = d; m <= N; m += d) {
        cnt[m]++;
        sum[m] += d;
    }"""),
 ("p", "That is `N / 1 + N / 2 + N / 3 + ...` steps, about `N * ln N` - some 14 million for "
       "`N = 10^6`. For example `cnt[12] = 6` (1, 2, 3, 4, 6, 12) and `sum[12] = 28`."),
 ("p", "**The largest prime factor.** Run the sieve, and when `p` is prime, write `p` into every "
       "multiple. Bigger primes come later and write over smaller ones, so at the end `big[x]` is "
       "the largest prime that divides `x`:"),
 ("code", """int big[N + 1];                      // big[x]: the largest prime factor of x

for (int p = 2; p <= N; p++)
    if (big[p] == 0)                 // nothing was written here: p is prime
        for (int m = p; m <= N; m += p)
            big[m] = p;"""),
 ("p", "Put `np[m]++` in the same inner loop and `np[x]` counts the **different** primes that "
       "divide `x`: `np[12] = 2` (2 and 3)."),
]),

# ---------------------------------------------------------------- 6
("when", "6. Sieve or test?", [
 ("p", "The sieve needs an array as long as the largest number. Up to about `10^7` that is fine. "
       "For one huge number, test it alone:"),
 ("table", ["The question", "The tool"], [
   ["is one number prime, up to `10^18`", "the test from lesson 20: divisors while `d * d <= n`"],
   ["many questions about numbers up to `10^7`", "the sieve once, then look up"],
   ["how many primes in `a..b`, many times", "the sieve and a prefix count"],
   ["divisor counts or sums for every number", "the divisor loop, about `N * ln N` steps"],
 ]),
]),

]

CHEATSHEET = [
 ("Sieve", "`if (!comp[p]) for (m = p * p; m <= N; m += p) comp[m] = true;`"),
 ("0 and 1", "`comp[0] = comp[1] = true`"),
 ("Outer loop", "`for (p = 2; p * p <= N; p++)`"),
 ("Is `x` prime?", "`!comp[x]` - one step"),
 ("Primes in `a..b`", "`pc[b] - pc[a - 1]`, with `pc[x] = pc[x - 1] + (comp[x] ? 0 : 1)`"),
 ("List of the primes", "`for (x = 2; x <= N; x++) if (!comp[x]) pr.push_back(x);`"),
 ("First multiple of `p` from `a`", "`(a + p - 1) / p * p`"),
 ("Divisor counts and sums", "`for (d = 1; d <= N; d++) for (m = d; m <= N; m += d)`"),
 ("Largest prime factor", "write `p` into every multiple of every prime `p`"),
 ("Different primes of `x`", "`np[m]++` for every multiple `m` of every prime"),
]

PITFALLS = [
 ("`1` called prime.",
  "Nothing crosses out 0 and 1. Set `comp[0] = comp[1] = true` before the loop."),
 ("Crossing out the prime itself.",
  "Starting the inner loop at `m = p` marks `p` as not prime. Start at `p * p` (or `2 * p`)."),
 ("The sieve array inside `main`.",
  "`bool comp[10000001]` inside `main` is too big for the stack and the program crashes. "
  "Declare it outside `main`."),
 ("Collecting primes only up to the square root.",
  "With the fast outer loop `p * p <= N`, primes above the square root are never visited. "
  "Collect the list in a separate loop up to `N`."),
 ("Sieving again for every question.",
  "One sieve costs a few times `N`. Doing it for each of `10^5` questions is far too slow. "
  "Sieve once, before reading the questions."),
]

COMPLEXITY = [
 ["Prime test for one number", "O(sqrt n)"],
 ["The sieve up to `N`", "about O(N log log N) - a few times `N`"],
 ["Is `x` prime, after the sieve", "O(1)"],
 ["Primes in `a..b` with a prefix count", "O(1) per question, after O(N) to build"],
 ["Divisor counts or sums for every number", "O(N log N)"],
]

EXERCISE = {
    "title": "Count the primes",
    "call": "countPrimes",
    "text": [
        "Return how many prime numbers there are from 1 to `n`, with the sieve of Eratosthenes "
        "(sections 1 to 3). The tests go up to `n = 100 000`.",
    ],
    "code": r"""bool composite[100001];

int countPrimes(int n) {
    int count = 0;
    // your code here

    return count;
}""",
    "tests": [
        (["10"], "4"),
        (["1"], "0"),
        (["2"], "1"),
        (["100"], "25"),
        (["100000"], "9592"),
    ],
    "hint": "Cross out 0 and 1. For `p` from 2 while `p * p <= n`: if `p` is not crossed out, cross "
            "out `p * p`, `p * p + p`, ... up to `n`. Then count the numbers from 2 to `n` that are "
            "left.",
    "solution": r"""bool composite[100001];

int countPrimes(int n) {
    int count = 0;
    composite[0] = composite[1] = true;
    for (int p = 2; p * p <= n; p++) {
        if (!composite[p]) {
            for (int m = p * p; m <= n; m += p) {
                composite[m] = true;
            }
        }
    }
    for (int x = 2; x <= n; x++) {
        if (!composite[x]) {
            count++;
        }
    }
    return count;
}""",
}
