"""Build CPU ETA experiments from the structural C3 notebooks."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(next(ROOT.parent.glob("11_C3*"))))
import build_structural as structural

base = structural.base
HOUR_FEATURES = structural.FEATURES.replace(
    "window = series.groupby(trip, sort=False).rolling(5, min_periods=1)",
    'timed = pd.Series(series.to_numpy(), index=timestamp)\n'
    '        window = timed.groupby(trip.to_numpy(), sort=False).rolling(\n'
    '            "60min", min_periods=1, closed="right"\n'
    '        )'
).replace(
    'return getattr(window, operation)().droplevel(0).sort_index()',
    'return pd.Series(getattr(window, operation)().to_numpy(), index=rows.index)'
).replace(
    '    valid = elapsed.notna() & distance_change.notna()',
    '    valid = elapsed.le(1) & distance_change.notna()'
).replace(
    '    speed_hours = elapsed.where(previous_speed.notna())',
    '    speed_hours = elapsed.where(previous_speed.notna() & elapsed.le(1))'
).replace(
    '    deceleration = (previous_speed - speed).ge(2) & elapsed.notna()',
    '    deceleration = (previous_speed - speed).ge(2) & elapsed.le(1)'
).replace(
    '    direction = np.hypot(',
    '    since = since.where(since.le(1))\n    direction = np.hypot('
)

EXTRA = '''
def xgb_params(rounds, seed):
    return dict(device="cpu", tree_method="hist", max_depth=6,
                learning_rate=0.05, n_estimators=rounds,
                random_state=seed, n_jobs=-1)


def physical_reference(frame):
    distance = frame["Dist_To_Berth_NM"].to_numpy(dtype=float)
    closing = frame[APPROACH_COLUMNS[0]].to_numpy(dtype=float)
    valid = np.isfinite(distance) & (distance >= 0)
    valid &= np.isfinite(closing) & (closing > 0)
    reference = np.zeros(len(frame))
    reference[valid] = np.log1p(distance[valid] / closing[valid])
    return reference, valid


def fit_residual(fit, val, eval_data, rounds, seed, fold):
    x, frame, y, _ = fit
    ref, valid = physical_reference(frame)
    if not valid.any():
        raise ValueError("No valid physical reference in Fit")
    model = xgb.XGBRegressor(**xgb_params(rounds, seed))
    model.fit(x.iloc[valid], np.log1p(y[valid]) - ref[valid])
    for split, (matrix, meta, target, baseline) in (
        ("Val_ES", val), ("Eval", eval_data)
    ):
        ref, valid = physical_reference(meta)
        pred = baseline.copy()
        log_eta = ref[valid] + model.predict(matrix.iloc[valid])
        pred[valid] = np.maximum(0, np.expm1(np.clip(log_eta, -20, 10)))
        record(split, "physical_residual", target, pred, seed, fold)
        SCORE_ROWS[-1]["reference_rows"] = int(valid.sum())
        SCORE_ROWS[-1]["fallback_rows"] = int((~valid).sum())


def fit_ordinal(fit, val, eval_data, rounds, seed, fold):
    x, _, y, _ = fit
    thresholds = np.array([24, 48, 72, 168])
    params = xgb_params(rounds, seed)
    gates = []
    for threshold in thresholds:
        labels = (y <= threshold).astype(np.int8)
        if len(np.unique(labels)) != 2:
            raise ValueError(f"Missing gate class at {threshold}h")
        gate = xgb.XGBClassifier(eval_metric="logloss", **params)
        gates.append(gate.fit(x, labels))
    groups = np.searchsorted(thresholds, y, side="left")
    experts = []
    for group in range(5):
        mask = groups == group
        if not mask.any():
            raise ValueError(f"Missing expert class {group}")
        model = xgb.XGBRegressor(**params)
        experts.append(model.fit(x.iloc[mask], np.log1p(y[mask])))

    for split, (matrix, _, target, _) in (
        ("Val_ES", val), ("Eval", eval_data)
    ):
        cdf = np.column_stack([g.predict_proba(matrix)[:, 1] for g in gates])
        crossed = (np.diff(cdf, axis=1) < 0).any(axis=1)
        ordered = np.maximum.accumulate(cdf, axis=1)
        weights = np.diff(ordered, axis=1, prepend=0, append=1)
        estimates = np.column_stack([m.predict(matrix) for m in experts])
        estimates = np.maximum(0, np.expm1(np.clip(estimates, -20, 10)))
        record(split, "ordinal_soft_gate", target,
               (weights * estimates).sum(axis=1), seed, fold)
        SCORE_ROWS[-1]["cdf_crossing_pct"] = float(100 * crossed.mean())
        for i, threshold in enumerate(thresholds):
            SCORE_ROWS[-1][f"brier_{threshold}h"] = float(
                np.square(ordered[:, i] - (target <= threshold)).mean()
            )
'''


def build(kind, seed):
    owner = "kien1344" if seed == 999 else "kienvo134"
    job = f"{kind}-{seed}"
    source = "approach-xgb" if kind == "history-hour" else "c3-xgb"
    template = structural.ROOT / f"{source}-{seed}" / "experiment.ipynb"
    nb = json.loads(template.read_text(encoding="utf8"))
    nb["cells"][0]["source"] = [
        f"# DS317 ETA {job}\n",
        "Fixed XGBoost configuration, three folds, Fit/Val_ES/Val_Cal.\n",
    ]
    engine = "".join(nb["cells"][2]["source"])
    run = "".join(nb["cells"][3]["source"])
    if kind == "history-hour":
        run = structural.replace_once(run, structural.FEATURES, HOUR_FEATURES)
    else:
        marker = "            if artifact:\n"
        fn = "fit_residual" if kind == "physical" else "fit_ordinal"
        hook = f"""
            {fn}(
                (x_fit, df_fit_4, df_fit_4["Target_Hours"].to_numpy(), None),
                (x_val_clean, df_val_clean_4, val_y, val_p),
                (x_eval, df_ev_4, y_eval_true, ep_hrs),
                int(artifact["best_iteration"]) + 1, seed_val, f_name,
            )
