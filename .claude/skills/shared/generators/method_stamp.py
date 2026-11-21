#!/usr/bin/env python3
"""Record which version of the method a run used (VA-195, RD-087, Head of R&D, 11 November 2026).

WHY THIS EXISTS. On 11 November 2026 Tom asked whether each new venture run uses the
method on GitHub. Only 7 of 36 run folders recorded a version, none after 2 November.
Runs also read method files that other sessions had changed and not committed, so
GitHub did not hold what they ran on. The run record standard asks for the version
mark; no step wrote it and nothing checked it.

    python3 -I method_stamp.py write <run folder> <event> [--vault <vault>]
    python3 -I method_stamp.py check <run folder> [--vault <vault>]

write  appends one line to <run folder>/method-stamp.jsonl and prints the gate-block line:
         method: <commit> · on GitHub: yes|no · uncommitted method files: N
       <event> is "open" at run open, or the challenge or gate being closed ("C3", "PDR").
check  exits 0 when the stamp is complete, 1 otherwise. Clauses:
  M1  the run folder has a method-stamp.jsonl with at least one line
  M2  the first line's event is "open"
  M3  every line names a commit of 7 or more hex characters
  M4  every commit named is known to the vault's version history
  M5  every uncommitted method file is listed with a 64-character fingerprint
  M6  every line states on_github as true or false
It refuses a missing or broken record. It does not refuse a run that used uncommitted
or unpushed method: that is reported, so a reader can tell, and the run goes on.

Not tested by this script: whether the run read only the files it says it read.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

STAMP = "method-stamp.jsonl"
METHOD_PATHS = [
    ".claude/skills",
    "04-Projects/TMTH_Venture_Studio/Forge/WS1",
    "04-Projects/Family_High_Performance/context/va-design-discipline.md",
]
SKIP = re.compile(r"\.pdf$|\.bak|\.proposed$|__pycache__|\.pyc$|\.DS_Store$|/runs/")
HEX = re.compile(r"^[0-9a-f]{7,40}$")
FP = re.compile(r"^[0-9a-f]{64}$")


def git(vault, *args):
    r = subprocess.run(["git", "-C", vault, *args], capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def default_vault():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.abspath(os.path.join(here, "..", "..", "..", ".."))


def fingerprint(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def uncommitted(vault):
    _, out = git(vault, "status", "--porcelain", "--untracked-files=all", "--", *METHOD_PATHS)
    files = []
    for line in out.splitlines():
        path = line[3:].strip().strip('"')
        if " -> " in path:
            path = path.split(" -> ")[1]
        if SKIP.search(path):
            continue
        full = os.path.join(vault, path)
        files.append({"path": path, "sha256": fingerprint(full) if os.path.isfile(full) else "deleted"})
    return files


def line_for(entry):
    return (f"method: {entry['commit'][:8]} · on GitHub: {'yes' if entry['on_github'] else 'no'} · "
            f"uncommitted method files: {len(entry['uncommitted'])}")


def write(run, event, vault):
    rc, commit = git(vault, "rev-parse", "HEAD")
    if rc:
        print("cannot read the vault's version")
        return 1
    git(vault, "fetch", "-q", "mine")
    on = git(vault, "merge-base", "--is-ancestor", commit, "mine/main")[0] == 0
    entry = {
        "date": datetime.datetime.now().isoformat(timespec="seconds"),
        "event": event,
        "commit": commit,
        "on_github": on,
        "uncommitted": uncommitted(vault),
    }
    os.makedirs(run, exist_ok=True)
    with open(os.path.join(run, STAMP), "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    print(line_for(entry))
    return 0


def check(run, vault):
    path = os.path.join(run, STAMP)
    fails = []
    entries = []
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            for n, raw in enumerate(fh, 1):
                if raw.strip():
                    try:
                        entries.append((n, json.loads(raw)))
                    except ValueError:
                        fails.append(f"M3 line {n}: not readable")
    if not entries:
        print(f"REFUSED M1: no {STAMP} in {run}")
        return 1
    if entries[0][1].get("event") != "open":
        fails.append("M2: the first stamp is not the run's open")
    for n, e in entries:
        c = str(e.get("commit", ""))
        if not HEX.match(c):
            fails.append(f"M3 line {n}: no commit")
        elif git(vault, "cat-file", "-e", c + "^{commit}")[0]:
            fails.append(f"M4 line {n}: commit {c[:8]} is not in the version history")
        for f in e.get("uncommitted", []) or []:
            if not FP.match(str(f.get("sha256", ""))) and f.get("sha256") != "deleted":
                fails.append(f"M5 line {n}: {f.get('path')} has no fingerprint")
        if not isinstance(e.get("on_github"), bool):
            fails.append(f"M6 line {n}: on_github not stated")
    for f in fails:
        print("REFUSED", f)
    if fails:
        return 1
    print(line_for(entries[-1][1]), f"· stamps: {len(entries)}")
    return 0


def main(argv):
    vault = default_vault()
    if "--vault" in argv:
        i = argv.index("--vault")
        vault = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) >= 3 and argv[0] == "write":
        return write(argv[1], argv[2], vault)
    if len(argv) >= 2 and argv[0] == "check":
        return check(argv[1], vault)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
