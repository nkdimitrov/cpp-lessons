# -*- coding: utf-8 -*-
"""Lesson 42 - Shortest paths II. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "42_Shortest_Paths"
LEGACY_DONE_KEY = "cpp_done_35_Shortest_Paths"
BRAND = "Lesson 42 · Shortest paths II"
FOOTER = ("Lesson 42 · C++17 shortest paths: all pairs, routes and states. Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Shortest paths II - every pair, the route itself, and states"
SUBTITLE = ("Lesson 42 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("which", "1. Which tool for which roads", [
 ("p", "This lesson builds on BFS (lesson 36) and Dijkstra (lesson 40). Both find the distances "
       "from **one** start. The first question is always which one the roads allow:"),
 ("table", ["The roads", "Tool", "Cost"], [
   ["every step costs the same (1 move, 1 minute)", "BFS with a `queue`", "O(n + m)"],
   ["steps cost different amounts, none negative", "Dijkstra with a `priority_queue`", "O(m log n)"],
   ["few vertices (up to about 400), every pair wanted", "Floyd - section 3", "O(n^3)"],
 ]),
 ("p", "When the places are not numbered `1..n` - coordinates, names - give each one a number "
       "first with a `map` (lesson 08), and run the usual algorithm on the numbers."),
]),

# ---------------------------------------------------------------- 2
("once", "2. One run, many questions", [
 ("p", "If many questions ask \"how far is cell `X` from the exit?\", do not run BFS once per "
       "question. Run it **once from the exit** - on two-way roads the distance from `X` to the "
       "exit equals the distance from the exit to `X` - and answer every question from `dist`:"),
 ("code", """// BFS from the exit (er, ec) over a grid of '.' and '#'
int dist[1005][1005];
for (int r = 0; r < n; r++)
    for (int c = 0; c < m; c++) dist[r][c] = -1;

queue<pair<int, int>> q;
dist[er][ec] = 0;
q.push({er, ec});
while (!q.empty()) {
    int r = q.front().first, c = q.front().second;
    q.pop();
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (g[nr][nc] == '#' || dist[nr][nc] != -1) continue;
        dist[nr][nc] = dist[r][c] + 1;
        q.push({nr, nc});
    }
}
// every question (x, y): print dist[x][y]"""),
 ("p", "Two people meeting: run BFS from each of them, then look at every cell for the best "
       "meeting place - for example the smallest time at which **both** can be there."),
]),

# ---------------------------------------------------------------- 3
("floyd", "3. Every pair at once: Floyd", [
 ("p", "For a small graph, one table `d[i][j]` can hold the distance between **every** pair. "
       "Start with the direct roads, then let every vertex `k` in turn serve as a stop in the "
       "middle:"),
 ("code", """const int INF = 1000000000;
int d[405][405];

for (int i = 1; i <= n; i++)
    for (int j = 1; j <= n; j++)
        d[i][j] = (i == j ? 0 : INF);
// for each road a - b of length w: d[a][b] = min(d[a][b], w) (and d[b][a] for two-way)

for (int k = 1; k <= n; k++)              // k MUST be the outer loop
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++)
            if (d[i][k] < INF && d[k][j] < INF)
                d[i][j] = min(d[i][j], d[i][k] + d[k][j]);"""),
 ("fig", "graph", {"nodes": {"i": [0, 1], "k": [1.6, 0], "j": [3.2, 1]},
                   "edges": [("i", "j", "10", "r"), ("i", "k", "3", "g"), ("k", "j", "4", "g")], "hi": {"a": ["k"]}},
  "For every pair, Floyd asks: is it shorter to stop at `k` on the way? Here `d[i][k] + d[k][j] = 3 + 4 = 7` "
  "beats the direct 10."),
 ("p", "After round `k`, `d[i][j]` is the shortest way that may stop only at vertices `1..k`. "
       "Three short loops - but `n^3` steps, so only for a few hundred vertices."),
]),

