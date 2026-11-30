# -*- coding: utf-8 -*-
"""Lesson 38 - Directed graphs and order. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "38_Graphs_Traversal"
LEGACY_DONE_KEY = "cpp_done_33_Graphs_Traversal"
BRAND = "Lesson 38 · One-way arrows and order"
FOOTER = ("Lesson 38 · C++17 directed graphs. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Graphs with one-way arrows - following them, and putting things in order"
SUBTITLE = ("Lesson 38 | Theory, cheat sheet and 4 practice problems "
            "from arena.olimpiici.com (3 from Group D, 1 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("arrows", "1. Arrows and how to store them", [
 ("p", "A **graph** is a set of points, the **vertices**, joined by lines, the **edges**. In this "
       "lesson the edges are **arrows**: `a -> b` lets you go from `a` to `b`, but not back. "
       "\"`a` must be done before `b`\", \"`a` points at `b`\", \"from city `a` a bus goes to "
       "`b`\" are all arrows."),
 ("p", "Store one list per vertex (lesson 06): the vertices its arrows point to. Count arrows "
       "going in and coming out as you read:"),
 ("code", """const int N = 100005;
vector<int> g[N];
int indeg[N], outdeg[N];

int n, m;
cin >> n >> m;
for (int i = 0; i < m; i++) {
    int a, b;
    cin >> a >> b;
    g[a].push_back(b);             // only this direction
    outdeg[a]++;
    indeg[b]++;
}"""),
 ("fig", "graph", {"dir": True, "nodes": {"a": [0, 0], "b": [1.3, 0], "c": [2.6, 0], "d": [3.9, 0]},
                   "edges": [("a", "b"), ("b", "c"), ("c", "d")], "hi": {"g": ["a"], "r": ["d"]},
                   "lab": {"a": "indeg 0", "d": "outdeg 0"}, "labpos": "s"},
  "A chain of tickets `a -> b -> c -> d`. The start is the only vertex with no arrows in; the end is the "
  "only one with no arrows out."),
 ("p", "Degrees alone answer many questions. In a chain of tickets `a -> b -> c -> d`, the start "
       "is the only vertex with `indeg == 0` and the end the only one with `outdeg == 0`. For "
       "two-way roads, add both `g[a].push_back(b)` and `g[b].push_back(a)` (lesson 33)."),
]),

# ---------------------------------------------------------------- 2
("matrix", "2. A table for small graphs", [
 ("p", "When there are only a few hundred vertices, a table `adj[a][b]` - \"is there an arrow "
       "from `a` to `b`?\" - is even simpler, and answers that question in one step:"),
 ("code", """bool adj[505][505];
adj[a][b] = true;                  // the arrow a -> b

int cnt = 0;                       // how many arrows go out of v
for (int u = 1; u <= n; u++)
    if (adj[v][u]) cnt++;"""),
 ("fig", "panels", {"arrow": False, "gap": 40, "panels": [
     ["graph", {"dir": True, "nodes": {"1": [0, 0], "2": [1.3, 0], "3": [1.3, 1.3], "4": [0, 1.3]},
                "edges": [("1", "2"), ("1", "3"), ("2", "3"), ("3", "4")]}],
     ["grid", {"cells": [[0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]], "rh": 1, "chh": 1, "cw": 30,
               "hi": {"g": [(0, 1), (0, 2), (1, 2), (2, 3)]}}, "adj[a][b]"]]},
  "Four arrows and their table: row `a`, column `b` holds 1 when there is an arrow `a -> b`."),
 ("table", ["", "List per vertex", "Table"], [
   ["memory", "O(n + m)", "O(n * n) - only for small `n`"],
   ["is there an arrow `a -> b`?", "walk the list of `a`", "O(1)"],
   ["all arrows out of `a`", "exactly those", "O(n), even if there are few"],
 ]),
]),

# ---------------------------------------------------------------- 3
("follow", "3. One arrow out of every vertex", [
 ("p", "Often every vertex has **exactly one** arrow out: \"each child passes the ball to "
       "`p[i]`\", \"box `i` holds the key to box `p[i]`\". Then you do not even need lists - "
       "`p[i]` is the arrow. Following the arrows from `x` is one line: `x = p[x]`."),
 ("p", "If `p` is a **permutation** (every vertex also has exactly one arrow in), the arrows form "
       "separate **cycles**. Count them by walking each cycle once and marking it:"),
 ("code", """bool vis[N];
