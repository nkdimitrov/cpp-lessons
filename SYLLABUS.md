# C++17 for Competitive Programming

A structured course built on the classified Olimpiici Arena catalogue (Groups C and D, 2007-2026)

Generated from `syllabus.json` by `tools/build_site.py` - edit the JSON, not this file.

- Site hub: [index.html](index.html)
- Problem catalogue: [Problem catalogue](Group C and D problems/index.html) - 768 problems, each tagged with a primary algorithm, an optional secondary algorithm, technique tags, a 1-5 difficulty and a one-line hint.

## Part I - Language and data structures

The C++17 you actually type in a contest, at the level of a 5th or 6th grader. Each lesson ends with 7 Group D problems and 3 Group C challenges.

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 01 | Setup, I/O and the contest toolkit | **written** | 10 assigned | `I/O parsing · Group D · level 1-3` |
| 02 | Numbers: int, long long, bool and double | **written** | 10 assigned | `Long long · Group D · level 1-3` |
| 03 | Arrays - a row of numbered boxes | **written** | 10 assigned | `Arrays · Group D · level 1-3` |
| 04 | Strings | **written** | 10 assigned | `String processing · Group D` |
| 05 | Counting and frequency arrays | **written** | 10 assigned | `Counting / Frequency arrays · Group D · level 2-4` |
| 06 | std::vector - a list that grows | **written** | 10 assigned | `Vectors · Group D · level 2-4` |
| 07 | Sorting | **written** | 10 assigned | `Sorting · Group D · level 2-4` |
| 08 | Sets and maps | **written** | 10 assigned | `Maps / Sets · Group D · level 2-4` |
| 09 | The <algorithm> toolbox | **written** | 10 assigned | `Vectors · Group D · level 2-3` |

### 01. Setup, I/O and the contest toolkit

The skeleton of every solution: reading numbers and characters, printing exactly what is asked, and checking before you send.

- the program skeleton, compiling and running
- cin >> and cout <<, spaces and new lines
- a count, then that many numbers - answering while reading
- the best so far and the longest streak
- reading characters one at a time, and until the input ends
- inputs like 12+7 and 21.05.2015
- fast input, and '
' instead of endl
- what the judge's verdicts mean

### 02. Numbers: int, long long, bool and double

Which number type to use, how / and % take a number apart, and when a formula beats a loop.

- int and long long - and overflow
- 1LL * a * b
- / and %: digits, units, rounding up
- n(n+1)/2 and counting multiples with a formula
- bool, &&, ||, !
- double, setprecision, and exact square roots

### 03. Arrays - a row of numbered boxes

Filling and scanning an array, looking at neighbours, going round a circle and sliding a window.

- declaring arrays outside main
- reading and printing, forwards and backwards
- sum, largest, smallest, count
- neighbours a[i-1] and a[i+1]
- going round a circle with %
- sliding a window of k boxes
- several passes and several arrays

### 04. Strings

Words and text: characters as numbers, walking along a string, counting letters and palindromes.

- s[i], s.size(), cin >> s
- characters as numbers: c - 'a', c - '0'
- <cctype> tests and changes
- runs of equal characters, and find
- +=, substr, reverse, comparing words
- getline and cin.ignore()
- counting letters with cnt[26]
- palindromes

### 05. Counting and frequency arrays

The value becomes the box number: counting, marking, the commonest value and counting sort.

- cnt[x]++ and choosing the size
- shifting negative values
- seen[] for marking
- the commonest value
- c * (c - 1) / 2 pairs
- counting as you go
- counting sort and the k-th smallest

### 06. std::vector - a list that grows

When you do not know the size in advance: push_back, digits in a vector, building new lists, and one list per group.

- push_back, size, back, pop_back
- vector<int> a(n) when the size is known
- sort and reverse on a vector
- the digits of a number in a vector
- building a new vector instead of erasing
- insert in the middle, and what it costs
- an array of vectors: one list per group

### 07. Sorting

sort in one line, sorting by your own rule, and the problems that become easy once things are in order.

- sort on arrays, vectors and strings
- largest first with greater<int>()
- neighbours after sorting, counting different values
- compare functions with several rules
- two sorted lists side by side
- sort first, then decide

### 08. Sets and maps

