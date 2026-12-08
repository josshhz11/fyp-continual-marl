"""Token ledger for OpenAI's free daily pools. Resets 08:00 SGT = 00:00 UTC, so a
quota day is a UTC date. A request that crosses the quota is billed in full, so
callers check `fits(estimate)` BEFORE sending."""

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "experiments" / "results" / "_ledger" / "raw" / "tokens.jsonl"
DEFAULT_CAPS = {"large": 230_000, "mini": 2_300_000}  # margin under 250K / 2.5M


class BudgetExceeded(RuntimeError):
    pass


def pool(model: str) -> str:
    name = model.lower().split("/")[-1]
    return "mini" if ("mini" in name or "nano" in name) else "large"


def quota_day() -> str:
    return datetime.now(timezone.utc).date().isoformat()


class Ledger:
    def __init__(self, caps: dict | None = None, path: Path = LEDGER):
        self.caps = {**DEFAULT_CAPS, **(caps or {})}
        self.path = path
        self.run = {}  # model -> {"input","cached","output","calls"} for this process

    def used_today(self, which: str) -> int:
        if not self.path.exists():
            return 0
        total = 0
        for line in self.path.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["day"] == quota_day() and r["pool"] == which:
                total += r["input"] + r["output"]
        return total

    def fits(self, model: str, estimate: int) -> bool:
        which = pool(model)
        return self.used_today(which) + estimate <= self.caps[which]

    def require(self, model: str, estimate: int) -> None:
        if not self.fits(model, estimate):
            which = pool(model)
            raise BudgetExceeded(
                f"{which} pool: {self.used_today(which)} used + {estimate} estimated > cap {self.caps[which]}"
            )

    def add(self, model: str, inp: int, out: int, cached: int = 0, who: str = "") -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        rec = dict(day=quota_day(), pool=pool(model), model=model, input=inp, cached=cached, output=out, who=who)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        m = self.run.setdefault(model, {"input": 0, "cached": 0, "output": 0, "calls": 0})
        m["input"] += inp
        m["cached"] += cached
        m["output"] += out
        m["calls"] += 1

    def summary(self) -> dict:
        pools = {}
        for model, m in self.run.items():
            pools[pool(model)] = pools.get(pool(model), 0) + m["input"] + m["output"]
        return {"by_model": self.run, "by_pool": pools}
