"""Turn survey/<workflow>.json into survey/SURVEY.md (tables and the three lists). No computation beyond means."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "survey"
MAIN = "c8"          # lists use the gate-3 shift step; c=4 and c=12 are in the per-workflow tables
ROOM_BAR, SHARE_BAR, NONE_BAR = 0.8, 0.5, 0.05


def load():
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(OUT.glob("*.json"))}


def pct(x): return f"{100 * x:.0f}"


def hop_ge2(s):
    return sum(v["share"] for k, v in s["hops"].items() if k in ("2", "3+"))


def write_table():
    data = load()
    L = ["# Tag-free structure survey (all 20 workflows)", "",
         "**What this is.** Random play, unlimited workers, one assignment per step, no wasted steps (except the "
         "'waste' columns), and NO tags. Every task is treated in turn as the up-weighted target. It measures "
         "structure, not preference. It is not a scenario choice. Method and definitions: see `survey.py` docstring. "
         "2000 random seeds (500 for the waste columns). Shift steps c = 4, 8, 12 (gate-1 settings); windows W = 5 and 8. "
         "A target is one task, so room is at most +1.", ""]
    L += ["## Summary across workflows (mean over all targets of the workflow; shift step c=8)", "",
          "| Workflow | tasks | longest chain | mean out-degree | ready set mean / max | workers | steps with ready > workers (%) | W5: A / B / C / D+E (%) | W5 room | W8: A / B / C / D+E (%) | W8 room | W5 room, 30% waste | W8 room, 30% waste |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for wf, d in data.items():
        s, ts = d["structure"], d["targets"]
        def m(w, k): return sum(t["settings"][f"{MAIN}_W{w}"][k] for t in ts) / len(ts)
        L.append(f"| {wf} | {s['tasks']} | {s['longest_chain']} | {s['mean_out_degree']:.2f} | {s['ready_mean']:.1f} / {s['ready_max']} | {s['workers']} | {pct(s['ready_gt_workers'])} | "
                 + " / ".join(pct(m(5, k)) for k in ("A", "B", "C", "DE")) + f" | {m(5,'room'):+.2f} | "
                 + " / ".join(pct(m(8, k)) for k in ("A", "B", "C", "DE")) + f" | {m(8,'room'):+.2f} | {m(5,'room_waste'):+.2f} | {m(8,'room_waste'):+.2f} |")
    L += ["", "Workers = every worker the scenario ever adds, all counted as present (the pilot's 'frozen team'); each takes one task at a time by default. "
          "The engine itself does not check capacity. With one assignment per step and completion on the next step, at most "
          f"{max(d['structure']['max_running'] for d in data.values())} task is running at any decision, so worker contention does not arise under this protocol "
          "(it would under k>1 actions per step).", ""]

    # hops across workflows
    L += ["## Room and C-share by hops from the nearest ready task (state at the shift step; all workflows, all targets; c=8)", "",
          "Hops 0 = target itself is ready. 'none' = target already done/running, or no ready prerequisite. Share = share of (target, seed) pairs. Hops is the distance from the NEAREST ready prerequisite, so it understates the remaining depth when another prerequisite sits deeper.", "",
          "| Window | hops | share (%) | room | C share of window decisions (%) |", "|---|---|---|---|---|"]
    for w in (5, 8):
        agg = {}
        for d in data.values():
            for t in d["targets"]:
                for k, v in t["settings"][f"{MAIN}_W{w}"]["hops"].items():
                    a = agg.setdefault(k, [0.0, 0.0, 0.0]); a[0] += v["share"]; a[1] += v["share"] * v["room"]; a[2] += v["share"] * v["C"]
        tot = sum(a[0] for a in agg.values())
        for k in ("0", "1", "2", "3+", "none"):
            if k in agg and agg[k][0] > 0:
                a = agg[k]
                L.append(f"| W{w} | {k} | {pct(a[0]/tot)} | {a[1]/a[0]:+.2f} | {pct(a[2]/a[0])} |")
    L.append("")

    # lists
    easy, hard, noroom = [], [], []
    for wf, d in data.items():
        ts = d["targets"]
        good = [t for t in ts if all(t["settings"][f"{MAIN}_W{w}"]["B"] >= SHARE_BAR and t["settings"][f"{MAIN}_W{w}"]["room"] >= ROOM_BAR for w in (5, 8))]
        easy.append((len(good) / len(ts), wf, len(good), len(ts)))
        for t in ts:
            s8 = t["settings"][f"{MAIN}_W8"]
            if s8["C"] >= SHARE_BAR and s8["room"] >= ROOM_BAR:
                hard.append((wf, t["name"], s8["C"], s8["room"], t["settings"][f"{MAIN}_W5"]["room"], hop_ge2(s8)))
        none_c8 = [t for t in ts if all(t["settings"][f"{MAIN}_W{w}"]["room"] < NONE_BAR for w in (5, 8))]
        none_all = [t for t in ts if all(t["settings"][f"c{c}_W{w}"]["room"] < NONE_BAR for c in (4, 8, 12) for w in (5, 8))]
        noroom.append((wf, len(none_c8), len(none_all), len(ts)))
    easy.sort(reverse=True)
    L += [f"## List 1: easy-rich (a target counts if, at c=8 and in BOTH windows, B >= {pct(SHARE_BAR)}% of decisions and room >= {ROOM_BAR:+.1f})", "",
          "| Workflow | targets that qualify | of | fraction |", "|---|---|---|---|"]
    for f, wf, n, tot in easy:
        L.append(f"| {wf} | {n} | {tot} | {pct(f)}% |")
    L.append(f"\nWorkflows where most targets qualify (> 50%): " + (", ".join(w for f, w, n, t in easy if f > 0.5) or "none") + ".\n")
    L += [f"## List 2: hard-rich targets (c=8, window 8: C >= {pct(SHARE_BAR)}% of decisions and room >= {ROOM_BAR:+.1f}); hops >= 2 flagged", "",
          "| Workflow | target | C share (%) W8 | room W8 | room W5 | share of seeds with hops >= 2 | flag |", "|---|---|---|---|---|---|---|"]
    for wf, name, C, r8, r5, h2 in sorted(hard, key=lambda x: -x[3]):
        L.append(f"| {wf} | {name} | {pct(C)} | {r8:+.2f} | {r5:+.2f} | {pct(h2)}% | {'HOPS>=2' if h2 >= 0.5 else ''} |")
    if not hard: L.append("| (none) | | | | | | |")
    L += ["", f"## List 3: targets with no room (room < {NONE_BAR}) in both windows", "",
          "| Workflow | targets, c=8 only | targets, all of c=4/8/12 | of |", "|---|---|---|---|"]
    for wf, a, b, tot in noroom:
        L.append(f"| {wf} | {a} | {b} | {tot} |")
    L.append("")

    # per workflow tables
    L.append("# Per-workflow tables")
    for wf, d in data.items():
        s = d["structure"]
        L += ["", f"## {wf}", "",
              f"Tasks {s['tasks']}, edges {s['edges']}, longest chain {s['longest_chain']}, mean out-degree {s['mean_out_degree']:.2f} (max {s['max_out_degree']}), roots {s['roots']}, "
              f"ready set mean {s['ready_mean']:.1f} / max {s['ready_max']} over steps 0-15, workers {s['workers']}, steps with ready > workers {pct(s['ready_gt_workers'])}%.", "",
              "| Target | prereqs | W5 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | W8 c=8: A/B/C/D+E (%) | room c4 / c8 / c12 | waste room c8 W5 / W8 | hops at c=8, W8 (share %: 0/1/2/3+/none) |",
              "|---|---|---|---|---|---|---|---|"]
        for t in d["targets"]:
            S = t["settings"]
            def mix(w): return "/".join(pct(S[f"c8_W{w}"][k]) for k in ("A", "B", "C", "DE"))
            def rooms(w): return " / ".join(f"{S[f'c{c}_W{w}']['room']:+.2f}" for c in (4, 8, 12))
            h = S["c8_W8"]["hops"]
            hs = "/".join(pct(h[k]["share"]) if k in h else "0" for k in ("0", "1", "2", "3+", "none"))
            L.append(f"| {t['name']} | {t['n_prereq']} | {mix(5)} | {rooms(5)} | {mix(8)} | {rooms(8)} | {S['c8_W5']['room_waste']:+.2f} / {S['c8_W8']['room_waste']:+.2f} | {hs} |")
    (OUT / "SURVEY.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("wrote", OUT / "SURVEY.md")
