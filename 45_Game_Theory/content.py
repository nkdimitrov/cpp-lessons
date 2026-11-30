# -*- coding: utf-8 -*-
"""Lesson 45 - Game theory. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "45_Game_Theory"
LEGACY_DONE_KEY = "cpp_done_41_Game_Theory"
BRAND = "Lesson 45 · Games"
FOOTER = ("Lesson 45 · C++17 game theory. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Games - who wins if both play perfectly?"
SUBTITLE = ("Lesson 45 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (2 from Group C, 1 from Group D)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("idea", "1. Two players, no luck", [
 ("p", "In the games of this lesson two players take turns, both see everything, and there is "
       "no dice. The question is always: **if both play perfectly, who wins** - or what score "
       "does the first player get?"),
 ("p", "\"Perfectly\" is the key word. You may not hope that the opponent makes a mistake. Your "
       "move must work against **every** answer."),
 ("p", "Example: a pile of `n` stones; a move takes 1, 2 or 3 stones; whoever takes the last "
       "stone wins. With 4 stones the player to move loses: whatever they take, the other one "
       "takes the rest."),
]),

# ---------------------------------------------------------------- 2
("wl", "2. Winning and losing positions", [
 ("p", "A **position** is everything that describes the game at one moment - here just the "
       "number of stones. Call a position **W** (winning) if the player to move can force a win, "
       "and **L** (losing) otherwise. Two rules decide everything:"),
 ("list", ["a position is **W** if **some** move leads to an L position (move there, and the "
           "opponent is stuck in a lost game);",
           "a position is **L** if **every** move leads to a W position - or there is no move "
           "at all (when \"cannot move\" means losing)."]),
 ("table", ["Stones", "0", "1", "2", "3", "4", "5", "6", "7", "8"], [
   ["Position", "L", "W", "W", "W", "L", "W", "W", "W", "L"],
 ]),
 ("fig", "cells", {"cells": ["L", "W", "W", "W", "L", "W", "W", "W", "L"], "idx": 0, "gap": 6,
                   "hi": {"r": [0, 4, 8], "g": [1, 2, 3, 5, 6, 7]},
                   "arcs": [[5, 4, "take 1", "a"], [4, 3, "", "d", "below"], [4, 2, "", "d", "below"],
                            [4, 1, "", "d", "below"]]},
  "Take 1, 2 or 3 stones. From 5, taking 1 leaves 4, an L position, so 5 is W. From 4 every move "
  "(grey) leads to a W position, so 4 is L."),
 ("p", "From 4 every move (to 3, 2 or 1) leads to W, so 4 is L. From 5, taking 1 leads to 4, "
       "which is L, so 5 is W."),
]),

# ---------------------------------------------------------------- 3
("table", "3. A table of W and L", [
 ("p", "The two rules are a DP (lesson 43): smaller piles first, every position from the ones it "
       "can move to:"),
 ("code", """int k, mv[10];                  // the allowed moves: take mv[0], ..., mv[k-1] stones
bool win[100005];               // win[x]: the player to move with x stones wins

win[0] = false;                 // no stones: the player to move has lost
for (int x = 1; x <= n; x++) {
    win[x] = false;
    for (int j = 0; j < k; j++)
        if (mv[j] <= x && !win[x - mv[j]]) win[x] = true;   // a move into an L position
}"""),
 ("p", "If the two players have **different** moves, \"who is to move\" becomes part of the "
       "position. Keep two tables, `winA[x]` and `winB[x]`: `winA[x]` is true if some move of A "
       "leads to an `x'` with `winB[x'] == false`, and the other way round."),
]),

# ---------------------------------------------------------------- 4
("pattern", "4. Look for a pattern", [
 ("p", "If `n` can be `10^18`, no table fits. Print the table for small `n` and look at it. In "
       "the example the L positions are 0, 4, 8, 12, ... - so the first player loses exactly when "
       "`n % 4 == 0`. Many games repeat with a period like this."),
 ("code", """for (int x = 0; x <= 40; x++) cout << (win[x] ? 'W' : 'L');
cout << '\\n';                   // LWWWLWWWLWWWL... - period 4"""),
 ("p", "A pattern seen on 40 values is a strong hint, not a proof - but it is how most such "
       "formulas are found in a contest. The table program is also a perfect checker for the "
       "formula."),
]),

