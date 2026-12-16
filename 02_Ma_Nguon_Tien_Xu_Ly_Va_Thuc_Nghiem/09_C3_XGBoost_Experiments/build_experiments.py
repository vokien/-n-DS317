import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = next(ROOT.parent.glob("04_*/*ket-hop-cac*.ipynb"))
OWNER = "kienvo134"
REFERENCE = OWNER + "/ds317-export-cpu05-combined-c3-full-log1p-3seeds"
FEATURES = {
    "calibration": [1, 2, 3, 4, 5],
    "g1": [1],
    "g1-g4": [1, 4],
    "without-g2": [1, 3, 4, 5],
}

METRICS = '''
from pathlib import Path

def record(split, candidate, target, pred, seed, fold):
    target = np.asarray(target, dtype=float)
    pred = np.asarray(pred, dtype=float)
    if not (np.isfinite(target).all() and np.isfinite(pred).all()):
        raise ValueError("Non-finite evaluation values")
    bounds = [(0, 24), (24, 48), (48, 72), (72, 168)]
    error = np.abs(pred - target)
    masks = [
        ((target >= lo) if lo == 0 else (target > lo)) & (target <= hi)
        for lo, hi in bounds
    ]
    mae = [float(error[mask].mean()) for mask in masks]
    scope = (target >= 0) & (target <= 168)
    if not np.isfinite(mae).all():
        raise ValueError("At least one scoring horizon is empty")
    row = {
        "seed": seed, "fold": fold, "split": split,
        "candidate": candidate, "macro_mae": float(np.mean(mae)),
        "pooled_mae": float(error[scope].mean()),
        "within_3h_pct": float(100 * (error[scope] <= 3).mean()),
    }
    for i, (mask, score) in enumerate(zip(masks, mae), 1):
        row[f"mae_h{i}"] = score
        row[f"n_h{i}"] = int(mask.sum())
    SCORE_ROWS.append(row)

def calibrate(cal_y, cal_p, pred, grouped, strength):
    residual = np.asarray(cal_y) - cal_p
    offset = float(np.median(residual))
    if grouped:
        edges = [24, 48, 72, 168]
        cal_bin = np.digitize(cal_p, edges, right=True)
        pred_bin = np.digitize(pred, edges, right=True)
        offsets = [
            float(np.median(residual[cal_bin == i]))
            if (cal_bin == i).sum() >= 100 else offset
            for i in range(5)
        ]
        offset = np.asarray(offsets)[pred_bin]
    return np.maximum(0, pred + strength * offset)

SCORE_ROWS = []
CANDIDATE = None
'''

HOOK = '''
            val_y = df_val_clean_4["Target_Hours"].to_numpy()
            val_p = m5.inverse_transform_y(vp_clean_raw)
            record("Val_ES", CANDIDATE, val_y, val_p, seed_val, f_name)
            record("Eval", CANDIDATE, y_eval_true, ep_hrs, seed_val, f_name)
            if JOB == "calibration":
                cal_y = df_val_cal_4["Target_Hours"].to_numpy()
                for grouped in (False, True):
                    method = "by_pred" if grouped else "global"
                    for strength in (0.25, 0.5, 1.0):
                        label = f"{method}_{strength}"
                        for split, target, pred in (
                            ("Val_ES", val_y, val_p),
                            ("Eval", y_eval_true, ep_hrs),
                        ):
                            adjusted = calibrate(
                                cal_y, vp_cal_hrs, pred, grouped, strength
                            )
                            record(split, label, target, adjusted,
                                   seed_val, f_name)
            if artifact:
                ext = _weight_extension_for_model(m_name)
                weight_name = f"{CANDIDATE}_{seed_val}_{f_name}{ext}"
                _save_model_artifact_file(
                    m_name, artifact, os.path.join(work_dir, weight_name)
                )
            continue

'''

CHECKPOINT = '''
            if JOB == "calibration":
                key = f"combined_modules_c3_full_log1p_{f_name}_XGBoost"
                files = [
                    path for path in Path("/kaggle/input").rglob(key + ".json")
                    if path.parent.name == seed_tag
                ]
                if len(files) != 1:
                    raise ValueError(f"Expected one checkpoint: {key}, {seed_tag}")
                frozen = xgb.XGBRegressor(device="cpu")
                frozen.load_model(files[0])
                frozen.set_params(device="cpu")
                vp_clean_raw = frozen.predict(x_val_clean)
                vp_cal_raw = frozen.predict(x_val_cal)
                ep_raw = frozen.predict(x_eval)
                if len(frozen.get_booster().feature_names or []) == 0:
                    assert frozen.n_features_in_ == x_eval.shape[1]
                artifact = {}
                refs = [
                    path for path in Path("/kaggle/input").rglob(key + ".parquet")
                    if path.parent.name == seed_tag
                ]
                if len(refs) != 1:
                    raise ValueError(f"Expected one reference prediction: {key}")
                ref = pd.read_parquet(refs[0], columns=["row_id", "y_pred"])
                expected = ref.set_index("row_id")["y_pred"].reindex(
                    df_ev_4["_eval_row_id"].to_numpy()
                )
                np.testing.assert_allclose(
                    m5.inverse_transform_y(ep_raw), expected.to_numpy(),
                    atol=0.005, rtol=0.00005,
                )
            else:
'''

