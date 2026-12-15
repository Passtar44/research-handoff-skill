"""Offline demo: python3 -I -B research_checkpoint/__init__.py"""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean


def report():
    root = Path(__file__).resolve().parent / "fixture"
    state = (root / "研究状态.md").read_text(encoding="utf-8")
    paper = (root / "paper.md").read_text(encoding="utf-8")
    grouped = defaultdict(list)
    with (root / "data.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            grouped[row["group"]].append(int(row["absolute_error_lx"]))
    group_means = list(map(mean, grouped.values()))
    expected = mean(group_means)
    pooled = mean(x for group in grouped.values() for x in group)
    if "只复算表 1" not in state or "整体 MAE 为 9.67 lx" not in paper:
        raise ValueError("The bundled synthetic checkpoint no longer matches the demo.")
    return dict(synthetic=True, group_means_lx=group_means,
                pooled_lx=f"{pooled:.2f}", group_equal_lx=f"{expected:.2f}",
                location="§3, sentence 1", original="9.67 lx",
                proposed=f"{expected:.2f} lx", state="awaiting_author_review")


def demo():
    print(json.dumps(report(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 1:
        raise SystemExit("Synthetic demo only; no arguments accepted.")
    demo()
else:
    from hmz.flows import AgentCollection, EnvCollection, FlowContext, FlowParams, flow

    class Agents(AgentCollection):
        pass

    class Envs(EnvCollection):
        pass

    @flow(agents=Agents, envs=Envs, params=FlowParams)
    async def research_checkpoint(
        task: str, *, agents: Agents, envs: Envs, params: FlowParams, ctx: FlowContext
    ) -> None:
        """Print a fixed synthetic checkpoint; read only the three bundled synthetic fixture files."""
        if task != "demo":
            raise ValueError("Only the literal task demo is supported")
        demo()
