# -*- coding: utf-8 -*-
from dbgtrace import Trace

KEY = "vscode_debugger"
CODE = True
TITLE = "The VS Code debugger"
BRAND = "Contest skills · The VS Code debugger"
SUBTITLE = ("Breakpoints, stepping, watching values and catching crashes · "
            "interactive, no problems to solve · for Part VIII")
MORE = "More contest skills"
LINKS_TITLE = "Related lessons"
LINKS_INTRO = "Where these tools help in the course:"
FOOTER = ("Interactive lesson for Part VIII. No problems to solve: read, try the boxes and answer the "
          "questions. Your answers are saved in this browser only.")

LEAD = ("A **debugger** pauses your program on any line you choose. While it is paused you can see "
        "every variable, and then let it go on one line at a time. You add nothing to the code, so "
        "there is nothing to remove before sending. This page uses VS Code, one of the editors from "
        "lesson 01, with the `g++` compiler. Each section has a practice box that behaves like the "
        "real debugger: click inside it and the keys work too. Try things there first, then on your "
        "own computer.")

CODE_LESSONS = [
    ("01_Setup_And_IO", "compiling and running your first program"),
    ("18_Recursion", "functions that call themselves, and the call stack"),
    ("49_Contest_Craft", "stress tests, edge cases and `assert`"),
]


def _sum():
    code = """#include <iostream>
using namespace std;

int main() {
    int a[6] = {4, 8, 15, 16, 23, 42};
    int sum = 0;
    for (int i = 0; i < 6; i++) {
        sum += a[i];
    }
    cout << sum << '\\n';
}"""
    T = Trace()
    T.call("main")
    T.stop(5)
    a = [4, 8, 15, 16, 23, 42]
    T.stop(6, a=a)
    s = 0
    T.stop(7, sum=s)
    for i in range(6):
        T.stop(8, i=i)
        s += a[i]
        T.stop(7, sum=s)
    T.drop("i")
    T.stop(10)
    T.write(s, "\n")
    T.stop(11)
    return T.spec(code, bps=[8])


def _digit_sum():
    code = """#include <iostream>
using namespace std;

int digitSum(int x) {
    int s = 0;
    while (x > 0) {
        s += x % 10;
        x /= 10;
    }
    return s;
}

int main() {
    int n = 987;
    int a = digitSum(n);
    int b = digitSum(a);
    cout << a << ' ' << b << '\\n';
}"""
    T = Trace()

    def ds(x):
        T.call("digitSum", x=x)
        T.stop(5)
        s = 0
        T.stop(6, s=s)
        while x > 0:
            T.stop(7)
            s += x % 10
            T.stop(8, s=s)
            x //= 10
            T.stop(6, x=x)
        T.stop(10)
        T.stop(11)
        T.ret()
        return s

    T.call("main")
    T.stop(14)
    n = 987
    T.stop(15, n=n)
    a = ds(n)
    T.back(15)
    T.stop(16, a=a)
    b = ds(a)
    T.back(16)
    T.stop(17, b=b)
    T.write(a, " ", b, "\n")
    T.stop(18)
    return T.spec(code, bps=[14])


def _drops():
    code = """#include <iostream>
using namespace std;

int a[8] = {2, 4, 4, 7, 6, 9, 9, 12};

int main() {
    int n = 8, drops = 0;
    for (int i = 0; i + 1 < n; i++) {
        if (a[i] > a[i + 1]) {
            drops++;
        }
    }
    cout << drops << '\\n';
}"""
    a = [2, 4, 4, 7, 6, 9, 9, 12]
    T = Trace(a=a)
    T.call("main")
    T.stop(7)
    n, d = 8, 0
    T.stop(8, n=n, drops=d)
    i = 0
    while i + 1 < n:
        T.stop(9, i=i)
        if a[i] > a[i + 1]:
            T.stop(10)
            d += 1
        T.stop(8, drops=d)
        i += 1
    T.drop("i")
    T.stop(13)
    T.write(d, "\n")
    T.stop(14)
    return T.spec(code, bps=[9])


