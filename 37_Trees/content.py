# -*- coding: utf-8 -*-
"""Lesson 37 - Trees. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "37_Trees"
LEGACY_DONE_KEY = "cpp_done_36_Trees"
BRAND = "Lesson 37 · Trees"
FOOTER = ("Lesson 37 · C++17 trees. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Trees - families, bosses and branches"
SUBTITLE = ("Lesson 37 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("tree", "1. A graph with no cycles", [
 ("p", "A **tree** is a connected graph with no cycles. Family trees, the bosses in a company, "
       "the folders on a computer are all trees. Three facts always hold:"),
 ("list", ["a tree with `n` vertices has exactly `n - 1` edges;",
           "between any two vertices there is exactly **one** path;",
           "removing any edge splits it into two pieces."]),
 ("p", "Because there is only one path, many questions that are hard on graphs are easy on "
       "trees: the distance between two vertices is just the length of that path."),
]),

# ---------------------------------------------------------------- 2
("root", "2. A root, parents and children", [
 ("p", "Hang the tree from one vertex, the **root**. Every other vertex now has one **parent** "
       "(the next one up) and some **children** (the ones right below). Vertices with no "
       "children are **leaves**. The input often gives the parent of each vertex directly:"),
 ("code", """int n, par[100005];               // par[root] = 0
vector<int> ch[100005];            // children of each vertex
int root = 0;

cin >> n;
for (int v = 1; v <= n; v++) {
    cin >> par[v];
    if (par[v] == 0) root = v;
    else ch[par[v]].push_back(v);
}"""),
 ("fig", "tree", {"tree": "1[2[4,5],3[6[7,8]]]", "sx": 0.9, "sy": 0.9,
                  "hi": {"a": ["1"], "g": ["4", "5", "7", "8"]},
                  "lab": {"1": "root", "6": "parent of 7 and 8"}, "labpos": {"1": "e", "6": "e"}},
  "A tree hung from its root, 1. The parent of 6 is 3; the children of 6 are 7 and 8; the leaves (green) "
  "have no children. 8 vertices and 7 edges."),
 ("p", "When the input gives names - \"Ivan is the father of Petar\" - number the names first "
       "with a `map<string, int>` (lesson 08). A child with two different fathers, or a "
       "father who is his own ancestor, means the data is wrong."),
]),

# ---------------------------------------------------------------- 3
("dfs", "3. Walking a tree from the root", [
 ("p", "DFS on a tree needs no `vis[]` array: from the root, go into each child, and you can "
       "never come back to a vertex you have seen, because there are no cycles. On the way down "
       "you can fill in the **depth**:"),
 ("code", """int depth[100005];
vector<int> order;                  // the order in which vertices are visited

void dfs(int v) {
    order.push_back(v);
    for (int c : ch[v]) {
        depth[c] = depth[v] + 1;
        dfs(c);
    }
}
// dfs(root);"""),
 ("p", "Look at `order`: every vertex is followed by all of its descendants, and then the next "
       "branch starts. So every **subtree** - a boss and all the people under them - forms one "
       "unbroken block in `order`. That makes \"seat every team together\" easy."),
 ("fig", "panels", {"dir": "v", "arrow": False, "gap": 14, "panels": [
     ["tree", {"tree": "1[2[4,5],3[6[7,8]]]", "sx": 0.9, "sy": 0.85,
               "hi": {"b": ["3", "6", "7", "8"]},
               "lab": {"1": "0", "2": "1", "3": "1", "4": "2", "5": "2", "6": "2", "7": "3", "8": "3"},
               "labpos": {"1": "w", "2": "w", "3": "e", "4": "w", "5": "e", "6": "e", "7": "w", "8": "e"},
               "labk": "d"}],
     ["cells", {"label": "order", "cells": [1, 2, 4, 5, 3, 6, 7, 8], "hi": {"b": [4, 5, 6, 7]},
                "spans": [[4, 7, "the subtree of 3", "b"]]}]]},
  "The small grey numbers are the depths. In the DFS order the subtree of 3 (blue) is one unbroken block."),
 ("note", "If the tree is given as edges without directions, pass the parent along: "
          "`dfs(int v, int p)` and skip the neighbour `p`."),
]),

# ---------------------------------------------------------------- 4
("up", "4. From the leaves up", [
 ("p", "Some values can only be worked out **after** the children are done: the size of a "
       "subtree, its height, its total. Compute them at the end of the call:"),
 ("code", """int sz[100005];

void subtree(int v) {
    sz[v] = 1;                      // v itself
    for (int c : ch[v]) {
        subtree(c);
        sz[v] += sz[c];             // the child's subtree is ready now
    }
}"""),
 ("p", "A **complete binary tree** needs no lists at all: number the root 1, and the children of "
       "`v` are `2 * v` and `2 * v + 1`. The leaves are the last numbers. Filling from the "
       "leaves up is then a plain loop from the end:"),
 ("fig", "tree", {"tree": "1[2[4,5],3[6,7]]", "sx": 0.9, "sy": 0.85, "hi": {"a": ["3"], "b": ["6", "7"]},
                  "lab": {"6": "2 * 3", "7": "2 * 3 + 1"}, "labpos": "s"},
  "In a complete binary tree the children of `v` are `2 * v` and `2 * v + 1`: the children of 3 are 6 and 7."),
 ("code", """// leaves are v = L .. 2L - 1 with their values in val[v]
for (int v = L - 1; v >= 1; v--)
    val[v] = max(val[2 * v], val[2 * v + 1]);   // or min, or +, as the problem says"""),
 ("p", "In a game played down such a tree, the level decides who chooses: one player takes the "
       "`max` of the two children, the other the `min` (lesson 45)."),
]),

