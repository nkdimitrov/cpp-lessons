# -*- coding: utf-8 -*-
"""Lesson 33 - Graphs and greedy walks. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "33_Greedy_Graph_Traversal"
LEGACY_DONE_KEY = "cpp_done_44_Greedy_Graph_Traversal"
BRAND = "Lesson 33 · Greedy walks on graphs"
FOOTER = ("Lesson 33 · C++17 graphs and greedy walks. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Graphs and greedy walks - always the best next step"
SUBTITLE = ("Lesson 33 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group D)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("graph", "1. Dots and lines", [
 ("p", "A **graph** is a set of dots joined by lines. The dots are called **vertices** and the lines "
       "are called **edges**. Towns and roads, people and friendships, rooms and doors: they are all "
       "graphs."),
 ("p", "Two vertices joined by an edge are **neighbours**. The number of neighbours of a vertex is "
       "its **degree**. Here are five friends, numbered 1 to 5, and four friendships: 1-2, 1-3, 2-3 "
       "and 4-5."),
 ("table", ["Vertex", "Neighbours", "Degree"], [
   ["1", "2, 3", "2"],
   ["2", "1, 3", "2"],
   ["3", "1, 2", "2"],
   ["4", "5", "1"],
   ["5", "4", "1"],
 ]),
 ("fig", "graph", {"nodes": {"1": [0, 0], "2": [1.4, 0], "3": [0.7, 1.1], "4": [2.8, 0.2], "5": [3.8, 0.9]},
                   "edges": [("1", "2"), ("1", "3"), ("2", "3"), ("4", "5")], "hi": {"a": ["1"]},
                   "lab": {"1": "degree 2"}, "labpos": "nw"},
  "Five friends and four friendships. Vertex 1 has two neighbours, 2 and 3, so its degree is 2."),
 ("p", "In this lesson every edge works **both ways**: if 1 is a friend of 2, then 2 is a friend of 1. "
       "Lesson 41 meets one-way edges."),
 ("p", "The input almost always looks the same: first `n` and `m`, the number of vertices and of "
       "edges, then `m` lines `a b`, one for each edge. The vertices are numbered from 1."),
]),

# ---------------------------------------------------------------- 2
("store", "2. One list per vertex", [
 ("p", "Lesson 06 ended with an array of vectors: one list per group. A graph is stored exactly like "
       "that. `g[v]` is the list of the neighbours of `v`. Each edge is added **twice**, once to each "
       "end:"),
 ("code", """const int N = 100005;
vector<int> g[N];

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);        // b is a neighbour of a
        g[b].push_back(a);        // and a is a neighbour of b
    }
    for (int v = 1; v <= n; v++) {
        cout << v << " has degree " << g[v].size() << '\\n';
    }
}"""),
 ("fig", "cells", {"gap": 6, "rgap": 6, "rows": [
     {"label": "g[1]", "cells": [2, 3]}, {"label": "g[2]", "cells": [1, 3]}, {"label": "g[3]", "cells": [1, 2]},
     {"label": "g[4]", "cells": [5], "k": "b"}, {"label": "g[5]", "cells": [4], "k": "b"}]},
  "The five friends stored as one list per vertex. The edge 4-5 appears twice (blue): in `g[4]` and in `g[5]`."),
 ("p", "To go through the neighbours of `v`, use the short loop from lesson 04: "
       "`for (int u : g[v]) { ... }`. It hands you each neighbour `u` in turn."),
 ("p", "Careful when the same pair can appear twice in the input, for example two letters between "
       "the same two people. The list then holds the neighbour twice and `g[v].size()` counts too "
       "many. To count **different** neighbours, keep a `set<int>` per vertex (lesson 08): "
       "`set<int> s[N];` and `s[a].insert(b);`. Then `s[a].size()` counts every neighbour once."),
]),

# ---------------------------------------------------------------- 3
("dfs", "3. Visiting everything you can reach", [
 ("p", "To explore a graph, start at a vertex, mark it, then go to every neighbour that is not marked "
       "yet, and do the same there. Recursion (lesson 18) writes this in a few lines. It is called "
       "**depth-first search**, or **DFS**: it goes as deep as it can, comes back, and tries the next "
       "edge."),
 ("code", """bool vis[N];