# ---------------------------------------------------------------- 4
("route", "4. The route, not just its length", [
 ("p", "To print the route itself, remember for every vertex **where it was reached from**. In "
       "BFS that is set at the same moment as `dist`:"),
 ("code", """// inside BFS, when u is reached from v:
dist[u] = dist[v] + 1;
from[u] = v;

// after BFS: walk back from the target t to the start s
vector<int> path;
for (int v = t; v != s; v = from[v]) path.push_back(v);
path.push_back(s);
reverse(path.begin(), path.end());     // now from s to t"""),
 ("p", "The same `from[]` works in Dijkstra: set it whenever a shorter distance is found."),
]),

# ---------------------------------------------------------------- 5
("ways", "5. Counting the shortest routes", [
 ("p", "How many different shortest routes are there from `s` to each vertex? A shortest route "
       "to `u` arrives from some `v` with `dist[v] + 1 == dist[u]`, so add up their counts. BFS "
       "finishes each distance ring before the next, so `ways[v]` is complete when it is used:"),
 ("code", """ways[s] = 1;
// inside BFS, for each neighbour u of v:
if (dist[u] == -1) {                   // first time: a new shortest distance
    dist[u] = dist[v] + 1;
    ways[u] = ways[v];
    q.push(u);
} else if (dist[u] == dist[v] + 1) {   // another shortest way in
    ways[u] += ways[v];
}"""),
 ("fig", "graph", {"nodes": {"s": [0, 0.8], "a": [1.3, 0], "b": [1.3, 1.6], "c": [2.6, 0], "d": [2.6, 1.6],
                             "t": [3.9, 0.8]},
                   "edges": [("s", "a"), ("s", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "t"), ("d", "t")],
                   "hi": {"a": ["s"], "g": ["t"]},
                   "lab": {"s": "1", "a": "1", "b": "1", "c": "1 + 1 = 2", "d": "1", "t": "2 + 1 = 3"},
                   "labpos": {"s": "n", "a": "n", "b": "s", "c": "n", "d": "s", "t": "n"}},
  "The small numbers are `ways`: each vertex adds up the counts of its neighbours one ring closer to s. "
  "There are 3 shortest routes from s to t."),
 ("note", "The counts grow very fast. Use `long long`, or the remainder the statement asks for."),
]),

# ---------------------------------------------------------------- 6
("states", "6. More than a place: states", [
 ("p", "Sometimes the position alone does not say everything. \"You may blow up **one** wall\": "
       "being at a cell with the bomb still in your pocket is not the same as being there without "
       "it. Make the pair `(cell, bomb used?)` the vertex - a **state** - and run BFS on states:"),
 ("code", """int dist[1005][1005][2];               // [row][col][0 = bomb unused, 1 = used]
// from (r, c, b) to a neighbour (nr, nc):
//   a free cell      -> (nr, nc, b)  at cost 1
//   a wall and b = 0 -> (nr, nc, 1)  at cost 1 (or the cost of blasting)"""),
 ("fig", "panels", {"ops": ["blow up the wall"], "panels": [
     ["grid", {"cells": ["..#..", "..#..", "..#.."], "fill": {"#": "w"}, "text": False, "cw": 30,
               "hi": {"a": [(1, 1)]}, "path": [(1, 0), (1, 1)]}, "bomb unused"],
     ["grid", {"cells": ["..#..", "..#..", "..#.."], "fill": {"#": "w"}, "text": False, "cw": 30,
               "hi": {"y": [(1, 2)], "g": [(1, 4)]}, "path": [(1, 2), (1, 3), (1, 4)]}, "bomb used"]]},
  "The state is the cell and whether the bomb is used. Blowing up a wall (yellow) moves you from the "
  "left copy of the grid to the right one, where no second wall can be blown up."),
 ("p", "Other states: how many litres are in each of three jugs, `(a, b, c)`; a word and the "
       "letters already swapped; the square of a knight. The question is always the same: what "
       "must I know about the past to choose the next move? Lesson 46 asks it again for dynamic "
       "programming."),
 ("p", "The number of states is the product of the parts - `1000 * 1000 * 2` here. Check that "
       "it fits in memory before you write the code."),
]),

]