Remembering what you have seen, for any values: different values, counts and fast lookups.

- set: insert, count, erase, size
- map: m[key]++ and the m[key] trap
- walking a set or a map in order
- looking up a partner with S - x
- array, set or map?

### 09. The <algorithm> toolbox

Ready-made loops: min, max, count, find, reverse, unique, next_permutation and binary search.

- a, a + n and v.begin(), v.end()
- min, max, swap, min_element, max_element
- count and find
- reverse, rotate, unique
- next_permutation: every order
- binary_search, lower_bound, upper_bound

## Part II - Core techniques

The techniques a contest asks for again and again, from simulation and brute force to the greedy choice and recursion. Lessons 12 and 18 end with 7 Group D problems and the others with 3; each adds up to 3 Group C challenges.

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 10 | Simulation - do exactly what the statement says | **written** | 6 assigned | `Implementation / Simulation · Group D · level 2-3` |
| 11 | Brute force - try every possibility | **written** | 6 assigned | `Brute force · Group D · level 2-3` |
| 12 | Two-dimensional arrays and grids | **written** | 10 assigned | `2D arrays · Group D · level 2-4` |
| 13 | Prefix sums and difference arrays | **written** | 6 assigned | `Prefix sums · Group D · level 2-3` |
| 14 | Two pointers | **written** | 4 assigned | `Two pointers · Group D · level 2-3` |
| 15 | Sliding windows | **written** | 5 assigned | `Two pointers · Group D · level 2-3` |
| 16 | Binary search, and searching for the answer | **written** | 6 assigned | `Binary search · Group D · level 2-3` |
| 17 | Greedy - and how to check it | **written** | 6 assigned | `Greedy · Group D · level 2-3` |
| 18 | Recursion | **written** | 10 assigned | `Recursion · Group D · level 2-4` |

### 10. Simulation - do exactly what the statement says

The statement is the program: the state, one step, clocks and calendars, and states that repeat.

- the state and one step
- step by step until it stops
- minutes since midnight, days and leap years
- when the state repeats: jump over the cycles
- long statements: one rule, one function

### 11. Brute force - try every possibility

When the possibilities are few enough, try them all: count them first, loop, and stop early.

- count the possibilities before you code
- every pair and every triple once
- trying every answer: every time, every year
- one loop fewer: work out the last number
- stopping early
- a slow answer you can trust

### 12. Two-dimensional arrays and grids

Tables of rows and columns: row and column scans, neighbours, spirals and diagonals.

- a[i][j]: row first, then column
- row sums and column sums
- grids of characters
- the four neighbours with dr / dc
- snake order, spiral and turning by 90 degrees
- diagonals and runs along a line

### 13. Prefix sums and difference arrays

The sum of any piece in one step, counting with prefix sums, adding to whole ranges, and rectangles.

- p[i] = p[i - 1] + a[i] and p[r] - p[l - 1]
- where the left equals the right
- counting with prefix sums
- difference arrays: adding to a whole range
- 2D prefix sums and rectangle sums

### 14. Two pointers

Two fingers that never go back: a pair from both ends, two sorted rows side by side, rows of totals, and matching from the front and from the back.

- a pair from both ends of a sorted row
- two sorted rows, one finger on each
- rows of running totals
- a piece from the start and a piece from the end
- matching from the front and from the back
- when two pointers work

### 15. Sliding windows

A piece of the row that moves along: windows of fixed length, windows that grow and shrink, a counting array inside, and counting every good window.

- a window of fixed length: one in, one out
- a window that grows and shrinks
- a window with a counting array inside
- at most k different values
- counting all good windows
- a window that allows k mistakes
- when a window works

### 16. Binary search, and searching for the answer

Halve it and halve it again: the first yes, sorted data by hand, and binary search on the answer.

- guess the number: log2 steps
- the first yes: one template
- lower_bound by hand
- binary search on the answer with a greedy check
- getting the edges right

### 17. Greedy - and how to check it

Take the best step now: sort then take, the biggest and smallest numbers, the farthest jump - and how to break a wrong idea.

- the best step now: coins
- sort, then take - and why it is right
- the largest and the smallest number from digits
- as far as you can, every time
- try to break it: a small counterexample

### 18. Recursion

A function that calls itself: the base case, remembering answers, and trying every choice.

