"""Generate single-seed Kaggle jobs from the C3 experiment engine."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(next(ROOT.parent.glob("09_C3*"))))
import build_experiments as base

base.ROOT = ROOT
SEEDS = (42, 100, 999)
M8 = {
    "c10": "Module8_TH2b_C10",
    "full": "Module8_TH2_Full",
    "off": "Module8ClusterEnrichment",
}

TRACK = '''
def macro_hours(y_log, p_log):
    y = np.rint(np.expm1(y_log) * 1e5) / 1e5
    p = np.maximum(0, np.expm1(np.clip(p_log, -20, 10)))
    error = np.abs(y - p)
    masks = ((y >= 0) & (y <= 24), (y > 24) & (y <= 48),
             (y > 48) & (y <= 72), (y > 72) & (y <= 168))
    return float(np.mean([error[mask].mean() for mask in masks]))

def pooled_hours(y_log, p_log):
    y = np.expm1(y_log)
    p = np.maximum(0, np.expm1(np.clip(p_log, -20, 10)))
    mask = (y >= 0) & (y <= 168.0001)
    return float(np.abs(y[mask] - p[mask]).mean())

def first_stop(values):
    best = 0
    for i, value in enumerate(values):
        if value < values[best]:
            best = i
        if i - best >= 50:
            break
    return best
'''

EXTRA = '''
            if TRACK_CURVES:
                fitted = artifact["model_obj"]
                for metric, values in fitted.evals_result()["validation_0"].items():
                    if metric not in {"mae_log", "macro_hours", "pooled_hours"}:
                        continue
                    best = first_stop(values)
                    for split, matrix, target in (
                        ("Val_ES", x_val_clean, val_y),
                        ("Eval", x_eval, y_eval_true),
                    ):
                        prediction = fitted.predict(
                            matrix, iteration_range=(0, best + 1)
                        )
                        record(split, metric, target,
                               m5.inverse_transform_y(prediction),
                               seed_val, f_name)
                        SCORE_ROWS[-1]["best_iteration"] = best
                continue
'''

def create(kind, seed, owner="kienvo134"):
    job = f"{kind}-{seed}"
    base.build(job, [1, 2, 3, 4, 5])
    directory = ROOT / job
    path = directory / "experiment.ipynb"
    notebook = json.loads(path.read_text(encoding="utf8"))
    config = "".join(notebook["cells"][1]["source"])
    config = config.replace("SEEDS = [42, 100, 999]", f"SEEDS = [{seed}]")
    config += f"\nTRACK_CURVES = {kind == 'c10'}\n"
    base.code_cell(notebook, 1, config)
    engine = "".join(notebook["cells"][2]["source"])
    needle = '        devs = [\'cuda\', \'cpu\'] if HAS_CUDA else [\'cpu\']'
    assert engine.count(needle) == 1
    engine = engine.replace(needle, '''        if TRACK_CURVES:
            params_x.pop("early_stopping_rounds")
            params_x["eval_metric"] = [macro_hours, pooled_hours]
            params_x["objective"] = "reg:squarederror"
            params_x["disable_default_eval_metric"] = False
''' + needle)
    # Use explicit log MAE in the same evaluation trace.
    engine = engine.replace(
        'params_x["eval_metric"] = [macro_hours, pooled_hours]',
        'params_x["eval_metric"] = all_metrics',
    )
    track = TRACK + """
def all_metrics(pred, matrix):
    y_log = matrix.get_label()
    return [
        ("mae_log", float(np.abs(y_log - pred).mean())),
        ("macro_hours", macro_hours(y_log, pred)),
        ("pooled_hours", pooled_hours(y_log, pred)),
    ]
"""
    original = "                model.fit(\n"
    pos = engine.index(original, engine.index("        if TRACK_CURVES:"))
    end = engine.index("                used_dev = dev", pos)
    original_fit = engine[pos:end]
    engine = (
        engine[:pos]
        + """                if TRACK_CURVES:
                    train = xgb.DMatrix(x_fit, label=y_fit)
                    valid = xgb.DMatrix(x_val_clean, label=y_val_clean)
                    train_params = {
                        key: value for key, value in p_try.items()
                        if key not in ("n_estimators", "eval_metric", "n_jobs")
                    }
                    train_params["nthread"] = -1
                    history = {}
                    booster = xgb.train(
                        train_params, train, num_boost_round=1000,
                        evals=[(valid, "validation_0")],
                        custom_metric=all_metrics, evals_result=history,
                        verbose_eval=False,
                    )
                    model._Booster = booster
                    model.evals_result_ = history
                else:
"""
        + "".join("    " + line for line in original_fit.splitlines(True))
        + engine[end:]
    )
    bailout = "            except Exception:\n                model = None"
    pos = engine.index(bailout, engine.index("        if TRACK_CURVES:"))
    engine = (engine[:pos] + bailout.replace(
        "                model = None",
        "                if TRACK_CURVES:\n                    raise\n"
        "                model = None",
    ) + engine[pos + len(bailout):])
    mark = '            record("Val_ES", CANDIDATE'
    assert engine.count(mark) == 1
    engine = engine.replace(mark, EXTRA + mark, 1)
    base.code_cell(notebook, 2, engine)
    run = "".join(notebook["cells"][3]["source"])
    run = run.replace("Module8_TH2b_C10,", M8[kind] + ",")
    run = run.replace("counts.eq(9)", "counts.eq(3)")
    base.code_cell(notebook, 3, track + "\n" + run)
    path.write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
    meta_path = directory / "kernel-metadata.json"
    meta = json.loads(meta_path.read_text())
    meta["id"] = f"{owner}/ds317-c3-next-{job}"
    meta["title"] = f"DS317 C3 Next {job}"
    meta_path.write_text(json.dumps(meta, indent=2), encoding="utf8")
    return directory


if __name__ == "__main__":
    jobs = [
        {"folder": str(create(kind, seed))}
        for kind in M8 for seed in SEEDS
    ]
    (ROOT / "queue.json").write_text(
        json.dumps({"workspace": "ds317", "jobs": jobs}, indent=2),
        encoding="utf8",
    )
