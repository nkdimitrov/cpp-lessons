# -*- coding: utf-8 -*-
"""Lesson 40 - Dijkstra's algorithm. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "40_Dijkstra"
LEGACY_DONE_KEY = "cpp_done_46_Dijkstra"
BRAND = "Lesson 40 · Dijkstra"
FOOTER = ("Lesson 40 · C++17 Dijkstra's algorithm. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Dijkstra's algorithm - the cheapest route"
SUBTITLE = ("Lesson 40 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("weights", "1. Roads with lengths", [
 ("p", "In lesson 36 every step cost 1. Real roads have **lengths**: kilometres, minutes, coins. A "
       "graph whose edges carry a number is a **weighted** graph. The best route is the one with the "
       "smallest **sum** of lengths, not the one with the fewest roads."),
 ("table", ["Road", "Length"], [
   ["1 - 2", "4"],
   ["1 - 3", "1"],
   ["3 - 2", "2"],
   ["2 - 4", "5"],
   ["3 - 4", "8"],
 ]),
 ("p", "BFS says town 2 is one road away from town 1, at length 4. But 1 - 3 - 2 uses two roads and "
       "costs only 1 + 2 = 3. With lengths, BFS gives wrong answers."),
 ("fig", "graph", {"nodes": {"1": [0, 0.7], "2": [1.8, 0], "3": [1.8, 1.4], "4": [3.6, 0.7]},
                   "edges": [("1", "2", "4", "r"), ("1", "3", "1", "g"), ("3", "2", "2", "g"), ("2", "4", "5"),
                             ("3", "4", "8")], "hi": {"a": ["1"]}},
  "BFS counts roads, so it says town 2 is one road from 1 (red, length 4). The way 1 - 3 - 2 (green) has "
  "two roads but costs only 1 + 2 = 3."),
 ("p", "Each neighbour now comes with the length of its road. Store a pair (neighbour, length) - "
       "lesson 19:"),
 ("code", """const int N = 100005;
vector<pair<int, int>> g[N];      // g[v]: pairs (neighbour, length)

