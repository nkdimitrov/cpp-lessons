# -*- coding: utf-8 -*-
"""Lesson 21 - Two pointers. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "21_Two_Pointers"
BRAND = "Lesson 21 · Two pointers"
FOOTER = ("Lesson 21 · C++17 two pointers and windows. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Two pointers - two fingers that never go back"
SUBTITLE = ("Lesson 21 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("ends", "1. From both ends of a sorted row", [
 ("p", "Is there a pair in a **sorted** array with sum `s`? Checking every pair takes `n * n / 2` "
       "steps. Put one finger `i` on the smallest number and one finger `j` on the largest:"),
 ("list", ["if `a[i] + a[j]` is too small, the only way to grow it is to move `i` right;",
           "if it is too big, move `j` left;",
           "if it is equal, you have found it."]),
 ("code", """sort(a, a + n);
int i = 0, j = n - 1;
bool found = false;
while (i < j) {
    int sum = a[i] + a[j];
    if (sum == s) { found = true; break; }
    if (sum < s) i++;
    else j--;
}"""),
 ("p", "Every step moves one finger one place towards the other, so there are at most `n` steps. "
       "That is the whole idea of **two pointers**: the fingers never move back, so the work is "
       "O(n) instead of O(n^2)."),
]),

# ---------------------------------------------------------------- 2
("window", "2. A window that grows and shrinks", [
 ("p", "A **window** is the piece of the array between a left end `l` and a right end `r`. In "
       "lesson 04 the window had a fixed length. Here it changes: the right end moves forward "
       "one place at a time, and the left end catches up when the window breaks a rule."),
 ("p", "All numbers positive: how many pieces have sum exactly `s`?"),
 ("code", """long long sum = 0, cnt = 0;
int l = 0;
for (int r = 0; r < n; r++) {
    sum += a[r];                 // a[r] joins the window
    while (sum > s) {            // too big: drop numbers from the left
        sum -= a[l];
        l++;
    }
    if (sum == s) cnt++;
}"""),
 ("p", "This only works because the numbers are positive: adding makes the sum bigger, "
       "dropping makes it smaller. With negative numbers that is no longer true, and you need "
       "prefix sums (lesson 20) instead."),
]),

# ---------------------------------------------------------------- 3
("repeat", "3. A window with no repeats", [
 ("p", "Put a counting array (lesson 06) inside the window. It says how many times each value is "
       "in the window **right now**. The longest piece with no value twice:"),
 ("code", """int cnt[1000001];                // values up to 10^6

int best = 0, l = 0;
for (int r = 0; r < n; r++) {
    cnt[a[r]]++;
    while (cnt[a[r]] > 1) {      // a[r] is now twice: shrink from the left
        cnt[a[l]]--;
        l++;
    }
    best = max(best, r - l + 1);
}"""),
 ("p", "The same shape answers \"the longest piece with at most `k` different values\": keep a "
       "counter `diff` of values with `cnt > 0`, and shrink while `diff > k`. For values too big "
       "for an array, use a `map` (lesson 11)."),
]),

# ---------------------------------------------------------------- 4
("countall", "4. Counting all good windows", [
 ("p", "If a window is good, every smaller window inside it is good too (no repeats, sum not too "
       "big...). Then for each right end `r`, the good windows ending at `r` are exactly those "
       "starting at `l, l + 1, ..., r` - that is `r - l + 1` of them:"),
 ("code", """long long total = 0;
// ... inside the loop of section 3, after shrinking:
total += r - l + 1;"""),
 ("p", "Another counting trick: write down the **places** of the special items. Pieces with "
       "exactly `k` zeros are pieces that contain the zeros number `i` to `i + k - 1` from that "
       "list, and nothing else. They may stretch left up to the zero before and right up to the "
       "zero after - and the number of such pieces is (choices on the left) x (choices on the "
       "right)."),
]),

# ---------------------------------------------------------------- 5
("why", "5. When two pointers work", [
 ("p", "Two pointers are allowed when moving a finger forward never needs to be undone:"),
 ("table", ["Works", "Does not work"], [
   ["positive numbers and a sum limit", "negative numbers - the sum can grow again"],
   ["\"no repeats\", \"at most `k` different\"", "\"exactly `k` different\" directly - count \"at most `k`\" minus \"at most `k - 1`\""],
   ["a sorted array and a pair sum", "an unsorted array - sort it first, if positions do not matter"],
 ]),
 ("p", "A useful twist: \"remove a piece from the start and a piece from the end\" means \"keep "
       "one window in the middle\". Search for the window instead."),
]),

]

CHEATSHEET = [
 ("Pair with sum `s` in a sorted array", "`i = 0`, `j = n - 1`; too small `i++`, too big `j--`"),
 ("Window loop", "`for (r = 0; r < n; r++) { add a[r]; while (broken) { remove a[l]; l++; } }`"),
 ("Window length", "`r - l + 1`"),
 ("Sum window", "only with positive numbers"),
 ("No repeats", "`cnt[a[r]]++`, shrink while `cnt[a[r]] > 1`"),
 ("At most `k` different", "count values with `cnt > 0`, shrink while more than `k`"),
 ("Big values in the window", "`map<int, int>` instead of `cnt[]`"),
 ("Count all good windows", "add `r - l + 1` for every `r`"),
 ("Exactly `k` of something", "use the list of their places, or at most `k` minus at most `k - 1`"),
 ("Remove a start and an end piece", "keep one window in the middle"),
]

PITFALLS = [
 ("Using a sum window with negative numbers.",
  "The window may need to grow again after shrinking, and the answer is missed. Use prefix sums "
  "instead."),
 ("Forgetting to take the left value out.",
  "When `l` moves, the window loses `a[l]`: subtract it from the sum, or `cnt[a[l]]--`, before "
  "`l++`."),
 ("Counting windows in `int`.",
  "There are up to `n * (n + 1) / 2` windows - about `5 * 10^9` for `n = 10^5`. Use `long long`."),
 ("Resetting the counting array for every left end.",
  "That makes it O(n^2) again. The array follows the window; it is never cleared."),
 ("Two pointers on unsorted data.",
  "From-both-ends only works on a sorted array. Sort first - if the original positions do not "
  "matter."),
]

COMPLEXITY = [
 ["Pair with sum `s`, sorted array", "O(n), plus O(n log n) to sort"],
 ["A growing and shrinking window", "O(n) - each end moves at most `n` times"],
 ["Window with a counting array inside", "O(n)"],
 ["Window with a `map` inside", "O(n log n)"],
 ["Every pair or every piece instead", "O(n^2)"],
]
