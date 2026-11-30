# -*- coding: utf-8 -*-
"""Lesson 50 - Practice contests. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "50_Practice_Contests"
LEGACY_DONE_KEY = "cpp_done_17_Practice_Contests"
BRAND = "Lesson 50 · Practice contests"
FOOTER = ("Lesson 50 · C++17 practice contests. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Practice contests - six rounds of three"
SUBTITLE = ("Lesson 50 | Contest habits, cheat sheet and 24 practice problems from "
            "arena.olimpiici.com: 6 Group D rounds and 2 Group C rounds of three")

SECTIONS = [

# ---------------------------------------------------------------- 1
("home", "1. A contest at home", [
 ("p", "In a Group D olympiad round you get three problems and a few hours. The six rounds at "
       "the end of this lesson - the last lesson of the course - are built the same way: three "
       "problems that no earlier lesson used, an easier one and two harder ones."),
 ("p", "The rounds follow the course. Rounds 1 and 2 are warm-ups that need little more than "
       "Part I. Round 3 brings in the techniques of Part II, round 4 the data structures of "
       "Part III, round 5 the maths of Part IV, and round 6 graphs, bitmasks and dynamic "
       "programming - it is the hardest, with one 4-star problem. You will not be told which "
       "lesson a problem needs. Finding that out is the skill this lesson trains."),
 ("list", ["Pick the next round. Set a timer - three hours is a good start.",
           "Open all three statements on the Arena before you write any code.",
           "Send your solutions to the Arena and let the judge score them.",
           "Cover the **Technique** column. It is a hint, and a real round has no hints.",
           "Stop when the timer rings, even if you are close. Then go to section 6."]),
 ("p", "Start every problem from the same skeleton, so that you never forget the fast-input lines "
       "from lesson 01:"),
 ("code", """#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    return 0;
}"""),
 ("note", "Do the rounds in order, one per sitting. After round 6 come two Group C rounds: the "
          "first needs only early tools, the second a sieve, a BFS and a table of sums that can "
          "be made."),
]),

# ---------------------------------------------------------------- 2
("order", "2. Read all three, then choose", [
 ("p", "Do not start with problem 1 just because it comes first. Read all three statements. For "
       "each one ask: do I know how to solve it, and how long will it take to write?"),
 ("list", ["Start with the problem you are surest about. Points in the bank calm you down.",
           "Next, the one where you have an idea - even a slow one.",
           "Leave the one you do not understand for last."]),
 ("p", "Stuck for half an hour with no new idea? Move to another problem and come back later. "
       "A fresh look often finds what you missed."),
 ("p", "Each problem is checked on many tests, and every test you pass gives points. So if you "
       "cannot find a fast solution, send the slow, simple one: it still passes the small tests "
       "(lesson 47)."),
]),

# ---------------------------------------------------------------- 3
("tools", "3. Which tool? Look for the signal", [
 ("p", "The hard part of a problem is often not the code but seeing which tool it needs. Words in "
       "the statement give you a clue:"),
 ("table", ["The statement says...", "Think of...", "Lesson"], [
   ["the answer can reach 10^18", "`long long`", "02"],
   ["a number with up to 100 digits", "a string, or a big integer", "04, 22"],
   ["how many times each letter or value appears", "a counting array `cnt[]`", "05"],
   ["has this value been seen before?", "`seen[]`, or a `set`", "05, 08"],
   ["smallest first, the k-th largest", "`sort`", "07"],
   ["days, weeks, months; the same rule, step after step", "simulate it in a loop", "10"],
   ["a board, a table, a map of squares", "a grid `a[i][j]` with `dr` / `dc`", "12"],
   ["the sum of many pieces of a row", "prefix sums", "13"],
   ["the longest piece with no repeats", "a sliding window", "15"],
   ["the smallest value that is big enough", "binary search on the answer", "16"],
   ["try every order, every choice", "`next_permutation`, recursion, backtracking", "09, 18, 30"],
   ["brackets, undo, the last one in", "a stack", "20"],
   ["divides, divisors, primes up to 10^6", "`gcd`, divisors up to the square root, the sieve",
    "23, 24"],
   ["every subset of at most 20 things", "a bitmask", "31"],
   ["the fewest moves, the nearest exit", "BFS", "36"],
   ["how many ways, the best total", "dynamic programming", "43, 44"],
 ]),
 ("p", "When nothing rings a bell, solve two or three small examples by hand, on paper. Watch what "
       "you do. The steps you repeat are your algorithm."),
]),

# ---------------------------------------------------------------- 4
("limits", "4. Read the limits before you code", [
 ("p", "The limits at the end of the statement tell you how fast your idea must be. Look at them "
       "before you choose it, not after:"),
 ("list", ["**How big is n?** Up to 5000: two loops inside each other are fine. Up to a million: "
           "sort, or one loop. Up to 10^18: you need a formula, or a loop that halves.",
           "**How big is the answer?** More than about 2 * 10^9 means `long long`.",
           "**How much memory?** Count the bytes of your biggest array."]),
 ("p", "Example: a statement says `n` is at most 100000 and you planned to compare every pair. "
       "That is 10^10 steps - far too slow. Think again before you type a single line."),
]),

# ---------------------------------------------------------------- 5
("test", "5. Test before you send", [
 ("p", "The example in the statement is only one test, and the friendliest one. The judge has many "
       "more. Before you send, try a few of your own:"),
 ("list", ["the smallest input the statement allows, such as `n = 1`;",
           "all values equal;",
           "the biggest values - does anything overflow an `int`?",
           "an example you worked out by hand."]),
 ("p", "Then check the output: one number per line, or all on one line? Exactly the words the "
       "statement shows? One extra space or word turns a right answer into \"Wrong answer\"."),
]),

# ---------------------------------------------------------------- 6
("after", "6. After the round", [
 ("p", "The round is not over when the timer rings. This is where most of the learning happens."),
 ("list", ["For each problem you did not solve, read the **Technique** line now. Then hide it and "
           "write the solution yourself, from the beginning.",
           "Still stuck? Look the problem up in the problem catalogue: its hint gives the idea "
           "in one line.",
           "Write down every mistake that cost you points - an overflow, a wrong space, a missed "
           "case. Read the list before your next round.",
           "Tick a problem only when the Arena accepts it."]),
 ("p", "A round where you solved one problem and then fixed the other two on your own teaches "
       "more than a round you solved by reading the hints."),
]),

]

CHEATSHEET = [
 ("Start every problem", "the skeleton, with the two fast-input lines"),
 ("Begin the round", "read all three statements before any code"),
 ("Choose the order", "surest first, the one you do not understand last"),
 ("Stuck for half an hour", "move to another problem, come back later"),
 ("No fast idea", "send the simple slow one - it passes the small tests"),
 ("n up to 5000 / a million / 10^18", "two loops / sort or one loop / a formula"),
 ("Answer above 2 * 10^9", "`long long`"),
 ("Test before sending", "smallest input, all equal, biggest values, a hand example"),
 ("Check the output", "exactly what the statement shows - no extra words or spaces"),
 ("After the round", "write the missed problems yourself, then tick them"),
]

PITFALLS = [
 ("Spending the whole round on one problem.",
  "Three hours on the hardest problem and none on the other two often ends with zero. Two easier "
  "problems solved score far more."),
 ("Choosing an idea before reading the limits.",
  "A correct O(n * n) solution for `n = 100000` gets \"Time limit exceeded\" on the big tests. "
  "Look at `n` first."),
 ("Testing only on the example.",
  "The example rarely has `n = 1`, equal values or the biggest numbers. The judge's tests do."),
 ("`int` where the answer needs `long long`.",
  "Sums of many numbers, products and counts of pairs pass 2 * 10^9 easily, and an overflow "
  "gives a wrong answer without any warning."),
 ("Debugging output left in the program.",
  "One forgotten `cout << \"here\\n\";` makes every answer wrong. Remove it before you send."),
]

COMPLEXITY = [
 ["counting array: add one value, or look one up (lesson 05)", "O(1)"],
 ["`sort` (lesson 07)", "O(n log n)"],
 ["`set` / `map`: add or find one value (lesson 08)", "O(log n)"],
 ["the sum of a piece, after prefix sums (lesson 13)", "O(1), after O(n)"],
 ["binary search on the answer (lesson 16)", "O(log range) checks"],
 ["divisors of `n` up to the square root (lesson 23)", "O(sqrt n)"],
 ["the sieve up to `N` (lesson 24)", "a few times `N`"],
 ["every subset of `n` things (lesson 31)", "O(2^n)"],
 ["BFS (lesson 36)", "O(vertices + edges)"],
]

EXERCISE = {
    "title": "The best day to sell",
    "call": "maxProfit",
    "text": [
        "`price[i]` is the price of a game card on day `i`. Buy it on one day and sell it on a "
        "**later** day. Return the biggest profit you can make, or 0 if every sale would lose money.",
        "One pass is enough, as in a real round: remember the cheapest day so far.",
    ],
    "code": r"""int maxProfit(vector<int> price) {
    int best = 0;
    // your code here

    return best;
}""",
    "tests": [
        (["{7, 1, 5, 3, 6, 4}"], "5"),
        (["{7, 6, 4, 3, 1}"], "0"),
        (["{5}"], "0"),
        (["{2, 4, 1, 9}"], "8"),
        (["{3, 3, 3}"], "0"),
    ],
    "hint": "Keep `cheapest`, the lowest price before today. For each day: `best = max(best, price[i] "
            "- cheapest);`, then `cheapest = min(cheapest, price[i]);`.",
    "solution": r"""int maxProfit(vector<int> price) {
    int best = 0;
    int n = price.size();
    int cheapest = price[0];
    for (int i = 1; i < n; i++) {
        best = max(best, price[i] - cheapest);
        cheapest = min(cheapest, price[i]);
    }
    return best;
}""",
}
