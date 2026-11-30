# -*- coding: utf-8 -*-
"""Lesson 34 - Depth-first search. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "34_DFS"
LEGACY_DONE_KEY = "cpp_done_48_DFS"
BRAND = "Lesson 34 · Depth-first search"
FOOTER = ("Lesson 34 · C++17 depth-first search. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Depth-first search - go deep, then come back"
SUBTITLE = ("Lesson 34 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group D)")

SECTIONS = [

("deep", "1. Going deep, then coming back", [
 ("p", "Lesson 33 wrote `dfs` in a few lines. This lesson looks at what it really does, and at what "
       "else it can do on the way. All the code below uses the same global arrays:"),
 ("code", """const int N = 100005;
vector<int> g[N];                 // g[v]: the neighbours of v
bool vis[N];

void dfs(int v) {
    vis[v] = true;                // mark first
    for (int u : g[v]) {
        if (!vis[u]) dfs(u);
    }
}"""),
 ("p", "Five vertices and the edges 1-2, 1-3, 2-4, 2-5, 3-5, read in that order. The lists are "
       "`g[1] = {2, 3}`, `g[2] = {1, 4, 5}`, `g[3] = {1, 5}`, `g[4] = {2}` and `g[5] = {2, 3}`. "
       "Here is `dfs(1)`, step by step:"),
 ("table", ["Step", "Inside", "What happens", "Open calls"], [
   ["1", "`dfs(1)`", "mark 1; 2 is not marked: go to 2", "1"],
   ["2", "`dfs(2)`", "mark 2; 1 is marked; 4 is not: go to 4", "1, 2"],
   ["3", "`dfs(4)`", "mark 4; its only neighbour 2 is marked: go back", "1, 2, 4"],
   ["4", "`dfs(2)`", "carry on with the list: 5 is not marked: go to 5", "1, 2"],
   ["5", "`dfs(5)`", "mark 5; 2 is marked; 3 is not: go to 3", "1, 2, 5"],
   ["6", "`dfs(3)`", "mark 3; 1 and 5 are marked: go back", "1, 2, 5, 3"],
   ["7", "`dfs(5)`, `dfs(2)`, `dfs(1)`", "nothing new in any list (3 is marked): back, back, back", "none"],
 ]),
 ("p", "The vertices are visited in the order 1, 2, 4, 5, 3. The open calls form a **pile**: a new "
       "call goes on top, and only the top one works. When it finishes, the call below carries on "
       "exactly where it stopped. That is the \"coming back\" of DFS: it goes as deep as it can, "
       "then returns along the edges it came down."),
 ("fig", "graph", {"nodes": {"1": [1, 0], "2": [0.2, 1], "3": [1.8, 1], "4": [-0.4, 2], "5": [1, 2]},
                   "edges": [("1", "2", "", "a"), ("1", "3", "", "d"), ("2", "4", "", "a"), ("2", "5", "", "a"),
                             ("3", "5", "", "a")],
                   "hi": {"a": ["1"]}, "lab": {"1": "1st", "2": "2nd", "4": "3rd", "5": "4th", "3": "5th"},
                   "labpos": {"1": "n", "2": "nw", "4": "s", "5": "s", "3": "ne"}},
  "`dfs(1)` visits 1, 2, 4, 5, 3. The orange edges are the ones the walk went down. The edge 1-3 is never "
  "used: when `dfs(1)` gets to it, 3 is already marked."),
 ("p", "The order depends on the order of the lists, so on the order of the input. Every order is a "
       "correct DFS. If the statement wants the smallest neighbour first, sort every list before the "
       "walk: `sort(g[v].begin(), g[v].end());`."),
 ("note", "A chain of 100 000 vertices puts 100 000 calls on the pile at once. That is usually fine on "
          "the judge. Lesson 35 shows what to do when it is not."),
]),

("grid", "2. A grid is a graph too", [
 ("p", "Many problems never say \"graph\". A map of free cells `.` and walls `#` is one: every free "
       "cell is a vertex, and two free cells that touch by a side are joined by an edge. You do not "
       "build `g` at all. The four neighbours of `(r, c)` are worked out when they are needed, with "
       "`dr` and `dc` from lesson 12:"),
 ("code", """int n, m;                         // n rows, m columns
