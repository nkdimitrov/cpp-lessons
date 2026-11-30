# -*- coding: utf-8 -*-
"""Lesson 41 - Dijkstra on one-way roads. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "41_Directed_Dijkstra"
LEGACY_DONE_KEY = "cpp_done_47_Directed_Dijkstra"
BRAND = "Lesson 41 · Dijkstra on one-way roads"
FOOTER = ("Lesson 41 · C++17 Dijkstra on directed graphs. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Dijkstra on one-way roads - directed graphs"
SUBTITLE = ("Lesson 41 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("arrows", "1. One-way roads", [
 ("p", "In a **directed** graph every edge is an **arrow** from `a` to `b`. You may go from `a` to "
       "`b`, but not back - unless there is a second arrow. One-way streets, flights, a bus line that "
       "only goes forward, moves in a game that cannot be undone: all of them are arrows."),
 ("p", "Storing it is easy: push the edge **only one way**."),
 ("code", """const int N = 100005;
vector<pair<int, int>> g[N];      // g[a]: the arrows out of a, as (b, length)

// inside main, after reading n and m:
for (int i = 0; i < m; i++) {
    int a, b, w;
    cin >> a >> b >> w;
    g[a].push_back({b, w});       // only a -> b
}"""),
 ("p", "Three towns and the arrows 1 -> 2 (length 3), 2 -> 3 (length 4) and 3 -> 1 (length 2). "
       "From 1 to 3 the only way is 1 -> 2 -> 3, length 7. From 3 to 1 there is a direct arrow, "
       "length 2. With arrows, \"from a to b\" and \"from b to a\" are two different questions."),
 ("fig", "graph", {"dir": True, "nodes": {"1": [0, 1], "2": [1.6, 0], "3": [3.2, 1]},
                   "edges": [("1", "2", "3"), ("2", "3", "4"), ("3", "1", "2", "a")], "hi": {"g": ["1"]}},
  "From 1 to 3 the only way is 1 -> 2 -> 3, length 7. From 3 to 1 there is a direct arrow of length 2."),
 ("p", "The statement tells you which kind of graph you have. \"A road **between** a and b\" is two-way. "
       "\"A road **from** a **to** b\", \"a flight\", \"a one-way street\" is an arrow."),
]),

# ---------------------------------------------------------------- 2
("same", "2. The same Dijkstra", [
 ("p", "Dijkstra from lesson 40 never asks whether a road is two-way. It only follows the lists in "
       "`g`. So on a directed graph the algorithm does not change **at all** - only the reading "
       "loop above pushes one arrow instead of two."),
 ("p", "One thing happens much more often: towns that **cannot be reached**. A town can have roads "
       "and still be unreachable, because all its arrows point away from it. Their `dist` stays "
       "`INF`, and the statement says what to print for them."),
 ("p", "With the three towns above, Dijkstra from town 1 gives `dist[2] = 3` and `dist[3] = 7`. "
       "Remove the arrow 1 -> 2 and nothing can be reached from 1 any more, although 1 still has an "
       "arrow coming in from 3."),
]),

# ---------------------------------------------------------------- 3
("price", "3. When the price depends on the direction", [
 ("p", "Even a move you can make both ways may cost a different amount each way. Uphill is slower "
       "than downhill. On a grid where every cell has its own time, stepping from a quick cell into "
       "a slow one costs the slow cell's time, and stepping back costs the quick cell's time."),
 ("p", "Think of such a move as **two arrows** with two different lengths. That is exactly what the "
       "grid code in lesson 40 did without saying so: the line `d[r][c] + t[nr][nc]` pays for the "
       "cell you step **into**."),
 ("p", "The same goes for a price that belongs to a **town**: a fee for entering it, or points you "
       "collect there. Put it on every arrow that goes **into** that town:"),
 ("code", """// a two-way road a - b of length w, and entering town v costs fee[v]
g[a].push_back({b, w + fee[b]});      // a -> b pays b's fee
g[b].push_back({a, w + fee[a]});      // b -> a pays a's fee"""),
 ("fig", "graph", {"dir": True, "nodes": {"a": [0, 0, "a"], "b": [2.6, 0, "b"]},
                   "edges": [("a", "b", "2 + 5 = 7", "a", 22), ("b", "a", "2 + 1 = 3", "b", 22)],
                   "lab": {"a": "fee 1", "b": "fee 5"}, "labpos": {"a": "w", "b": "e"}, "labk": "d"},
  "A two-way road of length 2 between towns with entry fees 1 and 5 becomes two arrows: 7 into `b`, "
  "3 into `a`."),
 ("p", "Now one two-way road has become two arrows of different lengths, and plain Dijkstra does the "
       "rest."),
]),

