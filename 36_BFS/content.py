# -*- coding: utf-8 -*-
"""Lesson 36 - Breadth-first search. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "36_BFS"
LEGACY_DONE_KEY = "cpp_done_45_BFS"
BRAND = "Lesson 36 · Breadth-first search"
FOOTER = ("Lesson 36 · C++17 breadth-first search. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Breadth-first search - the fewest steps"
SUBTITLE = ("Lesson 36 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group D)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("rings", "1. Spreading in rings", [
 ("p", "Drop a stone into a pond. The wave reaches the close points first, then the next ring, then "
       "the next. **Breadth-first search**, or **BFS**, explores a graph the same way: first the "
       "start, then all its neighbours, then all **their** new neighbours, and so on."),
 ("p", "The ring a vertex lands in is its **distance** from the start: the fewest edges you need to "
       "get there. Six vertices and the edges 1-2, 1-3, 2-4, 3-4, 4-5 (vertex 6 has no edges):"),
 ("table", ["Ring", "Vertices"], [
   ["0", "1 - the start"],
   ["1", "2 and 3 - the neighbours of 1"],
   ["2", "4 - the new neighbour of 2 and 3"],
   ["3", "5 - the new neighbour of 4"],
   ["never", "6 - no edge leads there"],
 ]),
 ("fig", "graph", {"nodes": {"1": [0, 0.6], "2": [1.3, 0], "3": [1.3, 1.2], "4": [2.6, 0.6], "5": [3.9, 0.6],
                             "6": [3.9, 1.6]},
                   "edges": [("1", "2"), ("1", "3"), ("2", "4"), ("3", "4"), ("4", "5")],
                   "hi": {"a": ["1"], "b": ["2", "3"], "g": ["4"], "y": ["5"], "d": ["6"]},
                   "lab": {"1": "0", "2": "1", "3": "1", "4": "2", "5": "3", "6": "never"}, "labpos": "n"},
  "BFS from 1 spreads in rings (one colour per ring). The small number is the distance: the fewest edges "
  "from 1. No edge leads to 6."),
 ("p", "Because the rings grow one step at a time, the **first** time BFS reaches a vertex it has "
       "used the fewest possible edges. So BFS gives the shortest path whenever every edge costs the "
       "same - one step, one move, one minute."),
]),

# ---------------------------------------------------------------- 2
("queue", "2. BFS with a queue", [
 ("p", "The queue from lesson 31 keeps the rings in order. Vertices join at the back and are taken "
       "from the front, so every ring-1 vertex comes out before any ring-2 vertex. `dist[v] = -1` "
       "means \"not reached yet\", so the same array is both the mark and the answer:"),
 ("code", """#include <iostream>
#include <vector>
#include <queue>
using namespace std;

const int N = 100005;
vector<int> g[N];
int dist[N];

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);
        g[b].push_back(a);
    }
    for (int v = 1; v <= n; v++) dist[v] = -1;

    queue<int> q;
    dist[1] = 0;
    q.push(1);
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        for (int u : g[v]) {
            if (dist[u] == -1) {              // not reached yet
                dist[u] = dist[v] + 1;        // one ring further out
                q.push(u);
            }
        }
    }
    for (int v = 1; v <= n; v++) cout << dist[v] << ' ';
    cout << '\\n';
}"""),
 ("fig", "cells", {"gap": 6, "rgap": 6, "rows": [
     {"label": "push 1", "cells": [1], "k": "a"},
     {"label": "pop 1, push 2 and 3", "cells": [2, 3], "k": "b"},
     {"label": "pop 2, push 4", "cells": [3, 4], "hi": {"b": [0], "g": [1]}},
     {"label": "pop 3", "cells": [4], "k": "g"},
     {"label": "pop 4, push 5", "cells": [5], "k": "y"},
     {"label": "pop 5", "cells": ["~(empty)"]}]},
  "The queue during BFS from 1, front on the left. Every ring-1 vertex (blue) leaves before any ring-2 "
  "vertex (green)."),
 ("p", "On the example above it prints `0 1 1 2 3 -1`."),
 ("p", "A vertex gets its distance at the moment it is **pushed**, not when it is popped. Then it can "
       "enter the queue only once."),
]),

# ---------------------------------------------------------------- 3
("pieces", "3. Pieces and their sizes", [
 ("p", "One BFS visits exactly one piece of the graph - the same piece a `dfs` from lesson 33 would "
       "visit. Count the vertices it pops and you have the **size** of that piece:"),
 ("code", """bool vis[N];

