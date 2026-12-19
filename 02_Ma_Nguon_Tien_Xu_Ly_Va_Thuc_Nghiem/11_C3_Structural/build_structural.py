"""Generate the C3 feature, model and soft-gating Kaggle experiments."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(next(ROOT.parent.glob("09_C3*"))))
import build_experiments as base

base.ROOT = ROOT
SEEDS = (42, 100, 999)
EXPERIMENTS = {
    "c3-xgb": ("XGBoost", False, False),
    "approach-xgb": ("XGBoost", True, False),
    "c3-cat": ("CatBoost", False, False),
    "approach-cat": ("CatBoost", True, False),
    "soft-gate": ("XGBoost", False, True),
}

FEATURES = '''
APPROACH_COLUMNS = [
    "approach_closing_nm_per_hour_5",
    "approach_slow_time_fraction_5",
    "approach_hours_since_deceleration",
    "approach_heading_concentration_5",
]


def add_approach_history(frame):
    order = frame[["trip_id", "base_date_time"]].copy()
    order["_position"] = np.arange(len(frame))
    if order.duplicated(["trip_id", "base_date_time"]).any():
        # Aggregate ties by selecting a deterministic representative. Tie
        # rows receive identical history, so no same-time row is sequenced.
        unique = order.drop_duplicates(["trip_id", "base_date_time"])
    else:
        unique = order
    unique = unique.sort_values(["trip_id", "base_date_time"], kind="stable")
    rows = frame.iloc[unique["_position"]].reset_index(drop=True)
    trip = rows["trip_id"]
    timestamp = pd.to_datetime(rows["base_date_time"], utc=True)
    distance = pd.to_numeric(rows["Dist_To_Berth_NM"], errors="coerce")
    speed = pd.to_numeric(rows["sog"], errors="coerce")
    elapsed = timestamp.groupby(trip, sort=False).diff().dt.total_seconds()
    elapsed = elapsed.div(3600).where(elapsed.gt(0))
    distance_change = -distance.groupby(trip, sort=False).diff()
    previous_speed = speed.groupby(trip, sort=False).shift()
    valid = elapsed.notna() & distance_change.notna()

    def rolling(series, operation):
        window = series.groupby(trip, sort=False).rolling(5, min_periods=1)
        return getattr(window, operation)().droplevel(0).sort_index()

    observed_hours = rolling(elapsed.where(valid), "sum")
    closing = rolling(distance_change.where(valid), "sum").div(
        observed_hours.where(observed_hours.gt(0))
    )
    speed_hours = elapsed.where(previous_speed.notna())
    slow_hours = speed_hours.where(previous_speed.le(3), 0).where(
        speed_hours.notna()
    )
    total_hours = rolling(speed_hours, "sum")
    slow_fraction = rolling(slow_hours, "sum").div(
        total_hours.where(total_hours.gt(0))
    )
    deceleration = (previous_speed - speed).ge(2) & elapsed.notna()
    last_event = timestamp.where(deceleration).groupby(
        trip, sort=False
    ).ffill()
    since = (timestamp - last_event).dt.total_seconds().div(3600)
    direction = np.hypot(
        rolling(rows["approach_cos"], "mean"),
        rolling(rows["approach_sin"], "mean"),
    )
    values = rows[["trip_id", "base_date_time"]].copy()
    for name, series in zip(
        APPROACH_COLUMNS, (closing, slow_fraction, since, direction)
    ):
        values[name] = series.to_numpy(dtype=np.float32)
    aligned = order.merge(
        values, on=["trip_id", "base_date_time"], sort=False,
        validate="many_to_one",
    ).sort_values("_position")
    frame = frame.copy()
    frame[APPROACH_COLUMNS] = aligned[APPROACH_COLUMNS].to_numpy()
    return frame


class M3WithApproach(Module3_AllCombined):
    def transform(self, df):
        return add_approach_history(super().transform(df))
'''

GATE = '''
def fit_soft_gate(x_fit, y_fit, x_val, y_val, x_eval, y_eval,
                  rounds, seed, fold):
    params = {
        "device": "cpu", "tree_method": "hist", "max_depth": 6,
        "learning_rate": 0.05, "n_estimators": rounds,
        "random_state": seed, "n_jobs": -1,
    }
    is_short = (y_fit >= 0) & (y_fit <= 24)
    if is_short.all() or not is_short.any():
        raise ValueError("Fit requires both ETA regimes")
    gate = xgb.XGBClassifier(eval_metric="logloss", **params)
    gate.fit(x_fit, is_short.astype(np.int8))
    short = xgb.XGBRegressor(objective="reg:squarederror", **params)
    long = xgb.XGBRegressor(objective="reg:squarederror", **params)
    for model, mask in ((short, is_short), (long, ~is_short)):
        model.fit(x_fit.iloc[mask], np.log1p(y_fit[mask]))

    for split, matrix, target in (
        ("Val_ES", x_val, y_val), ("Eval", x_eval, y_eval)
    ):
        prob = gate.predict_proba(matrix)[:, 1]
        near = np.maximum(0, np.expm1(np.clip(short.predict(matrix), -20, 10)))
        far = np.maximum(0, np.expm1(np.clip(long.predict(matrix), -20, 10)))
        pred = prob * near + (1 - prob) * far
        record(split, "soft_gate", target, pred, seed, fold)
        for label, mask in (
            ("0-24", (target >= 0) & (target <= 24)),
            (">24-48", (target > 24) & (target <= 48)),
            (">48-72", (target > 48) & (target <= 72)),
            (">72-168", (target > 72) & (target <= 168)),
        ):
            truth = target[mask] <= 24
            score = prob[mask]
            GATE_ROWS.append({
                "seed": seed, "fold": fold, "split": split,
                "horizon": label, "n": len(score),
                "mean_p_short": float(score.mean()),
                "wrong_side_pct_at_05": float(
                    100 * ((score >= 0.5) != truth).mean()
                ),
                "brier": float(np.square(score - truth).mean()),
            })
    for name, model in (("gate", gate), ("short", short), ("long", long)):
        model.save_model(Path("/kaggle/working") / f"{name}_{seed}_{fold}.json")


GATE_ROWS = []
'''


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one source anchor: {old}")
    return text.replace(old, new, 1)


def build(kind, seed, owner):
    model, approach, gate = EXPERIMENTS[kind]
    job = f"{kind}-{seed}"
    base.build(job, [1, 2, 3, 4, 5])
    folder = ROOT / job
    path = folder / "experiment.ipynb"
    notebook = json.loads(path.read_text(encoding="utf8"))
    config = "".join(notebook["cells"][1]["source"])
    config = replace_once(config, "SEEDS = [42, 100, 999]", f"SEEDS = [{seed}]")
    config = replace_once(
        config, 'ACTIVE_MODELS = ["XGBoost"]', f"ACTIVE_MODELS = [{model!r}]"
    )
    base.code_cell(notebook, 1, config)
    engine = "".join(notebook["cells"][2]["source"])
    pos = engine.index("def run_export_artifacts_experiment(")
    head, tail = engine[:pos], engine[pos:]
    if approach:
        marker = "        x_fit = m5.transform_x(df_fit_4)"
        tail = replace_once(
            tail, marker,
            "        for column in APPROACH_COLUMNS:\n"
            "            if column not in m5.selected_features:\n"
            "                m5.selected_features.append(column)\n"
            + marker,
        )
    if gate:
        marker = "            if artifact:\n"
        tail = replace_once(
            tail, marker,
            '            rounds = int(artifact["best_iteration"]) + 1\n'
            '            fit_soft_gate(\n'
            '                x_fit, df_fit_4["Target_Hours"].to_numpy(),\n'
            '                x_val_clean, val_y, x_eval, y_eval_true,\n'
            '                rounds, seed_val, f_name,\n'
            '            )\n' + marker,
        )
    # Metrics and checkpoints suffice for comparison.
    start = tail.index("        # Luu preprocessors.joblib")
    end = tail.index("        use_smear_split", start)
    section = tail[start:end]
    # Keep metadata which the inherited model call uses. Drop exports only.
    a = section.index("        prep_rel =")
    b = section.index("        prep_summary =", a)
    tail = tail[:start] + section[:a] + section[b:] + tail[end:]
    base.code_cell(notebook, 2, head + tail)
    run = "".join(notebook["cells"][3]["source"])
    run = replace_once(run, 'active_models=["XGBoost"]', f"active_models=[{model!r}]")
    if approach:
        run = replace_once(run, "m3_cls=M3Candidate,", "m3_cls=M3WithApproach,")
    run = replace_once(run, "counts.eq(9)", "counts.eq(3)")
    if gate:
        run += '''
pd.DataFrame(GATE_ROWS).to_csv(
    "/kaggle/working/gate_diagnostics.csv", index=False
)
'''
    base.code_cell(notebook, 3, (
        (FEATURES if approach else "") + (GATE if gate else "") + run
    ))
    notebook["cells"][0]["source"] = [
        f"# DS317 C3 structural experiment: {job}\n",
        f"Fixed {model} settings; CPU; seed {seed}; all three folds.\n",
        "Report row MAE over four disjoint horizons, plus pooled <=168h.\n",
    ]
    path.write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
    metadata_path = folder / "kernel-metadata.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf8"))
    metadata.update(
        id=f"{owner}/ds317-c3-s-{job}", title=f"DS317 C3 S {job}"
    )
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf8")
    return {"folder": str(folder)}


if __name__ == "__main__":
    jobs = [
        build(kind, seed, "kien1344" if seed == 999 else "kienvo134")
        for kind in EXPERIMENTS for seed in SEEDS
    ]
    (ROOT / "queue.json").write_text(
        json.dumps({"workspace": "ds317", "jobs": jobs}, indent=2),
        encoding="utf8",
    )
