"""Create independent fold/seed jobs for checkpoint, waiting and RF blending."""
import argparse
import ast
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent / "14_C3_Four_Horizons"
PAPER = ROOT.parent / "16_C3_Paper_Models"
ACCOUNTS = ("kienvo134", "kien1344", "tuankietquach", "locdovan211", "locdovan", "liem2006")
SLOTS = dict.fromkeys(ACCOUNTS, 5)


def edit(code, old, new):
    if code.count(old) != 1:
        raise ValueError(f"Expected one source anchor: {old}")
    return code.replace(old, new)


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def source(nb, ix):
    return "".join(nb["cells"][ix]["source"])


def write_cell(nb, ix, code):
    compile(code, f"cell {ix}", "exec")
    nb["cells"][ix].update(source=code.splitlines(keepends=True), outputs=[], execution_count=None)


def xgb_notebook(fold, seed, kind):
    nb = load(BASE / f"blend-{seed}" / "experiment.ipynb")
    config = source(nb, 1) + f"\nONE_FOLD = 'Fold_{fold}'\nREFINEMENT = {kind!r}\n"
    write_cell(nb, 1, config)
    engine = source(nb, 2)
    start = engine.index("            if TRACK_CURVES:\n                fitted = artifact")
    end = engine.index('            record("Val_ES", CANDIDATE', start)
    hook = (ROOT / "xgb_hook.py.txt").read_text(encoding="utf8")
    engine = engine[:start] + hook + "\n" + engine[end:]
    write_cell(nb, 2, engine)
    run = source(nb, 3)
    run = edit(run, '("macro_hours", macro_hours(y_log, pred)),',
               '("macro_hours", macro_hours(y_log, pred)),\n        ("short_hours", short_hours(y_log, pred)),')
    run = edit(run, "        if EXPERIMENT == 'gps':\n            add_gps_history(transformed)",
               "        if REFINEMENT == 'waiting':\n            add_waiting_history(transformed)")
    run = edit(run, 'quarters=["Q1", "Q2", "Q3", "Q4"],',
               'quarters=[*SELECTED_FOLD["train_quarters"], SELECTED_FOLD["eval_quarter"]],')
    run = edit(run, '            m1_cls=Module1SpeedCap,',
               '            fold_specs=[SELECTED_FOLD],\n            m1_cls=Module1SpeedCap,')
    run = edit(run, 'counts.eq(3)', 'counts.eq(1)')
    helpers = (ROOT / "features_and_blend.py").read_text(encoding="utf8")
    write_cell(nb, 3, helpers + "\nSELECTED_FOLD = next(f for f in EXPANDING_FOLDS if f['fold'] == ONE_FOLD)\n" + run)
    return nb


def rf_notebook(fold, seed, lo, hi):
    nb = load(PAPER / f"rf-f{fold}-s{seed}" / "experiment.ipynb")
    run = source(nb, -1)
    wanted = {"prepare_c3", "hash_rows"}
    code = "\n\n".join(ast.get_source_segment(run, node) for node in ast.parse(run).body
                       if getattr(node, "name", None) in wanted)
    assert all("def "+name+"(" in code for name in wanted)
    header = f"TREE_START = {lo}\nTREE_STOP = {hi}\n"
    runner = (ROOT / "rf_runner.py.txt").read_text(encoding="utf8")
    nb["cells"] = nb["cells"][:3] + [nb["cells"][-1]]
    write_cell(nb, 3, header + code + "\n\n" + runner)
    return nb


def main(owners):
    jobs = []
    loads = dict.fromkeys(owners, 0)
    specs = []
    for fold in (3, 2, 1):
        for seed in (42, 100, 999):
            for kind in ("checkpoints", "waiting"):
                specs.append((kind, fold, seed, None, None,
                             round(2400 + 1400 * fold + (360 if kind == 'waiting' else 0))))
    for fold in (3, 2, 1):
        pieces = 5 if fold == 3 else 3
        for seed in (42, 100, 999):
            ref = PAPER / "results" / f"rf-f{fold}-s{seed}" / "metrics.csv"
            with ref.open(encoding="utf-8-sig", newline="") as f:
                total = next(float(row["fit_predict_sec"]) for row in csv.DictReader(f) if row["split"] == "Eval")
            cuts = [350 * i // pieces for i in range(pieces + 1)]
            for lo, hi in zip(cuts, cuts[1:]):
                specs.append(("rf", fold, seed, lo, hi, round(total * (hi-lo) / 350 + 2400)))
    for kind, fold, seed, lo, hi, estimate in specs:
        owner = min(owners, key=loads.get)
        loads[owner] += estimate
        stem = f"{kind}-f{fold}-s{seed}"
        if kind == "rf":
            stem += f"-t{lo}"
            nb = rf_notebook(fold, seed, lo, hi)
        else:
            nb = xgb_notebook(fold, seed, kind)
        dest = ROOT / stem
        dest.mkdir(exist_ok=True)
        nb["cells"][0]["source"] = [f"# DS317 C3 ETA {stem}\n"]
        (dest / "experiment.ipynb").write_text(json.dumps(nb, ensure_ascii=False), encoding="utf8")
        slug = f"{owner}/ds317-c3-eta-refine-{stem}"
        meta = dict(id=slug, title=f"DS317 C3 ETA Refine {stem}", code_file="experiment.ipynb",
                    language="python", kernel_type="notebook", is_private=True,
                    enable_gpu=False, enable_internet=False,
                    dataset_sources=["kienvo134/dataset-noaa-rtma-2025",
                                     "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng"],
                    kernel_sources=[], competition_sources=[])
        (dest / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf8")
        jobs.append(dict(folder=stem, slug=slug, account=owner, device="cpu", kind=kind, fold=fold,
                         seed=seed, start=lo, stop=hi, status="pending", dependency=[],
                         predicted_runtime_sec=estimate, check_at=None, pushed_at=None,
                         last_api_check=None, retries=0, source_evidence=
                         "C3 Paper RF fit_predict_sec + prep" if kind == "rf" else
                         "C3 Four single-seed CPU engine, adjusted for one expanding fold"))
    (ROOT / "queue.json").write_text(json.dumps(jobs, indent=2), encoding="utf8")
    print(f"Compiled {len(jobs)} notebooks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--owners", nargs="+", choices=ACCOUNTS, default=ACCOUNTS[:2])
    main(tuple(dict.fromkeys(parser.parse_args().owners)))
