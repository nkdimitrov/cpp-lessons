# -*- coding: utf-8 -*-
"""Lesson 26 - Searching in text. Rendered to HTML + DOCX by tools/render_lesson.py."""

SLUG  = "26_String_Algorithms"
LEGACY_DONE_KEY = ["cpp_done_29_String_Algorithms", "cpp_done_39_String_Algorithms"]
BRAND = "Lesson 26 · Searching in text"
FOOTER = ("Lesson 26 · C++17 searching in text. Problem links point to arena.olimpiici.com; "
          "statements are in Bulgarian and downloadable as PDF from each problem page.")

TITLE = "C++17 Searching in text - occurrences, rotations and fingerprints"
SUBTITLE = ("Lesson 26 | Theory, cheat sheet and 4 practice problems "
            "from arena.olimpiici.com (3 from Group D, 1 from Group C)")

SECTIONS = [

# ---------------------------------------------------------------- 1
("naive", "1. Is the word there? Two loops", [
 ("p", "To find a word `t` inside a text `s`, try every starting place and compare letter by "
       "letter, stopping at the first difference:"),
 ("code", """int n = s.size(), m = t.size();
for (int i = 0; i + m <= n; i++) {
    int j = 0;
    while (j < m && s[i + j] == t[j]) j++;
    if (j == m) cout << "found at " << i << '\\n';
}"""),
 ("fig", "cells", {"rows": [
     {"label": "s", "cells": list("abracadabra"), "idx": 0},
     {"label": "i = 1", "cells": list("cad"), "x": 1, "hi": {"r": [0], "d": [1, 2]}, "note": "b is not c: stop"},
     {"label": "i = 4", "cells": list("cad"), "x": 4, "hi": {"g": [0, 1, 2]}, "note": "all 3 match: found"}],
   "rgap": 8},
  "Sliding `t = \"cad\"` along the text. At most places the very first letter already differs; at place 4 "
  "all three letters match."),
 ("p", "In the worst case this is `n * m` steps, but usually the comparison stops after a letter "
       "or two. `s.find(t)` from lesson 04 does the same job. For texts of a few thousand "
       "letters it is always enough; section 6 shows what to do when it is not."),
]),

# ---------------------------------------------------------------- 2
("words", "2. Questions about every word", [
 ("p", "Many problems ask the same small questions about each word of a list:"),
 ("table", ["Question", "Code"], [
   ["Does it start with `c`?", "`w[0] == c`"],
   ["Does it end with `c`?", "`w[w.size() - 1] == c`"],
   ["Does it contain `c`?", "`w.find(c) != string::npos`"],
   ["Does it start with the word `p`?", "`w.substr(0, p.size()) == p` (check the size first)"],
 ]),
 ("p", "Read the words one by one with `cin >> w`, ask the questions, and count. C++17 has no "
       "`starts_with` - that arrives in C++20 - so `substr` (or a short loop) does the job."),
]),

# ---------------------------------------------------------------- 3
("runs", "3. Patterns inside sentences", [
 ("p", "Some searches are not for one fixed word but for a **pattern**: four consonants in a "
       "row, two equal letters side by side. Walk along the text keeping a counter, as with runs "
       "in lesson 04, and reset it when the pattern breaks:"),
 ("code", """bool vowel(char c) {
    c = tolower(c);
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

int run = 0;
bool found = false;
for (char c : sentence) {
    if (isalpha(c) && !vowel(c)) run++;    // one more consonant (check which letters the statement calls vowels)
    else run = 0;                          // anything else breaks the run
    if (run >= 4) found = true;
}"""),
 ("p", "To check each sentence separately, read the whole text with `getline` and start a new "
       "sentence after every `.`, `!` or `?` - resetting `run` and `found` each time."),
]),

# ---------------------------------------------------------------- 4
("all", "4. Every occurrence, in any case", [
 ("p", "`s.find(t, from)` starts searching at place `from`. Calling it again from one place "
       "after the last hit finds **every** occurrence, overlapping ones included:"),
 ("code", """int cnt = 0;
size_t pos = s.find(t);
while (pos != string::npos) {
    cnt++;
    pos = s.find(t, pos + 1);        // pos + t.size() would skip overlaps
}"""),
 ("fig", "cells", {"cells": list("aaaa"), "idx": 0, "k": "b",
                   "spans": [[0, 1, "at 0"], [1, 2, "at 1", "a", "below", 1], [2, 3, "at 2", "a", "below", 2]]},
  "`\"aa\"` appears in `\"aaaa\"` three times, overlapping. Searching again from `pos + 1` finds all of them."),
 ("p", "To ignore big and small letters, search in a lower-case **copy**, and print from the "
       "original - the places are the same:"),
 ("code", """string low = s;
int n = low.size();
for (int i = 0; i < n; i++) low[i] = tolower(low[i]);
// search for the lower-case word in low, then print s.substr(...) around each hit"""),
]),

# ---------------------------------------------------------------- 5
("rot", "5. Rotations", [
 ("p", "Moving the first letter to the end, again and again, gives the **rotations** of a word: "
       "`abcd`, `bcda`, `cdab`, `dabc`. Every rotation of `s` appears inside `s + s`:"),
 ("code", """// is t a rotation of s?
bool rot = s.size() == t.size() && (s + s).find(t) != string::npos;

// how many steps turn s into t? the place where t starts in s + s
size_t k = (s + s).find(t);"""),
 ("fig", "cells", {"label": "s + s", "cells": list("abcdabcd"), "idx": 0, "hi": {"a": [2, 3, 4, 5]},
                   "spans": [[2, 5, "t = cdab, at place 2", "a", "above"]]},
  "Every rotation of `abcd` is a piece of `abcdabcd`. `cdab` starts at place 2: the first two letters "
  "moved to the end."),
 ("p", "The same trick works for sequences of numbers arranged in a circle."),
]),

# ---------------------------------------------------------------- 6
("hash", "6. Fingerprints: comparing pieces in one step", [
 ("p", "A **hash** turns a piece of text into one number - its fingerprint. Equal pieces always "
       "have equal fingerprints, and different pieces almost never do. Then comparing two pieces "
       "takes one step instead of a letter-by-letter loop."),
 ("p", "Read the letters as the digits of a big number in base `B`, keeping only the remainder "
       "modulo a large prime `M` (lesson 22). With prefix fingerprints, any piece's fingerprint "
       "takes one step, like a prefix sum:"),
 ("code", """const long long B = 131, M = 1000000007;
long long h[200005], pw[200005];

pw[0] = 1;
for (int i = 0; i < n; i++) {
    h[i + 1] = (h[i] * B + s[i]) % M;     // fingerprint of the first i + 1 letters
    pw[i + 1] = pw[i] * B % M;
}

long long piece(int l, int r) {           // fingerprint of s[l .. r - 1]
    return ((h[r] - h[l] * pw[r - l]) % M + M) % M;
}"""),
 ("p", "Is a piece a palindrome? Build the same arrays for the reversed string, and compare the "
       "piece's fingerprint with the fingerprint of its mirror image. Each check is one step, so "
       "trying every ending piece of a long word costs only O(n)."),
 ("note", "Two different pieces can, very rarely, share a fingerprint. With `M` near `10^9` this "
          "almost never happens in a contest; if you want to be safer, keep two fingerprints with "
          "two different `M`."),
]),

]

