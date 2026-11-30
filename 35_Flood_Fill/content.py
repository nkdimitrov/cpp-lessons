# -*- coding: utf-8 -*-
"""Lesson 35 - Flood fill. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "35_Flood_Fill"
LEGACY_DONE_KEY = "cpp_done_34_Flood_Fill"
BRAND = "Lesson 35 · Flood fill"
FOOTER = ("Lesson 35 · C++17 flood fill on grids. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Flood fill - regions of a grid, with recursion"
SUBTITLE = ("Lesson 35 | Theory, cheat sheet and 3 practice problems "
            "from arena.olimpiici.com (Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("grid", "1. A grid is a map", [
 ("p", "A grid of characters (lesson 12) is a map: `.` is land, `#` is water, `X` is a wall. "
       "Each cell has four neighbours, found with the `dr` / `dc` arrays, and a neighbour only "
       "counts if it is inside the grid:"),
 ("code", """int n, m;
char g[1005][1005];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

bool inside(int r, int c) {
    return r >= 0 && r < n && c >= 0 && c < m;
}"""),
 ("p", "A **region** is a group of equal cells joined through neighbours - an island, a field of "
       "one colour, a room. **Flood fill** marks a whole region, starting from one of its cells, "
       "like paint poured on the map."),
]),

# ---------------------------------------------------------------- 2
("fill", "2. Filling one region", [
 ("p", "To fill from `(r, c)`: mark it, then fill from each neighbour that is inside, of the "
       "same kind, and not marked yet. Recursion (lesson 18) does the rest:"),
 ("code", """bool vis[1005][1005];

void flood(int r, int c) {
    vis[r][c] = true;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (inside(nr, nc) && !vis[nr][nc] && g[nr][nc] == g[r][c])
            flood(nr, nc);
    }
}"""),
 ("fig", "grid", {"cells": ["~~~~~~~~", "~LL~~~L~", "~LLL~LL~", "~~L~~~L~", "~~~~~~~~"],
                  "fill": {"~": "b"}, "text": False, "cw": 30, "lab": {(2, 2): "S"},
                  "hi": {"g": [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2)], "a": [(2, 2)]}},
  "Flood fill from S marks the whole island S stands on (green). The island on the right is not touched."),
 ("p", "Every cell is marked once and looks at four neighbours, so a fill costs O(number of "
       "cells), whatever the shape of the region."),
 ("note", "Mark a cell **before** you go to its neighbours. Otherwise two neighbours keep calling "
          "each other and the program never stops."),
]),

# ---------------------------------------------------------------- 3
("count", "3. Counting regions and their sizes", [
 ("p", "Walk over all cells. Every unmarked land cell starts a new region: count it and fill it. "
       "Let the fill return how many cells it marked, and you also get the region's size:"),
 ("code", """int fill_size(int r, int c) {
    vis[r][c] = true;
    int size = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (inside(nr, nc) && !vis[nr][nc] && g[nr][nc] == '.')
            size += fill_size(nr, nc);
    }
    return size;
}

int regions = 0, biggest = 0;
for (int r = 0; r < n; r++)
    for (int c = 0; c < m; c++)
        if (g[r][c] == '.' && !vis[r][c]) {
            regions++;
            biggest = max(biggest, fill_size(r, c));
        }"""),
 ("p", "\"How many islands?\", \"how many separate rooms?\", \"how many viruses are needed if one "
       "virus spreads over a whole region?\" - all are this loop."),
]),

# ---------------------------------------------------------------- 4
("eight", "4. Eight neighbours", [
 ("p", "If cells touching only at a corner also belong together, use eight directions:"),
 ("code", """int dr8[8] = {-1, -1, -1, 0, 0, 1, 1, 1};
int dc8[8] = {-1, 0, 1, -1, 1, -1, 0, 1};"""),
 ("p", "Read the statement carefully: \"neighbouring cells have a common side\" means four, "
       "\"touch\" often means eight. The same grid can have 3 regions one way and 1 the other."),
 ("fig", "panels", {"arrow": False, "gap": 34, "panels": [
     ["grid", {"cells": [[""] * 3 for _ in range(3)], "cw": 30,
               "hi": {"a": [(1, 1)], "b": [(0, 1), (1, 0), (1, 2), (2, 1)]}}, "4 neighbours"],
     ["grid", {"cells": [[""] * 3 for _ in range(3)], "cw": 30,
               "hi": {"a": [(1, 1)], "b": [(r, c) for r in range(3) for c in range(3) if (r, c) != (1, 1)]}},
      "8 neighbours"],
     ["grid", {"cells": [[""] * 3 for _ in range(3)], "cw": 30, "hi": {"a": [(0, 0)], "g": [(1, 1)], "y": [(2, 2)]}},
      "4: 3 regions"],
     ["grid", {"cells": [[""] * 3 for _ in range(3)], "cw": 30, "hi": {"g": [(0, 0), (1, 1), (2, 2)]}},
      "8: 1 region"]]},
  "With 4 neighbours only cells sharing a side touch; with 8, corners count too. So the same diagonal "
  "of three cells is 3 regions one way and 1 region the other."),
 ("p", "In a minesweeper board, the eight neighbours also give each cell its number: count the "
       "mines among them."),
]),

# ---------------------------------------------------------------- 5
("border", "5. The border of a region", [
 ("p", "Sometimes what matters is around the region:"),
 ("list", ["**Its edge.** Inside the fill, count the neighbours that are outside the grid or of "
           "another kind - that is the length of the region's border.",
           "**What it touches.** A region of empty cells in minesweeper opens all the numbered "
           "cells around it too. Mark those as you meet them, without filling on from them.",
           "**Enclosed or not.** Fill from every border cell of the grid first. Any land cell "
           "still unmarked afterwards is enclosed - a lake inside an island, a room with no "
           "door."]),
 ("code", """// open a region of '0' cells and the numbered cells around it