# ---------------------------------------------------------------- 5
("lca", "5. The deepest vertex and the common ancestor", [
 ("p", "The longest chain from the root down is the largest `depth` plus one. The **common "
       "ancestor** of `a` and `b` - the lowest boss they share - is found by climbing with "
       "`par[]`:"),
 ("code", """int common(int a, int b) {
    while (depth[a] > depth[b]) a = par[a];   // bring them to the same level
    while (depth[b] > depth[a]) b = par[b];
    while (a != b) {                          // climb together until they meet
        a = par[a];
        b = par[b];
    }
    return a;
}"""),
 ("p", "The distance between `a` and `b` is then `depth[a] + depth[b] - 2 * depth[common]`. "
       "Each question takes as many steps as the tree is deep - fine for trees that are not "
       "extremely long chains."),
 ("fig", "tree", {"tree": "1[2[4,5[9,10]],3[6[7,8]]]", "sx": 0.8, "sy": 0.85,
                  "hi": {"a": ["4", "9"], "g": ["2"]}, "ehi": {"a": ["2-4", "2-5", "5-9"]},
                  "lab": {"2": "common", "4": "depth 2", "9": "depth 3"}, "labpos": {"2": "w", "4": "w", "9": "w"}},
  "4 and 9 first meet at 2 (depth 1), their common ancestor. Their distance is "
  "`2 + 3 - 2 * 1 = 3` edges (orange)."),
]),

]

CHEATSHEET = [
 ("Tree", "connected, no cycles, `n - 1` edges, one path between any two"),
 ("From a parent list", "`ch[par[v]].push_back(v)`, the root has `par = 0`"),
 ("Names", "number them with a `map<string, int>`"),
 ("DFS from the root", "no `vis[]`: go into each child"),
 ("Edges without directions", "`dfs(v, parent)` and skip the parent"),
 ("Depth", "`depth[c] = depth[v] + 1` on the way down"),
 ("Subtree size", "`sz[v] = 1 + sum of sz[children]` after the calls"),
 ("Each subtree in one block", "the order in which DFS visits the vertices"),
 ("Complete binary tree", "children of `v` are `2v` and `2v + 1`; fill from the end"),
 ("Common ancestor", "climb to the same depth, then climb together"),
 ("Distance in a tree", "`depth[a] + depth[b] - 2 * depth[common]`"),
]

PITFALLS = [
 ("Going back to the parent.",
  "With undirected edges, `dfs` from a child sees its parent as a neighbour. Pass the parent and "
  "skip it."),
 ("Using a value before the children are done.",
  "`sz[v]` is only complete after all `subtree(c)` calls have returned."),
 ("Forgetting the root.",
  "Find it (the vertex without a parent) instead of assuming it is vertex 1."),
 ("Very deep trees.",
  "A chain of `10^5` vertices means `10^5` nested calls. For such inputs, process vertices in "
  "an order without recursion, for example from the deepest up."),
 ("A \"tree\" that is not one.",
  "Two parents or a cycle in the input may be exactly what the problem asks you to detect."),
]

COMPLEXITY = [
 ["Reading the tree", "O(n)"],
 ["DFS: depths, visiting order", "O(n)"],
 ["All subtree sizes", "O(n)"],
 ["Complete binary tree, leaves up", "O(number of vertices)"],
 ["Common ancestor by climbing", "O(depth) per question"],
]

EXERCISE = {
    "title": "How deep is the tree?",
    "call": "depth",
    "text": [
        "A family tree has people numbered 0 to `n - 1`. `parent[v]` is the parent of `v`, and the "
        "root has `parent = -1`. The root has depth 0, and a child is one deeper than its parent. "
        "Return the largest depth (section 3).",
        "The children are already listed in `ch`. Only `walk` is missing.",
    ],
    "code": r"""vector<int> ch[105];
int best;

void walk(int v, int d) {
    // your code here
}

int depth(vector<int> parent) {
    int n = parent.size();
    int root = 0;
    for (int v = 0; v < n; v++) {
        if (parent[v] == -1) {
            root = v;
        } else {
            ch[parent[v]].push_back(v);
        }
    }
    best = 0;
    walk(root, 0);
    return best;
}""",
    "tests": [
        (["{-1, 0, 0, 1, 3}"], "3"),
        (["{-1}"], "0"),
        (["{1, -1, 1, 1}"], "1"),
        (["{-1, 0, 1, 2, 3, 4}"], "5"),
        (["{2, 2, -1, 0, 0}"], "2"),
    ],
    "hint": "`walk(v, d)`: keep `best = max(best, d);`, then call `walk(c, d + 1)` for every child "
            "`c` in `ch[v]`.",
    "solution": r"""vector<int> ch[105];
int best;

void walk(int v, int d) {
    best = max(best, d);
    for (int c : ch[v]) {
        walk(c, d + 1);
    }
}

int depth(vector<int> parent) {
    int n = parent.size();
    int root = 0;
    for (int v = 0; v < n; v++) {
        if (parent[v] == -1) {
            root = v;
        } else {
            ch[parent[v]].push_back(v);
        }
    }
    best = 0;
    walk(root, 0);
    return best;
}""",
}
