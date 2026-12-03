# -*- coding: utf-8 -*-
"""Lesson 24 - Geometry. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "24_Geometry"
LEGACY_DONE_KEY = ["cpp_done_27_Geometry", "cpp_done_40_Geometry"]
BRAND = "Lesson 24 · Geometry"
FOOTER = ("Lesson 24 · C++17 geometry basics. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Geometry - points, rectangles and triangles in whole numbers"
SUBTITLE = ("Lesson 24 | Theory, cheat sheet and 6 practice problems "
            "from arena.olimpiici.com (3 from Group D, 3 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("points", "1. Points as pairs of numbers", [
 ("p", "A point is two numbers `(x, y)`. Keep them in two arrays or in a `pair` (lesson 08). "
       "Two kinds of distance appear in problems:"),
 ("table", ["Distance", "Formula", "Example `(1, 2)` to `(4, 6)`"], [
   ["straight line", "`sqrt(dx * dx + dy * dy)`", "5"],
   ["along the grid (Manhattan)", "`abs(dx) + abs(dy)`", "7"],
 ]),
 ("fig", "plane", {"w": 6, "h": 7, "pts": {"A": [1, 2, "(1, 2)", "sw"], "B": [4, 6, "(4, 6)", "ne"]},
                   "segs": [["A", "B", "a"], ["A", [4, 2], "b", True], [[4, 2], "B", "b", True]]},
  "From (1, 2) to (4, 6): the straight line is 5 long (orange); along the grid it is `3 + 4 = 7` (blue)."),
 ("p", "To **compare** straight-line distances you do not need the square root: compare "
       "`dx * dx + dy * dy`. It stays a whole number, so there is no rounding at all."),
 ("p", "The golden rule of contest geometry: stay with **whole numbers** as long as you can. "
       "Instead of a midpoint `((x1 + x2) / 2, ...)`, keep the doubled point `(x1 + x2, y1 + y2)`; "
       "instead of an area, keep twice the area."),
]),

# ---------------------------------------------------------------- 2
("rect", "2. Rectangles along the axes", [
 ("p", "A rectangle with sides along the axes is given by two opposite corners: `x1 <= x2`, "
       "`y1 <= y2`. Then:"),
 ("code", """long long area = (long long)(x2 - x1) * (y2 - y1);
bool in = x1 <= px && px <= x2 && y1 <= py && py <= y2;   // point (px, py) inside or on it"""),
 ("p", "The **bounding box** of many points - the smallest such rectangle around all of them - "
       "is just the smallest and largest `x` and `y`:"),
 ("code", """int lx = 1000000000, hx = -1000000000, ly = 1000000000, hy = -1000000000;
for (int i = 0; i < n; i++) {
    lx = min(lx, x[i]); hx = max(hx, x[i]);
    ly = min(ly, y[i]); hy = max(hy, y[i]);
}"""),
 ("p", "Two rectangles overlap in the rectangle from `max` of the left sides to `min` of the "
       "right sides (and the same for top and bottom). If that comes out with negative width or "
       "height, they do not overlap."),
 ("fig", "plane", {"w": 9, "h": 7, "rects": [[1, 1, 5, 4, "b"], [3, 2, 8, 6, "y"], [3, 2, 5, 4, "g", "overlap"]]},
  "Rectangles (1, 1)-(5, 4) and (3, 2)-(8, 6) overlap from `max(1, 3) = 3` to `min(5, 8) = 5` across, "
  "and from `max(1, 2) = 2` to `min(4, 6) = 4` up."),
]),