int bfs(int s) {                  // marks the whole piece of s and returns its size
    queue<int> q;
    vis[s] = true;
    q.push(s);
    int size = 0;
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        size++;
        for (int u : g[v]) {
            if (!vis[u]) {
                vis[u] = true;
                q.push(u);
            }
        }
    }
    return size;
}"""),
 ("p", "Start a BFS from every vertex that is still unmarked. Each start is a new piece. Here we also "
       "keep the largest size and how many pieces have it:"),
 ("code", """int biggest = 0, cnt = 0;
for (int v = 1; v <= n; v++) {
    if (!vis[v]) {
        int s = bfs(v);
        if (s > biggest) {
            biggest = s;
            cnt = 1;
        } else if (s == biggest) {
            cnt++;
        }
    }
}"""),
]),

# ---------------------------------------------------------------- 4
("grid", "4. BFS on a grid", [
 ("p", "A grid is a graph without a list. Every free cell is a vertex, and its neighbours are the four "
       "cells next to it - the `dr` / `dc` steps from lesson 12. The queue holds pairs "
       "(row, column), as in lesson 30:"),
 ("code", """int n, m;                         // n rows, m columns
char a[1005][1005];               // '.' is free, '#' is a wall
int d[1005][1005];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void bfs(int sr, int sc) {
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) d[r][c] = -1;
    queue<pair<int, int>> q;
    d[sr][sc] = 0;
    q.push({sr, sc});
    while (!q.empty()) {
        int r = q.front().first, c = q.front().second;
        q.pop();
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;   // outside the grid
            if (a[nr][nc] == '#' || d[nr][nc] != -1) continue;       // a wall, or seen
            d[nr][nc] = d[r][c] + 1;
            q.push({nr, nc});
        }
    }
}"""),
 ("fig", "grid", {"cells": [[0, 1, 2, "#", 8, 9], [1, "#", 3, "#", 7, "#"], [2, "#", 4, 5, 6, 7],
                            [3, 4, 5, "#", "#", 8]], "fill": {"#": "w"}, "cw": 32, "hi": {"a": [(0, 0)]}},
  "BFS from the top-left cell. Each number is the fewest moves needed to reach that cell; the walls (grey) "
  "are never entered."),
 ("p", "`d[r][c]` is now the fewest moves from the start to every cell, and -1 for cells you cannot "
       "reach. Counting the pieces of free cells works exactly as in section 3: start a BFS from "
       "every free cell that is not marked yet."),
 ("note", "A recursive flood fill on a 1000 x 1000 grid can go a million calls deep and crash. BFS "
          "uses a queue instead of recursion, so it is the safe choice on big grids."),
]),

# ---------------------------------------------------------------- 5
("many", "5. Many starts, and two BFS runs", [
 ("p", "Water, fire or a virus often starts in **several** cells at once. Put every starting cell "
       "into the queue with distance 0 **before** the loop. The rings then grow from all of them "
       "together, and `d[r][c]` is the moment the flood reaches each cell:"),
 ("code", """// d[][] is already -1 everywhere
queue<pair<int, int>> q;
for (int r = 0; r < n; r++) {
    for (int c = 0; c < m; c++) {
        if (a[r][c] == '*') {             // every source starts at time 0
            d[r][c] = 0;
            q.push({r, c});
        }
    }
}
// ... then the same while loop as in section 4"""),
 ("fig", "grid", {"cells": [[min(r + c, 8 - r - c) for c in range(6)] for r in range(4)], "cw": 32,
                  "hi": {"a": [(0, 0), (3, 5)],
                         "b": [(r, c) for r in range(4) for c in range(6) if 0 < r + c < 4],
                         "g": [(r, c) for r in range(4) for c in range(6) if 4 < r + c < 8],
                         "y": [(r, c) for r in range(4) for c in range(6) if r + c == 4]}},
  "Water starts in two corners at once (time 0). Each number is the moment the water arrives. Blue cells "
  "are reached from the top-left corner, green ones from the other, yellow ones from both at the same time."),
 ("p", "Sometimes a person has to run while the water spreads. Do it in two runs. First BFS the "
       "water and keep its times in `water[][]`. Then BFS the person into `me[][]`, but let him step "
       "into a cell only if he arrives **before** the water does. Inside the second loop:"),
 ("code", """int t = me[r][c] + 1;                                       // when he would arrive
if (water[nr][nc] != -1 && t >= water[nr][nc]) continue;    // flooded by then"""),
 ("p", "`water[nr][nc] == -1` means the water never comes, so the cell is always safe. Whether "
       "arriving at the same moment as the water is allowed (`>=` or `>`) is written in the "
       "statement - read it."),
]),

]

