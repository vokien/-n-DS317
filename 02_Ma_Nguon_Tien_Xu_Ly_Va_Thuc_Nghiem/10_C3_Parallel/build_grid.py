"""Build the eight grid jobs after validation selects objective and metric."""
import argparse
import json

from build_parallel import M8, ROOT, base


def build_grid(objective, metric, m8):
    jobs = []
    for depth in (4, 6, 8):
        for child in (1, 10):
            seed_groups = ((42,), (100, 999)) if depth == 8 else ((42, 100, 999),)
            for seeds in seed_groups:
                name = f"grid-d{depth}-w{child}-s{seeds[0]}"
                base.build(name, [1, 2, 3, 4, 5])
                folder = ROOT / name
                path = folder / "experiment.ipynb"
                notebook = json.loads(path.read_text(encoding="utf8"))
                cfg = "".join(notebook["cells"][1]["source"])
                cfg = cfg.replace("SEEDS = [42, 100, 999]", f"SEEDS = {list(seeds)}")
                base.code_cell(notebook, 1, cfg)
                engine = "".join(notebook["cells"][2]["source"])
                pos = engine.index("        params_x: Dict[str, Any] = {")
                anchor = "        if USE_QUANTILE:"
                idx = engine.index(anchor, pos)
                engine = engine[:idx] + (
                    f'        params_x.update(max_depth={depth}, '
                    f'min_child_weight={child})\n'
                ) + engine[idx:]
                if metric != "mae_log":
                    device = "        devs = ['cuda', 'cpu'] if HAS_CUDA else ['cpu']"
                    assert engine.count(device) == 1
                    engine = engine.replace(
                        device, '        params_x["eval_metric"] = stop_metric\n'
                        '        params_x["disable_default_eval_metric"] = True\n'
                        + device, 1,
                    )
                base.code_cell(notebook, 2, engine)
                run = "".join(notebook["cells"][3]["source"])
                i = run.index("variants = (")
                j = run.index("for seed in SEEDS:", i)
                scale = "raw" if objective == "quantile_raw" else "log1p"
                variant = (name, scale, objective != "current")
                run = run[:i] + f"variants = [{variant!r}]\n\n" + run[j:]
                run = run.replace("Module8_TH2b_C10,", M8[m8] + ",")
                run = run.replace("counts.eq(9)", f"counts.eq({3 * len(seeds)})")
                scoring = f"""
def stop_metric(y, pred):
    if {scale != 'raw'}:
        y = np.expm1(y.astype(float))
        pred = np.maximum(0, np.expm1(np.clip(pred, -20, 10)))
    error = np.abs(y - pred)
    if {metric == 'pooled_hours'}:
        return float(error[(y >= 0) & (y <= 168.0001)].mean())
    edges = (0, 24.00001, 48.00002, 72.00003, 168.0001)
    masks = [
        ((y >= lo) if i == 0 else (y > lo)) & (y <= hi)
        for i, (lo, hi) in enumerate(zip(edges[:-1], edges[1:]))
    ]
    return float(np.mean([error[mask].mean() for mask in masks]))

"""
                base.code_cell(notebook, 3, scoring + run)
                path.write_text(json.dumps(notebook, ensure_ascii=False),
                                encoding="utf8")
                jobs.append({"folder": str(folder)})
    (ROOT / "queue_grid.json").write_text(
        json.dumps({"workspace": "ds317", "jobs": jobs}, indent=2),
        encoding="utf8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--objective", required=True,
                        choices=("current", "quantile_raw", "quantile_log"))
    parser.add_argument("--metric", required=True,
                        choices=("mae_log", "macro_hours", "pooled_hours"))
    parser.add_argument("--m8", required=True, choices=M8)
    args = parser.parse_args()
    build_grid(args.objective, args.metric, args.m8)
