# -*- coding: utf-8 -*-

KEY = "combinatorics"
TITLE = "Combinatorics basics"
BRAND = "Maths basics · Combinatorics"
SUBTITLE = "Ranges, choices, orders, groups, overlaps and routes · maths only, no code · for Part III"

LEAD = ("Combinatorics is the maths of counting: how many codes, orders, teams or routes there are. "
        "Usually there are far too many to write out one by one, so you learn a few ideas that count "
        "them quickly. Every section ends with questions: type your answer and press **Check** (or "
        "Enter). Stuck? Open the hint first, and the solution only after a real try.")

CODE_LESSONS = [
    ("23_Combinatorics", "all of these ideas, turned into C++ (Pascal's triangle as a table)"),
]

SECTIONS = [

("range", "1. Counting a range", [
 ("p", "How many numbers are there from 5 to 12? Not `12 − 5 = 7`. Count them: 5, 6, 7, 8, 9, 10, "
       "11, 12. There are **8**. From `a` to `b` there are `b − a + 1` numbers. The `+ 1` is there "
       "because both ends count."),
 ("p", "This is the **fence-post** problem: a fence 10 metres long with a post every metre has 11 posts, "
       "not 10."),
 ("p", "Counting multiples: from 1 to 100 there are `100 ÷ 3 = 33` multiples of 3 (drop the remainder; "
       "`33 × 3 = 99`). From 30 to 100? Count those up to 100 and take away those up to 29: "
       "`33 − 9 = 24`."),
 ("q", "A chapter of a book runs from page 15 to page 47. How many pages is that?",
  33,
  "Both page 15 and page 47 belong to the chapter.",
  "`47 − 15 + 1 = 33` pages."),
 ("q", "How many two-digit numbers are there?",
  90,
  "They run from 10 to 99.",
  "`99 − 10 + 1 = 90`."),
 ("q", "How many multiples of 7 are there from 50 to 200?",
  21,
  "Count the multiples up to 200, then take away those up to 49.",
  "Up to 200: `200 ÷ 7 = 28` (remainder 4). Up to 49: 7. So `28 − 7 = 21`: from `56 = 7 × 8` "
  "to `196 = 7 × 28`."),
 ("q", "A path 30 metres long has a tree at the start, a tree at the end, and a tree every 3 metres "
       "in between. How many trees are there?",
  11,
  "Fence posts! How many 3-metre gaps are there?",
  "`30 ÷ 3 = 10` gaps, and one more tree than gaps: **11**."),
]),

("mult", "2. Choices multiply", [
 ("p", "You have 3 T-shirts and 2 pairs of jeans. Each T-shirt goes with either pair, so there are "
       "`3 × 2 = 6` outfits. When you make one choice **and then** another, **multiply** the numbers "
       "of options. This is the **product rule**."),
 ("widget", "outfits", "Change the numbers and watch the outfits. Each row is one T-shirt.",
  {"s": 3, "j": 2, "c": 1}),
 ("p", "It works for any number of steps. A bike lock with 3 wheels, each showing 0–9, has "
       "`10 × 10 × 10 = 1000` codes."),
 ("p", "Sometimes one choice uses up an option. Choosing a captain and then a vice-captain from "
       "5 players: 5 choices, then only 4 are left, so `5 × 4 = 20`."),
 ("h3", "Or means add"),
 ("p", "When you choose **one thing or another**, and you cannot do both, **add**. A café sells "
       "4 sandwiches and 3 soups. If you take one item, there are `4 + 3 = 7` choices. If you take a "
       "sandwich **and** a soup, there are `4 × 3 = 12`."),
 ("note", "Ask yourself: do I make **all** of these choices (multiply), or just **one** of them (add)?"),
 ("q", "A menu has 3 starters, 4 main courses and 2 desserts. How many different three-course meals "
       "are there?",
  24,
  "Choose a starter, and then a main course, and then a dessert.",
  "`3 × 4 × 2 = 24`."),
 ("q", "How many three-digit numbers have only odd digits?",
  125,
  "Each of the three places can be 1, 3, 5, 7 or 9.",
  "5 choices for each place: `5 × 5 × 5 = 125`."),
 ("q", "How many three-digit numbers have three different digits?",
  648,
  "The first digit cannot be 0. Then each new digit must differ from those before it.",
  "First digit: 1–9, so 9 choices. Second: any digit except the first, 9 choices (0 is allowed now). "
  "Third: 8 choices. `9 × 9 × 8 = 648`."),
 ("q", "A password is either one letter from A, B, C followed by one digit, or else two digits. "
       "How many passwords are there?",
  130,
  "Count each kind with the product rule, then join the two kinds with the sum rule.",
  "Letter then digit: `3 × 10 = 30`. Two digits: `10 × 10 = 100`. Either kind: `30 + 100 = 130`."),
]),

("order", "3. Putting things in order", [
 ("p", "In how many orders can 4 friends stand in a queue? Any of the 4 can be first. Then 3 are left "
       "for second place, then 2, then 1. That is `4 × 3 × 2 × 1 = 24`."),
 ("p", "This product has a name: **4 factorial**, written `4!`. In general "
       "`n! = 1 × 2 × 3 × … × n`, and it grows very fast:"),
 ("table", ["n", "1", "2", "3", "4", "5", "6", "7", "8"],
  [["n!", "1", "2", "6", "24", "120", "720", "5 040", "40 320"]]),
 ("widget", "perm", "Type some letters and see every order they can stand in.", {"start": "ABC"}),
 ("p", "If only the first few places matter, stop early. Gold, silver and bronze among 8 runners: "
       "`8 × 7 × 6 = 336`."),
 ("q", "In how many orders can 5 different books stand on a shelf?",
  120,
  "5 choices for the first place, then 4, …",
  "`5! = 5 × 4 × 3 × 2 × 1 = 120`."),
 ("q", "10 runners race. In how many ways can the gold, silver and bronze medals be given out?",
  720,
  "Only the first three places matter.",
  "`10 × 9 × 8 = 720`."),
 ("q", "How many different “words” can you make from all four letters of MATH? A word here is any "
       "order of the letters; it does not have to mean anything.",
  24,
  "Four different letters in a row.",
  "`4! = 24`."),
 ("q", "6 children sit on a bench, and Ana must sit at the left end. In how many ways can they sit?",
  120,
  "Ana's place is fixed. How many children are left to arrange?",
  "The other 5 children fill the other 5 places in any order: `5! = 120`."),
]),

("choose", "4. Choosing a group", [
 ("p", "Sometimes the order does not matter. You choose 2 of your 4 friends A, B, C and D to come to "
       "the cinema. Choosing A and B is the same as choosing B and A."),
 ("p", "Count as if order mattered, then fix the double counting. There are `4 × 3 = 12` ordered pairs, "
       "but each pair was counted twice (AB and BA), so there are `12 ÷ 2 = 6` pairs: "
       "AB, AC, AD, BC, BD, CD."),
 ("p", "For groups of 3 out of 5: `5 × 4 × 3 = 60` ordered picks, but each group of 3 appears in "
       "`3! = 6` orders. So there are `60 ÷ 6 = 10` groups. The number of ways to choose `k` things "
       "from `n` is written `C(n, k)`, said “n choose k”."),
 ("note", "**Handshakes.** When 6 people all shake hands with each other, there is one handshake for "
          "each pair: `C(6, 2) = 6 × 5 ÷ 2 = 15`."),
 ("h3", "Pascal's triangle"),
 ("p", "Write 1s down both sides. Every other number is the sum of the two numbers just above it. "
       "Row `n` lists `C(n, 0)`, `C(n, 1)`, …, `C(n, n)`. Row 5 is 1, 5, 10, 10, 5, 1, so "
       "`C(5, 2) = 10`."),
 ("p", "Notice that `C(5, 3) = 10` as well: choosing 3 to take is the same as choosing 2 to leave "
       "behind. Each row reads the same from both ends."),
 ("widget", "pascal", "Click a number to see the two numbers it is made from.", {"r": 6}),
 ("q", "8 friends all shake hands with each other once. How many handshakes are there?",
  28,
  "One handshake for each pair of friends.",
  "`C(8, 2) = 8 × 7 ÷ 2 = 28`."),
 ("q", "An ice-cream shop has 6 flavours. In how many ways can you choose 2 different flavours for a "
       "cone, if the order does not matter?",
  15,
  "Count ordered pairs, then divide by 2.",
  "`6 × 5 ÷ 2 = 15`."),
 ("q", "In how many ways can a teacher choose a team of 3 pupils from 7?",
  35,
  "Ordered picks first: `7 × 6 × 5`. Each team appears in `3!` orders.",
  "`7 × 6 × 5 ÷ 6 = 210 ÷ 6 = 35`."),
 ("q", "How many diagonals does an octagon (8 corners) have?",
  20,
  "Every pair of corners is joined by a line. Some of those lines are sides, not diagonals.",
  "Pairs of corners: `C(8, 2) = 28`. Take away the 8 sides: `28 − 8 = 20` diagonals."),
 ("q", "What is `C(10, 8)`?",
  45,
  "Choosing 8 to take is the same as choosing 2 to leave behind.",
  "`C(10, 8) = C(10, 2) = 10 × 9 ÷ 2 = 45`."),
]),

("equal", "5. Equal letters and things that stick together", [
 ("p", "How many words can you make from the letters of ANNA? If all four letters were different, "
       "there would be `4! = 24`. But swapping the two As changes nothing, and nor does swapping the "
       "two Ns. Each real word was counted `2 × 2 = 4` times, so there are `24 ÷ 4 = 6`: AANN, ANAN, "
       "ANNA, NAAN, NANA, NNAA."),
 ("p", "The rule: divide by the factorial of each repeat. BANANA has 6 letters, with 3 As and 2 Ns: "
       "`6! ÷ (3! × 2!) = 720 ÷ 12 = 60`."),
 ("widget", "perm", "Try words with repeated letters, such as ANNA, LEVEL or BOOK.", {"start": "ANNA"}),
 ("h3", "Glue them together"),
 ("p", "If two people must stand next to each other, tie them into one block. 5 friends stand in a "
       "row, and Bo and Cy must be side by side. The block and the other 3 friends are 4 things, which "
       "stand in `4! = 24` orders. Inside the block they can stand as Bo-Cy or Cy-Bo, so there are "
       "`24 × 2 = 48` orders."),
 ("q", "How many different words can you make from the letters of LEVEL?",
  30,
  "5 letters: L twice, E twice, V once.",
  "`5! ÷ (2! × 2!) = 120 ÷ 4 = 30`."),
 ("q", "3 identical red books and 2 identical blue books stand on a shelf. How many different colour "
       "patterns can they make?",
  10,
  "It is the same as the words made from RRRBB.",
  "`5! ÷ (3! × 2!) = 120 ÷ 12 = 10`. Or: choose which 2 of the 5 places are blue, `C(5, 2) = 10`."),
 ("q", "4 friends stand in a row, and two of them, Ivo and Mia, want to stand together. In how many "
       "orders can they stand?",
  12,
  "Glue Ivo and Mia into one block. How many things are there now?",
  "The block and the 2 others make 3 things: `3! = 6` orders. Inside the block, 2 orders. "
  "`6 × 2 = 12`."),
]),

("cases", "6. Count the opposite, and overlaps", [
 ("p", "Sometimes it is easier to count what you **do not** want and subtract. How many three-digit "
       "numbers have at least one digit 7? “At least one” is messy, but “no 7 at all” is easy: "
       "`8 × 9 × 9 = 648` (the first digit cannot be 0 or 7, the others cannot be 7). There are 900 "
       "three-digit numbers, so `900 − 648 = 252` of them have a 7."),
 ("h3", "Overlaps"),
 ("p", "How many numbers from 1 to 30 divide by 2 or by 3? There are 15 multiples of 2 and "
       "10 multiples of 3. But numbers like 6 and 12 are in **both** lists, so they were counted twice. "
       "They are the multiples of 6, and there are 5 of them. So the answer is `15 + 10 − 5 = 20`."),
 ("widget", "venn", "Change the numbers and watch the overlap.", {"N": 30, "a": 2, "b": 3}),
 ("note", "Add the two groups, then take away the overlap **once**, because it was counted twice."),
 ("q", "How many numbers from 1 to 100 divide by 3 or by 5?",
  47,
  "Multiples of 3, plus multiples of 5, minus the numbers in both lists (multiples of 15).",
  "`33 + 20 − 6 = 47`."),
 ("q", "How many two-digit numbers have at least one digit 5?",
  18,
  "Count the two-digit numbers with no 5 at all, and subtract.",
  "No 5: the first digit is 1–9 but not 5 (8 choices), the second is 0–9 but not 5 (9 choices), "
  "so `8 × 9 = 72`. Then `90 − 72 = 18`."),
 ("q", "In a class of 28 pupils, 15 play football, 12 play basketball and 6 play both. How many play "
       "neither?",
  7,
  "First count the pupils who play at least one of the two.",
  "At least one: `15 + 12 − 6 = 21`. Neither: `28 − 21 = 7`."),
 ("q", "4 friends sit in a row, but Ivo and Mia refuse to sit next to each other. In how many orders "
       "can they sit?",
  12,
  "All orders, minus the orders where Ivo and Mia are together (you counted those in section 5).",
  "All orders: `4! = 24`. Together: 12. Apart: `24 − 12 = 12`."),
 ("q", "How many numbers from 1 to 100 divide by neither 2 nor 5?",
  40,
  "Count those that divide by 2 or by 5, then subtract from 100.",
  "By 2 or by 5: `50 + 20 − 10 = 60`. Neither: `100 − 60 = 40`."),
]),

("paths", "7. Routes on a grid, and sharing out", [
 ("p", "You walk along the lines of a grid from the bottom-left corner to the top-right corner, one "
       "step at a time, only **right** or **up**. How many routes are there?"),
 ("p", "Write at each corner the number of routes that reach it. Along the bottom edge and the left "
       "edge there is only 1 route: straight. Every other corner is reached either from the left or "
       "from below, so its number is the **sum** of those two. It is Pascal's triangle again, turned "
       "on its side."),
 ("widget", "grid", "Change the size of the grid, click a corner, or draw a random route.", {"w": 3, "h": 2}),
 ("p", "There is a shortcut. On a grid 3 wide and 2 high, every route has 5 steps: 3 right and 2 up. "
       "A route is fixed once you choose which 2 of the 5 steps go up, so there are `C(5, 2) = 10` "
       "routes."),
 ("h3", "Sharing sweets"),
 ("p", "In how many ways can 7 identical sweets be shared among 3 children, so that everyone gets at "
       "least one? Put the sweets in a row. There are 6 gaps between them. Put 2 dividers into 2 "
       "different gaps: the sweets before the first divider go to the first child, those between the "
       "dividers to the second, and the rest to the third."),
 ("p", "Every choice of 2 gaps gives a different sharing, and every sharing comes from one choice of "
       "gaps. So there are `C(6, 2) = 15` ways."),
 ("widget", "share", "Click the gaps between the sweets to put dividers in or take them out.",
  {"n": 7, "cuts": [3, 5]}),
 ("q", "How many right-or-up routes are there across a grid 2 wide and 2 high?",
  6,
  "Every route has 4 steps, and 2 of them go up.",
  "`C(4, 2) = 6`."),
 ("q", "And across a grid 4 wide and 3 high?",
  35,
  "Every route has 7 steps, and 3 of them go up.",
  "`C(7, 3) = 7 × 6 × 5 ÷ 6 = 35`."),
 ("q", "In how many ways can 6 identical apples be shared among 3 children, so that everyone gets at "
       "least one?",
  10,
  "6 apples have 5 gaps between them. How many dividers do 3 children need?",
  "3 children need 2 dividers, placed in 2 of the 5 gaps: `C(5, 2) = 10`."),
 ("q", "In how many ways can 10 identical sweets be shared between 2 children, so that each gets at "
       "least one?",
  9,
  "One divider in one of the 9 gaps.",
  "The divider can go in any of the 9 gaps: the first child gets 1, 2, …, or 9 sweets. **9** ways."),
]),

("mix", "8. Mixed problems", [
 ("p", "These problems mix the ideas above, the way a competition does. Ask yourself each time: does "
       "order matter? Is it “and” or “or”? Would the opposite be easier to count?"),
 ("q", "How many even four-digit numbers can be written using each of the digits 1, 2, 3 and 4 "
       "exactly once?",
  12,
  "Start with the last digit: it must be even.",
  "The last digit is 2 or 4 (2 choices). The other three digits fill the first three places in "
  "`3! = 6` orders. `2 × 6 = 12`."),
 ("q", "In a chess tournament with 10 players, each player plays every other player once. How many "
       "games are played?",
  45,
  "One game for each pair of players.",
  "`C(10, 2) = 10 × 9 ÷ 2 = 45`."),
 ("q", "6 points are marked on a circle. How many triangles have all three corners at these points?",
  20,
  "A triangle is a choice of 3 of the 6 points.",
  "`C(6, 3) = 6 × 5 × 4 ÷ 6 = 20`."),
 ("q", "A flag has 3 horizontal stripes. Each stripe is red, white or green, and two stripes next to "
       "each other must have different colours. How many flags are there?",
  12,
  "Colour the stripes from the top down. How many choices does each new stripe have?",
  "Top: 3 choices. Middle: any colour but the top one, 2 choices. Bottom: any colour but the middle "
  "one, 2 choices. `3 × 2 × 2 = 12`."),
 ("q", "How many three-digit numbers have their digits in increasing order, like 147 or 389?",
  84,
  "Choose 3 different digits; there is only one way to put them in increasing order. Can one of "
  "them be 0?",
  "0 cannot be used: it would have to come first. So choose any 3 of the digits 1–9: "
  "`C(9, 3) = 9 × 8 × 7 ÷ 6 = 84`."),
]),

]