- base case and step: factorial, digit sum, gcd
- how the calls wait for each other
- remembering answers (Fibonacci)
- all 0/1 strings and all groups
- all orders with backtracking

## Part III - Maths

Big integers, divisors and primes, the sieve, remainders, counting and geometry. Lesson 19 ends with 7 Group D problems and the others with 3; each adds 3 Group C challenges.

Maths basics, no code: [Number theory basics](Maths_Basics/number_theory.html) - divisors, primes, gcd and lcm, remainders, bases · [Combinatorics basics](Maths_Basics/combinatorics.html) - choices, orders, groups, overlaps, routes

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 19 | Big integers - arithmetic beyond long long | **written** | 10 assigned | `Big numbers · Group D · level 2-5` |
| 20 | Number theory I: divisors, primes and GCD | **written** | 6 assigned | `Number theory · Group D · level 2-3` |
| 21 | The sieve of Eratosthenes | **written** | 6 assigned | `Number theory · Group D · level 2-3` |
| 22 | Number theory II: remainders and fast powers | **written** | 6 assigned | `Number theory · Modular arithmetic · Group D · level 2-3` |
| 23 | Combinatorics - counting without listing | **written** | 6 assigned | `Combinatorics · Group D · level 2-3` |
| 24 | Geometry in whole numbers | **written** | 6 assigned | `Geometry · level 2-3` |

### 19. Big integers - arithmetic beyond long long

Numbers with hundreds of digits, handled digit by digit like sums on paper.

- digits stored backwards in a vector
- adding with a carry
- multiplying by a small number
- subtracting and comparing
- multiplying two long numbers
- dividing by a small number, and the remainder

### 20. Number theory I: divisors, primes and GCD

Divisors up to the square root, the prime test, other bases, gcd and lcm, and breaking a number into primes.

- divisors in pairs up to the square root
- testing whether one number is prime
- other bases: digits with % b
- gcd, lcm and dividing first
- factorising, and the number of divisors

### 21. The sieve of Eratosthenes

All the primes up to N at once: cross out the multiples, count primes with a prefix count, keep a list of primes, and sieve divisor counts and sums for every number.

- crossing out multiples
- starting at p * p and stopping at the square root
- counting primes with a prefix count
- a list of the primes
- divisor counts and sums for every number
- the largest prime factor of every number
- when to sieve and when to test one number

### 22. Number theory II: remainders and fast powers

Keeping only the remainder, negative remainders, fast powers, and remainders that repeat.

- (a + b) % m and (a * b) % m
- ((x % m) + m) % m
- fast power by halving the exponent
- remainders repeat: last digits, digital roots, Fibonacci periods
- "print the answer modulo 10^9 + 7"

### 23. Combinatorics - counting without listing

Choices multiply, orders and pairs, Pascal's triangle, counting by cases, sharing out, and the k-th code.

- the product and sum rules
- orders, pairs, blocks and equal letters
- C(n, k) from Pascal's triangle
- counting by cases, or counting the opposite
- sharing N into parts: C(N - 1, k - 1)
- the k-th code: an odometer of mixed sizes

### 24. Geometry in whole numbers

Points, rectangles along the axes, triangles and the cross product, left or right turns, midpoints and angles.

- points, squared and Manhattan distances
- rectangles, bounding boxes and overlaps
- the cross product and twice the area
- left, right or on one line
- doubled midpoints, parallelograms and mirrors
- angles round a circle

## Part IV - Advanced algorithms

Sorting by clever keys, searching in text, backtracking, bitmasks and range questions. Each lesson ends with 3 problems and up to 3 Group C challenges; where the catalogue has no Group D problems on a topic, Group C ones take their place.

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 25 | Sorting techniques - keys, events and pairs | **written** | 6 assigned | `Sorting · Group D · level 2-3` |
| 26 | Searching in text: occurrences, rotations and fingerprints | **written** | 4 assigned | `String processing · Group D · level 2-4` |
| 27 | Backtracking - choose, try, undo | **written** | 6 assigned | `Brute force · Recursion · Group D · level 3-4` |
| 28 | Bitmasks - a set in one number | **written** | 6 assigned | `Bitmask · Group D · level 2-3` |
| 29 | Range questions: sparse tables and the Fenwick tree | **written** | 3 assigned | `Data structures · Prefix sums · Group C · level 3-4` |