void dfs(int v) {
    vis[v] = true;                // mark first, so we never come back here
    for (int u : g[v]) {
        if (!vis[u]) dfs(u);
    }
}"""),
 ("p", "Without `vis[]` the walk would go 1, 2, 1, 2, ... for ever."),
 ("p", "A graph can fall apart into **pieces**: groups of vertices joined to each other but not to "
       "the rest. Start a `dfs` from every vertex that is not marked yet. Each start is a new piece:"),
 ("code", """int pieces = 0;
for (int v = 1; v <= n; v++) {
    if (!vis[v]) {
        pieces++;
        dfs(v);                   // marks the whole piece of v
    }
}"""),
 ("p", "With the five friends this gives 2: the piece {1, 2, 3} and the piece {4, 5}."),
 ("fig", "graph", {"nodes": {"1": [0, 0], "2": [1.4, 0], "3": [0.7, 1.1], "4": [2.8, 0.2], "5": [3.8, 0.9]},
                   "edges": [("1", "2", "", "g"), ("1", "3", "", "g"), ("2", "3", "", "g"), ("4", "5", "", "b")],
                   "hi": {"g": ["1", "2", "3"], "b": ["4", "5"]},
                   "lab": {"1": "start 1", "4": "start 2"}, "labpos": {"1": "nw", "4": "nw"}},
  "`dfs(1)` marks the piece {1, 2, 3} (green). Vertex 4 is still unmarked, so a second start marks {4, 5} "
  "(blue): 2 pieces."),
 ("note", "A chain of 100 000 vertices means 100 000 calls inside each other. That is usually fine on "
          "the judge. If it ever crashes, lesson 36 does the same job with a queue and no recursion."),
]),

# ---------------------------------------------------------------- 4
("greedy", "4. Greedy: take the best step now", [
 ("p", "A **greedy** algorithm makes the choice that looks best right now and never changes its mind. "
       "On a graph that means: from where you stand, go to the best next vertex - the nearest, the "
       "cheapest, or the one with the smallest number."),
 ("p", "The simplest greedy walk: start at 1 and always go to the smallest neighbour you have not "
       "visited yet. Stop when every neighbour is visited:"),
 ("code", """int v = 1;
vis[v] = true;
while (true) {
    int best = -1;
    for (int u : g[v]) {
        if (!vis[u] && (best == -1 || u < best)) best = u;
    }
    if (best == -1) break;        // stuck: every neighbour is visited
    vis[best] = true;
    v = best;
}"""),
 ("p", "Now houses along a street. A postman starts at house `s` and always walks to the **nearest** "
       "house he has not visited yet. Sort the positions first. The visited houses always form a "
       "block of neighbours in the sorted order, so the nearest unvisited house is either just left "
       "of the block or just right of it. Two pointers, `l` and `r`, are enough:"),
 ("code", """// x[0] < x[1] < ... < x[n-1] are the sorted houses; the walk starts at house s
