# -*- coding: utf-8 -*-
"""Lesson 39 - Union-find. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "39_DSU"
LEGACY_DONE_KEY = "cpp_done_37_DSU"
BRAND = "Lesson 39 · Union-find"
FOOTER = ("Lesson 39 · C++17 union-find (disjoint set union). Problem links point to "
          "arena.olimpiici.com; statements are in Bulgarian and downloadable as PDF from each "
          "problem page.")

TITLE = "C++17 Union-find - which group is it in?"
SUBTITLE = ("Lesson 39 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (1 from Group D, 2 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("idea", "1. Groups that join", [
 ("p", "`n` people start alone. Again and again, two of them become friends, and their whole "
       "groups of friends join into one. At any moment we want to know: are `a` and `b` in the "
       "same group?"),
 ("p", "**Union-find** (also called **DSU**, disjoint set union) keeps every group as a little "
       "tree. Each person points to a **parent**; following the parents you reach the group's "
       "**leader**, whose parent is itself. Two people are in the same group exactly when they "
       "have the same leader."),
 ("code", """int par[100005];

for (int i = 1; i <= n; i++) par[i] = i;   // everybody is their own leader"""),
 ("fig", "graph", {"dir": True, "nodes": {"1": [0.6, 0], "2": [0, 1], "3": [1.2, 1], "4": [1.2, 2],
                                          "5": [3, 0], "6": [2.5, 1], "7": [3.5, 1]},
                   "edges": [("2", "1"), ("3", "1"), ("4", "3"), ("6", "5"), ("7", "5")],
                   "hi": {"a": ["1", "5"]}, "lab": {"1": "leader", "5": "leader"}, "labpos": "n"},
  "Two groups, each a little tree. Every person points to a parent; following the arrows ends at the "
  "leader (orange). 4 and 2 have the same leader, 1, so they are in the same group."),
]),

# ---------------------------------------------------------------- 2
("find", "2. find and join", [
 ("p", "`find(x)` climbs to the leader. On the way back it points every person it passed "
       "**straight at the leader**, so the next climb is short - this is called **path "
       "compression**. `join(a, b)` makes one leader point at the other:"),
 ("code", """int find(int x) {
    if (par[x] == x) return x;
    par[x] = find(par[x]);           // remember the leader directly
    return par[x];
}

void join(int a, int b) {
    a = find(a);
    b = find(b);
    if (a != b) par[a] = b;          // two different groups become one
}

// same group?  find(a) == find(b)"""),
 ("fig", "panels", {"ops": ["find(4)"], "panels": [
     ["graph", {"dir": True, "nodes": {"1": [0, 0], "2": [0, 1], "3": [0, 2], "4": [0, 3]},
                "edges": [("2", "1"), ("3", "2"), ("4", "3")], "hi": {"a": ["1"]}, "unit": 50}, "before"],
     ["graph", {"dir": True, "nodes": {"1": [1, 0], "2": [0, 1.2], "3": [1, 1.2], "4": [2, 1.2]},
                "edges": [("2", "1"), ("3", "1", "", "g"), ("4", "1", "", "g")], "hi": {"a": ["1"]}, "unit": 50},
      "after"]]},
  "Path compression: `find(4)` climbs 4, 3, 2, 1. On the way back it points 4 and 3 straight at the leader "
  "(green), so the next climb is short."),
 ("p", "These fifteen lines are the whole structure. With path compression the climbs stay so "
       "short that every operation is practically one step."),
]),

# ---------------------------------------------------------------- 3
("size", "3. Sizes and the number of groups", [
 ("p", "Keep the size of each group at its leader, and hang the **smaller** group under the "
       "bigger one - the trees stay flat. Count the groups as you go: every real join makes one "
       "group fewer."),
 ("code", """int sz[100005], groups;

// at the start: par[i] = i, sz[i] = 1, groups = n

void join(int a, int b) {
    a = find(a);
    b = find(b);
    if (a == b) return;              // already together
    if (sz[a] > sz[b]) swap(a, b);   // a is the smaller group
    par[a] = b;
    sz[b] += sz[a];
    groups--;
}"""),
 ("fig", "graph", {"dir": True, "nodes": {"1": [0.6, 0], "2": [0, 1], "3": [1.2, 1], "5": [2.4, 1], "6": [2.4, 2]},
                   "edges": [("2", "1"), ("3", "1"), ("6", "5"), ("5", "1", "", "a")],
                   "hi": {"a": ["1"], "b": ["5"]}, "lab": {"1": "size 3 + 2 = 5", "5": "size 2"},
                   "labpos": {"1": "e", "5": "e"}},
  "Joining a group of 3 (leader 1) and a group of 2 (leader 5): the smaller one is hung under the bigger "
  "one, so the trees stay flat."),
 ("p", "The size of `x`'s group is `sz[find(x)]` - read it at the leader only."),
]),