# ---------------------------------------------------------------- 3
("cross", "3. Triangles and the cross product", [
 ("p", "For the points `A`, `B`, `C`, the **cross product** is one formula worth learning by "
       "heart:"),
 ("code", """long long cross(long long ax, long long ay, long long bx, long long by,
                long long cx, long long cy) {
    return (bx - ax) * (cy - ay) - (cx - ax) * (by - ay);
}"""),
 ("p", "Its absolute value is **twice the area** of the triangle `ABC`. For `(0, 0)`, `(4, 0)`, "
       "`(0, 3)`: `4 * 3 - 0 * 0 = 12`, and the area is 6. Keep the doubled value to stay with "
       "whole numbers."),
 ("fig", "plane", {"w": 5, "h": 4, "rects": [[0, 0, 4, 3, "d"]],
                   "pts": {"A": [0, 0, "A", "ne"], "B": [4, 0, "B", "ne"], "C": [0, 3, "C", "ne"]},
                   "polys": [[["A", "B", "C"], "a"]]},
  "The triangle (0, 0), (4, 0), (0, 3) is half of a 4 by 3 rectangle: the cross product is 12 and the "
  "area is 6."),
 ("p", "A shape with a slanted side often becomes easy as \"a rectangle minus some right "
       "triangles in its corners\" - each of those is half of its own little rectangle."),
]),

# ---------------------------------------------------------------- 4
("turn", "4. Left, right, or on one line", [
 ("p", "The **sign** of the cross product says which way you turn when you walk `A -> B -> C`:"),
 ("table", ["`cross(A, B, C)`", "Meaning"], [
   ["`> 0`", "a left turn (counter-clockwise)"],
   ["`< 0`", "a right turn (clockwise)"],
   ["`== 0`", "`A`, `B` and `C` lie on one straight line"],
 ]),
 ("p", "So \"are these three points on a line?\" is one multiplication and one subtraction - "
       "no slopes, no division by zero."),
 ("fig", "plane", {"w": 8, "h": 6, "pts": {"A": [1, 1, "A", "sw"], "B": [4, 2, "B", "s"],
                                           "C1": [5, 5, "C1", "n", "g"], "C2": [7, 1, "C2", "s", "r"]},
                   "arrows": [["A", "B", "a"], ["B", "C1", "g"], ["B", "C2", "r"]]},
  "Walking from A to B: C1 is a left turn (`cross > 0`) and C2 is a right turn (`cross < 0`)."),
 ("p", "On special grids, lines have special forms. On a square grid, a horizontal line keeps "
       "`y`, a vertical one keeps `x`, and the two diagonals keep `x - y` or `x + y`. Turn the "
       "positions into such coordinates first, then compare."),
]),

# ---------------------------------------------------------------- 5
("mid", "5. Midpoints and mirrors", [
 ("p", "Four points form a **parallelogram** exactly when its two diagonals share their "
       "midpoint. With doubled midpoints there are no fractions: the pairs `(A, C)` and "
       "`(B, D)` work when `xA + xC == xB + xD` and `yA + yC == yB + yD`."),
 ("fig", "plane", {"w": 7, "h": 5, "pts": {"A": [1, 1, "A", "sw"], "B": [5, 1, "B", "se"], "C": [6, 4, "C", "ne"],
                                           "D": [2, 4, "D", "nw"], "M": [3.5, 2.5, "-", "n", "b"]},
                   "polys": [[["A", "B", "C", "D"], "y"]], "segs": [["A", "C", "b", True], ["B", "D", "b", True]]},
  "The diagonals AC and BD cross at their common midpoint: `xA + xC = 1 + 6 = 7 = xB + xD`, and the "
  "same for `y`."),
 ("p", "To count parallelograms, count pairs of points by their doubled midpoint in a `map` "
       "(lesson 08): `k` pairs sharing a midpoint give `k * (k - 1) / 2` parallelograms."),
 ("p", "A **mirror** in the line `x = 0` sends `(x, y)` to `(-x, y)`; in `y = 0` to `(x, -y)`. "
       "On an `n x n` board numbered from 0, the mirror of column `c` is column `n - 1 - c`."),
]),

# ---------------------------------------------------------------- 6
("circle", "6. Going round a circle", [
 ("p", "Angles repeat every 360 degrees. Bring any angle into `0..359` with the safe remainder "
       "from lesson 22:"),
 ("code", """int norm(int a) {
    return ((a % 360) + 360) % 360;
}"""),
 ("p", "An arc from `a` going `len` degrees may pass 0. The simplest test for \"do two arcs "
       "overlap?\": check whether either one contains the start of the other, measuring how far "
       "past a start a point lies with `norm(point - start)`."),
 ("code", """bool contains(int start, int len, int p) {   // is p on the arc start .. start + len?
    return norm(p - start) <= len;
}
// arcs (a, la) and (b, lb) overlap: contains(a, la, b) || contains(b, lb, a)"""),
]),

]