CHEATSHEET = [
 ("Fewest steps, every step costs the same", "BFS"),
 ("Start", "`dist[v] = -1` for all, then `dist[s] = 0; q.push(s);`"),
 ("The loop", "`while (!q.empty()) { int v = q.front(); q.pop(); ... }`"),
 ("A new vertex", "`if (dist[u] == -1) { dist[u] = dist[v] + 1; q.push(u); }`"),
 ("Cannot be reached", "`dist[v]` is still -1"),
 ("The size of a piece", "count the pops of one BFS"),
 ("Count the pieces", "a new BFS from every vertex that is not marked yet"),
 ("A queue of cells", "`queue<pair<int, int>> q; q.push({r, c});`"),
 ("The four neighbours", "`dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1}`, test \"outside\" first"),
 ("Many starts at once", "push every source with distance 0 before the loop"),
 ("A race against a flood", "BFS the flood first, then BFS the runner into cells the flood reaches later"),
]

PITFALLS = [
 ("Marking a vertex when it is popped.",
  "Then it can be pushed many times before it comes out, and the program gets slow or runs out of "
  "memory. Set `dist[u]` (or `vis[u]`) at the moment you push `u`."),
 ("Not resetting between two runs.",
  "The second BFS sees the marks of the first and stops at once. Use a separate array for each run, "
  "or set it back to -1."),
 ("Looking at `a[nr][nc]` before the \"outside\" test.",
  "For a cell on the edge `nr` can be -1 or `n`. Test the border first, then the wall."),
 ("Rows and columns mixed up.",
  "`a[r][c]` is row first. Read `n` and `m` in the order the statement gives them."),
 ("Using DFS for \"the fewest steps\".",
  "DFS finds **a** path, not the shortest one. Only BFS goes out ring by ring."),
 ("Forgetting the cells that are never reached.",
  "Their distance is still -1. Do not add -1 to a total or compare it as a time."),
]

COMPLEXITY = [
 ["BFS on `n` vertices and `m` edges", "O(n + m)"],
 ["BFS on an R x C grid", "O(R x C) - every cell enters the queue at most once"],
 ["Counting all the pieces", "O(n + m) - every vertex belongs to one BFS only"],
 ["BFS with many starts at once", "O(n + m) - the same as one BFS"],
 ["Two BFS runs", "twice one BFS"],
]

EXERCISE = {
    "title": "The shortest way out",
    "call": "shortestPath",
    "text": [
        "`g` is a maze with a start `'S'`, an exit `'E'`, walls `'#'` and free cells `'.'`. One step "
        "moves up, down, left or right to a cell that is not a wall. Return the fewest steps from `S` "
        "to `E`, or `-1` if `E` cannot be reached (section 4).",
    ],
    "code": r"""int shortestPath(vector<string> g) {
    int n = g.size();
    int m = g[0].size();
    vector<vector<int>> dist(n, vector<int>(m, -1));
    queue<pair<int, int>> q;
    int dr[4] = {-1, 1, 0, 0};
    int dc[4] = {0, 0, -1, 1};
    // your code here

    return -1;
}""",
    "tests": [
        (['{"S.E"}'], "2"),
        (['{"S#E"}'], "-1"),
        (['{"S.#", ".##", "..E"}'], "4"),
        (['{"S..", "##.", "E.."}'], "6"),
        (['{"SE"}'], "1"),
    ],
    "hint": "Find `S`, give it `dist` 0 and push it. While the queue is not empty, take the front "
            "cell. For each neighbour that is inside the maze, is not a wall and still has `dist == "
            "-1`: set its `dist` to one more than the front's and push it. At the end, return the "
            "`dist` of `E`.",
    "solution": r"""int shortestPath(vector<string> g) {
    int n = g.size();
    int m = g[0].size();
    vector<vector<int>> dist(n, vector<int>(m, -1));
    queue<pair<int, int>> q;
    int dr[4] = {-1, 1, 0, 0};
    int dc[4] = {0, 0, -1, 1};
    int er = 0, ec = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) {
            if (g[r][c] == 'S') {
                dist[r][c] = 0;
                q.push({r, c});
            }
            if (g[r][c] == 'E') {
                er = r;
                ec = c;
            }
        }
    }
    while (!q.empty()) {
        int r = q.front().first, c = q.front().second;
        q.pop();
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) {
                continue;
            }
            if (g[nr][nc] == '#' || dist[nr][nc] != -1) {
                continue;
            }
            dist[nr][nc] = dist[r][c] + 1;
            q.push({nr, nc});
        }
    }
    return dist[er][ec];
}""",
}