// inside main, after reading n and m:
for (int i = 0; i < m; i++) {
    int a, b, w;
    cin >> a >> b >> w;
    g[a].push_back({b, w});
    g[b].push_back({a, w});       // a two-way road
}"""),
]),

# ---------------------------------------------------------------- 2
("idea", "2. The idea: finish the nearest town", [
 ("p", "Keep `dist[v]`, the shortest length found **so far** from the start to `v`. At the start it "
       "is 0 for the start town and \"infinity\" for all others. Then repeat:"),
 ("list", ["take the unfinished town with the **smallest** `dist` and call it finished;",
           "for every road `v - u` of length `w` out of it: if `dist[v] + w < dist[u]`, a shorter "
           "way to `u` has been found, so set `dist[u] = dist[v] + w`."]),
 ("p", "Why is the nearest unfinished town really finished? Any other way to it would pass through a "
       "town that is at least as far away, and the lengths are never negative, so that way cannot be "
       "shorter. This is the greedy idea from lesson 33, done right: we do not walk the shortest "
       "road, we **finish** the nearest town."),
 ("p", "The example from section 1, starting at town 1 (`-` means infinity):"),
 ("table", ["Town finished", "dist[1], dist[2], dist[3], dist[4]"], [
   ["(start)", "0, -, -, -"],
   ["1", "0, 4, 1, -"],
   ["3", "0, **3**, 1, 9"],
   ["2", "0, 3, 1, **8**"],
   ["4", "0, 3, 1, 8"],
 ]),
 ("fig", "panels", {"panels": [
     ["graph", {"nodes": {"1": [0, 0.7], "2": [1.8, 0], "3": [1.8, 1.4], "4": [3.6, 0.7]}, "unit": 48,
                "edges": [("1", "2", "4", "b"), ("1", "3", "1", "b"), ("3", "2", "2"), ("2", "4", "5"), ("3", "4", "8")],
                "hi": {"a": ["1"]}, "lab": {"1": "0", "2": "4", "3": "1", "4": "-"},
                "labpos": {"1": "n", "2": "n", "3": "s", "4": "n"}}, "finish 1"],
     ["graph", {"nodes": {"1": [0, 0.7], "2": [1.8, 0], "3": [1.8, 1.4], "4": [3.6, 0.7]}, "unit": 48,
                "edges": [("1", "2", "4"), ("1", "3", "1"), ("3", "2", "2", "b"), ("2", "4", "5"), ("3", "4", "8", "b")],
                "hi": {"g": ["1"], "a": ["3"]}, "lab": {"1": "0", "2": "3", "3": "1", "4": "9"},
                "labpos": {"1": "n", "2": "n", "3": "s", "4": "n"}}, "finish 3"],
     ["graph", {"nodes": {"1": [0, 0.7], "2": [1.8, 0], "3": [1.8, 1.4], "4": [3.6, 0.7]}, "unit": 48,
                "edges": [("1", "2", "4"), ("1", "3", "1"), ("3", "2", "2"), ("2", "4", "5", "b"), ("3", "4", "8")],
                "hi": {"g": ["1", "3"], "a": ["2"]}, "lab": {"1": "0", "2": "3", "3": "1", "4": "8"},
                "labpos": {"1": "n", "2": "n", "3": "s", "4": "n"}}, "finish 2"]]},
  "Dijkstra from town 1. Each time the nearest unfinished town (orange) is finished, and its roads (blue) "
  "may lower the `dist` of its neighbours. The small numbers are `dist`; `-` means infinity. Green towns "
  "are already finished."),
 ("p", "Finishing town 3 found the shorter way to 2 (1 + 2 = 3). Finishing town 2 found the shorter "
       "way to 4 (3 + 5 = 8)."),
]),

# ---------------------------------------------------------------- 3
("pq", "3. Dijkstra with a priority queue", [
 ("p", "Searching all the towns for the smallest `dist` takes a whole loop each time. A smallest-first "
       "priority queue (lesson 21) of pairs (distance, town) hands it to you at once. Pairs compare "
       "by `first`, so the distance goes first:"),
 ("code", """#include <iostream>
#include <vector>
#include <queue>
using namespace std;

const int N = 100005;
const long long INF = 1e18;           // "infinity": larger than any real route
vector<pair<int, int>> g[N];          // (neighbour, length)
long long dist[N];

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int a, b, w;
        cin >> a >> b >> w;
        g[a].push_back({b, w});
        g[b].push_back({a, w});
    }
    for (int v = 1; v <= n; v++) dist[v] = INF;

    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    dist[1] = 0;
    pq.push({0, 1});
    while (!pq.empty()) {
        long long d = pq.top().first;
        int v = pq.top().second;
        pq.pop();
        if (d > dist[v]) continue;            // an old entry: v was already finished
        for (pair<int, int> e : g[v]) {
            int u = e.first, w = e.second;
            if (dist[v] + w < dist[u]) {
                dist[u] = dist[v] + w;
                pq.push({dist[u], u});
            }
        }
    }
    for (int v = 1; v <= n; v++) {
        if (dist[v] == INF) cout << -1 << ' ';
        else cout << dist[v] << ' ';
    }
    cout << '\\n';
}"""),
 ("p", "On the example it prints `0 3 1 8`."),
 ("p", "A town can enter the queue several times, each time with a better distance. The smallest "
       "entry comes out first and finishes the town. The older, larger entries come out later, and "
       "the line `if (d > dist[v]) continue;` throws them away."),
]),

# ---------------------------------------------------------------- 4
("grid", "4. Dijkstra on a grid", [
 ("p", "Now every cell of a grid has its own time `t[r][c]`, the time it takes to cross it. Stepping "
       "into a cell costs that cell's time. The cells are the vertices and the four `dr` / `dc` steps "
       "are the roads. To keep the queue simple, turn a cell into one number: `id = r * m + c`. Back "
       "again: `r = id / m`, `c = id % m`."),
 ("code", """int n, m;                             // n rows, m columns