CHEATSHEET = [
 ("Word inside text, small sizes", "two loops, or `s.find(t)`"),
 ("Starts / ends with `c`", "`w[0] == c` / `w[w.size() - 1] == c`"),
 ("Contains", "`w.find(c) != string::npos`"),
 ("Starts with a word `p`", "`w.substr(0, p.size()) == p` - no `starts_with` in C++17"),
 ("A pattern like four consonants", "a counter that grows and resets"),
 ("Every occurrence, overlapping", "`pos = s.find(t, pos + 1)` until `npos`"),
 ("Ignore case", "search a `tolower` copy, print the original"),
 ("Is `t` a rotation of `s`?", "same length and `(s + s).find(t) != npos`"),
 ("Fingerprint of a prefix", "`h[i + 1] = (h[i] * B + s[i]) % M`"),
 ("Fingerprint of `s[l..r-1]`", "`h[r] - h[l] * pw[r - l]`, kept in `0..M-1`"),
]

PITFALLS = [
 ("`find` returns `npos`, not `-1`.",
  "Compare with `string::npos`, and keep the result in `size_t` (or check before converting)."),
 ("Skipping overlapping matches.",
  "Continuing from `pos + t.size()` misses `aa` at place 1 of `aaa`. Use `pos + 1` when overlaps "
  "count."),
 ("Changing the original text to lower case.",
  "If the answer must show the text as it was, search in a copy."),
 ("A negative fingerprint.",
  "`h[r] - h[l] * pw[r - l]` can be negative. Add `M` and take `% M` again."),
 ("`w[0]` of an empty word.",
  "Check the size before looking at the first or last letter."),
]

COMPLEXITY = [
 ["Two-loop search / `find`", "O(n * m) in the worst case, usually much less"],
 ["All occurrences with `find`", "O(n * m) in the worst case"],
 ["Rotation test with `s + s`", "the same as one `find` on a text of length `2n`"],
 ["Building fingerprints", "O(n)"],
 ["Comparing two pieces by fingerprint", "O(1)"],
]

EXERCISE = {
    "title": "Count the occurrences",
    "call": "countOccurrences",
    "text": [
        "Return how many times the word `t` appears inside `s`. Occurrences may overlap: `aa` appears "
        "3 times in `aaaa` (section 4).",
    ],
    "code": r"""int countOccurrences(string s, string t) {
    int count = 0;
    // your code here

    return count;
}""",
    "tests": [
        (['"abababa"', '"aba"'], "3"),
        (['"aaaa"', '"aa"'], "3"),
        (['"abc"', '"d"'], "0"),
        (['"banana"', '"an"'], "2"),
        (['"hello"', '"hello"'], "1"),
        (['"ab"', '"abc"'], "0"),
    ],
    "hint": "`size_t pos = s.find(t);` gives the first place, or `string::npos`. While `pos != "
            "string::npos`: count it, then look again from the next place: `pos = s.find(t, pos + "
            "1);`.",
    "solution": r"""int countOccurrences(string s, string t) {
    int count = 0;
    size_t pos = s.find(t);
    while (pos != string::npos) {
        count++;
        pos = s.find(t, pos + 1);
    }
    return count;
}""",
}