int cycles = 0;
for (int i = 1; i <= n; i++) {
    if (vis[i]) continue;
    cycles++;                      // a new cycle starts at i
    int x = i;
    while (!vis[x]) {              // walk round it
        vis[x] = true;
        x = p[x];
    }
}"""),
 ("p", "For `p = {2, 3, 1, 5, 4}` the cycles are `1 -> 2 -> 3 -> 1` and `4 -> 5 -> 4`. A useful "
       "fact: to sort a permutation by swapping two elements at a time, you need exactly "
       "`n - cycles` swaps."),
 ("p", "If arrows may meet (two vertices pointing at the same one), a walk from any vertex still "
       "ends up going round a cycle - but some vertices lead **into** a cycle without being on "
       "one."),
 ("fig", "graph", {"dir": True, "nodes": {"1": [0, 0], "7": [-1.2, 1.2], "6": [0, 1.2], "2": [1.2, 0.6],
                                          "3": [2.4, 0.6], "4": [3.5, 0], "5": [3.5, 1.2]},
                   "edges": [("1", "2"), ("7", "6"), ("6", "2"), ("2", "3"), ("3", "4"), ("4", "5"), ("5", "3")],
                   "hi": {"a": ["3", "4", "5"]}},
  "One arrow out of every vertex. The walks from 1 and from 7 lead into the cycle 3 -> 4 -> 5 -> 3 "
  "(orange) without being on it."),
]),

# ---------------------------------------------------------------- 4
("reach", "4. Everything you can reach", [
 ("p", "Which vertices can be reached from `s` by following arrows? Visit `s`, then every vertex "
       "its arrows point to, and so on - marking each vertex the first time, so it is visited only "
       "once. Recursion (lesson 18) does it in a few lines. This is **depth-first search**, "
       "**DFS**:"),
 ("code", """bool vis[N];
int cnt = 0;

void dfs(int v) {
    vis[v] = true;
    cnt++;
    for (int u : g[v])
        if (!vis[u]) dfs(u);
}

// dfs(s); now vis[v] says whether v is reachable, and cnt how many are"""),
 ("p", "With two-way roads, one `dfs` visits exactly one **piece** of the graph. Start a new "
       "`dfs` from every vertex not yet visited and you count the pieces. Inside `dfs` you can "
       "also add up anything about the piece - how many vertices, how many roads (each road is "
       "seen twice, once from each end)."),
]),

# ---------------------------------------------------------------- 5
("topo", "5. Who goes first: topological order", [
 ("p", "Arrows mean \"before\": a task `a -> b` must be done before `b`. In what order can all "
       "tasks be done? Repeat: take a task with **no arrows coming in** (nothing has to happen "
       "before it), do it, and remove its arrows. A queue (lesson 20) keeps the ready tasks:"),
 ("code", """queue<int> q;
for (int v = 1; v <= n; v++)
    if (indeg[v] == 0) q.push(v);

vector<int> order;
while (!q.empty()) {
    int v = q.front();
    q.pop();
    order.push_back(v);
    for (int u : g[v]) {
        indeg[u]--;                // one requirement of u is done
        if (indeg[u] == 0) q.push(u);
    }
}
if ((int)order.size() < n) cout << "there is a cycle\\n";"""),
 ("fig", "graph", {"dir": True, "nodes": {"1": [0, 0], "2": [0, 1.3], "3": [1.4, 0.4], "5": [1.4, 1.6],
                                          "4": [2.8, 0.9]},
                   "edges": [("1", "3"), ("2", "3"), ("3", "4"), ("2", "5"), ("5", "4")],
                   "lab": {"1": "1st", "2": "2nd", "3": "3rd", "5": "4th", "4": "5th"},
                   "labpos": {"1": "n", "2": "s", "3": "n", "5": "s", "4": "n"}},
  "Each time, take a task with no arrows coming in. 1 and 2 are ready at the start; 3 and 5 become ready "
  "once 1 and 2 are done; 4 comes last."),
 ("p", "If the arrows go round in a **cycle**, none of its tasks ever becomes ready - so fewer "
       "than `n` tasks come out. That is also the simplest test for \"is there a cycle?\"."),
 ("p", "The order also gives longest chains: going through `order`, set "
       "`len[u] = max(len[u], len[v] + 1)` for every arrow `v -> u`."),
]),

]