def _squares():
    code = """#include <iostream>
using namespace std;

int main() {
    long long s = 0;
    for (int i = 1; i <= 100; i++) {
        s += i * i;
    }
    cout << s << '\\n';
}"""
    T = Trace()
    T.call("main")
    T.stop(5)
    s = 0
    T.stop(6, s=s)
    for i in range(1, 101):
        T.stop(7, i=i)
        s += i * i
        T.stop(6, s=s)
    T.drop("i")
    T.stop(9)
    T.write(s, "\n")
    T.stop(10)
    return T.spec(code, bps=[7])


def _crash():
    code = """#include <iostream>
using namespace std;

int total[4] = {20, 9, 0, 12};
int cnt[4]   = {4, 3, 0, 2};

int main() {
    for (int g = 0; g < 4; g++) {
        int avg = total[g] / cnt[g];
        cout << "group " << g << ": " << avg << '\\n';
    }
}"""
    total, cnt = [20, 9, 0, 12], [4, 3, 0, 2]
    T = Trace(total=total, cnt=cnt)
    T.call("main")
    T.stop(8)
    for g in range(4):
        T.stop(9, g=g)
        if cnt[g] == 0:
            T.crash(9, "Arithmetic exception")
            break
        avg = total[g] // cnt[g]
        T.stop(10, avg=avg)
        T.write("group ", g, ": ", avg, "\n")
        T.drop("avg")
        T.stop(8)
    return T.spec(code, start="Not running, and there are no breakpoints. Press <b>Continue</b> (F5).")


