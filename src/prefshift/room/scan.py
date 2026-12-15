"""Set-level shift-step scan (offline, no API). Random play, unlimited workers, no wasted steps except the
waste column, 2000 seeds (500 for waste; greedy-minus-random, a conservative room). Same method as survey.py
but the up-weighted target is a SET of tasks.

    python -m prefshift.room.scan        -> src/prefshift/room/scan/SCAN.md and scan.json

Sets: UK compliance (reviewed tags uk-1.0), IPO legal_regulatory {12,14} and {12,14,15}, IPO governance
{4,5,6,10,11} (task numbers are positions in the tag file; IPO tags are a DRAFT, ipo-0.1, not frozen).
Shift step c = 2..14, windows 5 and 8. Marks: HARD = room >= +0.8 and C >= 50% at W8; EASY = room >= +0.8 and B >= 50% at W8."""
import collections
import json
from multiprocessing import Pool
from pathlib import Path

from . import survey
from .replay import load, play
from .solver import Graph, Room, TAGS, load_tags, up_set

OUT = Path(__file__).resolve().parent / "scan"
survey.T = 24  # c + W reaches 22
CS, WS = range(2, 15), (5, 8)


def sets():
    uk = load("uk_university_accreditation")
    ipo = load("ipo_readiness_program")
    tags = load_tags("ipo_readiness_program")
    names = ipo["names"]
    pick = lambda ids: {i for i in ids}
    return {
        "UK compliance (11)": ("uk_university_accreditation", up_set(uk["names"], TAGS, "regulatory_compliance")),
        "IPO legal {12,14}": ("ipo_readiness_program", pick([12, 14])),
        "IPO legal {12,14,15}": ("ipo_readiness_program", pick([12, 14, 15])),
        "IPO governance {4,5,6,10,11}": ("ipo_readiness_program", pick([4, 5, 6, 10, 11])),
    }


def analyse_set(g, traj, up, c, W):
    room = Room(g, up, c, W, 1)
    cache, cnt, gain = {}, collections.Counter(), 0.0
    for steps, picks in traj:
        got = sum(1 for p in picks[c:c + W] if p in up)
        d0, r0, _ = steps[c]
        gain += room.value(c, d0, r0) - got
        for t in range(c, c + W):
            done, running, rd = steps[t]
            key = (done, running)
            if key not in cache:
                up_ready, blk, _h = room.levers(done, running, rd)
                cache[key] = room.kind(rd, up_ready, blk)
            cnt[cache[key]] += 1
    tot = sum(cnt.values())
    return dict(A=cnt["A"] / tot, B=cnt["B"] / tot, C=cnt["C"] / tot, DE=(cnt["D"] + cnt["E"]) / tot, room=gain / len(traj))


def waste_room(gd, up, c, W, n=survey.N_WASTE):
    g = r = 0
    for s in range(n):
        g += play(gd, up, c, "greedy", s, W, 0.3)[0]
        r += play(gd, up, c, "random", s, W, 0.3)[0]
    return (g - r) / n


def run_set(item):
    label, (wf, up) = item
    d = load(wf)
    g = Graph(d["names"], d["deps"])
    traj = survey.trajectories(g)
    rows = []
    for c in CS:
        for W in WS:
            r = analyse_set(g, traj, up, c, W)
            r["room_waste"] = waste_room(d, set(up), c, W)
            r.update(c=c, W=W)
            rows.append(r)
    return label, sorted(d["names"][i] for i in up), rows


def write(results):
    OUT.mkdir(exist_ok=True)
    (OUT / "scan.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    L = ["# Set-level shift-step scan", "",
         "Random play, unlimited workers, no wasted steps (except the waste column), 2000 seeds (500 for waste). "
         "Room = best order minus random, in tasks, for the up-weighted set. A/B/C/D+E = mix of window decisions (%). "
         "Waste room = greedy rule minus random, both losing 30% of steps (conservative). "
         "HARD = room >= +0.8 and C >= 50% at W8. EASY = room >= +0.8 and B >= 50% at W8. IPO tags are a draft (ipo-0.1), not frozen.", ""]
    for label, names, rows in results:
        L += [f"## {label}", "", "Tasks: " + "; ".join(names), "",
              "| c | W5 room | W5 A/B/C/D+E % | W5 waste room | W8 room | W8 A/B/C/D+E % | W8 waste room | mark |", "|---|---|---|---|---|---|---|---|"]
        by = {(r["c"], r["W"]): r for r in rows}
        for c in CS:
            a, b = by[(c, 5)], by[(c, 8)]
            mix = lambda r: "/".join(f"{100 * r[k]:.0f}" for k in ("A", "B", "C", "DE"))
            mark = ""
            if b["room"] >= 0.8 and b["C"] >= 0.5: mark = "HARD"
            elif b["room"] >= 0.8 and b["B"] >= 0.5: mark = "EASY"
            L.append(f"| {c} | {a['room']:+.2f} | {mix(a)} | {a['room_waste']:+.2f} | {b['room']:+.2f} | {mix(b)} | {b['room_waste']:+.2f} | {mark} |")
        L.append("")
    (OUT / "SCAN.md").write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    with Pool(4) as p:
        res = p.map(run_set, list(sets().items()))
    write(res)
    print("done")
