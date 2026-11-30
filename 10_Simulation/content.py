# -*- coding: utf-8 -*-
"""Lesson 10 - Simulation. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "10_Simulation"
LEGACY_DONE_KEY = "cpp_done_19_Simulation"
BRAND = "Lesson 10 · Simulation"
FOOTER = ("Lesson 10 · C++17 simulation. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Simulation - do exactly what the statement says"
SUBTITLE = ("Lesson 10 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("state", "1. The statement is the program", [
 ("p", "In a **simulation** problem there is no clever trick. The statement describes a little "
       "world and the rules for how it changes, and you make the computer play it out."),
 ("p", "Two questions organise every simulation:"),
 ("list", ["**What is the state?** The few variables that describe the world right now: where the "
           "lift is, how much money is left, what time it is.",
           "**What is one step?** How the state changes when one thing happens."]),
 ("p", "Example: a lift starts on floor 0 and visits `n` requested floors in order. How many "
       "floors does it travel?"),
 ("code", """int n;
cin >> n;
int floor = 0;                 // the state: where the lift is
long long total = 0;           // and what we are asked about
for (int i = 0; i < n; i++) {
    int f;
    cin >> f;
    total += abs(f - floor);   // one step: go to floor f
    floor = f;
}
cout << total << '\\n';"""),
 ("fig", "line", {"series": [{"pts": [0, 5, 2, 7], "k": "a", "vals": True}],
                  "x": ["start", "1st", "2nd", "3rd"], "dx": 70, "h": 100, "lo": 0, "hi": 8},
  "The state is one number, the floor. Requests 5, 2, 7: the lift travels 5 + 3 + 5 = 13 floors."),
]),

# ---------------------------------------------------------------- 2
("loop", "2. Step by step until it stops", [
 ("p", "When you do not know how many steps there will be, use `while` with the stopping rule "
       "from the statement. Here a number is halved when it is even and becomes `3n + 1` when it "
       "is odd, until it reaches 1:"),
 ("code", """long long n;
cin >> n;
int steps = 0;
while (n != 1) {
    if (n % 2 == 0) n = n / 2;
    else n = 3 * n + 1;
    steps++;
}
cout << steps << '\\n';"""),
 ("fig", "cells", {"cells": [6, 3, 10, 5, 16, 8, 4, 2, 1], "hi": {"g": [8]}, "gap": 10,
                   "arcs": [[0, 1, "/2", "b", "below"], [1, 2, "3n+1", "a"], [2, 3, "/2", "b", "below"],
                            [3, 4, "3n+1", "a"], [4, 5, "/2", "b", "below"], [5, 6, "/2", "b", "below"],
                            [6, 7, "/2", "b", "below"], [7, 8, "/2", "b", "below"]]},
  "Starting from 6: halve when even, `3n + 1` when odd. The loop stops at 1 after 8 steps."),
 ("p", "Before you send, ask two questions: does the loop always stop, and how many steps can "
       "it make? If the statement allows a billion steps, a plain simulation is too slow - look "
       "for a repeat (section 4) or a formula."),
 ("note", "Change the state only **after** you have read everything you need from the old state. "
          "When two things move at the same moment, compute both new positions first, then "
          "assign them."),
]),

# ---------------------------------------------------------------- 3
("time", "3. Clocks and calendars", [
 ("p", "Times are easiest as **one number**: minutes (or seconds) since midnight. Comparing, "
       "adding and subtracting become ordinary arithmetic, and `%` wraps round:"),
 ("code", """int t = h * 60 + m;                    // 13:45 -> 825
t = (t + 500) % 1440;                  // 500 minutes later, past midnight
cout << t / 60 << ':' << t % 60 << '\\n';"""),
 ("p", "A week is `7 * 1440` minutes, so the same trick works for \"Monday 08:00\": "
       "`t = day * 1440 + h * 60 + m`."),
 ("p", "Dates need the lengths of the months, and the leap-year rule: divisible by 4, but not by "
       "100 unless also by 400."),
 ("code", """int mdays[13] = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};

bool leap(int y) {
    return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
}

int day_of_year(int d, int m, int y) {  // 1 January -> 1
    int r = d;
    for (int i = 1; i < m; i++) {
        r += mdays[i];
        if (i == 2 && leap(y)) r++;
    }
    return r;
}"""),
 ("p", "To go forward one day at a time, add 1 to the day, and when it passes the length of the "
       "month, move to day 1 of the next month (and the next year after December)."),
]),

# ---------------------------------------------------------------- 4
("repeat", "4. When the state repeats", [
 ("p", "Suppose the state is a single number below `m`, and the same rule is applied again and "
       "again. After at most `m` steps some state must come back - and from then on everything "
       "repeats in a **cycle**."),
 ("p", "Remember the step at which each state was first seen. When a state comes back, you know "
       "the length of the cycle, and you can jump over all the full rounds at once:"),
 ("code", """// the state after k steps of x -> (x * x + 1) % m, for k up to 10^18
int first[100000];                     // first[x] = step when x was seen, -1 = never
for (int i = 0; i < m; i++) first[i] = -1;