SECTIONS = [

("setup", "1. Getting ready", [
 ("p", "You need three things: **VS Code**, its **C/C++** extension, and the **g++** compiler "
       "together with **gdb**, the debugger that does the real work behind VS Code's buttons. "
       "You set them up once."),
 ("list", [
   "In VS Code open **Extensions** (`Ctrl+Shift+X`), search for **C/C++** and install the one "
   "by Microsoft.",
   "On Windows, `g++` and `gdb` come with **MSYS2** (from msys2.org). After installing it, open the "
   "**MSYS2 UCRT64** window and type "
   "`pacman -S --needed base-devel mingw-w64-ucrt-x86_64-toolchain`, then press Enter to accept.",
   "Add `C:\\msys64\\ucrt64\\bin` to the Windows **Path**, so other programs can find `g++`. "
   "Check it in a new terminal: `g++ --version` and `gdb --version` must both answer.",
   "In VS Code use **File > Open Folder** on the folder with your solutions, and open `sol.cpp`.",
 ]),
 ("p", "Now press the small arrow next to the ▷ button at the top right of the editor, choose "
       "**Debug C/C++ File**, and pick **C/C++: g++.exe build and debug active file**. VS Code "
       "compiles the file and starts it in the debugger. It also writes a file "
       "`.vscode/tasks.json` that says how to compile. Open it and add `-std=c++17` and `-Wall` "
       "to the list called `args`:"),
 ("code", r""""args": [
    "-fdiagnostics-color=always",
    "-std=c++17",
    "-Wall",
    "-g",
    "${file}",
    "-o",
    "${fileDirname}\\${fileBasenameNoExtension}.exe"
],"""),
 ("p", "The `-g` flag is the important one. It keeps the line numbers and the names of your "
       "variables inside the program, so the debugger can show them."),
 ("note", "Do **not** add `-O2` while debugging. The optimiser moves and removes code: the yellow "
          "line jumps around and variables show `<optimized out>`. Speed does not matter here; "
          "the judge uses its own flags anyway."),
 ("mc", "Which flag lets the debugger show your line numbers and variable names?",
  ["`-O2`", "`-g`", "`-Wall`", "`-std=c++17`"], 1,
  "`-g` stores the line numbers and names in the program. `-O2` makes it fast, `-Wall` turns "
  "on warnings and `-std=c++17` picks the version of C++."),
 ("mc", "While debugging, the yellow line jumps back and forth and a variable shows "
        "`<optimized out>`. What happened?",
  ["the program has a bug", "it was compiled with `-O2`", "`gdb` is not installed",
   "the breakpoint is on an empty line"], 1,
  "The optimiser rearranged the program. Take `-O2` out of `tasks.json` while debugging."),
]),

("input", "2. Giving the program its input", [
 ("p", "Your program reads its test with `cin`. Typing the same test again on every run is slow "
       "and easy to get wrong. Instead, save the test in a file `in.txt` in the same folder as "
       "`sol.cpp`, and add one line at the start of `main`:"),
 ("code", """#include <cstdio>
#include <iostream>
using namespace std;

int main() {
    freopen("in.txt", "r", stdin);    // while testing only: delete before sending!
    int n;
    cin >> n;
    // ...
}"""),
 ("p", "`freopen` makes `cin` read from `in.txt` instead of the keyboard. Every run now gets exactly "
       "the same test, which is just what you want while hunting a bug."),
 ("note", "Delete the `freopen` line before you send. On the judge there is no `in.txt`: your "
          "program would read nothing and fail every test."),
 ("p", "If you would rather type the input, open the **Run and Debug** view (`Ctrl+Shift+D`), "
       "choose **create a launch.json file**, and in it set `\"externalConsole\": true`. The program "
       "then gets its own window, and you type the input there."),
 ("mc", "Why must the `freopen` line be deleted before sending?",
  ["it makes the program slower", "the judge gives the test through `cin`, and there is no `in.txt` on the judge",
   "`freopen` is not allowed in C++17", "it hides the output"], 1,
  "With the line left in, the program tries to read `in.txt`, which the judge does not have, so "
  "it reads nothing and every answer is wrong."),
 ("mc", "Where must `in.txt` be?",
  ["on the desktop", "in the same folder as `sol.cpp`", "inside the `.vscode` folder",
   "anywhere: the computer finds it"], 1,
  "The program runs in the folder of `sol.cpp` and looks for `in.txt` there."),
]),

("bp", "3. Breakpoints: where to pause", [
 ("p", "A **breakpoint** is a red dot to the left of a line number. Click there to put one, and "
       "click the dot again to remove it; `F9` does the same for the line the cursor is on."),
 ("p", "Press `F5` (**Continue**) to start. The program runs at full speed until it reaches a line "
       "with a breakpoint, and pauses **before** that line runs. A yellow arrow and a yellow "
       "background mark the line that is about to run. The **Variables** panel shows the values at "
       "this moment, and you can also hover over a name in the code to see its value."),
 ("p", "Press `F5` again and the program runs on until it reaches a breakpoint again, here the "
       "same line on the next turn of the loop."),
 ("widget", "dbg", "There is already a breakpoint on line 8. Press **Continue** a few times and "
  "watch `i` and `sum` in the Variables panel.", _sum()),
 ("note", "Before its line has run, a new variable can show a strange large number: whatever was "
          "left in that memory. That is not a bug. It gets its real value when its line runs."),
 ("q", "Press **Continue** once. The program pauses on line 8. What is `i`?",
  0,
  "This is the first turn of the loop.",
  "`i` is **0**: the loop has just started, and line 8 has not run yet, so `sum` is 0 too."),
 ("q", "Press **Continue** three more times. What is `sum` now?",
  27,
  "Each pause comes just before one more number is added.",
  "On the fourth pause `i` is 3. Three numbers have been added: `4 + 8 + 15 = 27`."),
 ("q", "Click the red dot to remove the breakpoint and press **Continue**. What does the program print?",
  108,
  "With no breakpoint left, the program runs to the end.",
  "`4 + 8 + 15 + 16 + 23 + 42 = 108`."),
 ("mc", "The program is paused on line 8, `sum += a[i];`. Has line 8 run yet?",
  ["yes", "no, it runs when you continue or step", "only half of it", "it depends on `i`"], 1,
  "The debugger always pauses **before** the yellow line. It runs when you let the program go on."),
]),

("step", "4. Stepping: one line at a time", [
 ("p", "Once the program is paused, you can move it forward one line at a time. These buttons "
       "appear in a small bar at the top of VS Code while debugging:"),
 ("table", ["Button", "Key", "What it does"], [
   ["Continue", "`F5`", "run until the next breakpoint, or to the end"],
   ["Step Over", "`F10`", "run the yellow line and pause on the next one; a function called on this line runs all at once"],
   ["Step Into", "`F11`", "like Step Over, but if this line calls one of **your** functions, go inside it"],
   ["Step Out", "`Shift+F11`", "finish the function you are in and pause back where it was called"],
   ["Restart", "`Ctrl+Shift+F5`", "start the program again from the beginning"],
   ["Stop", "`Shift+F5`", "end the debugging"],
 ]),
 ("p", "The **Call stack** panel shows which function you are in, and below it the function that "
       "called it. In the box below, `main` calls `digitSum` twice."),
 ("widget", "dbg", "Press **Continue** to pause on line 14, then use **Step Over**, **Step Into** "
  "and **Step Out**.", _digit_sum()),
 ("note", "A debugger cannot go back. If you step past the interesting line, press **Restart**."),
 ("q", "From line 14, press **Step Over** until the yellow line is on line 16. What is `a`?",
  24,
  "Step Over ran the whole of `digitSum(n)` on line 15 in one go.",
  "`digitSum(987)` is `9 + 8 + 7 =` **24**."),
 ("q", "Now press **Step Into**. Which line is yellow?",
  5,
  "Line 16 calls `digitSum`, and Step Into goes inside.",
  "The first line of `digitSum` that does something: line **5**, `int s = 0;`."),
 ("mc", "What does the **Call stack** panel show now?",
  ["only `main()`", "`digitSum()` on top and `main()` below it", "`main()` on top and `digitSum()` below it",
   "nothing: the program is not paused"], 1,
  "The function you are in is on top. Below it is `main`, waiting on line 16 for `digitSum` to "
  "finish."),
 ("q", "What is `x` inside `digitSum` now?",
  24,
  "Line 16 called `digitSum(a)`.",
  "`x` got the value of `a`, which is **24**."),
 ("q", "Press **Step Out**, then **Step Over** once. What is `b`?",
  6,
  "Step Out finishes `digitSum(24)`; Step Over then stores its answer in `b`.",
  "`2 + 4 =` **6**. The program prints `24 6`."),
]),

("watch", "5. Watching values", [
 ("p", "The **Variables** panel lists the variables of the function you are in, under **Locals**. "
       "A value that has just changed is shown in colour."),
 ("p", "**Global variables are not listed there**, and in contest code the arrays are usually "
       "global. Add them to the **Watch** panel instead: click the **+**, type a name or a whole "
       "expression, and press Enter. VS Code works it out again at every pause. Good things to "
       "watch are `a[i]`, `sum + a[i]` or a whole condition such as `a[i] > a[i + 1]`."),
 ("p", "A global array of 100 000 boxes is too long to read. Watch one box, `a[i]`, or a few: "
       "`a[0]@10` shows the 10 boxes starting at `a[0]`. In the box below, type expressions "
       "into the Watch panel the same way."),
 ("widget", "dbg", "This counts the places where a number is bigger than the next one. The array "
  "`a` is global. Pause on line 9, then add the watch `a[i] > a[i + 1]` and press **Continue** "
  "again and again.", _drops()),
 ("p", "You can also type an expression in the **Debug Console** at the bottom of VS Code and press "
       "Enter: it shows the value once, like a calculator that knows all your variables."),
 ("mc", "The program is paused on line 9. Which variables does **Locals** show?",
  ["`a`, `n`, `drops` and `i`", "`n`, `drops` and `i`", "only `i`", "only `a`"], 1,
  "`a` is a global variable, declared above `main`, so it is not among the locals. Add it to Watch "
  "to see it."),
 ("q", "Watch `a[i] > a[i + 1]`. For which `i` does it first show `true`?",
  3,
  "Compare each number with the next one: 2 and 4, 4 and 4, …",
  "At `i = 3`, `a[3] = 7` is bigger than `a[4] = 6`."),
 ("q", "What does the program print?",
  1,
  "How many times does the watch show `true`?",
  "Only `7 > 6` is a drop, so it prints **1**."),
]),

("cond", "6. When the bug is on step 5000", [
 ("p", "Suppose the answer goes wrong on the 5000th turn of a loop. You cannot press `F5` five "
       "thousand times. Give the breakpoint a **condition** instead: it pauses only when the "
       "condition is true."),
 ("list", [
   "Right-click the red dot, choose **Edit Breakpoint...**, pick **Expression** and type "
   "`i == 5000`, then press Enter. The dot gets a small `=` inside it.",
   "Or right-click left of a line number and choose **Add Conditional Breakpoint...**.",
   "**Hit Count** in the same menu pauses on, say, the 50th time the line is reached.",
 ]),
 ("p", "In the box below, type the condition into the **Breakpoints** panel instead, and press Enter."),
 ("widget", "dbg", "This adds up `1 × 1 + 2 × 2 + ... + 100 × 100`. Give the breakpoint on line 7 "
  "a condition, then press **Continue**.", _squares()),
 ("h3", "Logpoints and Run to Cursor"),
 ("p", "A **logpoint** prints a message every time the program passes a line, without pausing. "
       "Right-click left of the line number, choose **Add Logpoint...** and type, for example, "
       "`i = {i}, s = {s}`. The names in `{ }` are replaced by their values, and the messages "
       "appear in the Debug Console. It is like a `cerr` line, but it is not in your code, so "
       "there is nothing to delete before sending."),
 ("p", "**Run to Cursor** is a one-off breakpoint: while paused, right-click any line and choose "
       "**Run to Cursor**. The program runs on and pauses when it gets there."),
 ("q", "Give the breakpoint the condition `i == 50` and press **Continue**. What is `s`?",
  40425,
  "The pause comes before `50 × 50` is added, so `s` holds the squares from 1 to 49.",
  "`1 × 1 + 2 × 2 + ... + 49 × 49 =` **40 425**."),
 ("q", "Change the condition to `s > 1000`. At which `i` does it first pause?",
  15,
  "Add the squares until the total passes 1000. The pause shows `s` before this turn's square is added.",
  "The squares from 1 to 13 add up to 819, and adding `14 × 14 = 196` gives 1015. So `s` first "
  "passes 1000 after the turn with `i = 14`, and the next pause is at `i =` **15**."),
 ("mc", "You want to see `i` and `s` on every turn without pausing and without changing the code. "
        "What do you use?",
  ["a breakpoint with a condition", "a logpoint", "Step Into", "`-O2`"], 1,
  "A logpoint prints its message each time the line is reached and lets the program run on."),
]),

("crash", "7. Catching a crash", [
 ("p", "When the judge says **Runtime error**, run the failing test in the debugger, with no "
       "breakpoints at all. When the program crashes, VS Code stops on the exact line that failed "
       "and shows a box saying **Exception has occurred**, with the reason: for example "
       "*Arithmetic exception* (dividing by zero) or *Segmentation fault* (using memory outside "
       "an array)."),
 ("p", "Now look at the variables on that line. Usually one of them explains everything: a divisor "
       "that is 0, or an index that is too big or negative. If the crash is deep inside a "
       "recursion (lesson 18), the **Call stack** shows the same function hundreds of times: the "
       "base case is never reached."),
 ("widget", "dbg", "This prints the average of each group. Press **Continue** and see where it "
  "stops.", _crash()),
 ("note", "Not every wrong index crashes. Reading just past the end of an array often gives a "
          "strange value instead, and the program goes on. If a value looks impossible, check "
          "the index that produced it."),
 ("q", "On which line does the program stop?",
  9,
  "The yellow line has the red background.",
  "Line **9**, `int avg = total[g] / cnt[g];`."),
 ("q", "What is `g` there?",
  2,
  "Look at Locals, or hover over `g`.",
  "`g` is **2**, and `cnt[2]` is 0. Add `cnt[g]` to Watch to see it."),
 ("mc", "How do you fix the program?",
  ["make `avg` a `long long`", "only divide when `cnt[g] > 0`, and print something else otherwise",
   "start the loop at `g = 1`", "remove the breakpoint"], 1,
  "Group 2 is empty, so its average does not exist. Check `cnt[g] > 0` before dividing, and print "
  "what the statement asks for when a group is empty."),
 ("h3", "The keys to remember"),
 ("table", ["Key", "Action"], [
   ["`F9`", "add or remove a breakpoint on the cursor's line"],
   ["`F5`", "start, or continue to the next breakpoint"],
   ["`F10`", "Step Over: next line, calls run in one go"],
   ["`F11`", "Step Into: go inside your function"],
   ["`Shift+F11`", "Step Out: finish this function"],
   ["`Shift+F5`", "Stop"],
   ["`Ctrl+Shift+D`", "open the Run and Debug view"],
 ]),
]),

]