CHEATSHEET = [
 ("Whole numbers first", "doubled midpoints, doubled areas, squared distances"),
 ("Compare distances", "`dx * dx + dy * dy` - no `sqrt`"),
 ("Manhattan distance", "`abs(dx) + abs(dy)`"),
 ("Rectangle area", "`(x2 - x1) * (y2 - y1)` in `long long`"),
 ("Bounding box", "smallest and largest `x` and `y`"),
 ("Overlap of two rectangles", "`max` of the lows, `min` of the highs"),
 ("Cross product", "`(bx - ax) * (cy - ay) - (cx - ax) * (by - ay)`"),
 ("Twice the triangle area", "`abs(cross(A, B, C))`"),
 ("Left / right / straight", "sign of `cross`: `>0` / `<0` / `0`"),
 ("Parallelogram", "diagonals share a doubled midpoint"),
 ("Angle in `0..359`", "`((a % 360) + 360) % 360`"),
]

PITFALLS = [
 ("Using `double` when whole numbers would do.",
  "`0.1 + 0.2 == 0.3` is false in a computer. Compare squared distances and doubled areas."),
 ("Overflow in the cross product.",
  "Coordinates up to `10^9` make products up to `10^18`. Use `long long` everywhere."),
 ("Forgetting `abs` for the area.",
  "The cross product is negative for a clockwise triangle. The area is its absolute value / 2."),
 ("Rectangle corners in the wrong order.",
  "If the input may give the corners in any order, swap so that `x1 <= x2` and `y1 <= y2`."),
 ("Negative angles.",
  "`-30 % 360` is `-30` in C++. Use the safe remainder."),
]

COMPLEXITY = [
 ["Distance, area, cross product", "O(1)"],
 ["Bounding box of `n` points", "O(n)"],
 ["Points inside each of `q` rectangles", "O(n * q) by checking every point"],
 ["Counting pairs by midpoint", "O(n^2 log n) with a `map`"],
 ["Arc overlap", "O(1)"],
]

EXERCISE = {
    "title": "Left or right?",
    "call": "turn",
    "text": [
        "You walk from point A to point B and then on to point C. Return `1` if you turn left at B, "
        "`-1` if you turn right, and `0` if C is on the same straight line. Use the sign of the cross "
        "product (section 4).",
        "The coordinates go up to `10^9` in size, so even `bx - ax` may not fit in an `int`.",
    ],
    "code": r"""int turn(int ax, int ay, int bx, int by, int cx, int cy) {
    long long cross = 0;
    // your code here

    return 0;
}""",
    "tests": [
        (["0", "0", "1", "0", "1", "1"], "1"),
        (["0", "0", "1", "0", "1", "-1"], "-1"),
        (["0", "0", "1", "1", "3", "3"], "0"),
        (["0", "0", "0", "5", "3", "10"], "-1"),
        (["-1000000000", "-1000000000", "1000000000", "-1000000000", "1000000000", "1000000000"], "1"),
    ],
    "hint": "Turn every difference into `long long` first, like `long long dx1 = (long long)bx - "
            "ax;`. Then `cross = dx1 * dy2 - dx2 * dy1`, where `dx2` and `dy2` come from C minus A. "
            "Positive means left.",
    "solution": r"""int turn(int ax, int ay, int bx, int by, int cx, int cy) {
    long long dx1 = (long long)bx - ax, dy1 = (long long)by - ay;
    long long dx2 = (long long)cx - ax, dy2 = (long long)cy - ay;
    long long cross = dx1 * dy2 - dx2 * dy1;
    if (cross > 0) {
        return 1;
    }
    if (cross < 0) {
        return -1;
    }
    return 0;
}""",
}