### 25. Sorting techniques - keys, events and pairs

What becomes easy in the right order: worked-out keys, several rules, events in time order, and sums over all pairs.

- sorting by a worked-out key
- several rules in one compare function
- events: +1 and -1 in time order
- a rule that compares two items: a + b > b + a
- sort, then add up all pairwise distances

### 26. Searching in text: occurrences, rotations and fingerprints

Words inside text: the two-loop search, questions about every word, patterns, every occurrence, rotations and hashing.

- the two-loop search and find
- questions about every word: first, last, contains
- patterns inside sentences
- every occurrence, ignoring case
- rotations inside s + s
- fingerprints (hashing) for comparing pieces in one step

### 27. Backtracking - choose, try, undo

Systematic search with undo: subsets, answers grown piece by piece, boards, early stops and counting.

- the choose / try / undo skeleton
- take it or leave it: every subset
- growing an answer and stopping at a bad beginning
- placing pieces on a board
- stopping early when you cannot win
- counting instead of listing

### 28. Bitmasks - a set in one number

Bits and their operators, every subset with one loop, seven-segment masks, XOR and bitset.

- binary and 1 << i
- &, |, ^, << and >>; test, set, clear and flip a bit
- every subset with one loop
- seven-segment digits as masks
- XOR: pairs cancel
- bitset: a long row of yes/no in little memory

### 29. Range questions: sparse tables and the Fenwick tree

When prefix sums are not enough: range minimum with a sparse table, brackets in a range, sums with changes, inversions.

- why prefix sums fail for minimum and for changes
- the sparse table: range minimum in one step
- brackets: the balance and its lowest point
- the Fenwick tree: add and prefix sum
- counting inversions; which tool when

## Part V - Advanced data structures

Three more containers: pairs and structs, stacks and queues, and priority queues. Each lesson ends with 3 Group D problems and 3 Group C challenges.

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 30 | Pairs and structs | **written** | 6 assigned | `Pairs / Structs · Group D · level 2-4` |
| 31 | Stacks, queues and deques | **written** | 6 assigned | `Stacks / Queues / Deque · Group D · level 2-4` |
| 32 | Priority queues | **written** | 6 assigned | `Priority queue · Group D · level 3-5` |

### 30. Pairs and structs

Keeping values that belong together, sorting them, and returning two things from a function.

- pair, .first and .second
- sorting pairs: by first, then by second
- {value, number} to remember who is who
- struct with named fields
- sorting structs with a compare function
- returning a pair from a function

### 31. Stacks, queues and deques

Piles and lines: three containers with one simple rule each.

- stack: push, top, pop, empty
- queue: push, front, pop
- deque: both ends
- the circle game with a queue
- checking brackets
- a stack that keeps only what matters

### 32. Priority queues

A box that always hands you the largest - or the smallest - value.

- priority_queue: push, top, pop
- smallest first with greater<int>
- joining the two smallest
- pairs in a priority queue
- events in time order
- priority queue or sort?

## Part VI - Graphs: DFS, BFS, shortest paths, trees and union-find

Moving around a graph: the first walks, trees, one-way arrows and groups that join, then the cheapest route. Each lesson ends with 3 problems, the easiest the catalogue holds for its topic; some add Group C challenges.

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 33 | Graphs and greedy walks | **written** | 3 assigned | `Graph traversal / Greedy · Group D · level 1-3` |
| 34 | Depth-first search - go deep, then come back | **written** | 3 assigned | `Graph traversal · Group D · level 2-3` |
| 35 | Flood fill and regions of a grid | **written** | 3 assigned | `Flood fill · Group C · level 2-3` |
| 36 | Breadth-first search - the fewest steps | **written** | 3 assigned | `Graph traversal · Queues · Group D · level 1-3` |
| 37 | Trees | **written** | 3 assigned | `Trees · Group C · level 3-4` |
| 38 | Graphs with one-way arrows | **written** | 4 assigned | `Graph traversal · Group D · level 3-4` |
| 39 | Union-find - which group is it in? | **written** | 3 assigned | `Data structures / Graph traversal · level 2-4` |
| 40 | Dijkstra's algorithm - the cheapest route | **written** | 3 assigned | `Shortest path · level 1-3` |
| 41 | Dijkstra on one-way roads | **written** | 3 assigned | `Shortest path · level 1-3` |
| 42 | Shortest paths II: every pair, the route, and states | **written** | 6 assigned | `Graph traversal · Queues · Group C · level 2-3` |

