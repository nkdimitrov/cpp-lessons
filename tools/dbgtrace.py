# -*- coding: utf-8 -*-
import copy


class Trace:
    def __init__(self, **globs):
        self.g = dict(globs)
        self.frames = []
        self.out = ""
        self.steps = []

    def call(self, name, **args):
        self.frames.append([name, 0, dict(args)])

    def ret(self):
        self.frames.pop()

    def set(self, **vals):
        self.frames[-1][2].update(vals)

    def glob(self, **vals):
        self.g.update(vals)

    def drop(self, *names):
        for n in names:
            self.frames[-1][2].pop(n, None)

    def write(self, *parts):
        self.out += "".join(str(p) for p in parts)

    def stop(self, line, note=None, **vals):
        self.set(**vals)
        self._rec(line, note=note)

    def back(self, line):
        self._rec(line, r=1)

    def crash(self, line, why, **vals):
        self.set(**vals)
        self._rec(line, x=why)

    def _rec(self, line, r=0, x=None, note=None):
        self.frames[-1][1] = line
        st = {"l": line, "f": copy.deepcopy(self.frames), "g": copy.deepcopy(self.g), "o": self.out}
        if r:
            st["r"] = 1
        if x:
            st["x"] = x
        if note:
            st["n"] = note
        self.steps.append(st)

    def spec(self, code, **opts):
        d = {"code": code.strip("\n"), "steps": self.steps, "final": self.out}
        d.update(opts)
        return d
