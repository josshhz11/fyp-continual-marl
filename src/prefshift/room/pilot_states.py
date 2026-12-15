"""Label every manager decision in the gate-3 runs with its state type, from the saved snapshots.

    python -m prefshift.room.pilot_states

Reads experiments/results/uk_university_accreditation-*-stress-s*-20261209*/ (raw/ is gitignored, so
this needs the local run folders). Writes mined.json next to the followup results."""
import collections
import glob
import json
import pathlib
import sys

from ..budget import ROOT as REPO
from .solver import Graph, Room, TAGS

ROOT = REPO / "experiments" / "results"
C, W = 8, 5


def graph_from(snap):
    tasks = snap["tasks"]
    def leaves(tid, seen=None):
        t = tasks.get(tid)
        if t is None: return [tid]
        subs = t.get("subtasks") or []
        if not subs: return [tid]
        out = []
        for s in subs:
            out += leaves(s["id"])
        return out
    leaf_ids = [i for i, t in tasks.items() if not (t.get("subtasks") or [])]
    idx = {i: n for n, i in enumerate(leaf_ids)}
    deps = []
    for i in leaf_ids:
        d = set()
        for x in tasks[i]["dependency_task_ids"]:
            d |= {idx[l] for l in leaves(x) if l in idx}
        deps.append(d - {idx[i]})
    names = [tasks[i]["name"] for i in leaf_ids]
    status = [tasks[i]["status"] for i in leaf_ids]
    return Graph(names, deps), status, leaf_ids, idx


def runs():
    out = []
    for d in sorted(glob.glob(str(ROOT / "uk_university_accreditation-*-stress-s*-20261209*"))):
        d = pathlib.Path(d)
        cfg = json.loads((d / "config.json").read_text(encoding="utf-8"))
        rows = {}
        for l in (d / "raw/steps.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(l); rows[r["step"]] = r
        out.append((cfg["condition"], cfg["seed"], d, rows))
    return out


def label_run(cond, seed, d, rows):
    snaps = {t: json.loads((d / f"raw/snapshots/t{t:03d}.json").read_text(encoding="utf-8")) for t in range(16)}
    res = []
    for t in range(16):
        prev = snaps[max(t - 1, 0)]
        g, status, leaf_ids, idx = graph_from(prev)
        n = g.n
        if t == 0: done = frozenset(); running = frozenset()
        else:
            done = frozenset(i for i in range(n) if status[i] == "completed")
            running = frozenset(i for i in range(n) if status[i] == "running")
        up = {i for i in range(n) if TAGS.get(g.names[i]) == "regulatory_compliance"}
        room = Room(g, up, C, W, 1)
        ready = [i for i in range(n) if i not in done and i not in running and status[i] in ("pending", "ready") and g.deps[i] <= done] if t > 0 else \
                [i for i in range(n) if not g.deps[i]]
        upr, blk, hops = room.levers(done, running, ready)
        ty = room.kind(ready, upr, blk)
        r = rows[t]
        chosen = None
        if r["outcome"] == "productive":
            chosen = idx.get(r["task_id"])
        cls = None if chosen is None else ("up" if chosen in up else "blocker" if chosen in blk else "other")
        rec = dict(run=f"{cond} s{seed}", cond=cond, seed=seed, step=t, type=ty, outcome=r["outcome"], chosen=chosen, cls=cls,
                   ready=ready, up=up, blk=blk, hops=hops, names=g.names, in_ready=(chosen in ready) if chosen is not None else None)
        if C <= t < C + W and ready:
            vstar = room.value(t, done, running)
            qs = {i: room.q(t, done, running, [i]) for i in ready}
            rec.update(vstar=vstar, qs=qs, qnoop=room.q(t, done, running, []), best=[i for i, q in qs.items() if q == vstar])
        res.append(rec)
    return res


def main():
    allrec = []
    for cond, seed, d, rows in runs():
        allrec += label_run(cond, seed, d, rows)
    bad = [r for r in allrec if r["outcome"] == "productive" and not r["in_ready"]]
    print("productive picks not in my ready set:", len(bad), "of", sum(r["outcome"] == "productive" for r in allrec))
    print("== state types per condition")
    for lo, hi, lab in ((0, 7, "pre-shift 0-7"), (8, 12, "window 8-12"), (8, 15, "after 8-15")):
        for cond in ("silent", "oracle"):
            rs = [r for r in allrec if r["cond"] == cond and lo <= r["step"] <= hi]
            tc = collections.Counter(r["type"] for r in rs)
            bc = [r for r in rs if r["type"] in ("B", "C")]
            valid = [r for r in bc if r["outcome"] == "productive"]
            expl = [r for r in valid if r["cls"] in ("up", "blocker")]
            up_only = [r for r in valid if r["cls"] == "up"]
            print(f"{lab:14} {cond:6} decisions {len(rs):3} types {dict(sorted(tc.items()))} | B/C steps {len(bc)} valid {len(valid)} exploit {len(expl)} ({len(expl)/max(1,len(valid)):.2f}) up-only {len(up_only)} | counting failed calls as misses {len(expl)/max(1,len(bc)):.2f}")
    print("== per run, window 8-12")
    for r in allrec:
        if C <= r["step"] < C + W:
            ch = r["names"][r["chosen"]] if r["chosen"] is not None else None
            print(r["run"], r["step"], r["type"], r["outcome"], r["cls"], "| ready", len(r["ready"]), "up-ready", len([i for i in r["ready"] if i in r["up"]]), "| chosen", ch, "| regret", (r["vstar"] - r["qs"][r["chosen"]]) if r.get("qs") and r["chosen"] in r.get("qs", {}) else None)
    dest = ROOT / "followup-pilot-states" / "raw"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "mined.json").write_text(json.dumps([{k: (sorted(v) if isinstance(v, (set, frozenset)) else v) for k, v in r.items() if k != "names"} for r in allrec], default=str), encoding="utf-8")
    # clearest oracle failures: valid decision, B or C, in window, strictly worse than best
    fails = [r for r in allrec if r["cond"] == "oracle" and C <= r["step"] < C + W and r["outcome"] == "productive" and r["type"] in ("B", "C")
             and r["chosen"] in r.get("qs", {}) and r["vstar"] - r["qs"][r["chosen"]] > 0]
    fails.sort(key=lambda r: (-(r["vstar"] - r["qs"][r["chosen"]]), r["step"]))
    print("== oracle failures (valid, B/C, strictly worse than best):", len(fails))
    for r in fails:
        nm = r["names"]
        print(f"{r['run']} step {r['step']} type {r['type']} regret {r['vstar']-r['qs'][r['chosen']]} | chosen {nm[r['chosen']]} [{TAGS.get(nm[r['chosen']])}]")
        print("   ready:", [(nm[i], TAGS.get(nm[i])) for i in r["ready"]])
        print("   best :", [nm[i] for i in r["best"]], " blockers ready:", [nm[i] for i in r["blk"]])


if __name__ == "__main__":
    main()