### 33. Graphs and greedy walks

What a graph is, how to store it, visiting everything you can reach, and walking it greedily - always the best next step, and when that goes wrong.

- vertices, edges, neighbours and degree
- vector<int> g[N]: one list per vertex
- dfs with vis[] and counting the pieces
- the greedy walk: the nearest or smallest next vertex
- two colours, and the better side of each piece
- when greedy is wrong

### 34. Depth-first search - go deep, then come back

The walk behind every graph lesson: how DFS goes deep and comes back, a grid as a graph, what is inside a piece, finding a way and finding a cycle.

- going deep and coming back: the pile of calls
- a grid is a graph too: dfs(r, c)
- the size and the edges of each piece
- is there a way? par[] and the route back
- finding a cycle: edges against vertices, and the parent
- a permutation: every piece is one cycle

### 35. Flood fill and regions of a grid

Recursive flood fill: one region, counting regions and sizes, eight neighbours, borders, and deep recursion.

- the grid as a map: four neighbours and inside()
- filling one region with recursion
- counting regions and their sizes
- eight neighbours
- borders, minesweeper, enclosed regions
- your own stack when recursion goes too deep

### 36. Breadth-first search - the fewest steps

Spreading out in rings with a queue: distances when every step costs one, the pieces of a graph, grids, many starting points and a race between two searches.

- rings of distance 0, 1, 2, ...
- BFS with a queue and dist[] = -1
- pieces and their sizes
- BFS on a grid with dr / dc
- many starts at once
- two BFS runs: a race against the flood

### 37. Trees

Graphs with no cycles: roots and parents, the visiting order, values from the leaves up, and common ancestors.

- n - 1 edges, one path between any two
- a root, parents and children; names with a map
- DFS from the root and the visiting order
- from the leaves up: sizes and complete binary trees
- the deepest vertex and the common ancestor by climbing

### 38. Graphs with one-way arrows

Arrows and degrees, a table for small graphs, one arrow out of every vertex, DFS, and topological order.

- arrows: g[a].push_back(b), in- and out-degrees
- a table adj[a][b] for small graphs
- one arrow out of each vertex: cycles of a permutation
- everything reachable: DFS with vis[]
- who goes first: topological order with a queue

### 39. Union-find - which group is it in?

Groups that join: find with path compression, join by size, counting groups, and joining through something shared.

- the parent array and the leader
- find with path compression, and join
- sizes and the number of groups
- joining through a shared prime, a permutation or a grid
- union-find or DFS? the cheapest network

### 40. Dijkstra's algorithm - the cheapest route

Roads with lengths: finish the nearest town first, keep the candidates in a priority queue, run it on a grid, and decide what a road really costs.

- weighted graphs: vector<pair<int, int>> g[N]
- the idea: the nearest unfinished town is final
- Dijkstra with a priority queue
- skipping old queue entries
- Dijkstra on a grid
- what the weight means; no negative costs

### 41. Dijkstra on one-way roads

Directed graphs: arrows instead of lines, prices that depend on the direction, the reversed graph for 'everyone to one place', there and back, and arrows that only go forward.

- one-way roads: g[a].push_back({b, w}) only
- the same Dijkstra, more unreachable vertices
- prices that depend on the direction
- everyone to one place: reverse the arrows
- there and back: two runs
- arrows that only go forward: a plain loop

### 42. Shortest paths II: every pair, the route, and states

After lessons 36 and 40: one run for many questions, Floyd, rebuilding the route, counting routes, and BFS on states.

- which tool for which roads
- one run, many questions
- every pair at once: Floyd
- rebuilding the route with from[]
- counting the shortest routes
- states: a place plus something more

## Part VII - Dynamic programming