long long x = x0, step = 0;
while (step < k && first[x] == -1) {
    first[x] = step;
    x = (x * x + 1) % m;
    step++;
}
if (step < k) {                        // x was seen before: a cycle
    long long len = step - first[x];
    long long left = (k - step) % len; // skip the full rounds
    for (long long i = 0; i < left; i++) x = (x * x + 1) % m;
}
cout << x << '\\n';"""),
 ("fig", "graph", {"dir": True, "unit": 62,
                   "nodes": {"3": [0, 1], "0": [1.4, 1], "1": [1.9, 0.15], "2": [2.9, 0.15], "5": [3.4, 1],
                             "6": [2.9, 1.85], "7": [1.9, 1.85]},
                   "edges": [("3", "0"), ("0", "1"), ("1", "2"), ("2", "5"), ("5", "6"), ("6", "7"),
                             ("7", "0", "", "r")],
                   "hi": {"d": ["3"], "a": ["0"]},
                   "lab": {"3": "step 0", "0": "step 1 and 7", "1": "2", "2": "3", "5": "4", "6": "5", "7": "6"},
                   "labpos": {"3": "n", "0": "sw", "1": "n", "2": "n", "5": "e", "6": "s", "7": "s"}},
  "`x -> (x * x + 1) % 10` starting from 3. The state 0, first seen at step 1, is back at step 7: "
  "from there on everything repeats in a cycle of length `7 - 1 = 6`."),
 ("p", "The same idea answers \"at which step does it repeat?\" and \"how long is the "
       "period?\" - those are `step` and `len`."),
]),

# ---------------------------------------------------------------- 5
("parts", "5. Long statements: one rule, one function", [
 ("p", "Simulation statements are long, and marks are lost on the one rule you skimmed. Work "
       "like this:"),
 ("list", ["Read the statement twice. Write every rule as a short line on paper, with its "
           "number.",
           "Decide the state: which variables, which arrays.",
           "Give each rule its own small function - `bool can_move(...)`, `void step()`, "
           "`int score()` - and keep `main` short.",
           "Play the sample by hand and print the state after every step of your program. The "
           "first line that differs shows the bug."]),
 ("note", "Watch the words that change everything: \"at the same time\", \"if several, the "
          "smallest number\", \"inclusive\", \"before\" and \"after\"."),
]),

]

CHEATSHEET = [
 ("Every simulation", "the state (a few variables) and one step (how it changes)"),
 ("Unknown number of steps", "`while (not finished) { one step; }`"),
 ("Two things change at once", "compute both new values first, then assign"),
 ("A time", "minutes since midnight: `h * 60 + m`"),
 ("Wrap round a day / a week", "`% 1440` / `% (7 * 1440)`"),
 ("Back to hours and minutes", "`t / 60`, `t % 60`"),
 ("Leap year", "`(y % 4 == 0 && y % 100 != 0) || y % 400 == 0`"),
 ("Days in each month", "`int mdays[13] = {0, 31, 28, ...};` plus 1 for a leap February"),
 ("A repeat", "`first[state]` = step when it was seen; the cycle is `step - first[x]`"),
 ("Too many steps", "skip the full cycles: `(k - step) % len` steps are left"),
 ("Long statement", "one rule, one function; print the state after every step"),
]

PITFALLS = [
 ("Changing the state too early.",
  "Updating `a` and then using the new `a` to update `b`, when both should change from the old "
  "values. Keep copies, or compute both first."),
 ("A loop that never stops.",
  "If the stopping condition can be missed, the program runs until the time limit. Make sure "
  "every step gets closer to the end, or cap the steps."),
 ("Off by one on dates and times.",
  "Is the first day day 0 or day 1? Is \"from 10:00 to 10:05\" five minutes or six moments? "
  "Check it on the sample."),
 ("Forgetting February 29.",
  "Leap years add a day. Use the full rule with 100 and 400, not just `% 4`."),
 ("Simulating a billion steps.",
  "A plain loop over `10^9` steps with any real work inside is too slow. Look for a cycle or a "
  "formula."),
]

COMPLEXITY = [
 ["One step of the simulation", "usually O(1) or O(size of the state)"],
 ["The whole simulation", "number of steps x cost of one step"],
 ["Date to day of the year", "O(12)"],
 ["Finding a cycle among `m` states", "O(m) steps and an array of size `m`"],
 ["`k` steps after the cycle is found", "O(m), whatever `k` is"],
]

EXERCISE = {
    "title": "Steps to reach 1",
    "call": "stepsToOne",
    "text": [
        "Start from `n` and repeat one rule until the number is 1: an even number is halved, and an "
        "odd number `x` becomes `3 * x + 1`. Return how many steps that takes (section 2).",
        "For `6` the numbers are 6, 3, 10, 5, 16, 8, 4, 2, 1: that is 8 steps.",
    ],
    "code": r"""int stepsToOne(int n) {
    int steps = 0;
    // your code here

    return steps;
}""",
    "tests": [
        (["6"], "8"),
        (["1"], "0"),
        (["7"], "16"),
        (["16"], "4"),
        (["27"], "111"),
    ],
    "hint": "`while (n != 1)`: one step changes `n` and adds 1 to `steps`. A number is even when `n % "
            "2 == 0`.",
    "solution": r"""int stepsToOne(int n) {
    int steps = 0;
    while (n != 1) {
        if (n % 2 == 0) {
            n = n / 2;
        } else {
            n = 3 * n + 1;
        }
        steps++;
    }
    return steps;
}""",
}