# ---------------------------------------------------------------- 4
("reverse", "4. Everyone to one place: turn the arrows round", [
 ("p", "Dijkstra gives the distance **from** one start **to** every town. Sometimes you need the "
       "opposite: the distance from every town **to** one place, for example to the hospital. Running "
       "Dijkstra from every town is far too slow."),
 ("p", "The trick: build a second graph with every arrow **turned round**, and run Dijkstra on it "
       "once, from the hospital. A route v -> ... -> H in the real graph is a route "
       "H -> ... -> v in the turned graph, with the same length."),
 ("fig", "panels", {"ops": ["turn round"], "panels": [
     ["graph", {"dir": True, "unit": 52, "nodes": {"H": [0, 0], "A": [1.5, 0], "B": [1.5, 1.3], "C": [3, 1.3]},
                "edges": [("A", "H", "3"), ("B", "A", "2"), ("B", "H", "6"), ("C", "B", "1")], "hi": {"a": ["H"]}},
      "real arrows"],
     ["graph", {"dir": True, "unit": 52, "nodes": {"H": [0, 0], "A": [1.5, 0], "B": [1.5, 1.3], "C": [3, 1.3]},
                "edges": [("H", "A", "3"), ("A", "B", "2"), ("H", "B", "6"), ("B", "C", "1")], "hi": {"a": ["H"]}},
      "turned arrows"]]},
  "Every route from a town to H in the real graph (left) is a route from H to that town in the turned "
  "graph (right), with the same length. One Dijkstra from H on the right answers every town."),
 ("p", "Keep both graphs in one array, `g[0]` for the real arrows and `g[1]` for the turned ones, "
       "and give Dijkstra the number of the graph to use:"),
 ("code", """const int N = 100005;
const long long INF = 1e18;
vector<pair<int, int>> g[2][N];       // g[0]: the real arrows, g[1]: the same arrows turned round
long long dist[2][N];
int n;

void dijkstra(int k, int s) {         // Dijkstra on graph g[k] from s, into dist[k]
    for (int v = 1; v <= n; v++) dist[k][v] = INF;
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    dist[k][s] = 0;
    pq.push({0, s});
    while (!pq.empty()) {
        long long d = pq.top().first;
        int v = pq.top().second;
        pq.pop();
        if (d > dist[k][v]) continue;
        for (pair<int, int> e : g[k][v]) {
            int u = e.first, w = e.second;
            if (dist[k][v] + w < dist[k][u]) {
                dist[k][u] = dist[k][v] + w;
                pq.push({dist[k][u], u});
            }
        }
    }
}"""),
 ("code", """// reading one arrow a -> b of length w
g[0][a].push_back({b, w});            // the real arrow
g[1][b].push_back({a, w});            // the same arrow, turned round"""),
 ("p", "After `dijkstra(1, h)`, `dist[1][v]` is the length from `v` **to** `h`. With two-way roads both "
       "graphs are the same, so the trick is only needed for arrows."),
]),

# ---------------------------------------------------------------- 5
("back", "5. There and back", [
 ("p", "You leave home `h`, visit one shop and come back. With one-way streets the way back is a "
       "different route with a different length. For every town `v`:"),
 ("list", ["`dist[0][v]` - from home to `v`: Dijkstra on the real graph from `h`;",
           "`dist[1][v]` - from `v` back home: Dijkstra on the turned graph from `h`;",
           "the round trip through `v` costs `dist[0][v] + dist[1][v]`."]),
 ("code", """dijkstra(0, h);
dijkstra(1, h);
long long best = INF;
for (int v = 1; v <= n; v++) {
    if (!shop[v]) continue;
    if (dist[0][v] == INF || dist[1][v] == INF) continue;     // cannot get there, or back
    best = min(best, dist[0][v] + dist[1][v]);
}"""),
 ("p", "Two runs of Dijkstra answer the question for every shop at once."),
]),

# ---------------------------------------------------------------- 6
("forward", "6. Arrows that only go forward", [
 ("p", "The stops of a bus line are numbered 1, 2, ..., n, and you can only travel forward. Every "
       "arrow goes from a smaller stop to a larger one. Then you do not even need a priority queue. "
       "Go through the stops in order. By the time you reach stop `i`, every arrow into `i` has come "
       "from an earlier stop, which is already final:"),
 ("code", """// every arrow in g[i] goes from stop i to a later stop
for (int i = 1; i <= n; i++) dist[i] = INF;
dist[1] = 0;
for (int i = 1; i <= n; i++) {
    if (dist[i] == INF) continue;         // stop i cannot be reached
    for (pair<int, int> e : g[i]) {
        int j = e.first, w = e.second;
        if (dist[i] + w < dist[j]) dist[j] = dist[i] + w;
    }
}"""),
 ("p", "It gives the same answers as Dijkstra, in a single loop. Here `g` and `dist` are the "
       "one-graph arrays from lesson 40. The loop is right **only** when every arrow goes forward. If "
       "one arrow can go back, use Dijkstra."),
 ("fig", "cells", {"label": "dist", "cells": [0, 3, 4, 9, 8], "idx": 1, "gap": 30, "hi": {"g": [0]},
                   "arcs": [[0, 1, "3", "b"], [1, 2, "1", "b"], [2, 4, "4", "b"],
                            [0, 2, "5", "a", "below"], [1, 3, "6", "a", "below"], [3, 4, "1", "a", "below"]]},
  "Bus stops 1 to 5, and arrows that only go forward. Going through the stops in order, every arrow into a "
  "stop comes from an earlier stop whose `dist` is already final."),
]),

]