Build the answer from the answers to smaller questions: one index, two indices, games won or lost by a table, and choosing what to remember. Each lesson ends with 3 problems; the three DP lessons add 3 Group C challenges.

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 43 | Dynamic programming I: one dimension | **written** | 6 assigned | `Dynamic programming · Group D · level 2-3` |
| 44 | Dynamic programming II: tables with two indices | **written** | 6 assigned | `Dynamic programming · 2D arrays · Group D · level 2-3` |
| 45 | Games - who wins with perfect play? | **written** | 3 assigned | `Game theory · level 3-4` |
| 46 | Dynamic programming III: choosing what to remember | **written** | 6 assigned | `Dynamic programming · Group C · level 3` |

### 43. Dynamic programming I: one dimension

Build the answer from smaller answers: the recipe, the best way along a row, the best piece and coins.

- from remembering to a table: the stairs
- the recipe: meaning, rule, start
- the cheapest way along a row, and printing it
- the best piece (maximum sum)
- coins: the fewest, and how many ways

### 44. Dynamic programming II: tables with two indices

Paths in grids, steps and places, two strings, and which sums can be made.

- counting paths in a grid
- the best path, and the order of filling
- steps and places: dp[t][i][j]
- two strings: the longest common subsequence
- which sums can be made: going down for each item once

### 45. Games - who wins with perfect play?

Winning and losing positions, a W/L table, patterns, max and min, and simulating an obvious best move.

- perfect play, and no luck
- W and L positions
- a W/L table by DP; different moves per player
- looking for a pattern
- the best score: minimax
- simulating when the best move is clear

### 46. Dynamic programming III: choosing what to remember

Richer states: one more flag, counting numbers by their digits, the last digit, pieces of a string.

- dp[i][0/1]: remember one more thing
- counting numbers by their digits: dp[len][sum]
- the last digit and the direction in the state
- pieces of a string: dp[l][r]
- choosing the state, and counting the cells

## Part VIII - Contest skills

Time limits, problems with no standard algorithm, testing and partial points, and to finish, practice rounds over the whole course. Lesson 47 has 7 Group D problems and lessons 48 and 49 have 3, each with 3 Group C challenges; lesson 50 has six Group D rounds and two Group C rounds of three. Two interactive lessons, on finding bugs and on the VS Code debugger, set no problems.

Interactive lessons, no problems: [Debugging - finding the bug](Contest_Skills/debugging.html) - verdicts, compiler messages, classic bugs, tracing, printing the state · [The VS Code debugger](Contest_Skills/vscode_debugger.html) - breakpoints, stepping, watching values, conditions, crashes

| # | Lesson | Status | Candidate problems | Catalogue filter |
|---|--------|--------|--------------------|------------------|
| 47 | Time and memory limits | **written** | 10 assigned | `Memory optimization · Group D · level 3-5` |
| 48 | Ad hoc and constructive problems | **written** | 6 assigned | `Ad hoc / Constructive · Group D · level 2-3` |
| 49 | Contest craft: testing, debugging and partial points | **written** | 6 assigned | `level 2-3 · National` |
| 50 | Practice contests - six rounds of three | **written** | 24 assigned | `Group D · level 2-4` |

### 47. Time and memory limits

Counting steps and bytes before you write a line, and the shortcuts that make a slow idea fast.

- counting steps: O(n), O(n * n), O(log n)
- about 10^8 steps per second
- which n allows which solution
- formulas and the square-root shortcut
- bytes per value and the memory limit
- a checklist before coding

### 48. Ad hoc and constructive problems

When no algorithm fits: small cases first, invariants, parity, local rules, pigeonholes and building an answer.

- small cases first: let a brute force print the table
- invariants: what never changes
- odd and even
- a small local rule instead of a big check
- pigeonholes and the majority vote
- building an answer, and checking it

### 49. Contest craft: testing, debugging and partial points

The part that is not the algorithm: partial points, a slow solution, stress tests, edge cases and finding bugs.

- limits and partial points
- a slow solution you trust
- stress testing with rand()
- edge cases that come back
- finding the bug: shrink, print, assert
- using the time

### 50. Practice contests - six rounds of three

The whole course at once: 18 new Group D problems in six rounds of three, from Part I warm-ups to graphs and DP, then two Group C rounds.

- a contest at home: three problems and a timer
- reading all three, then choosing an order
- spotting which tool a problem needs
- reading the limits before you code
- testing before you send
- after the round: learning from what you missed
- rounds that follow the course, the last one with a 4-star problem