CHEATSHEET = [
 ("Equal steps", "BFS (lesson 36)"),
 ("Different non-negative costs", "Dijkstra (lesson 40)"),
 ("Every pair, `n` up to about 400", "Floyd, `k` outer: `d[i][j] = min(d[i][j], d[i][k] + d[k][j])`"),
 ("Names or coordinates as places", "number them with a `map` first"),
 ("Many questions about distance to one place", "one BFS from that place"),
 ("Meeting of two", "a BFS from each, then check every cell"),
 ("Print the route", "`from[u] = v`, walk back from the target, reverse"),
 ("Number of shortest routes", "`ways[u] += ways[v]` when `dist[u] == dist[v] + 1`"),
 ("Extra condition (one bomb, keys...)", "BFS on states `(place, extra)`"),
 ("Size of a state space", "the product of the parts - must fit in memory"),
]

PITFALLS = [
 ("Running BFS once per question.",
  "`q` questions on a `1000 x 1000` grid is `q` million steps each. Run once from the fixed end."),
 ("`k` not the outer loop in Floyd.",
  "With `i` or `j` outside, some distances are never improved. `k` comes first."),
 ("`INF + INF` overflow.",
  "Adding two \"infinite\" distances goes negative. Check both are below `INF` first."),
 ("Counting ways too early.",
  "Only add `ways[v]` when `dist[u] == dist[v] + 1` - a longer way in does not count."),
 ("A state without the extra part.",
  "Marking `dist[r][c]` without the bomb flag blocks the cell for the other case. Mark the whole "
  "state."),
]

COMPLEXITY = [
 ["BFS from one place", "O(n + m), or O(rows * cols) on a grid"],
 ["Answering each question afterwards", "O(1)"],
 ["Floyd", "O(n^3) time, O(n^2) memory"],
 ["Rebuilding a route", "O(its length)"],
 ["BFS on states", "O(number of states x moves per state)"],
]

EXERCISE = {
    "title": "The two farthest towns",
    "call": "farthest",
    "text": [
        "`n` towns, numbered 1 to `n`; every road `{a, b, w}` goes both ways and has length `w`, and "
        "all the towns are connected. Find the shortest distance between every two towns with Floyd's "
        "algorithm (section 3), and return the largest of those distances.",
    ],
    "code": r"""int d[105][105];

int farthest(int n, vector<vector<int>> roads) {
    const int INF = 1e8;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            d[i][j] = (i == j) ? 0 : INF;
        }
    }
    for (vector<int> r : roads) {
        d[r[0]][r[1]] = min(d[r[0]][r[1]], r[2]);
        d[r[1]][r[0]] = min(d[r[1]][r[0]], r[2]);
    }
    int best = 0;
    // your code here

    return best;
}""",
    "tests": [
        (["3", "{{1, 2, 4}, {2, 3, 5}}"], "9"),
        (["2", "{{1, 2, 7}}"], "7"),
        (["1", "{}"], "0"),
        (["4", "{{1, 2, 1}, {2, 3, 1}, {3, 4, 1}, {4, 1, 1}}"], "2"),
        (["4", "{{1, 2, 10}, {1, 3, 1}, {3, 2, 1}, {2, 4, 1}}"], "3"),
    ],
    "hint": "Floyd: `for k`, then `for i`, then `for j`, all from 1 to `n`: `d[i][j] = min(d[i][j], "
            "d[i][k] + d[k][j]);`. Then look at every `d[i][j]` and keep the largest.",
    "solution": r"""int d[105][105];

int farthest(int n, vector<vector<int>> roads) {
    const int INF = 1e8;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            d[i][j] = (i == j) ? 0 : INF;
        }
    }
    for (vector<int> r : roads) {
        d[r[0]][r[1]] = min(d[r[0]][r[1]], r[2]);
        d[r[1]][r[0]] = min(d[r[1]][r[0]], r[2]);
    }
    int best = 0;
    for (int k = 1; k <= n; k++) {
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
            }
        }
    }
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            best = max(best, d[i][j]);
        }
    }
    return best;
}""",
}
