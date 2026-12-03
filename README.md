# C++17 for Competitive Programming

A C++17 course for Bulgarian olympiad preparation — NOI Groups C and D — written for
5th–6th graders, together with a searchable catalogue of 768 classified competition
problems from the Olimpiici Arena (2007–2026).

The whole thing is a static site: a hub that lists the lessons, one page per lesson,
and the problem catalogue. No build system, no runtime dependencies, no JavaScript
framework. Open `index.html` in a browser and it works, over `file://` as well as
over HTTP.

Once GitHub Pages is enabled for this repository (Settings → Pages → deploy from
`main`, root folder), it is served at <https://nkdimitrov.github.io/cpp-lessons/>.

## What is here

| | |
|---|---|
| **50 lessons planned** | 9 on the language and its data structures, 9 on core techniques, 6 on maths, 5 on advanced algorithms, 3 on advanced data structures, 10 on graphs, 4 on dynamic programming, 4 on contest skills |
| **50 lessons written** | all of Part I (01–09): setup and I/O, numbers, arrays, strings, counting arrays, vectors, sorting, sets and maps and the `<algorithm>` toolbox; all of Part II (10–18): simulation, brute force, grids, prefix sums, two pointers, sliding windows, binary search, greedy and recursion; all of Part III (19–24): big integers, number theory, the sieve of Eratosthenes, remainders, combinatorics and geometry; all of Part IV (25–29): sorting techniques, searching in text, backtracking, bitmasks and range queries; all of Part V (30–32): pairs and structs, stacks and queues, and priority queues; all of Part VI (33–42): greedy walks on graphs, DFS, flood fill, BFS, trees, one-way graphs, union-find, Dijkstra, Dijkstra on one-way roads and shortest paths; all of Part VII (43–46): dynamic programming and games; and all of Part VIII (47–50): time and memory limits, ad hoc problems, contest craft and, last, practice contests over the whole course |
| **768 problems classified** | difficulty 1–5, primary and secondary algorithm, technique tags, a one-line hint, a `short` flag for statements that are quick to read, and a link to the Arena statement |

Each lesson page carries theory, a cheat sheet, the pitfalls that actually cost marks,
a complexity table, and 7 practice problems from Group D: two easy triads that cover the
lesson, then one medium challenge — every practice group mapped back to the theory section that solves it.
Each Part I lesson then adds 3 Group C challenges, the easiest Group C problems on the topic.
Apart from lessons 12, 18 and 19, which keep the 7 + 3 set, every lesson in Parts II–V carries 3 Group D problems, one per group, followed by 3 Group C
challenges (fewer for two pointers and sliding windows, where the catalogue runs out); where the catalogue has no Group D problems on a topic (range queries), Group C ones
take their place. Parts VI (graphs) and VII (dynamic programming) end each lesson with 3 problems,
the easiest the catalogue holds for the topic — Group D where it has them, otherwise Group C — and
some add Group C challenges. In Part VIII, lesson 47 has the full set of 7 and lessons 48 and 49 have 3 each, all
with 3 Group C challenges; lesson 50 closes the course with 18 unused Group D problems in six
contest-style rounds of three that follow the course, then two Group C rounds of three. Progress ticks and the light/dark theme are stored per browser in
`localStorage`.

Right after the theory, every lesson has a **Your turn** exercise: one small problem in the
style of LeetCode, typed and run on the page. The input is already in the brackets of a
function; the pupil writes the body, presses **Run the tests**, and sees each test pass or
fail. **Debug** steps through their own code in the same mock VS Code debugger as the
Contest_Skills pages. The code runs in the browser, offline, in a small C++17 interpreter
written for the course (`tools/js/cppi.js`), so nothing is sent anywhere.

Lesson pages are also exported to Word (`NN_Topic/NN_Topic.docx`) for printing.

Two parts also carry interactive pages with questions and no problems: maths basics in Part III
(`Maths_Basics/`), and in Part VIII a lesson on finding bugs and one on the VS Code debugger,
with a practice debugger you can step through in the browser (`Contest_Skills/`). Rebuild them with
`python tools/render_maths.py`.

## Layout

```
index.html                     site hub                  (generated)
SYLLABUS.md                    the lesson plan           (generated)
syllabus.json                  the plan, editable        <- edit this
Group C and D problems/
    index.html                 the 768-problem catalogue (source of truth)
    olympiad-problems.xlsx     the spreadsheet it came from
NN_Topic/                      one directory per lesson
    content.py                 lesson text               <- write this
    problems.json              problem selection         <- build with tools/catalog.py
    NN_Topic.html              generated
    NN_Topic.docx              generated
assets/
    runner.js, runner.css      the exercise box      (generated from tools/js)
tools/
    catalog.py                 query the classification
    render_lesson.py           content.py + problems.json -> HTML + DOCX
    build_site.py              syllabus.json -> index.html + SYLLABUS.md
    check_exercises.py         run every exercise's solution and starting code (needs Node.js)
    js/                        the C++ interpreter, the exercise box and the debugger widget
```

Generated files are committed so the site can be served straight from the repository.
Edit `syllabus.json`, `content.py` and `problems.json`; never the generated HTML.

## Building

Python 3.9+ is all you need. `python-docx` is optional and only used for the Word export.

Render one lesson (add `--html-only` when `python-docx` is not installed):

```bash
python tools/render_lesson.py 04_Strings
```

Rebuild the hub and the syllabus after adding a lesson or assigning problems:

```bash
python tools/build_site.py
```

Check the exercises after writing or changing one (needs Node.js):

```bash
python tools/check_exercises.py
```

## Querying the problem catalogue

`tools/catalog.py` reads the classification embedded in `Group C and D problems/index.html`
and is how problems are chosen for a lesson — never by hand, and never by fetching the
Arena site.

```bash
python tools/catalog.py vocab
```

```bash
python tools/catalog.py find --any-tech Stacks --any-tech Queues --diff 2-3 --limit 20
```

```bash
python tools/catalog.py pick --alg "Greedy" --diff 2-3 --limit 6 --section A --out 17_Greedy/problems.json
```

Filters: `--alg`, `--any-alg`, `--exclude-alg`, `--tech`, `--any-tech`, `--group`,
`--diff`, `--year`, `--comp`, `--q`, and `--not-used`, which hides problems already
placed in some lesson so the same problem is not assigned twice.

## Writing a lesson

[CLAUDE.md](CLAUDE.md) is the working specification: the content conventions (how much
C++ a 5th-grader may be shown, only the basics, contest style over production style, British
English), the problem-selection rules (7 Group D problems: two triads of 1★–2★ problems,
each opening on a 1★, then one 3★ challenge; then 3 Group C challenges), and the shape of `content.py`. [04_Strings](04_Strings/)
is the reference lesson — match it.

## Note on the statements

Problem statements on the Arena are in Bulgarian and are not redistributed here; the
catalogue links to them. The `hint` and `en` fields carry the English gloss. Lesson prose
is in English.
