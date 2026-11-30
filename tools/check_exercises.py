# -*- coding: utf-8 -*-
import json, sys, shutil, pathlib, tempfile, subprocess, importlib.util

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")


def main():
    node = shutil.which("node")
    if not node:
        sys.exit("Node.js is needed for this check (https://nodejs.org).")
    only = set(sys.argv[1:])
    out = {}
    for d in sorted(ROOT.glob("[0-9][0-9]_*")):
        if only and d.name not in only:
            continue
        spec = importlib.util.spec_from_file_location("lesson_content", d / "content.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        e = getattr(mod, "EXERCISE", None)
        if not e:
            print("%s: no EXERCISE" % d.name)
            continue
        out[d.name] = {"call": e["call"], "code": e["code"], "solution": e["solution"],
                       "tests": [[list(a), w] for a, w in e["tests"]]}
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(out, f)
    try:
        r = subprocess.run([node, str(ROOT / "tools" / "js" / "check_exercises.js"), f.name])
    finally:
        pathlib.Path(f.name).unlink()
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
