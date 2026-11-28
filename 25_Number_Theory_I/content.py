# -*- coding: utf-8 -*-
"""Lesson 25 - Number theory I. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "25_Number_Theory_I"
BRAND = "Lesson 25 · Divisors, primes and GCD"
FOOTER = ("Lesson 25 · C++17 number theory I. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Number theory I - divisors, primes and GCD"
SUBTITLE = ("Lesson 25 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("div", "1. Divisors", [
 ("p", "`d` **divides** `n` when `n % d == 0`. Divisors come in pairs: `d` and `n / d`. One of "
       "the two is at most the square root of `n`, so a loop up to the square root finds them "
       "all (lesson 16):"),
 ("code", """int cnt = 0;                         // how many divisors n has
for (long long d = 1; d * d <= n; d++) {
    if (n % d == 0) {
        cnt++;                       // d
        if (d != n / d) cnt++;       // and its partner n / d
    }
}"""),
 ("p", "For `n = 36` the pairs are 1-36, 2-18, 3-12, 4-9 and 6-6. The square 6 is its own "
       "partner, which is why `d != n / d` is checked."),
 ("p", "The same loop solves \"write `x` as a product `p * q`\": every divisor `d` up to the "
       "square root gives the pair `d` and `x / d`."),
]),

# ---------------------------------------------------------------- 2
("prime", "2. Primes and the sieve", [
 ("p", "A **prime** has exactly two divisors: 1 and itself. 2, 3, 5, 7, 11, ... To test one "
       "number, look for a divisor up to its square root:"),
 ("code", """bool is_prime(long long n) {
    if (n < 2) return false;
    for (long long d = 2; d * d <= n; d++)
        if (n % d == 0) return false;
    return true;
}"""),
 ("p", "For **all** numbers up to `N`, the **sieve of Eratosthenes** is much faster. Start with "
       "everything marked prime; for each prime `p`, cross out its multiples:"),
 ("code", """const int N = 1000000;
bool comp[N + 1];                   // comp[x] = true: x is not prime

comp[0] = comp[1] = true;
for (long long p = 2; p * p <= N; p++)
    if (!comp[p])
        for (long long m = p * p; m <= N; m += p)
            comp[m] = true;"""),
 ("p", "Crossing out starts at `p * p`, because smaller multiples were already crossed out by "
       "smaller primes. Add a prefix count (lesson 20) and \"how many primes are there between "
       "`a` and `b`?\" takes one step."),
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
       "rule from lesson 15 also works as a loop, and C++17 has it ready in `<numeric>` as "
       "`gcd(a, b)`:"),
 ("code", """long long g(long long a, long long b) {
    while (b != 0) {
        long long r = a % b;
        a = b;
        b = r;
    }
    return a;
}"""),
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
 ("All primes up to `N`", "the sieve: for each prime `p`, cross out `p * p, p * p + p, ...`"),
 ("Primes in `a..b` many times", "sieve, then prefix count"),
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
  "1 has only one divisor. Start the sieve with `comp[0] = comp[1] = true`."),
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
 ["The sieve up to `N`", "about O(N log log N) - almost O(N)"],
 ["Converting to base `b`", "O(number of digits)"],
 ["gcd(a, b)", "O(log) - very few steps"],
 ["Factorising `n` by trial division", "O(sqrt n)"],
]