CHEATSHEET = [
 ("Store an arrow `a -> b`", "`g[a].push_back(b);` - only this way"),
 ("Two-way road", "push both directions"),
 ("Arrows in / out", "`indeg[b]++`, `outdeg[a]++` while reading"),
 ("Small graph", "`bool adj[N][N]` - one-step check"),
 ("One arrow out of each vertex", "`p[x]`; follow with `x = p[x]`"),
 ("Cycles of a permutation", "walk each unvisited `i` round its cycle, marking"),
 ("Swaps to sort a permutation", "`n - cycles`"),
 ("Reachable from `s`", "`dfs(s)` with `vis[]`"),
 ("Pieces of a two-way graph", "a new `dfs` from every unvisited vertex"),
 ("An order that respects every arrow", "queue of `indeg == 0`, remove arrows"),
 ("Is there a cycle?", "fewer than `n` vertices came out of the queue"),
]

PITFALLS = [
 ("Storing an arrow both ways.",
  "`a -> b` is not `b -> a`. Push only `g[a].push_back(b)` unless the roads are two-way."),
 ("Forgetting `vis[]`.",
  "With a cycle, `dfs` without marks goes round for ever and crashes."),
 ("Marking too late.",
  "Set `vis[v] = true` at the start of `dfs(v)`, before visiting the neighbours."),
 ("Recursion too deep.",
  "A chain of `10^5` vertices means `10^5` calls inside each other, which may crash. Then use a "
  "loop with your own `stack` instead of recursion."),
 ("A table for a big graph.",
  "`bool adj[100000][100000]` is 10 GB. Use lists when `n` is large."),
]

COMPLEXITY = [
 ["Reading `m` arrows into lists", "O(n + m)"],
 ["Table `adj[n][n]`", "O(n * n) memory"],
 ["Counting the cycles of a permutation", "O(n)"],
 ["`dfs` from one vertex / over all pieces", "O(n + m)"],
 ["Topological order", "O(n + m)"],
]

EXERCISE = {
    "title": "Is there a cycle?",
    "call": "hasCycle",
    "text": [
        "There are `n` tasks, numbered 1 to `n`. An arrow `{a, b}` means that task `a` must be done "
        "before task `b`. Return `true` if the arrows go round in a circle, so that no order of the "
        "tasks can respect them all.",
        "Take out the tasks with no arrows coming in, one by one, as in section 5. If some tasks are "
        "never taken out, there is a cycle.",
    ],
    "code": r"""bool hasCycle(int n, vector<pair<int, int>> arrows) {
    vector<int> g[105];
    int indeg[105] = {0};
    for (pair<int, int> e : arrows) {
        g[e.first].push_back(e.second);
        indeg[e.second]++;
    }
    queue<int> q;
    int removed = 0;
    // your code here

    return removed < n;
}""",
    "tests": [
        (["3", "{{1, 2}, {2, 3}}"], "false"),
        (["3", "{{1, 2}, {2, 3}, {3, 1}}"], "true"),
        (["1", "{}"], "false"),
        (["4", "{{1, 2}, {2, 1}, {3, 4}}"], "true"),
        (["4", "{{1, 2}, {1, 3}, {2, 4}, {3, 4}}"], "false"),
    ],
    "hint": "Push every task with `indeg == 0`. While the queue is not empty: take the front task "
            "`v`, do `removed++`, and for every `u` in `g[v]` do `indeg[u]--`; when it reaches 0, "
            "push `u`.",
    "solution": r"""bool hasCycle(int n, vector<pair<int, int>> arrows) {
    vector<int> g[105];
    int indeg[105] = {0};
    for (pair<int, int> e : arrows) {
        g[e.first].push_back(e.second);
        indeg[e.second]++;
    }
    queue<int> q;
    int removed = 0;
    for (int v = 1; v <= n; v++) {
        if (indeg[v] == 0) {
            q.push(v);
        }
    }
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        removed++;
        for (int u : g[v]) {
            indeg[u]--;
            if (indeg[u] == 0) {
                q.push(u);
            }
        }
    }
    return removed < n;
}""",
}