# ---------------------------------------------------------------- 4
("shared", "4. Joining through something shared", [
 ("p", "Often the statement does not list pairs - you have to see what makes two things belong "
       "together:"),
 ("list", ["**A permutation `p`**: join `i` with `p[i]`. Each group is one cycle (lesson 38), so "
           "`groups` counts the cycles.",
           "**Numbers that share a prime factor**: factorise each number (lesson 20). For every "
           "prime, remember the first number that had it, `first[p]`, and join every later "
           "number with that one. Two numbers sharing any prime end up together, even through "
           "a chain of others.",
           "**Cells of a grid**: give cell `(r, c)` the number `r * m + c` and join it with its "
           "free neighbours."]),
 ("code", """int first[1000001];                  // 0 = no number had this prime yet

for (int i = 1; i <= n; i++) {
    int x = a[i];
    for (int p = 2; p * p <= x; p++) {
        if (x % p != 0) continue;
        while (x % p == 0) x /= p;
        if (first[p] == 0) first[p] = i; else join(i, first[p]);
    }
    if (x > 1) {                      // one prime factor is left
        if (first[x] == 0) first[x] = i; else join(i, first[x]);
    }
}"""),
]),

# ---------------------------------------------------------------- 5
("when", "5. Union-find or DFS?", [
 ("table", ["Situation", "Use"], [
   ["the whole graph is given, then you count its pieces once", "DFS (lesson 34) or union-find"],
   ["joins and questions are mixed, one after another", "union-find"],
   ["you need distances or the route", "BFS (lesson 36) - union-find knows only \"same group\""],
   ["things must be split apart again", "neither directly - union-find can only join"],
 ]),
 ("p", "One famous use: the **cheapest network**. Sort all possible roads by price (lesson 07) "
       "and take each road that joins two different groups. Roads inside a group are skipped, "
       "because the towns are already connected. The result connects everything at the least "
       "total price."),
]),

]

CHEATSHEET = [
 ("Start", "`par[i] = i`, `sz[i] = 1`, `groups = n`"),
 ("Leader", "`find(x)`: climb `par`, pointing every step at the leader"),
 ("Same group?", "`find(a) == find(b)`"),
 ("Join", "leaders `a`, `b`; if different, hang the smaller under the bigger"),
 ("Size of `x`'s group", "`sz[find(x)]`"),
 ("Number of groups", "`groups--` on every real join"),
 ("Permutation cycles", "join `i` with `p[i]`"),
 ("Sharing a prime", "join each number with the first that had the prime"),
 ("Grid cell `(r, c)`", "number `r * m + c`"),
 ("Cheapest network", "sort roads by price; take a road if it joins two groups"),
]

PITFALLS = [
 ("Joining the people instead of the leaders.",
  "`par[a] = b` without `find` first breaks the trees. Always join `find(a)` with `find(b)`."),
 ("Reading `sz[x]` for a non-leader.",
  "Only the leader's size is kept up to date. Use `sz[find(x)]`."),
 ("Counting a join that changed nothing.",
  "If `a` and `b` already share a leader, `groups` must not go down."),
 ("Forgetting to start every `par[i] = i`.",
  "A global array is all 0, so every `find` climbs to the non-existent vertex 0."),
 ("Expecting distances.",
  "Union-find answers only \"same group or not\". For how far apart, use BFS."),
]

COMPLEXITY = [
 ["`find` and `join` with path compression", "practically O(1) each"],
 ["`n` people and `m` joins", "about O(n + m)"],
 ["Joining numbers through their prime factors", "O(n * sqrt(max value))"],
 ["Cheapest network with `m` roads", "O(m log m) - the sorting"],
 ["Memory", "two arrays of size `n`"],
]

EXERCISE = {
    "title": "The first useless road",
    "call": "firstUseless",
    "text": [
        "`n` villages, numbered 1 to `n`, get roads one at a time, in the order of `roads`. A road is "
        "**useless** if its two villages were already connected by earlier roads. Return the number "
        "(1, 2, ...) of the first useless road, or 0 if every road is useful. Use union-find (section "
        "2).",
    ],
    "code": r"""int par[105];

int find(int x) {
    if (par[x] == x) {
        return x;
    }
    return par[x] = find(par[x]);
}

int firstUseless(int n, vector<pair<int, int>> roads) {
    for (int i = 1; i <= n; i++) {
        par[i] = i;
    }
    // your code here

    return 0;
}""",
    "tests": [
        (["3", "{{1, 2}, {2, 3}, {1, 3}}"], "3"),
        (["4", "{{1, 2}, {3, 4}}"], "0"),
        (["2", "{{1, 2}, {2, 1}}"], "2"),
        (["5", "{{1, 2}, {3, 4}, {2, 3}, {4, 1}, {5, 5}}"], "4"),
        (["3", "{{2, 2}}"], "1"),
    ],
    "hint": "For road number `i` (counting from 1), find both leaders: `int a = find(roads[i - "
            "1].first);` and the same for `second`. If they are equal, return `i`. Otherwise join "
            "them: `par[a] = b;`.",
    "solution": r"""int par[105];

int find(int x) {
    if (par[x] == x) {
        return x;
    }
    return par[x] = find(par[x]);
}

int firstUseless(int n, vector<pair<int, int>> roads) {
    for (int i = 1; i <= n; i++) {
        par[i] = i;
    }
    int k = roads.size();
    for (int i = 1; i <= k; i++) {
        int a = find(roads[i - 1].first);
        int b = find(roads[i - 1].second);
        if (a == b) {
            return i;
        }
        par[a] = b;
    }
    return 0;
}""",
}