CHEATSHEET = [
 ("A one-way road a -> b", "`g[a].push_back({b, w});` - only this one"),
 ("A two-way road", "push it both ways, as in lesson 40"),
 ("Dijkstra on arrows", "exactly the code of lesson 40"),
 ("Cannot be reached", "`dist[v] == INF` - much more common with arrows"),
 ("A price for entering town `v`", "add it to every arrow into `v`: `{b, w + fee[b]}`"),
 ("Two graphs in one array", "`vector<pair<int, int>> g[2][N]; long long dist[2][N];`"),
 ("Turn an arrow round", "`g[0][a].push_back({b, w}); g[1][b].push_back({a, w});`"),
 ("From every town to `h`", "`dijkstra(1, h)`, then read `dist[1][v]`"),
 ("There and back through `v`", "`dist[0][v] + dist[1][v]`, skipping `INF`"),
 ("Arrows only forward", "a plain loop over the stops `i = 1 ... n`"),
]

PITFALLS = [
 ("Two arrows where the statement has one.",
  "Pushing a one-way road both ways lets the route use it backwards, and the answer comes out too "
  "small. Read \"from a to b\" against \"between a and b\"."),
 ("The arrow the wrong way round.",
  "\"a can be reached from b\" is the arrow b -> a. Draw the first example from the statement and "
  "check that your arrows match it."),
 ("Dijkstra from every town.",
  "To get the distance from every town to one place, turn the arrows round and run Dijkstra once. "
  "`n` runs are too slow."),
 ("Adding `INF`.",
  "A town you cannot reach, or cannot leave, has `INF`. Skip it before you add `dist[0][v] + dist[1][v]`, "
  "or it can look like an answer."),
 ("The town's price on the wrong arrows.",
  "A fee for **entering** `v` goes on the arrows **into** `v`. Put it on the arrows out of `v` and the "
  "route pays for the start and never for the end."),
 ("The forward loop on a graph with a backward arrow.",
  "The plain loop only works when every arrow goes from a smaller number to a larger one. Otherwise "
  "use Dijkstra."),
]

COMPLEXITY = [
 ["Reading a directed graph", "O(n + m) - every arrow stored once"],
 ["Dijkstra on arrows", "O((n + m) log n), the same as lesson 40"],
 ["From every town to one place, with the turned graph", "one Dijkstra instead of `n`"],
 ["There and back for every town", "two Dijkstras, then O(n)"],
 ["Arrows that only go forward", "O(n + m) - no priority queue"],
]

EXERCISE = {
    "title": "There and back",
    "call": "roundTrip",
    "text": [
        "`n` towns, numbered 1 to `n`, and one-way roads: `{a, b, w}` goes only from `a` to `b` and "
        "costs `w`. Return the cheapest cost to go from town 1 to town `n` **and back** to town 1, or "
        "`-1` if that is impossible. Run Dijkstra twice (section 5).",
    ],
    "code": r"""const long long INF = 1e18;
vector<pair<int, int>> g[105];

long long dijkstra(int n, int s, int t) {
    vector<long long> dist(n + 1, INF);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    // your code here

    return dist[t];
}

long long roundTrip(int n, vector<vector<int>> arrows) {
    for (vector<int> a : arrows) {
        g[a[0]].push_back({a[1], a[2]});
    }
    long long there = dijkstra(n, 1, n);
    long long back = dijkstra(n, n, 1);
    // your code here

    return -1;
}""",
    "tests": [
        (["2", "{{1, 2, 3}, {2, 1, 4}}"], "7"),
        (["2", "{{1, 2, 3}}"], "-1"),
        (["3", "{{1, 2, 1}, {2, 3, 1}, {3, 1, 5}, {1, 3, 9}}"], "7"),
        (["3", "{{1, 3, 2}, {3, 2, 1}, {2, 1, 1}, {3, 1, 10}}"], "4"),
        (["1", "{}"], "0"),
    ],
    "hint": "`dijkstra` is the code of lesson 40, with each road going one way only. In `roundTrip`: "
            "if `there` or `back` is `INF`, return -1; otherwise return their sum.",
    "solution": r"""const long long INF = 1e18;
vector<pair<int, int>> g[105];

long long dijkstra(int n, int s, int t) {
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
    return dist[t];
}

long long roundTrip(int n, vector<vector<int>> arrows) {
    for (vector<int> a : arrows) {
        g[a[0]].push_back({a[1], a[2]});
    }
    long long there = dijkstra(n, 1, n);
    long long back = dijkstra(n, n, 1);
    if (there == INF || back == INF) {
        return -1;
    }
    return there + back;
}""",
}
