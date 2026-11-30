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
 ("p", "The size of `x`'s group is `sz[find(x)]` - read it at the leader only."),
]),

# ---------------------------------------------------------------- 4
("shared", "4. Joining through something shared", [
 ("p", "Often the statement does not list pairs - you have to see what makes two things belong "
       "together:"),
 ("list", ["**A permutation `p`**: join `i` with `p[i]`. Each group is one cycle (lesson 38), so "
           "`groups` counts the cycles.",
           "**Numbers that share a prime factor**: factorise each number (lesson 23). For every "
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
