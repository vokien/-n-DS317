"""Build CPU exporters using the established C3 and Random Forest notebooks."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "17_C3_ETA_Refinement"
sys.path.insert(0, str(SOURCE))
import build as base

ACCOUNTS = (*base.ACCOUNTS, "trnhnglnh")
SPLITS = ("Fit", "Val_ES", "Val_Cal", "Eval")
XGB_EXPORT = '''
                for split, frame, matrix in (
                    ("Fit", df_fit_4, x_fit),
                    ("Val_ES", df_val_clean_4, x_val_clean),
                    ("Val_Cal", df_val_cal_4, x_val_cal),
                    ("Eval", df_ev_4, x_eval),
                ):
                    target = frame["Target_Hours"].to_numpy(dtype=np.float64)
                    order_rows, identity = alignment_hash(frame, target)
                    if GROUPS == [1]:
                        output = m5.inverse_transform_y(fitted.predict(
                            matrix, iteration_range=(0, best["mae_log"]+1)
                        ))[:, None]
                    else:
                        parts = cal_pred if split == "Val_Cal" else (
                            ev_pred if split == "Eval" else predictions(matrix)
                        )
                        bins = np.digitize(parts[:,0], ETA_EDGES, right=True)
                        mixed = np.einsum("ij,ij->i", parts, weights[bins])
                        output = np.column_stack((parts[:,0], parts[:,2], mixed))
                    np.savez_compressed(f"/kaggle/working/{split}.npz",
                        prediction=output[order_rows], target=target[order_rows], identity=identity)
'''
RF_RUN = '''
from sklearn.ensemble import RandomForestRegressor

frames, matrices, (y_fit, _), _ = prepare_c3()
median = matrices[0].median().fillna(0)
rng = np.random.RandomState(BENCH_SEED)
rng.randint(np.iinfo(np.int32).max, size=TREE_START)
params = dict(BEST_PARAMS["RandomForest"])
assert params.pop("n_estimators") == 350
model = RandomForestRegressor(**params, n_estimators=TREE_STOP-TREE_START,
                              random_state=rng, n_jobs=-1, verbose=2)
model.fit(matrices[0].fillna(median), y_fit)
for split, frame, matrix in zip(("Fit", "Val_ES", "Val_Cal", "Eval"), frames, matrices):
    target = frame["Target_Hours"].to_numpy(dtype=np.float64)
    order_rows, identity = alignment_hash(frame, target)
    raw = model.predict(matrix.fillna(median))
    np.savez_compressed(f"/kaggle/working/{split}.npz",
        prediction=raw[order_rows], identity=identity,
        tree_start=TREE_START, tree_stop=TREE_STOP)
'''


def notebook(job):
    fold, seed = job["fold"], job["seed"]
    if job["kind"] == "rf":
        nb = base.rf_notebook(fold, seed, job["start"], job["stop"])
        source = base.source(nb, 3)
        cutoff = source.index("(_, _, cal, evaluation)")
        base.write_cell(nb, 3, source[:cutoff] + RF_RUN)
        return nb

    nb = base.xgb_notebook(fold, seed, "checkpoints")
    if job["kind"] == "g1":
        base.write_cell(nb, 1, base.source(nb, 1) + "\nGROUPS = [1]\n")
    engine = base.source(nb, 2)
    anchor = "                for name, pred in candidates:"
    base.write_cell(nb, 2, base.edit(engine, anchor, XGB_EXPORT + anchor))
    return nb


def build_jobs():
    specs = [dict(j) for j in base.load(SOURCE / "queue.json") if j["kind"] == "rf"]
    for fold in (3, 2, 1):
        for seed in (42, 100, 999):
            for kind in ("full", "g1"):
                specs.append(dict(kind=kind, fold=fold, seed=seed, start=None, stop=None,
                                  predicted_runtime_sec=2400+1400*fold))
    jobs = []
    workload = dict.fromkeys(ACCOUNTS, 0)
    for spec in sorted(specs, key=lambda j: -j["predicted_runtime_sec"]):
        kind, fold, seed = spec["kind"], spec["fold"], spec["seed"]
        owner = min(ACCOUNTS, key=workload.get)
        workload[owner] += spec["predicted_runtime_sec"]
        stem = f"{kind}-f{fold}-s{seed}"
        if kind == "rf":
            stem += f"-t{spec['start']}"
        slug = f"{owner}/ds317-c3-ols-fit-{stem}"
        folder = ROOT / stem
        folder.mkdir(exist_ok=True)
        nb = notebook(spec)
        nb["cells"][0]["source"] = [
            f"# DS317 OLS Fit · {stem}\n",
            "Xuất dự báo theo dòng cho Fit, Val_ES, Val_Cal và Eval.\n",
        ]
        (folder / "experiment.ipynb").write_text(json.dumps(nb, ensure_ascii=False), encoding="utf8")
        meta = base.load(SOURCE / f"checkpoints-f{fold}-s{seed}" / "kernel-metadata.json")
        meta.update(id=slug, title=f"DS317 C3 OLS Fit {stem}")
        (folder / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf8")
        job = {k: spec[k] for k in ("kind","fold","seed","start","stop","predicted_runtime_sec")}
        job.update(folder=stem, slug=slug, account=owner, device="cpu", status="pending", dependency=[])
        jobs.append(job)
    (ROOT / "queue.json").write_text(json.dumps(jobs, indent=2), encoding="utf8")
    for owner in ACCOUNTS:
        print(owner, sum(j["account"] == owner for j in jobs))
    return jobs


if __name__ == "__main__":
    build_jobs()