int l = s - 1, r = s + 1;         // the first unvisited house on each side
int at = s;
long long walked = 0;
for (int step = 1; step < n; step++) {
    int next;
    if (l < 0) next = r;                                  // nothing left on the left
    else if (r >= n) next = l;                            // nothing left on the right
    else if (x[at] - x[l] <= x[r] - x[at]) next = l;      // on a tie we go left
    else next = r;
    walked += abs(x[next] - x[at]);
    if (next == l) l--;
    else r++;
    at = next;
}"""),
 ("fig", "cells", {"label": "x", "cells": [1, 3, 4, 8, 9, 15], "idx": 0, "gap": 8, "hi": {"g": [1, 2, 3]},
                   "ptrs": [[0, "l"], [4, "r"], [3, "at", "g", "above"]]},
  "The visited houses (green) always form one block. The next house is the nearer of `x[l]` and `x[r]`, "
  "the two houses just outside the block."),
 ("p", "Each step looks at two houses instead of all of them, so the walk costs O(n) after sorting, "
       "not O(n^2). The tie rule here is only an example: the statement says what to do on a tie."),
]),

# ---------------------------------------------------------------- 5
("colour", "5. Greedy inside each piece: two colours", [
 ("p", "Some problems split the vertices into two teams so that neighbours are always in "
       "**different** teams. Give the start vertex colour 0. Every neighbour of a vertex with colour "
       "`c` gets the other colour, `1 - c`. If a neighbour already has the **same** colour, the split "
       "is impossible - a triangle, for example, cannot be split."),
 ("fig", "graph", {"nodes": {"1": [0, 0], "2": [1.2, 0], "3": [1.2, 1.2], "4": [0, 1.2],
                             "5": [2.6, 0.2], "6": [3.6, 0.6], "7": [4.6, 1]},
                   "edges": [("1", "2"), ("2", "3"), ("3", "4"), ("4", "1"), ("5", "6"), ("6", "7")],
                   "hi": {"a": ["1", "3", "5", "7"], "b": ["2", "4", "6"]}},
  "Neighbours always get different colours. Inside a piece, the first choice decides everything; "
  "the two pieces are decided separately."),
 ("p", "Inside one piece the colours are forced as soon as the first one is chosen. The only free "
       "choice is which team is which. Different pieces do not touch each other, so each piece can be "
       "decided on its own: take its better side. That is greedy, and here it is right, because a "
       "choice in one piece never changes another piece."),
 ("code", """int col[N];                       // -1 means: not coloured yet
long long w[N];                   // the reward of each vertex
long long sum[2];                 // the reward of each colour inside the current piece
bool ok = true;

void paint(int v, int c) {
    col[v] = c;
    sum[c] += w[v];
    for (int u : g[v]) {
        if (col[u] == -1) paint(u, 1 - c);
        else if (col[u] == c) ok = false;     // two neighbours with the same colour
    }
}"""),
 ("code", """for (int v = 1; v <= n; v++) col[v] = -1;
