"""Build 3 Kaggle CPU notebooks and queue for CatBoost Quantile Demo export."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
TEMPLATE = (
    ROOT.parent
    / "17_C3_ETA_Refinement"
    / "checkpoints-f1-s42"
    / "experiment.ipynb"
)
RUNNER_PATH = ROOT / "exp27_runner.py.txt"
ACCOUNTS_CFG = ROOT.parent / "24_C3_Baseline7_Upgrades" / "accounts.json"

DATASET_SOURCES = [
    "kienvo134/dataset-noaa-rtma-2025",
    "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng",
]
SEEDS = (42, 100, 999)
PREFERRED_CPU_ACCOUNTS = ("locdovan", "tuankietquach", "lcnguynhubo")

HOOK_BLOCK = '''        for m_name in pending_models:
            run_exp27_catboost_quantile_export(
                df_fit_4=df_fit_4,
                x_fit=x_fit,
                y_fit_tr=y_fit_tr,
                df_val_clean_4=df_val_clean_4,
                x_val_clean=x_val_clean,
                y_vc_tr=y_vc_tr,
                df_val_cal_4=df_val_cal_4,
                x_val_cal=x_val_cal,
                y_vcal_true=y_vcal_true,
                df_ev_4=df_ev_4,
                x_eval=x_eval,
                y_eval_true=y_eval_true,
                m2=m2,
                m5=m5,
                m8=m8,
                feature_cols=feature_cols,
                tr_qs=tr_qs,
                ev_q=ev_q,
                seed_val=seed_val,
                f_name=f_name,
                work_dir=work_dir,
            )
            continue
'''

CELL3_PREAMBLE = '''
import gc
import hashlib
from pathlib import Path


def eval_fingerprint(frame):
    columns = ["_eval_row_id", "trip_id", "base_date_time", "Target_Hours"]
    hashes = pd.util.hash_pandas_object(frame[columns], index=False)
    return hashlib.sha256(hashes.to_numpy().tobytes()).hexdigest()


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
        "seed": seed,
        "fold": fold,
        "split": split,
        "candidate": candidate,
        "macro_mae": float(np.mean(mae)),
        "pooled_mae": float(error[scope].mean()),
        "within_3h_pct": float(100 * (error[scope] <= 3).mean()),
    }
    for i, (mask, score) in enumerate(zip(masks, mae), 1):
        row[f"mae_h{i}"] = score
        row[f"n_h{i}"] = int(mask.sum())
    SCORE_ROWS.append(row)


SCORE_ROWS = []


class M3Candidate(Module3AdvancedFeatureCreator):
    def __init__(self):
        super().__init__(groups=[1, 2, 3, 4, 5])
'''

CELL3_RUN = '''
for seed in SEEDS:
    set_global_seed(seed)
    quarter_cache = load_quarter_cache(
        quarters=["Q1", "Q2", "Q3", "Q4"],
        max_trips=MAX_TRIPS_PER_QUARTER,
        seed=seed,
        recover_q1_raw_nans=RECOVER_Q1_RAW_NANS,
    )
    run_export_artifacts_experiment(
        seed_val=seed,
        experiment_name="Combined_Modules_Quantile_Export",
        variant_name="C3_Full_Log1p_Quantile_Log",
        active_models=["CatBoost"],
        quarter_cache=quarter_cache,
        work_dir=WORK_DIR,
        resume_from_disk=False,
        fold_specs=EXPANDING_FOLDS,
        m1_cls=Module1SpeedCap,
        m2_cls=Module2_V4_FullCombined,
        m3_cls=M3Candidate,
        m4_cls=Module4RTMAWeatherEnricher,
        m5_cls=make_m5_class(None, "log1p", "c3_quantile_log"),
        m7_cls=Module7AdaptiveClusteringIntervals,
        m8_cls=Module8_TH2b_C10,
    )
    del quarter_cache
    gc.collect()
    finalize_exp27_outputs(seed, WORK_DIR)
'''


def read_nb(path: Path) -> dict[str, Any]:
    """Load notebook JSON file."""
    return json.loads(path.read_text(encoding="utf8"))


def cell_src(nb: dict[str, Any], idx: int) -> str:
    """Return concatenated source string for a notebook cell."""
    return "".join(nb["cells"][idx]["source"])


def set_cell(nb: dict[str, Any], idx: int, code: str) -> None:
    """Syntax-check and update a notebook cell."""
    compile(code, f"cell_{idx}", "exec")
    nb["cells"][idx].update(
        source=code.splitlines(keepends=True),
        outputs=[],
        execution_count=None,
    )


def strip_heavy_template_exports(c2_tail: str) -> str:
    """Remove redundant default preprocessors and eval_meta parquet writes."""
    prep_s = c2_tail.index("        # Luu preprocessors.joblib")
    prep_e = c2_tail.index("        prep_summary =", prep_s)
    return c2_tail[:prep_s] + c2_tail[prep_e:]


def build_base_notebook() -> dict[str, Any]:
    """Build patched Engine v2.1 notebook base for CatBoost Quantile export."""
    nb = read_nb(TEMPLATE)
    nb["cells"] = nb["cells"][:4]

    c2 = cell_src(nb, 2)
    fn_pos = c2.index("def run_export_artifacts_experiment(")
    c2_head, c2_tail = c2[:fn_pos], c2[fn_pos:]
    c2_tail = strip_heavy_template_exports(c2_tail)

    anchor_start = "        for m_name in pending_models:\n"
    anchor_end = "            # 1. Luu trong so mo hinh"
    i0 = c2_tail.index(anchor_start)
    i1 = c2_tail.index(anchor_end, i0)
    c2_tail = c2_tail[:i0] + HOOK_BLOCK + "\n" + c2_tail[i1:]
    set_cell(nb, 2, c2_head + c2_tail)

    runner_code = RUNNER_PATH.read_text(encoding="utf8")
    set_cell(
        nb,
        3,
        CELL3_PREAMBLE + "\n" + runner_code + "\n" + CELL3_RUN,
    )
    return nb


def make_seed_notebook(
    base_nb: dict[str, Any],
    seed_val: int,
) -> dict[str, Any]:
    """Customize notebook cells for one seed run."""
    nb = json.loads(json.dumps(base_nb))
    nb["cells"][0]["source"] = [
        f"# DS317 CatBoost Quantile Log1p Demo Export (Seed {seed_val})\n"
    ]
    c1 = cell_src(nb, 1)
    c1 = c1.replace("RUN_MODE = 'GBDT'", "RUN_MODE = 'GBDT'")
    c1 = c1.replace(
        'ACTIVE_MODELS = ["XGBoost"]', 'ACTIVE_MODELS = ["CatBoost"]'
    )
    c1 = c1.replace("SEEDS = [42]", f"SEEDS = [{seed_val}]")
    c1 = c1.replace("JOB = 'c10-42'", f"JOB = 'cat-qlog-demo-s{seed_val}'")
    set_cell(nb, 1, c1)
    return nb


def build_all() -> None:
    """Create 3 seed notebooks, kernel-metadata.json files, and queue."""
    acc_data = json.loads(ACCOUNTS_CFG.read_text(encoding="utf8"))["accounts"]
    enabled_cpu = {
        a["owner"]
        for a in acc_data
        if a.get("enabled", True) and a["cpu_slots"] > 0
    }
    owners = [o for o in PREFERRED_CPU_ACCOUNTS if o in enabled_cpu]
    if len(owners) < len(SEEDS):
        raise ValueError(f"Need {len(SEEDS)} CPU accounts, found {owners}")

    base_nb = build_base_notebook()
    queue: list[dict[str, Any]] = []
    for seed_val, owner in zip(SEEDS, owners):
        job_name = f"cat-qlog-demo-s{seed_val}"
        slug = f"{owner}/ds317-e27-cat-qlog-demo-s{seed_val}"
        job_dir = ROOT / "jobs" / job_name
        job_dir.mkdir(parents=True, exist_ok=True)

        nb = make_seed_notebook(base_nb, seed_val)
        (job_dir / "experiment.ipynb").write_text(
            json.dumps(nb, indent=1, ensure_ascii=False),
            encoding="utf8",
        )
        meta = {
            "id": slug,
            "title": f"DS317 E27 CatBoost Quantile Demo s{seed_val}",
            "code_file": "experiment.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": "true",
            "enable_gpu": "false",
            "enable_internet": "false",
            "dataset_sources": DATASET_SOURCES,
            "competition_sources": [],
            "kernel_sources": [],
            "model_sources": [],
        }
        (job_dir / "kernel-metadata.json").write_text(
            json.dumps(meta, indent=2),
            encoding="utf8",
        )
        queue.append(
            {
                "folder": f"jobs/{job_name}",
                "slug": slug,
                "account": owner,
                "device": "cpu",
                "kind": "exp27_demo_export",
                "group": "CatBoost_Quantile_Demo_Export",
                "variant": "quantile_log",
                "seed": seed_val,
                "models": ["CatBoost"],
                "expected_eval_rows": 3,
                "status": "pending",
                "predicted_runtime_sec": 1800,
            }
        )

    (ROOT / "queue_exp27.json").write_text(
        json.dumps(queue, indent=2, ensure_ascii=False),
        encoding="utf8",
    )
    print(f"Built {len(queue)} Exp27 CPU export notebooks cleanly.")


if __name__ == "__main__":
    build_all()