RUN = '''
class M3Candidate(Module3AdvancedFeatureCreator):
    def __init__(self):
        super().__init__(groups=GROUPS)

variants = (
    [("control_log", "log1p", False),
     ("quantile_raw", "raw", True),
     ("quantile_log", "log1p", True)]
    if JOB == "objective" else
    [("c3_baseline" if JOB == "calibration" else JOB, "log1p", False)]
)

for seed in SEEDS:
    set_global_seed(seed)
    quarter_cache = load_quarter_cache(
        quarters=["Q1", "Q2", "Q3", "Q4"],
        max_trips=MAX_TRIPS_PER_QUARTER,
        seed=seed,
        recover_q1_raw_nans=RECOVER_Q1_RAW_NANS,
    )
    for CANDIDATE, transform, USE_QUANTILE in variants:
        print(f"START seed={seed} candidate={CANDIDATE}", flush=True)
        run_export_artifacts_experiment(
            seed_val=seed,
            experiment_name="C3_XGB_Experiments",
            variant_name=CANDIDATE,
            active_models=["XGBoost"],
            quarter_cache=quarter_cache,
            work_dir=WORK_DIR,
            resume_from_disk=False,
            m1_cls=Module1SpeedCap,
            m2_cls=Module2_V4_FullCombined,
            m3_cls=M3Candidate,
            m4_cls=Module4RTMAWeatherEnricher,
            m5_cls=make_m5_class(None, transform, CANDIDATE),
            m7_cls=Module7AdaptiveClusteringIntervals,
            m8_cls=Module8_TH2b_C10,
        )
    del quarter_cache
    gc.collect()
    stage = Path("/kaggle/working/metrics.partial.csv")
    pd.DataFrame(SCORE_ROWS).to_csv(stage, index=False)
    stage.replace(stage.with_name("metrics.csv"))

scores = pd.DataFrame(SCORE_ROWS)
counts = scores.groupby(["split", "candidate"]).size()
assert counts.eq(9).all(), counts
print(scores.groupby(["split", "candidate"])[
    ["macro_mae", "pooled_mae", "within_3h_pct"]
].mean().to_string())
'''

def code_cell(notebook, idx, code):
    cell = notebook["cells"][idx]
    compile(code, f"cell_{idx}", "exec")
    cell.update(source=code.splitlines(keepends=True), outputs=[],
                execution_count=None)


def build(job, groups):
    notebook = copy.deepcopy(json.loads(SOURCE.read_text(encoding="utf8")))
    notebook["cells"] = notebook["cells"][:4]
    notebook["cells"][0]["source"] = [
        f"# DS317 C3 XGBoost CPU - {job}\n",
        "3 seeds x 3 expanding folds. Primary metric: macro MAE H1-H3 "
        "(four disjoint horizons up to 168 hours). Select using validation."
    ]
    config = "".join(notebook["cells"][1]["source"])
    config = config.replace("RUN_MODE = 'ALL'", "RUN_MODE = 'GBDT'")
    config = config.replace("ACTIVE_MODELS = MODEL_GROUPS[RUN_MODE]",
                            'ACTIVE_MODELS = ["XGBoost"]')
    config += f"\nJOB = {job!r}\nGROUPS = {groups!r}\nUSE_QUANTILE = False\n"
    code_cell(notebook, 1, config)
    engine = "".join(notebook["cells"][2]["source"])
    pos = engine.index("def run_export_artifacts_experiment(")
    head, tail = engine[:pos], engine[pos:]
    anchor = "        if custom_obj is not None:\n            base ="
    head = head.replace(anchor, '''        if USE_QUANTILE:
            params_x["objective"] = "reg:quantileerror"
            params_x["quantile_alpha"] = 0.5
'''+anchor, 1)
    start = tail.index("            vp_clean_raw, vp_cal_raw, ep_raw, artifact =")
    end = tail.index("\n\n            smear_f", start)
    tail = (tail[:start] + CHECKPOINT
            + "".join("    " + line for line in
                      tail[start:end].splitlines(keepends=True)) + tail[end:])
    mark = "            # 1. Luu trong so mo hinh"
    assert tail.count(mark) == 1
    tail = tail.replace(mark, HOOK + mark, 1)
    code_cell(notebook, 2, head + tail)
    code_cell(notebook, 3, "import gc\n" + METRICS + RUN)
    folder = ROOT / job
    folder.mkdir(exist_ok=True)
    (folder / "experiment.ipynb").write_text(
        json.dumps(notebook, ensure_ascii=False, indent=2), encoding="utf8"
    )
    metadata = {
        "id": f"{OWNER}/ds317-c3-xgb-{job}",
        "title": f"DS317 C3 XGB {job}", "code_file": "experiment.ipynb",
        "language": "python", "kernel_type": "notebook", "is_private": True,
        "enable_gpu": False, "enable_internet": False,
        "dataset_sources": [
            OWNER + "/dataset-noaa-rtma-2025",
            OWNER + "/noaa-ais-2025-full-year-tin-x-l-nn-tng",
        ],
        "kernel_sources": [REFERENCE] if job == "calibration" else [],
        "competition_sources": [],
    }
    (folder / "kernel-metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf8"
    )


if __name__ == "__main__":
    for job, groups in FEATURES.items():
        build(job, groups)
    build("objective", FEATURES["calibration"])


