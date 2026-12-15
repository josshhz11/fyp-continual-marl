"""Decision-state tables for the follow-up analysis (offline).

    python -m prefshift.room.report <mode> [N]     modes: states, window, sweep, k2, k3

Writes JSON to experiments/results/followup-<mode>/raw/ (gitignored) and prints a short summary."""

import json
import sys

from ..budget import ROOT
from .solver import analyse, cases


def main():
    mode = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    res = {}
    for name, (g, up, c) in cases().items():
        if mode == "states":
            res[name] = analyse(g, up, c, 5, 1, n)
        elif mode == "window":
            res[name] = {w: analyse(g, up, c, w, 1, n) for w in (3, 5, 8)}
        elif mode == "sweep":
            res[name] = {cc: analyse(g, up, cc, 5, 1, n) for cc in (1, 2, 3, 4, 6, 8, 10, 12)}
        elif mode in ("k2", "k3"):
            res[name] = {cc: analyse(g, up, cc, 5, int(mode[1]), n) for cc in (2, 3, 4, 5, 8)}
        else:
            raise SystemExit(f"unknown mode {mode}")
        print(name, "done", flush=True)
    out = ROOT / "experiments" / "results" / f"followup-{mode}" / "raw"
    out.mkdir(parents=True, exist_ok=True)
    (out / "rooms.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("saved", out / "rooms.json")


if __name__ == "__main__":
    main()