char a[1005][1005];               // '.' free, '#' wall
bool vis[1005][1005];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void dfs(int r, int c) {
    vis[r][c] = true;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;   // off the map
        if (a[nr][nc] == '.' && !vis[nr][nc]) dfs(nr, nc);
    }
}"""),
 ("p", "Counting the pieces works exactly as in lesson 33: a new `dfs` from every free cell that is "
       "not marked yet. Each start is one more piece of the map:"),
 ("code", """int pieces = 0;
for (int r = 0; r < n; r++) {
    for (int c = 0; c < m; c++) {
        if (a[r][c] == '.' && !vis[r][c]) {
            pieces++;
            dfs(r, c);            // marks the whole piece of (r, c)
        }
    }
}"""),
 ("p", "The map with the rows `..#.`, `..#.` and `##..` has 2 pieces: the square of four cells on "
       "the left, and the four cells on the right. Lesson 35 does much more with grids."),
 ("fig", "grid", {"cells": ["..#.", "..#.", "##.."], "fill": {"#": "w"}, "text": False, "cw": 34,
                  "hi": {"g": [(0, 0), (0, 1), (1, 0), (1, 1)], "b": [(0, 3), (1, 3), (2, 2), (2, 3)]}},
  "The map `..#.`, `..#.`, `##..`. Free cells that touch by a side form 2 pieces (green and blue)."),
]),

("inside", "3. What is inside a piece", [
 ("p", "One `dfs` visits every vertex of one piece exactly once. So anything you add up inside it is "
       "a fact about that piece. The two most useful counts are its vertices and its edges:"),
 ("code", """int cntV, cntE;

void dfs(int v) {
    vis[v] = true;
    cntV++;                       // one more vertex
    cntE += g[v].size();          // its edges - each edge is seen from both ends
    for (int u : g[v])
        if (!vis[u]) dfs(u);
}"""),
 ("code", """int best = 0;
bool allFull = true;
for (int v = 1; v <= n; v++) {
    if (!vis[v]) {
        cntV = 0;                 // a new piece starts from zero
        cntE = 0;
        dfs(v);
        int edges = cntE / 2;
        best = max(best, cntV);                                   // the largest piece
        if (edges != 1LL * cntV * (cntV - 1) / 2) allFull = false;
    }
}"""),
 ("p", "Every edge is added twice, once from each end, so the piece has `cntE / 2` edges. Friends "
       "1-2, 2-3, 1-3 and 4-5 give two pieces: {1, 2, 3} with 3 vertices and 3 edges, and {4, 5} with "
       "2 vertices and 1 edge."),
 ("p", "In a piece of `k` people where **everyone knows everyone**, each person has `k - 1` friends. "
       "Every friendship is shared by two people, so there are `k * (k - 1) / 2` of them. Both "
       "pieces above are like that: 3 * 2 / 2 = 3 and 2 * 1 / 2 = 1. Write it with `1LL`: for "
       "`k` = 100 000 it is about 5 * 10^9."),
]),

("way", "4. Is there a way, and which one?", [
 ("p", "After `dfs(s)`, `vis[t]` says whether `t` can be reached from `s`. To print the way itself, "
       "remember where you came from: when the walk steps from `v` to `u`, write `par[u] = v`:"),
 ("code", """int par[N];

void dfs(int v) {
    vis[v] = true;
    for (int u : g[v]) {
        if (!vis[u]) {
            par[u] = v;           // we came to u from v
            dfs(u);
        }
    }
}"""),
 ("p", "Then climb from `t` back to `s` and turn the list round:"),
 ("code", """dfs(s);