void open(int r, int c) {
    vis[r][c] = true;
    if (g[r][c] != '0') return;          // a number is opened but does not spread
    for (int d = 0; d < 8; d++) {
        int nr = r + dr8[d], nc = c + dc8[d];
        if (inside(nr, nc) && !vis[nr][nc] && g[nr][nc] != '*')
            open(nr, nc);
    }
}"""),
]),

# ---------------------------------------------------------------- 6
("deep", "6. When recursion goes too deep", [
 ("p", "A snake-shaped region in a `1000 x 1000` grid can make a million calls inside each other. "
       "That can crash the program (lesson 18). If the region can be that long, replace the "
       "recursion with your own `stack` (lesson 20):"),
 ("code", """stack<pair<int, int>> st;
st.push({r0, c0});
vis[r0][c0] = true;
while (!st.empty()) {
    int r = st.top().first, c = st.top().second;
    st.pop();
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (inside(nr, nc) && !vis[nr][nc] && g[nr][nc] == g[r][c]) {
            vis[nr][nc] = true;          // mark when pushing
            st.push({nr, nc});
        }
    }
}"""),
 ("p", "With a `queue` instead of a `stack`, the same loop is BFS (lesson 36), which also gives "
       "distances."),
]),

]

CHEATSHEET = [
 ("Neighbours", "`dr[4] = {-1, 1, 0, 0}`, `dc[4] = {0, 0, -1, 1}`, check `inside`"),
 ("Fill", "`flood`: mark, then flood every inside, unmarked neighbour of the same kind"),
 ("Count regions", "loop over cells; each unmarked one: `regions++`, fill"),
 ("Region size", "`fill_size` returns `1 +` the sizes of the neighbours' fills"),
 ("Corners count too", "eight directions `dr8`, `dc8`"),
 ("Border length", "count neighbours outside the grid or of another kind"),
 ("Enclosed regions", "fill from the border first; what is left is enclosed"),
 ("Opening minesweeper", "numbered cells are opened but do not spread"),
 ("Very long regions", "your own `stack` instead of recursion"),
 ("Distances too", "a `queue`: BFS (lesson 36)"),
]

PITFALLS = [
 ("Marking after the recursive calls.",
  "Two neighbours call each other for ever. Mark first."),
 ("Leaving the grid.",
  "`g[-1][c]` reads garbage or crashes. Check `inside` before reading the cell."),
 ("Four or eight?",
  "Count with the wrong number of directions and every answer is wrong. Decide from the "
  "statement."),
 ("Forgetting the size of a region is one cell or more.",
  "Start `size` at 1 for the cell itself, not at 0."),
 ("Recursion on a huge region.",
  "A million calls inside each other may crash. Use a `stack` for big grids."),
]

COMPLEXITY = [
 ["Filling one region of `k` cells", "O(k)"],
 ["Counting all regions of an `n x m` grid", "O(n * m) - each cell is marked once"],
 ["Eight directions instead of four", "still O(n * m), twice the work per cell"],
 ["Depth of the recursion", "up to the size of the largest region"],
 ["Memory", "the grid plus one mark per cell"],
]

EXERCISE = {
    "title": "Count the lakes",
    "call": "countLakes",
    "text": [
        "`grid` is a map: `'.'` is water and `'#'` is land. Water cells that touch by a side belong "
        "to one lake. Return how many lakes there are (section 3).",
        "`flood` may turn the water it visits into land, so that no lake is counted twice.",
    ],
    "code": r"""vector<string> g;
int n, m;
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void flood(int r, int c) {
    // your code here
}

int countLakes(vector<string> grid) {
    g = grid;
    n = g.size();
    m = g[0].size();
    int lakes = 0;
    // your code here

    return lakes;
}""",
    "tests": [
        (['{"..#", "###", "#.."}'], "2"),
        (['{"###"}'], "0"),
        (['{"."}'], "1"),
        (['{".#.", "#.#", ".#."}'], "5"),
        (['{"....", ".##.", "...."}'], "1"),
    ],
    "hint": "`flood(r, c)`: return at once if `(r, c)` is outside the map or is not `'.'`. Otherwise "
            "set `g[r][c] = '#';` and flood the four neighbours. In `countLakes`, every `'.'` you "
            "still find starts a new lake.",
    "solution": r"""vector<string> g;
int n, m;
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void flood(int r, int c) {
    if (r < 0 || r >= n || c < 0 || c >= m) {
        return;
    }
    if (g[r][c] != '.') {
        return;
    }
    g[r][c] = '#';
    for (int d = 0; d < 4; d++) {
        flood(r + dr[d], c + dc[d]);
    }
}

int countLakes(vector<string> grid) {
    g = grid;
    n = g.size();
    m = g[0].size();
    int lakes = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) {
            if (g[r][c] == '.') {
                lakes++;
                flood(r, c);
            }
        }
    }
    return lakes;
}""",
}
