# -*- coding: utf-8 -*-
"""Lesson 25 - Sorting techniques. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "25_Sorting_Techniques"
LEGACY_DONE_KEY = ["cpp_done_28_Sorting_Techniques", "cpp_done_24_Sorting_Techniques"]
BRAND = "Lesson 25 · Sorting techniques"
FOOTER = ("Lesson 25 · C++17 sorting techniques. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Sorting techniques - the right key, events and pairs of items"
SUBTITLE = ("Lesson 25 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("key", "1. Sort by a worked-out key", [
 ("p", "Lesson 07 sorted numbers by their value. Often the order you need is decided by "
       "something you **work out** from each item: its digit sum, its distance, its score. Put "
       "that key in `first` and the item in `second` of a `pair` (you met `pair` in lesson 08). "
       "Pairs compare by `first`, and on a tie by `second`, so sorting the pairs does the job:"),
 ("code", """int ds(int x) {                       // digit sum
    int s = 0;
    while (x > 0) { s += x % 10; x /= 10; }
    return s;
}

pair<int, int> p[100005];             // (key, value)
for (int i = 0; i < n; i++) p[i] = {ds(a[i]), a[i]};
sort(p, p + n);                       // by digit sum, then by value
for (int i = 0; i < n; i++) cout << p[i].second << ' ';"""),
 ("p", "Working out the key once per item, before sorting, is faster and simpler than working it "
       "out again inside every comparison."),
]),

# ---------------------------------------------------------------- 2
("rules", "2. Several rules at once", [
 ("p", "When the order has several rules - \"by difference, and on a tie by the shorter one\" - "
       "write them in a compare function (lesson 07), the first rule first. A `struct` glues a few "
       "named values into one item, `x.a` and `x.b` (lesson 30 shows more):"),
 ("code", """struct P { int a, b; };               // a pair of lengths, a <= b

bool cmp(P x, P y) {
    if (x.b - x.a != y.b - y.a) return x.b - x.a < y.b - y.a;   // rule 1
    return x.a < y.a;                                            // rule 2
}

sort(v, v + m, cmp);"""),
 ("p", "If the items are made from the input - every pair of `n` socks, say - build them all in "
       "an array first (about `n * n / 2` of them), then sort that array."),
]),

# ---------------------------------------------------------------- 3
("events", "3. Events in time order", [
 ("p", "People come into a room and leave. When were most people inside? Turn every visit into "
       "two **events**: `(time in, +1)` and `(time out, -1)`. Sort all the events by time and walk "
       "through them, keeping a running count:"),
 ("code", """vector<pair<int, int>> ev;            // (time, +1 or -1)
for (int i = 0; i < n; i++) {
    ev.push_back({in[i], +1});
    ev.push_back({out[i], -1});
}
sort(ev.begin(), ev.end());           // equal times: -1 comes before +1

int now = 0, most = 0;
for (int i = 0; i < (int)ev.size(); i++) {
    now += ev[i].second;
    most = max(most, now);
}"""),
 ("fig", "cells", {"cw": 30, "ch": 22, "rgap": 6, "rows": [
     {"label": "1 to 5", "cells": [""] * 4, "x": 0, "k": "b"},
     {"label": "2 to 7", "cells": [""] * 5, "x": 1, "k": "b"},
     {"label": "4 to 6", "cells": [""] * 2, "x": 3, "k": "b"},
     {"label": "8 to 9", "cells": [""], "x": 7, "k": "b"},
     {"label": "now", "cells": [1, 2, 2, 3, 2, 1, 0, 1], "hi": {"a": [3]}}]},
  "Four visits on a time line. Walking the events in time order, `now` goes up by 1 at every arrival and "
  "down by 1 at every leaving. It reaches 3 between times 4 and 5."),
 ("p", "Sorting pairs puts `-1` before `+1` at the same time, so somebody leaving at 5 and "
       "somebody arriving at 5 are never counted together. If the statement says they do meet, "
       "store the leaving time as `out + 1`."),
 ("p", "The same walk measures the **length covered** by segments: between two neighbouring "
       "events, if `now > 0`, add the gap `ev[i + 1].first - ev[i].first`."),
]),

# ---------------------------------------------------------------- 4
("compare2", "4. A rule that compares two items", [
 ("p", "Glue the numbers 9, 34 and 3 into the largest possible number. Sorting by value fails, "
       "and so does sorting the strings: `\"34\" > \"3\"`, but `343` is smaller than `334`."),
 ("p", "The rule that works compares the two ways of gluing a pair: `a` goes first if `a + b` is "
       "bigger than `b + a`:"),
 ("code", """bool before(string a, string b) {
    return a + b > b + a;             // "3" + "34" = "334" < "343" = "34" + "3"
}

