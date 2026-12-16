"""Build three independent CPU jobs per experiment using the C3 engine."""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(next(ROOT.parent.glob("10_C3*"))))
import build_parallel as parallel

HOOK = '''
            if TRACK_CURVES:
                fitted = artifact["model_obj"]
                curves = fitted.evals_result()["validation_0"]
                best = {name: first_stop(curves[name])
                        for name in ("mae_log", "macro_hours")}
                checkpoints = {}
                for split, matrix, target in (
                    ("Val_ES", x_val_clean, val_y),
                    ("Val_Cal", x_val_cal, y_vcal_true),
                    ("Eval", x_eval, y_eval_true),
                ):
                    checkpoints[split] = {}
                    for name, iteration in best.items():
                        prediction = m5.inverse_transform_y(fitted.predict(
                            matrix, iteration_range=(0, iteration + 1)
                        ))
                        checkpoints[split][name] = prediction
                        record(split, EXPERIMENT + "_" + name, target,
                               prediction, seed_val, f_name)
                        SCORE_ROWS[-1]["best_iteration"] = iteration
                    if split == "Eval":
                        row_hash = eval_fingerprint(df_ev_4)
                        for score in SCORE_ROWS[-2:]:
                            score["eval_sha256"] = row_hash
                if EXPERIMENT == "blend":
                    cal = checkpoints["Val_Cal"]
                    eval_pred = checkpoints["Eval"]
                    global_weight, weights = blend_weights(
                        y_vcal_true, cal["mae_log"], cal["macro_hours"]
                    )
                    bins = np.digitize(eval_pred["mae_log"], ETA_EDGES, right=True)
                    first, second = eval_pred["mae_log"], eval_pred["macro_hours"]
                    for name, alpha in (
                        ("blend_fixed", 0.5),
                        ("blend_global_cal", global_weight),
                        ("blend_by_pred_cal", weights[bins]),
                    ):
                        record("Eval", name, y_eval_true,
                               first + alpha * (second - first), seed_val, f_name)
                        SCORE_ROWS[-1]["eval_sha256"] = row_hash
                    BLEND_ROWS.append(dict(seed=seed_val, fold=f_name,
                                           global_weight=global_weight,
                                           weights=weights.tolist(),
                                           best_iteration=best))
                continue

'''


def build(kind, seed, owner, helpers):
    # Reuse the C10 trainer, including its paired checkpoint trace.
    with TemporaryDirectory(dir=ROOT) as staging:
        parallel.ROOT = parallel.base.ROOT = Path(staging)
        source = parallel.create("c10", seed, owner)
        notebook = json.loads((source / "experiment.ipynb").read_text(encoding="utf8"))
        meta = json.loads((source / "kernel-metadata.json").read_text(encoding="utf8"))
    job = f"{kind}-{seed}"
    folder = ROOT / job
    folder.mkdir(exist_ok=True)
    path = folder / "experiment.ipynb"
    notebook["cells"][0]["source"] = [
        f"# DS317 C3 four-horizon experiment: {kind} / seed {seed}\n",
        "Private CPU notebook. Expanding folds. Use Val_ES for checkpoints, "
        "Val_Cal for blending and Eval for final comparison.\n",
    ]
    config = "".join(notebook["cells"][1]["source"])
    config += f"\nEXPERIMENT = {kind!r}\n"
    if kind == "g1":
        config += "GROUPS = [1]\n"
    parallel.base.code_cell(notebook, 1, config)
    engine = "".join(notebook["cells"][2]["source"])
    if engine.count(parallel.EXTRA) != 1:
        raise ValueError("Expected one checkpoint comparison hook")
    engine = engine.replace(parallel.EXTRA, HOOK)
    parallel.base.code_cell(notebook, 2, engine)
    run = "".join(notebook["cells"][3]["source"])
    run = run.replace(
        "class M3Candidate(Module3AdvancedFeatureCreator):\n"
        "    def __init__(self):\n"
        "        super().__init__(groups=GROUPS)\n",
        "class M3Candidate(Module3AdvancedFeatureCreator):\n"
        "    def __init__(self):\n"
        "        super().__init__(groups=GROUPS)\n"
        "\n"
        "    def transform(self, df):\n"
        "        transformed = super().transform(df)\n"
        "        if EXPERIMENT == 'gps':\n"
        "            add_gps_history(transformed)\n"
        "        return transformed\n",
    )
    assert "add_gps_history(transformed)" in run
    run = run.replace(
        '    stage.replace(stage.with_name("metrics.csv"))',
        '    stage.replace(stage.with_name("metrics.csv"))\n'
        '    if BLEND_ROWS:\n'
        '        Path("/kaggle/working/blend_weights.json").write_text(\n'
        '            json.dumps(BLEND_ROWS, indent=2), encoding="utf8"\n'
        '        )',
    )
    parallel.base.code_cell(notebook, 3, helpers + "\n" + run)
    path.write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
    meta_path = folder / "kernel-metadata.json"
    meta.update(id=f"{owner}/ds317-c3-four-{job}", title=f"DS317 C3 Four {job}")
    meta_path.write_text(json.dumps(meta, indent=2), encoding="utf8")
    return {"folder": job, "slug": meta["id"], "account": owner,
            "dependency": [], "status": "pending"}


def main():
    helpers = (ROOT / "experiment_helpers.py").read_text(encoding="utf8")
    jobs = []
    for kind, owners in (
        ("g1", ("kienvo134", "kien1344", "kienvo134")),
        ("gps", ("kien1344", "kienvo134", "kien1344")),
        ("blend", ("kienvo134", "kien1344", "kienvo134")),
    ):
        for seed, owner in zip((42, 100, 999), owners):
            jobs.append(build(kind, seed, owner, helpers))
    (ROOT / "queue.json").write_text(json.dumps(jobs, indent=2), encoding="utf8")
    print(f"Built and compiled {len(jobs)} notebooks")


if __name__ == "__main__":
    main()