"""
        engine = structural.replace_once(engine, marker, hook + marker)
        run = EXTRA + run
        if kind == "physical":
            run = structural.FEATURES + run
            run = structural.replace_once(
                run, "m3_cls=M3Candidate,", "m3_cls=M3WithApproach,"
            )
            marker = "        x_fit = m5.transform_x(df_fit_4)"
            split_at = engine.index("def run_export_artifacts_experiment(")
            engine = engine[:split_at] + structural.replace_once(
                engine[split_at:], marker,
                "        m5.selected_features = [\n"
                "            col for col in m5.selected_features\n"
                "            if col not in APPROACH_COLUMNS\n"
                "        ]\n" + marker,
            )
    base.code_cell(nb, 2, engine)
    base.code_cell(nb, 3, run)
    folder = ROOT / job
    folder.mkdir(exist_ok=True)
    path = folder / "experiment.ipynb"
    path.write_text(json.dumps(nb, ensure_ascii=False), encoding="utf8")
    source_meta = template.with_name("kernel-metadata.json")
    meta = json.loads(source_meta.read_text(encoding="utf8"))
    meta.update(id=f"{owner}/ds317-c3-eta-{job}", title=f"DS317 C3 ETA {job}")
    (folder / "kernel-metadata.json").write_text(
        json.dumps(meta, indent=2), encoding="utf8"
    )
    return {"folder": str(folder)}


if __name__ == "__main__":
    jobs = {kind: [build(kind, seed) for seed in (42, 100, 999)]
            for kind in ("physical", "history-hour", "ordinal")}
    for name, kinds in (("queue", ("physical", "history-hour")),
                        ("queue_ordinal", ("ordinal",))):
        queue = [job for kind in kinds for job in jobs[kind]]
        (ROOT / f"{name}.json").write_text(
            json.dumps({"workspace": "ds317", "jobs": queue}, indent=2),
            encoding="utf8",
        )