string s[105];
sort(s, s + n, before);               // 9, 34, 3
string r = "";
for (int i = 0; i < n; i++) r += s[i];   // "9343\""""),
 ("fig", "cells", {"rgap": 8, "rows": [
     {"label": "\"3\" + \"34\"", "cells": ["3", "3", "4"], "hi": {"b": [0]}, "note": "334"},
     {"label": "\"34\" + \"3\"", "cells": ["3", "4", "3"], "hi": {"b": [0, 1]}, "k": "g",
      "note": "343 is bigger: 34 goes first"}]},
  "To decide between `\"3\"` and `\"34\"`, glue them both ways and keep the bigger result."),
 ("p", "Such a compare function must be consistent: if `a` goes before `b` and `b` before `c`, "
       "then `a` before `c`. This one is - which is why the trick is safe."),
]),

# ---------------------------------------------------------------- 5
("sum", "5. Sort, then add up all pairs at once", [
 ("p", "The sum of `|x[i] - x[j]|` over all pairs looks like O(n^2). After sorting, each "
       "`x[i]` is bigger than every number before it, so its distance to all of them is "
       "`x[i] * i - (x[0] + ... + x[i - 1])`. Keep that sum as you go:"),
 ("code", """sort(x, x + n);
long long total = 0, before = 0;       // before = x[0] + ... + x[i - 1]
for (int i = 0; i < n; i++) {
    total += (long long)x[i] * i - before;
    before += x[i];
}"""),
 ("fig", "cells", {"label": "x", "cells": [1, 3, 4, 8], "idx": 0, "gap": 14, "hi": {"a": [3], "b": [0, 1, 2]},
                   "arcs": [[3, 0, "7", "a-", "below"], [3, 1, "5", "a-", "below"], [3, 2, "4", "a-", "below"]],
                   "note": "8 * 3 - (1 + 3 + 4) = 16"},
  "After sorting, 8 is bigger than all three numbers before it, so its distances add up to "
  "`8 * 3 - (1 + 3 + 4) = 7 + 5 + 4 = 16`."),
 ("p", "For points on a grid, the Manhattan distance `|x1 - x2| + |y1 - y2|` splits into an "
       "x-part and a y-part: sort the x's, sort the y's, and add the two totals."),
]),

]

CHEATSHEET = [
 ("Order by a worked-out value", "pairs `(key, item)`, then `sort`"),
 ("Several rules", "compare function: first rule, then `return` the tie-breaker"),
 ("Items made from the input", "build them all in an array, then sort"),
 ("Most at once", "events `(time, +1)` / `(time, -1)`, sort, running count"),
 ("Leaving and arriving at the same time", "pairs put `-1` first; use `out + 1` if they should meet"),
 ("Length covered by segments", "between neighbouring events, add the gap while `now > 0`"),
 ("Largest glued number", "`sort(s, s + n, before)` with `a + b > b + a`"),
 ("Sum of all pairwise distances", "sort, then `x[i] * i - (sum before)`"),
 ("Manhattan distances", "x-part and y-part separately"),
]

PITFALLS = [
 ("Working out the key inside the compare function.",
  "It is called about `n log n` times. Work the key out once per item and sort pairs."),
 ("A compare function with `<=`.",
  "`sort` needs \"strictly before\". `return a <= b;` can crash the program on equal items."),
 ("The wrong order of events at the same time.",
  "Decide from the statement whether leaving at 5 and arriving at 5 overlap, and order the "
  "events to match."),
 ("Sorting the strings plainly to glue the largest number.",
  "`\"3\"` before `\"34\"` gives `334`, but `343` is larger. Compare `a + b` with `b + a`."),
 ("Overflow in pairwise sums.",
  "`x[i] * i` can pass two billion. Use `long long`."),
]

COMPLEXITY = [
 ["Sorting `n` items", "O(n log n)"],
 ["Building every pair, then sorting", "O(n^2 log n)"],
 ["Events: sort and sweep", "O(n log n)"],
 ["Comparing glued strings of length `L`", "O(L) per comparison: O(n log n * L)"],
 ["Sum of all pairwise distances after sorting", "O(n)"],
]

EXERCISE = {
    "title": "The largest glued number",
    "call": "largestNumber",
    "text": [
        "Glue all the numbers in `a` together, in any order you like, to make the largest possible "
        "number, and return it as a string. Sort them with your own rule: `x` goes before `y` when `x "
        "+ y > y + x` (section 4).",
    ],
    "code": r"""bool before(string x, string y) {
    // your code here
    return false;
}

string largestNumber(vector<string> a) {
    string result = "";
    // your code here

    return result;
}""",
    "tests": [
        (['{"3", "30", "34", "5", "9"}'], '"9534330"'),
        (['{"10", "2"}'], '"210"'),
        (['{"7"}'], '"7"'),
        (['{"12", "121"}'], '"12121"'),
        (['{"8", "89", "898"}'], '"898988"'),
    ],
    "hint": "In `before`: `return x + y > y + x;`. Then `sort(a.begin(), a.end(), before);` and add "
            "the strings to `result` in that order.",
    "solution": r"""bool before(string x, string y) {
    return x + y > y + x;
}

string largestNumber(vector<string> a) {
    string result = "";
    sort(a.begin(), a.end(), before);
    for (string s : a) {
        result += s;
    }
    return result;
}""",
}