if (!vis[t]) {
    cout << "no way\\n";
} else {
    vector<int> way;
    for (int v = t; v != s; v = par[v]) way.push_back(v);
    way.push_back(s);
    reverse(way.begin(), way.end());      // now it runs from s to t
    for (int v : way) cout << v << ' ';
    cout << '\\n';
}"""),
 ("p", "On the graph of section 1, from 1 to 3: the walk went 1, 2, 5, 3, so `par[3] = 5`, "
       "`par[5] = 2` and `par[2] = 1`. Climbing from 3 gives 3 5 2 1, and turned round, `1 2 5 3`."),
 ("fig", "graph", {"nodes": {"1": [1, 0], "2": [0.2, 1], "3": [1.8, 1], "4": [-0.4, 2], "5": [1, 2]}, "dir": True,
                   "edges": [("2", "1", "", "a"), ("1", "3", "", "d-"), ("4", "2", "", "d-"), ("5", "2", "", "a"),
                             ("3", "5", "", "a")],
                   "hi": {"g": ["1"], "a": ["3"]}, "lab": {"3": "par[3] = 5", "5": "par[5] = 2", "2": "par[2] = 1"},
                   "labpos": {"3": "e", "5": "s", "2": "w"}},
  "Each arrow points from a vertex to its `par`. Climbing the arrows from 3 gives 3, 5, 2, 1; "
  "turned round, the way is 1 2 5 3."),
 ("note", "This is **a** way, not the shortest one: the edge 1-3 was right there. For the fewest "
          "edges use BFS (lesson 36)."),
]),

("cycle", "5. Finding a cycle", [
 ("p", "A **cycle** leaves a vertex and comes back to it without using an edge twice, like 1-2-5-3-1 "
       "in section 1. The counts of section 3 already tell whether a piece has one. A piece of `k` "
       "vertices needs `k - 1` edges to hold together. With exactly `k - 1` edges it has no cycle "
       "(it is a tree, lesson 37). With more, it has at least one."),
 ("table", ["Piece", "Vertices", "Edges", "Cycle?"], [
   ["the graph of section 1", "5", "5", "yes"],
   ["the chain 1-2-3", "3", "2", "no"],
   ["the friends {1, 2, 3}", "3", "3", "yes"],
 ]),
 ("p", "To notice the cycle during the walk, pass along the vertex you came from. A marked neighbour "
       "that is **not** the one you came from has been reached by another way, so it closes a cycle:"),
 ("code", """bool cyc = false;

void dfs(int v, int from) {
    vis[v] = true;
    for (int u : g[v]) {
        if (u == from) continue;          // the edge we just came along
        if (vis[u]) cyc = true;           // reached by another way: a cycle
        else dfs(u, v);
    }
}
// start with dfs(s, 0): the vertices are numbered from 1, so 0 is nobody"""),
 ("p", "One special case is worth knowing. When every vertex has exactly two edges, every piece **is** "
       "one ring. A permutation `p` is like that: join `i` with `p[i]` for every `i`. For "
       "`p = 2 3 1 5 4` the pieces are the rings 1-2-3 and 4-5, and a number already in its place is "
       "a ring of one. So counting the cycles of a permutation is just counting the pieces."),
 ("fig", "graph", {"dir": True, "nodes": {"1": [0, 0], "2": [1.2, 0], "3": [0.6, 1], "4": [2.4, 0.5], "5": [3.6, 0.5]},
                   "edges": [("1", "2"), ("2", "3"), ("3", "1"), ("4", "5"), ("5", "4")],
                   "hi": {"a": ["1", "2", "3"], "b": ["4", "5"]}},
  "The permutation `2 3 1 5 4` drawn as arrows `i -> p[i]`: two rings, 1-2-3 and 4-5."),
]),

]

CHEATSHEET = [
 ("The walk", "`vis[v] = true;` then `dfs(u)` for every unmarked `u` in `g[v]`"),
 ("Smallest neighbour first", "`sort(g[v].begin(), g[v].end());` for every `v`, before the walk"),
 ("A grid", "`dfs(r, c)`; neighbours `r + dr[d]`, `c + dc[d]`; test the border first"),
 ("Count the pieces", "a new `dfs` from every vertex, or free cell, that is not marked yet"),
 ("The size of a piece", "`cntV++` inside `dfs`; set it to 0 before each start"),
 ("The edges of a piece", "`cntE += g[v].size();` then `cntE / 2`"),
 ("Everyone knows everyone", "`edges == 1LL * k * (k - 1) / 2`"),
 ("Can `t` be reached from `s`?", "`dfs(s);` then look at `vis[t]`"),
 ("The way from `s` to `t`", "`par[u] = v` on every step; climb from `t` to `s`, then `reverse`"),
 ("A cycle in a piece", "edges >= vertices, or a marked neighbour that is not `from`"),
 ("The cycles of a permutation", "join `i` with `p[i]`, then count the pieces"),
]

