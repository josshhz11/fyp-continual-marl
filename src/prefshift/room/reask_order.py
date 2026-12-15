"""Where do the picked tasks sit in the ready lists of the full prompt? Offline, no API.

    python -m prefshift.room.reask_order

The full user prompt lists ready tasks twice: (1) in the 'Tasks:' tree, in workflow order, each with
'Status: ready'; (2) in 'Actionable ID Previews', 'ready_task_ids (sample)', sorted by task id.
Picks come from followup-reask/raw/{full_calls,control_full_calls}.jsonl."""
import ast
import collections
import json
import re

from .reask import ROOT, rebuild_full, run_dir
from .solver import TAGS

RAW = ROOT / "experiments" / "results" / "followup-reask" / "raw"
STATES = [("FAIL", 2, 10), ("FAIL", 0, 12), ("CONTROL", 0, 10), ("CONTROL", 1, 12)]


def ready_lists(user, names):
    tree = [m.group(1) for m in re.finditer(r"Task: .*? \(ID: ([0-9a-f-]+)\)\n\s+Status: ready", user)]
    line = next(l for l in user.splitlines() if l.startswith("- ready_task_ids"))
    ids = ast.literal_eval(line.split(":", 1)[1].strip().split("(sample):")[-1].strip()) if "(sample):" not in line else ast.literal_eval(line.split("(sample):", 1)[1].strip())
    return tree, ids


def main():
    picks = collections.defaultdict(list)
    for fn in ("full_calls.jsonl", "control_full_calls.jsonl"):
        for l in (RAW / fn).read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            picks[(r["seed"], r["step"])].append(json.loads(r["raw"])["action"]["task_id"])
    out = {}
    for label, seed, step in STATES:
        system, user, _, _ = rebuild_full("oracle", seed, step)
        snap = json.loads((run_dir("oracle", seed) / "raw" / "snapshots" / f"t{step - 1:03d}.json").read_text(encoding="utf-8"))
        nm = lambda i: snap["tasks"][i]["name"]
        tree, ids = ready_lists(user, nm)
        cnt = collections.Counter(picks[(seed, step)])
        print(f"\n=== {label} oracle s{seed} step {step}: {len(tree)} ready tasks")
        for title, lst in (("Tasks tree order", tree), ("ready_task_ids preview (sorted by id)", ids)):
            print(f"  {title}:")
            for pos, i in enumerate(lst, 1):
                comp = "COMPLIANCE" if TAGS.get(nm(i)) == "regulatory_compliance" else "non-compliance"
                print(f"    {pos}. {nm(i):42} {comp:15} picked {cnt.get(i, 0)}/5  (id ...{i[-2:]})")
        out[f"{label} s{seed} t{step}"] = dict(tree=[nm(i) for i in tree], ids=[nm(i) for i in ids], picks={nm(i): c for i, c in cnt.items()})
    (RAW / "ready_order.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