int t[1005][1005];                    // the time to cross each cell
long long d[1005][1005];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void dijkstra(int sr, int sc) {
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) d[r][c] = INF;
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    d[sr][sc] = t[sr][sc];                // the start cell is crossed too
    pq.push({d[sr][sc], sr * m + sc});
    while (!pq.empty()) {
        long long dd = pq.top().first;
        int r = pq.top().second / m, c = pq.top().second % m;
        pq.pop();
        if (dd > d[r][c]) continue;
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (d[r][c] + t[nr][nc] < d[nr][nc]) {
                d[nr][nc] = d[r][c] + t[nr][nc];
                pq.push({d[nr][nc], nr * m + nc});
            }
        }
    }
}"""),
 ("fig", "grid", {"cells": [[1, 3, 1, 2, 9], [1, 9, 1, 9, 1], [1, 1, 1, 9, 1], [9, 9, 1, 1, 1]], "cw": 34,
                  "hi": {"r": [(0, 4), (1, 1), (1, 3), (2, 3), (3, 0), (3, 1)]},
                  "path": [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2), (3, 3), (3, 4)]},
  "Every cell has its own crossing time. The cheapest way from the top-left to the bottom-right corner "
  "takes more steps but goes round all the 9s (red)."),
 ("p", "Whether the start cell's own time counts is up to the statement. When there are **many** "
       "possible ends - say, any cell on the border - run Dijkstra **once** from the start, then "
       "take the smallest `d` over all the end cells."),
]),

# ---------------------------------------------------------------- 5
("meaning", "5. What does a road cost?", [
 ("p", "The algorithm never changes. The real work is deciding what a vertex is and what each road "
       "costs. Some stories and their costs:"),
 ("table", ["The story", "The cost of a road"], [
   ["a road of length L with speed limit S", "the time `L / S` - a fraction, so `dist` is `double`"],
   ["you want the **most** of something", "turn it into the **least** of something else, e.g. time minus points"],
   ["every road costs the same", "no Dijkstra needed: BFS from lesson 36"],
 ]),
 ("p", "With `double` distances only the types change: `double dist[N]`, "
       "`priority_queue<pair<double, int>, vector<pair<double, int>>, greater<pair<double, int>>>`, "
       "and the road length becomes a `double`. Print with `setprecision`, as in lesson 02."),
 ("note", "Dijkstra needs costs that are **never negative**. With a negative road a finished town could "
          "still get cheaper later, and the answer would be wrong. When you build a cost such as time "
          "minus points, check that it cannot drop below zero."),
]),

]

CHEATSHEET = [
 ("A road with a length", "`vector<pair<int, int>> g[N];` and `g[a].push_back({b, w}); g[b].push_back({a, w});`"),
 ("Start", "`dist[v] = INF` for all, `dist[s] = 0; pq.push({0, s});`"),
 ("Smallest-first queue of (distance, vertex)", "`priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;`"),
 ("Take the nearest", "`long long d = pq.top().first; int v = pq.top().second; pq.pop();`"),
 ("Skip an old entry", "`if (d > dist[v]) continue;`"),
 ("Try a road", "`if (dist[v] + w < dist[u]) { dist[u] = dist[v] + w; pq.push({dist[u], u}); }`"),
 ("Never reached", "`dist[v] == INF`"),
 ("A cell as one number", "`id = r * m + c`, back: `r = id / m`, `c = id % m`"),
 ("Many possible ends", "one Dijkstra, then the smallest `dist` over the ends"),
 ("Every road costs the same", "BFS instead"),
]

PITFALLS = [
 ("The largest on top.",
  "A plain `priority_queue` gives the **largest** distance first. Without `greater` the algorithm "
  "finishes the farthest town first and the answers are wrong or very slow."),
 ("`int` distances.",
  "Sums of many lengths overflow `int`. Use `long long dist[]` and `INF = 1e18`. Do not use "
  "`INT_MAX` as infinity: `INT_MAX + w` overflows."),
 ("The pair the wrong way round.",
  "The graph stores (neighbour, length), the queue stores (distance, vertex). The queue sorts by "
  "`first`, so the distance must be first there."),
 ("Forgetting the skip line.",
  "Without `if (d > dist[v]) continue;` every old entry tries all its roads again. The answer stays "
  "right, but the program can run out of time."),
 ("A negative cost.",
  "Dijkstra is only right when no road is cheaper than 0. Check any cost you build yourself."),
 ("A two-way road stored one way.",
  "\"Between a and b\" means both `g[a]` and `g[b]`. Roads that really are one way are lesson 41."),
]

COMPLEXITY = [
 ["Dijkstra with a priority queue, `n` vertices and `m` roads", "O((n + m) log n)"],
 ["Dijkstra that searches all towns for the nearest", "O(n^2) - fine only for small `n`"],
 ["Dijkstra on an R x C grid", "O(R x C x log(R x C))"],
 ["Many possible ends", "one Dijkstra, then one look at each end"],
 ["Every road costs the same: BFS", "O(n + m)"],
]

EXERCISE = {
    "title": "The cheapest route",
    "call": "cheapest",
    "text": [
        "`n` towns, numbered 1 to `n`. A road `{a, b, w}` joins towns `a` and `b` both ways and costs "
        "`w`. Return the cheapest cost from `s` to `t`, or `-1` if there is no way (section 3).",
    ],
    "code": r"""long long cheapest(int n, vector<vector<int>> roads, int s, int t) {
    vector<pair<int, int>> g[105];
    for (vector<int> r : roads) {
        g[r[0]].push_back({r[1], r[2]});
        g[r[1]].push_back({r[0], r[2]});
    }
    const long long INF = 1e18;
    vector<long long> dist(n + 1, INF);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    // your code here

    return -1;
}""",
    "tests": [
        (["4", "{{1, 2, 5}, {2, 3, 1}, {1, 3, 10}}", "1", "3"], "6"),
        (["2", "{}", "1", "2"], "-1"),
        (["3", "{{1, 2, 4}}", "2", "1"], "4"),
        (["5", "{{1, 2, 2}, {2, 5, 2}, {1, 3, 1}, {3, 4, 1}, {4, 5, 1}}", "1", "5"], "3"),
        (["1", "{}", "1", "1"], "0"),
    ],
    "hint": "`dist[s] = 0; pq.push({0, s});`. While `pq` is not empty: read the top `{d, v}`, pop it, "
            "and skip it if `d > dist[v]`. For every road `{u, w}` from `v`: if `dist[v] + w < "
            "dist[u]`, set `dist[u]` and push `{dist[u], u}`. At the end, `dist[t] == INF` means "
            "there is no way.",
    "solution": r"""long long cheapest(int n, vector<vector<int>> roads, int s, int t) {
    vector<pair<int, int>> g[105];
    for (vector<int> r : roads) {
        g[r[0]].push_back({r[1], r[2]});
        g[r[1]].push_back({r[0], r[2]});
    }
    const long long INF = 1e18;
    vector<long long> dist(n + 1, INF);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    dist[s] = 0;
    pq.push({0, s});
    while (!pq.empty()) {
        long long d = pq.top().first;
        int v = pq.top().second;
        pq.pop();
        if (d > dist[v]) {
            continue;
        }
        for (pair<int, int> e : g[v]) {
            int u = e.first, w = e.second;
            if (dist[v] + w < dist[u]) {
                dist[u] = dist[v] + w;
                pq.push({dist[u], u});
            }
        }
    }
    if (dist[t] == INF) {
        return -1;
    }
    return dist[t];
}""",
}