# ---------------------------------------------------------------- 5
("minimax", "5. The best score: max and min", [
 ("p", "Some games end with a **score**: the first player wants it large, the second small. "
       "Then each position has a value - the score that perfect play reaches from it. The player "
       "who wants a large score takes the **max** over the moves, the other the **min**. This "
       "is called **minimax**."),
 ("p", "A game played down a complete binary tree (lesson 37): the players take turns choosing "
       "the left or right child, and the leaf reached gives the score. Fill the values from the "
       "leaves up, alternating `max` and `min` level by level:"),
 ("code", """// leaves are v = L .. 2L - 1; level[v] = depth of v, the root has depth 0
for (int v = L - 1; v >= 1; v--) {
    if (level[v] % 2 == 0) val[v] = max(val[2 * v], val[2 * v + 1]);   // first player chooses
    else val[v] = min(val[2 * v], val[2 * v + 1]);                     // second player chooses
}
cout << val[1] << '\\n';"""),
 ("fig", "tree", {"tree": "3[3#b[3#c,5],2[2#b,9]]", "sx": 1.0, "sy": 0.9,
                  "ehi": {"a": ["3-3#b", "3#b-3#c"]}, "hi": {"a": ["3"], "b": ["3#b", "2"], "d": ["5", "2#b", "9"]},
                  "lab": {"3": "max", "3#b": "min", "2": "min"}, "labpos": {"3": "e", "3#b": "w", "2": "e"},
                  "labk": "d"},
  "The leaves give the score. The second player (min) takes the smaller child: 3 and 2. The first player "
  "(max) then takes the larger: the game is worth 3 (orange path)."),
]),

# ---------------------------------------------------------------- 6
("sim", "6. When the best move is clear: simulate", [
 ("p", "Sometimes a little thinking shows that each player has an obviously best move at every "
       "turn - take the bigger end, take the largest pile. Then you do not need a table: just "
       "**play the game** with a loop, making the best move for whoever is on turn."),
 ("p", "Before simulating, simplify the position: if equal neighbouring values behave like a "
       "single one, merge them first. A shorter game is faster to play and easier to reason "
       "about."),
 ("note", "Always check such an \"obvious\" move with the W/L table on small cases. Obvious "
          "moves are wrong surprisingly often."),
]),

]

CHEATSHEET = [
 ("Perfect play", "your move must work against every answer"),
 ("W position", "some move leads to an L position"),
 ("L position", "every move leads to a W position, or no move at all"),
 ("Table", "`win[x] = true` if some move `m` has `!win[x - m]`"),
 ("Different moves per player", "two tables, `winA[x]`, `winB[x]`"),
 ("Huge `n`", "print the table for small `n`, find the pattern"),
 ("Take 1..k stones, last one wins", "loses exactly when `n % (k + 1) == 0`"),
 ("Scores", "minimax: `max` on your turn, `min` on the opponent's"),
 ("Game on a complete binary tree", "fill from the leaves up, alternating `max` and `min`"),
 ("An obviously best move", "simulate - but check it on small cases"),
]

PITFALLS = [
 ("Hoping the opponent makes a mistake.",
  "A position is W only if you win against **every** reply."),
 ("Getting the end wrong.",
  "\"The one who cannot move loses\" and \"the one who takes the last stone loses\" give "
  "different tables. Read which one it is."),
 ("Forgetting whose turn it is.",
  "With different moves per player, or alternating `max` and `min`, the turn is part of the "
  "position."),
 ("Trusting a pattern after five values.",
  "Print at least a few dozen, and compare the formula with the table."),
 ("An \"obvious\" greedy move.",
  "Taking the most now can lose later. Test it against the table."),
]

COMPLEXITY = [
 ["W/L table up to `n` with `k` moves", "O(n * k)"],
 ["The same with two players' own moves", "O(n * k), two tables"],
 ["A found pattern", "O(1) per question"],
 ["Minimax on a complete binary tree", "O(number of vertices)"],
 ["Simulating a game of `n` turns", "O(n)"],
]

EXERCISE = {
    "title": "Who wins the stones?",
    "call": "firstWins",
    "text": [
        "There are `n` stones. Two players take turns, and a move takes 1, 3 or 4 stones. The player "
        "who takes the last stone wins. Return `true` if the first player wins with perfect play.",
        "Fill a table of winning and losing positions (section 3): a position is winning when some "
        "move leads to a losing one.",
    ],
    "code": r"""bool firstWins(int n) {
    vector<bool> win(n + 1, false);
    int moves[3] = {1, 3, 4};
    // your code here

    return win[n];
}""",
    "tests": [
        (["1"], "true"),
        (["2"], "false"),
        (["3"], "true"),
        (["7"], "false"),
        (["50"], "true"),
        (["100"], "false"),
    ],
    "hint": "`win[0]` is false: with no stones left, you have already lost. For `x` from 1 to `n`: "
            "`win[x]` is true if some move `m` with `m <= x` has `!win[x - m]`.",
    "solution": r"""bool firstWins(int n) {
    vector<bool> win(n + 1, false);
    int moves[3] = {1, 3, 4};
    for (int x = 1; x <= n; x++) {
        for (int k = 0; k < 3; k++) {
            int m = moves[k];
            if (m <= x && !win[x - m]) {
                win[x] = true;
            }
        }
    }
    return win[n];
}""",
}
