"""Tag-free structure survey of all 20 MA-Gym workflows. Offline: no engine, no LLM, no API.

    python -m prefshift.room.survey run  [workflow ...]    -> src/prefshift/room/survey/<workflow>.json
    python -m prefshift.room.survey table                  -> src/prefshift/room/survey/SURVEY.md

What it measures (STRUCTURE, not preference): random play, unlimited workers, one assignment per step,
no wasted steps, no tags. Every task in turn is treated as the hypothetical up-weighted target (a set of
one). For each target, shift step c in {4, 8, 12} (the gate-1 settings) and window W in {5, 8}:
  - 2000 random-play trajectories (seeds 0..1999), uniform among ready tasks, same step order as the
    pinned engine (a task assigned at t completes at t+1, its dependents are ready at t+2);
  - every decision at t = c .. c+W-1 is typed A-E (solver.Room.kind);
  - room = exact best number of target assignments in the window from the state at c (memoised search)
    minus what random play achieved, averaged over seeds. A single target can add at most 1.
  - waste variant: both the greedy rule (target, then its prerequisites) and random play lose 30% of
    steps (same wasted-step stream per seed); room_waste = greedy - random. Greedy is a lower bound
    on the true best, so this is a conservative room, and 500 seeds (not 2000) to keep the run short.
A: exactly one ready task. B: >=2 ready and the target is ready. C: >=2 ready, target not ready,
>=1 ready prerequisite of it. D: >=2 ready, no lever. E: nothing ready."""
import collections
import json
import random
import sys
from multiprocessing import Pool
from pathlib import Path

from .replay import SCENARIOS, load, play
from .solver import Graph, Room

OUT = Path(__file__).resolve().parent / "survey"
N_SEEDS, N_WASTE, T = 2000, 500, 20
SHIFTS, WINDOWS = (4, 8, 12), (5, 8)
MAX_STEPS = 16  # benchmark run length used in gate 3


def trajectories(g, n=N_SEEDS):
    """Random play from step 0. Per seed: [(done, running, ready)] for t < T and the picks."""
    out = []
    for s in range(n):
        rng = random.Random(s)
        done, running, steps, picks = frozenset(), frozenset(), [], []
        for t in range(T):
            ready = tuple(i for i in range(g.n) if i not in done and i not in running and g.deps[i] <= done)
            steps.append((done, running, ready))
            p = rng.choice(ready) if ready else None
            picks.append(p)
            done, running = done | running, frozenset([p] if p is not None else [])
        out.append((steps, picks))
    return out


def structure(g, traj, workers):
    depth = [0] * g.n
    for i in range(g.n):  # tasks are not topologically ordered by index; relax
        pass
    memo = {}
    def d(i):
        if i not in memo:
            memo[i] = 1 + max((d(p) for p in g.deps[i]), default=0)
        return memo[i]
    longest = max(d(i) for i in range(g.n))
    edges = sum(len(x) for x in g.deps)
    sizes = [len(steps[t][2]) for steps, _ in traj for t in range(MAX_STEPS)]
    over = sum(1 for x in sizes if x > workers) / len(sizes)
    running = [len(steps[t][1]) for steps, _ in traj for t in range(MAX_STEPS)]
    return dict(tasks=g.n, edges=edges, longest_chain=longest, mean_out_degree=edges / g.n,
                max_out_degree=max(len(k) for k in g.kids), roots=sum(1 for x in g.deps if not x),
                ready_mean=sum(sizes) / len(sizes), ready_max=max(sizes), workers=workers,
                ready_gt_workers=over, max_running=max(running))


def analyse_target(g, traj, u, c, W):
    room = Room(g, {u}, c, W, 1)
    cache = {}
    cnt = collections.Counter()
    gain = 0.0
    bins = collections.defaultdict(lambda: dict(n=0, room=0.0, dec=0, C=0))
    for steps, picks in traj:
        got = 1 if u in picks[c:c + W] else 0
        d0, r0, rd0 = steps[c]
        best = room.value(c, d0, r0)
        gain += best - got
        hop_bin, ncd, nC = None, 0, 0
        for t in range(c, c + W):
            done, running, rd = steps[t]
            key = (done, running)
            if key not in cache:
                up_ready, blk, hops = room.levers(done, running, rd)
                cache[key] = (room.kind(rd, up_ready, blk), 0 if up_ready else hops)
            ty, hp = cache[key]
            cnt[ty] += 1
            if t == c:
                hop_bin = "none" if hp is None else "0" if hp == 0 else "1" if hp == 1 else "2" if hp == 2 else "3+"
            if ty == "C": nC += 1
        b = bins[hop_bin]
        b["n"] += 1; b["room"] += best - got; b["dec"] += W; b["C"] += nC
    tot = sum(cnt.values())
    return dict(A=cnt["A"] / tot, B=cnt["B"] / tot, C=cnt["C"] / tot, DE=(cnt["D"] + cnt["E"]) / tot,
                room=gain / len(traj),
                hops={k: dict(share=v["n"] / len(traj), room=v["room"] / v["n"], C=v["C"] / v["dec"]) for k, v in bins.items()})


def waste_room(g, u, c, W, waste=0.3, n=N_WASTE):
    gd = {"names": g.names, "deps": g.deps}
    tot_g = tot_r = 0
    for s in range(n):
        tot_g += play(gd, {u}, c, "greedy", s, W, waste)[0]
        tot_r += play(gd, {u}, c, "random", s, W, waste)[0]
    return (tot_g - tot_r) / n


def run_workflow(name):
    data = load(name)
    g = Graph(data["names"], data["deps"])
    spec = SCENARIOS[name]
    workers = sum(1 for _, ch in spec.create_team_timeline().items() for a, p, r in ch if a == "add")
    traj = trajectories(g)
    res = dict(workflow=name, structure=structure(g, traj, workers), targets=[])
    for u in range(g.n):
        t = dict(id=u, name=g.names[u], n_prereq=len(g.anc[u]), n_dependents=len(g.kids[u]), settings={})
        for c in SHIFTS:
            for W in WINDOWS:
                r = analyse_target(g, traj, u, c, W)
                r["room_waste"] = waste_room(g, u, c, W)
                t["settings"][f"c{c}_W{W}"] = r
        res["targets"].append(t)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return name


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "run":
        names = sys.argv[2:] or list(SCENARIOS)
        with Pool(min(len(names), 14)) as p:
            for n in p.imap_unordered(run_workflow, names):
                print("done", n, flush=True)
    elif mode == "table":
        from .survey_table import write_table
        write_table()