long long best = 0;
for (int v = 1; v <= n; v++) {
    if (col[v] == -1) {
        sum[0] = 0;
        sum[1] = 0;
        paint(v, 0);
        best += max(sum[0], sum[1]);          // the better side of this piece
    }
}"""),
]),

# ---------------------------------------------------------------- 6
("wrong", "6. When greedy is wrong", [
 ("p", "Greedy is short and fast, but it is only right when you can say **why** the best step now "
       "never spoils the future. Look at four towns and their roads:"),
 ("table", ["Road", "Length"], [
   ["1 - 2", "1"],
   ["2 - 4", "10"],
   ["1 - 3", "3"],
   ["3 - 4", "3"],
 ]),
 ("fig", "graph", {"nodes": {"1": [0, 0.6], "2": [1.6, 0], "3": [1.6, 1.4], "4": [3.2, 0.6]},
                   "edges": [("1", "2", "1", "r"), ("2", "4", "10", "r"), ("1", "3", "3", "g"), ("3", "4", "3", "g")],
                   "hi": {"a": ["1", "4"]}},
  "Taking the shortest road first leads 1 - 2 - 4 and costs 11 (red). The route 1 - 3 - 4 costs only 6 (green)."),
 ("p", "From town 1 to town 4, \"always take the shortest road\" goes 1 - 2 (length 1), then 2 - 4 "
       "(length 10): 11 in all. The route 1 - 3 - 4 costs only 6. The cheap first road led into a "
       "trap."),
 ("table", ["Greedy rule", "Why", "Right?"], [
   ["nearest unvisited house on a street", "the next house is always at one end of the visited block", "yes"],
   ["better side of each piece", "the pieces do not affect each other", "yes"],
   ["shortest road first, to reach a town", "the example above", "no"],
 ]),
 ("p", "Before you trust a greedy rule, try it on small examples by hand, especially ones built to "
       "trick it. Lesson 40 fixes the road problem: Dijkstra's algorithm is greedy too, but it "
       "chooses the nearest **town** to finish, not the shortest road to walk."),
]),

]

CHEATSHEET = [
 ("Store a graph", "`vector<int> g[N];` then `g[a].push_back(b); g[b].push_back(a);`"),
 ("The neighbours of `v`", "`for (int u : g[v]) { ... }`"),
 ("The degree of `v`", "`g[v].size()`"),
 ("Different neighbours only", "`set<int> s[N]; s[a].insert(b);` then `s[a].size()`"),
 ("Visit everything reachable", "`dfs(v)`: `vis[v] = true;` then `dfs(u)` for every unmarked `u`"),
 ("Count the pieces", "a new `dfs` from every vertex that is not marked yet"),
 ("Smallest unvisited neighbour", "scan `g[v]`, keep the best `u` with `!vis[u]`"),
 ("Nearest unvisited house on a street", "sort; keep `l` and `r` just outside the visited block"),
 ("Two colours", "a neighbour gets `1 - c`; the same colour twice means impossible"),
 ("The better side of each piece", "`sum[0] = sum[1] = 0; paint(v, 0); best += max(sum[0], sum[1]);`"),
]

PITFALLS = [
 ("Adding an edge only one way.",
  "For a two-way edge push it to both `g[a]` and `g[b]`. Otherwise half of the walks are missing "
  "and the pieces come out wrong."),
 ("Marking a vertex too late.",
  "`vis[v] = true` must be the first line of `dfs`. Mark it later and the walk can come back to `v` "
  "and loop until the program crashes."),
 ("Vertices numbered from 1.",
  "The arrays need room for vertex `n`, and the loops run `v = 1` to `n`, not `0` to `n - 1`."),
 ("The same edge twice in the input.",
  "`g[v].size()` then counts that neighbour twice. Use a `set<int>` per vertex when the statement "
  "allows repeats."),
 ("Forgetting to reset before each piece.",
  "`sum[0]` and `sum[1]` must go back to 0 before every new piece. The total needs `long long`."),
 ("Trusting a greedy rule without testing it.",
  "\"Shortest road first\" looks right and is wrong. Try a small example built to trick the rule "
  "before you write the code."),
]

COMPLEXITY = [
 ["Reading `n` vertices and `m` edges into lists", "O(n + m)"],
 ["`dfs` over the whole graph, or counting the pieces", "O(n + m) - every vertex once, every edge twice"],
 ["Greedy walk to the smallest unvisited neighbour", "O(n + m)"],
 ["Nearest unvisited house on a street", "O(n log n) to sort, then O(n) for the walk"],
 ["Two colours and the better side of each piece", "O(n + m)"],
]

EXERCISE = {
    "title": "Count the pieces",
    "call": "countPieces",
    "text": [
        "There are `n` towns, numbered 1 to `n`, and two-way roads between some of them. Return how "
        "many separate pieces the map falls into: towns that can reach each other belong to one piece "
        "(section 3).",
        "The roads are already stored in `g`. Write `dfs`, then start it from every town that is not "
        "visited yet.",
    ],
    "code": r"""vector<int> g[105];
bool vis[105];

void dfs(int v) {
    // your code here
}

int countPieces(int n, vector<pair<int, int>> roads) {
    for (pair<int, int> r : roads) {
        g[r.first].push_back(r.second);
        g[r.second].push_back(r.first);
    }
    int pieces = 0;
    // your code here

    return pieces;
}""",
    "tests": [
        (["5", "{{1, 2}, {2, 3}, {4, 5}}"], "2"),
        (["3", "{}"], "3"),
        (["4", "{{1, 2}, {3, 4}, {2, 3}}"], "1"),
        (["1", "{}"], "1"),
        (["6", "{{1, 6}, {2, 5}}"], "4"),
    ],
    "hint": "In `dfs(v)`: `vis[v] = true;`, then call `dfs(u)` for every `u` in `g[v]` that is not "
            "visited. In `countPieces`, every town from 1 to `n` that is still not visited starts a "
            "new piece.",
    "solution": r"""vector<int> g[105];
bool vis[105];

void dfs(int v) {
    vis[v] = true;
    for (int u : g[v]) {
        if (!vis[u]) {
            dfs(u);
        }
    }
}

int countPieces(int n, vector<pair<int, int>> roads) {
    for (pair<int, int> r : roads) {
        g[r.first].push_back(r.second);
        g[r.second].push_back(r.first);
    }
    int pieces = 0;
    for (int v = 1; v <= n; v++) {
        if (!vis[v]) {
            pieces++;
            dfs(v);
        }
    }
    return pieces;
}""",
}