PITFALLS = [
 ("Counters not reset before each piece.",
  "`cntV` and `cntE` must go back to 0 before every new `dfs`. Otherwise each piece also counts all "
  "the pieces before it."),
 ("Forgetting that every edge is counted twice.",
  "`cntE` is the sum of the degrees. Compare `cntE` itself with `k * (k - 1) / 2` and every check "
  "fails. Halve it first."),
 ("`int` for `k * (k - 1) / 2`.",
  "For `k` = 100 000 the product is about 10^10 and an `int` overflows without a warning. Write "
  "`1LL * k * (k - 1) / 2`."),
 ("Looking at `a[nr][nc]` before the border test.",
  "For a cell on the edge, `nr` can be -1 or `n`. Test \"off the map\" first, then the wall."),
 ("Taking the DFS way for the shortest one.",
  "DFS finds **a** way. When the statement asks for the fewest steps, use BFS (lesson 36)."),
 ("Recursion too deep.",
  "A snake-shaped region of a `1000 x 1000` map is a million calls deep and can crash the program. "
  "Lesson 35 replaces the recursion with your own `stack`."),
]

COMPLEXITY = [
 ["`dfs` over `n` vertices and `m` edges", "O(n + m) - every vertex once, every edge twice"],
 ["`dfs` over an R x C grid", "O(R x C) - every cell once, four neighbours each"],
 ["Counting the pieces, with their sizes and edges", "O(n + m)"],
 ["Rebuilding the way from `par[]`", "O(length of the way)"],
 ["Sorting every neighbour list first", "O(m log m)"],
]

EXERCISE = {
    "title": "The biggest piece",
    "call": "biggestPiece",
    "text": [
        "`n` towns, numbered 1 to `n`, and two-way roads. Return how many towns the biggest piece "
        "has: count the towns inside `dfs` (section 3).",
    ],
    "code": r"""vector<int> g[105];
bool vis[105];
int cnt;

void dfs(int v) {
    // your code here
}

int biggestPiece(int n, vector<pair<int, int>> roads) {
    for (pair<int, int> r : roads) {
        g[r.first].push_back(r.second);
        g[r.second].push_back(r.first);
    }
    int best = 0;
    // your code here

    return best;
}""",
    "tests": [
        (["6", "{{1, 2}, {2, 3}, {4, 5}}"], "3"),
        (["3", "{}"], "1"),
        (["4", "{{1, 2}, {3, 4}, {2, 3}}"], "4"),
        (["7", "{{1, 2}, {3, 4}, {4, 5}, {5, 3}, {6, 7}}"], "3"),
        (["5", "{{2, 3}}"], "2"),
    ],
    "hint": "`dfs(v)`: mark `v`, do `cnt++`, then go into every unmarked neighbour. Before each new "
            "start, `cnt = 0;`. After `dfs(v)` returns, `cnt` is the size of that piece: keep the "
            "largest.",
    "solution": r"""vector<int> g[105];
bool vis[105];
int cnt;

void dfs(int v) {
    vis[v] = true;
    cnt++;
    for (int u : g[v]) {
        if (!vis[u]) {
            dfs(u);
        }
    }
}

int biggestPiece(int n, vector<pair<int, int>> roads) {
    for (pair<int, int> r : roads) {
        g[r.first].push_back(r.second);
        g[r.second].push_back(r.first);
    }
    int best = 0;
    for (int v = 1; v <= n; v++) {
        if (!vis[v]) {
            cnt = 0;
            dfs(v);
            best = max(best, cnt);
        }
    }
    return best;
}""",
}
