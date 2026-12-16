"""Build the 99 Kaggle notebooks and queue for Experiment 26 (Dot 26)."""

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
RUNNER_PATH = ROOT / "exp26_runner.py.txt"
ACCOUNTS_CFG = ROOT.parent / "24_C3_Baseline7_Upgrades" / "accounts.json"

DATASET_SOURCES = [
    "kienvo134/dataset-noaa-rtma-2025",
    "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng",
]
SEEDS = (42, 100, 999)
DL_MODELS = ["Bi-LSTM", "PatchTST", "TFT", "ST-GNN"]

MODEL_SLUGS = {
    "LightGBM": "lgb",
    "CatBoost": "cat",
    "XGBoost": "xgb",
}

VARIANTS: dict[str, dict[str, Any]] = {
    "c3_export": {
        "group": "09_14_17_18_19_BaseExport",
        "m3_cls": "M3Candidate",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 15,
        "est_cpu": 5200,
        "est_gpu": 4000,
    },
    "g1": {
        "group": "09_14_19_G1",
        "m3_cls": "M3G1",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 2,
        "est_cpu": 4600,
        "est_gpu": 3600,
    },
    "g1_g4": {
        "group": "09_M3_Ablation",
        "m3_cls": "M3G1G4",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 1,
        "est_cpu": 4400,
        "est_gpu": 3500,
    },
    "without_g2": {
        "group": "09_M3_Ablation",
        "m3_cls": "M3WithoutG2",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 1,
        "est_cpu": 4400,
        "est_gpu": 3500,
    },
    "objective": {
        "group": "09_Objective_Quantile",
        "m3_cls": "M3Candidate",
        "cpu_models": ("LightGBM", "CatBoost", "XGBoost"),
        "eval_per_model_fold": 2,
        "est_cpu": 5600,
        "est_gpu": 4600,
    },
    "approach": {
        "group": "11_Structural",
        "m3_cls": "M3WithApproach5Msg",
        "cpu_models": ("LightGBM",),
        "eval_per_model_fold": 1,
        "est_cpu": 4800,
        "est_gpu": 3600,
    },
    "soft_gate": {
        "group": "11_Structural",
        "m3_cls": "M3Candidate",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 1,
        "est_cpu": 5400,
        "est_gpu": 5200,
    },
    "gps": {
        "group": "14_Four_Horizons",
        "m3_cls": "M3WithGPS",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 3,
        "est_cpu": 4800,
        "est_gpu": 3700,
    },
    "waiting": {
        "group": "17_ETA_Refinement",
        "m3_cls": "M3WithWaiting",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 3,
        "est_cpu": 4800,
        "est_gpu": 3700,
    },
    "weighted": {
        "group": "18_Pipeline_Upgrade",
        "m3_cls": "M3Candidate",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 3,
        "est_cpu": 4700,
        "est_gpu": 3600,
    },
    "ais": {
        "group": "18_Pipeline_Upgrade",
        "m3_cls": "M3WithAISQuality",
        "cpu_models": ("LightGBM", "CatBoost"),
        "eval_per_model_fold": 3,
        "est_cpu": 4900,
        "est_gpu": 3700,
    },
}

HOOK_BLOCK = '''        for m_name in pending_models:
            run_exp26_model(
                m_name=m_name,
                variant=EXP26_VARIANT,
                df_fit_4=df_fit_4,
                x_fit=x_fit,
                y_fit_tr=y_fit_tr,
                df_val_clean_4=df_val_clean_4,
                x_val_clean=x_val_clean,
                y_vc_tr=y_vc_tr,
                val_y=df_val_clean_4["Target_Hours"].to_numpy(),
                df_val_cal_4=df_val_cal_4,
                x_val_cal=x_val_cal,
                y_vcal_true=y_vcal_true,
                df_ev_4=df_ev_4,
                x_eval=x_eval,
                y_eval_true=y_eval_true,
                dl_fold_cache=dl_fold_cache,
                m6_loss_mod=m6,
                seed_val=seed_val,
                f_name=f_name,
                work_dir=work_dir,
            )
            _stage_path = Path(
                "/kaggle/working/metrics.partial.csv"
                if IS_KAGGLE
                else os.path.join(work_dir, "metrics.partial.csv")
            )
            pd.DataFrame(SCORE_ROWS).to_csv(_stage_path, index=False)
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
_M3_MAP = {
    "M3Candidate": M3Candidate,
    "M3G1": M3G1,
    "M3G1G4": M3G1G4,
    "M3WithoutG2": M3WithoutG2,
    "M3WithApproach5Msg": M3WithApproach5Msg,
    "M3WithGPS": M3WithGPS,
    "M3WithWaiting": M3WithWaiting,
    "M3WithAISQuality": M3WithAISQuality,
}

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
        experiment_name=f"Exp26_{EXP26_VARIANT}",
        variant_name=EXP26_VARIANT,
        active_models=ACTIVE_MODELS,
        quarter_cache=quarter_cache,
        work_dir=WORK_DIR,
        resume_from_disk=False,
        fold_specs=EXPANDING_FOLDS,
        m1_cls=Module1SpeedCap,
        m2_cls=Module2_V4_FullCombined,
        m3_cls=_M3_MAP[EXP26_M3_CLASS],
        m4_cls=Module4RTMAWeatherEnricher,
        m5_cls=make_m5_class(None, "log1p", EXP26_VARIANT),
        m7_cls=Module7AdaptiveClusteringIntervals,
        m8_cls=Module8_TH2b_C10,
    )
    del quarter_cache
    gc.collect()
    stage_p = Path(
        "/kaggle/working/metrics.partial.csv"
        if IS_KAGGLE
        else os.path.join(WORK_DIR, "metrics.partial.csv")
    )
    out_p = stage_p.with_name("metrics.csv")
    pd.DataFrame(SCORE_ROWS).to_csv(stage_p, index=False)
    stage_p.replace(out_p)

scores = pd.DataFrame(SCORE_ROWS)
eval_rows = scores[scores["split"] == "Eval"]
assert len(eval_rows) == EXPECTED_EVAL_ROWS, (
    f"Expected {EXPECTED_EVAL_ROWS} Eval rows, got {len(eval_rows)}"
)
print(
    eval_rows.groupby(["model", "variant", "candidate_tag"])[
        ["macro_mae", "pooled_mae", "within_3h_pct"]
    ]
    .mean()
    .to_string()
)
'''


def read_nb(path: Path) -> dict[str, Any]:
    """Load notebook JSON."""
    return json.loads(path.read_text(encoding="utf8"))


def cell_src(nb: dict[str, Any], idx: int) -> str:
    """Return notebook cell source text."""
    return "".join(nb["cells"][idx]["source"])


def set_cell(nb: dict[str, Any], idx: int, code: str) -> None:
    """Compile-check and replace notebook cell source."""
    compile(code, f"cell_{idx}", "exec")
    nb["cells"][idx].update(
        source=code.splitlines(keepends=True),
        outputs=[],
        execution_count=None,
    )


def strip_heavy_exports(c2_tail: str) -> str:
    """Skip writing redundant preprocessors.joblib and eval_meta parquets."""
    prep_s = c2_tail.index("        # Luu preprocessors.joblib")
    prep_e = c2_tail.index("        prep_summary =", prep_s)
    c2_tail = c2_tail[:prep_s] + c2_tail[prep_e:]
    return c2_tail


def build_base_notebook() -> dict[str, Any]:
    """Patch template Cell 2 and Cell 3 once for Exp 26."""
    nb = read_nb(TEMPLATE)
    nb["cells"] = nb["cells"][:4]

    c2 = cell_src(nb, 2)
    fn_pos = c2.index("def run_export_artifacts_experiment(")
    c2_head, c2_tail = c2[:fn_pos], c2[fn_pos:]
    c2_tail = strip_heavy_exports(c2_tail)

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


def make_job_notebook(
    base_nb: dict[str, Any],
    spec: dict[str, Any],
) -> dict[str, Any]:
    """Customize Cell 0 and Cell 1 for a single Exp 26 job."""
    nb = json.loads(json.dumps(base_nb))
    nb["cells"][0]["source"] = [f"# {spec['title']}\n"]

    vcfg = VARIANTS[spec["variant"]]
    c1 = cell_src(nb, 1)
    c1 = c1.replace("RUN_MODE = 'GBDT'", f"RUN_MODE = {spec['run_mode']!r}")
    c1 = c1.replace(
        'ACTIVE_MODELS = ["XGBoost"]', f"ACTIVE_MODELS = {spec['models']!r}"
    )
    c1 = c1.replace("SEEDS = [42]", f"SEEDS = [{spec['seed']}]")
    c1 = c1.replace("JOB = 'c10-42'", f"JOB = {spec['job_tag']!r}")
    c1 += (
        f"\nEXP26_VARIANT = {spec['variant']!r}\n"
        f"EXP26_M3_CLASS = {vcfg['m3_cls']!r}\n"
        f"EXPECTED_EVAL_ROWS = {int(spec['expected_eval_rows'])!r}\n"
    )
    set_cell(nb, 1, c1)
    return nb


def build_all() -> None:
    """Generate all 99 Exp 26 notebooks and queue_exp26.json."""
    acc_data = json.loads(ACCOUNTS_CFG.read_text(encoding="utf8"))["accounts"]
    cpu_owners = [
        a["owner"] for a in acc_data if a.get("enabled", True) and a["cpu_slots"] > 0
    ]
    gpu_owners = [
        a["owner"] for a in acc_data if a.get("enabled", True) and a["gpu_slots"] > 0
    ]
    if not cpu_owners or not gpu_owners:
        raise ValueError("Missing CPU or GPU accounts in accounts.json")

    specs: list[dict[str, Any]] = []
    # CPU jobs: 10 variants x (lgb, cat) + approach x lgb + objective x xgb = 66 NB
    for variant, vcfg in VARIANTS.items():
        vslug = variant.replace("_", "-")
        n_eval = 3 * int(vcfg["eval_per_model_fold"])
        for model in vcfg["cpu_models"]:
            mslug = MODEL_SLUGS[model]
            for seed in SEEDS:
                specs.append({
                    "folder": f"jobs/cpu-{mslug}-{variant}-s{seed}",
                    "slug_tail": f"ds317-e26-{mslug}-{vslug}-s{seed}",
                    "title": f"DS317 E26 {mslug} {variant} s{seed}",
                    "job_tag": f"{mslug}-{variant}-s{seed}",
                    "device": "cpu",
                    "run_mode": "GBDT",
                    "models": [model],
                    "variant": variant,
                    "group": vcfg["group"],
                    "seed": seed,
                    "expected_eval_rows": n_eval,
                    "est_sec": int(vcfg["est_cpu"]),
                })

        # GPU DL4 multi-fold jobs: 11 variants x 3 seeds = 33 NB
        for seed in SEEDS:
            specs.append({
                "folder": f"jobs/dl4-{variant}-s{seed}",
                "slug_tail": f"ds317-e26-dl4-{vslug}-s{seed}",
                "title": f"DS317 E26 DL4 {variant} s{seed}",
                "job_tag": f"dl4-{variant}-s{seed}",
                "device": "gpu",
                "run_mode": "DL",
                "models": DL_MODELS,
                "variant": variant,
                "group": vcfg["group"],
                "seed": seed,
                "expected_eval_rows": 4 * n_eval,
                "est_sec": int(vcfg["est_gpu"]),
            })

    assert len(specs) == 99, f"Expected 99 jobs, got {len(specs)}"

    # Schedule GPU jobs and heavier variants first, prioritizing c3_export & g1
    specs.sort(
        key=lambda s: (
            0 if s["device"] == "gpu" else 1,
            0 if s["variant"] in ("c3_export", "g1") else 1,
            -s["est_sec"],
            s["seed"],
        )
    )

    base_nb = build_base_notebook()
    cpu_load = dict.fromkeys(cpu_owners, 0)
    gpu_load = dict.fromkeys(gpu_owners, 0)
    jobs: list[dict[str, Any]] = []

    for sp in specs:
        if sp["device"] == "gpu":
            owner = min(gpu_owners, key=gpu_load.get)
            gpu_load[owner] += sp["est_sec"]
        else:
            owner = min(cpu_owners, key=cpu_load.get)
            cpu_load[owner] += sp["est_sec"]

        nb_dir = ROOT / sp["folder"]
        nb_dir.mkdir(parents=True, exist_ok=True)
        nb = make_job_notebook(base_nb, sp)
        (nb_dir / "experiment.ipynb").write_text(
            json.dumps(nb, ensure_ascii=False), encoding="utf8"
        )
        slug = f"{owner}/{sp['slug_tail']}"
        meta = {
            "id": slug,
            "title": sp["title"],
            "code_file": "experiment.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": sp["device"] == "gpu",
            "enable_internet": False,
            "dataset_sources": DATASET_SOURCES,
            "kernel_sources": [],
            "competition_sources": [],
        }
        (nb_dir / "kernel-metadata.json").write_text(
            json.dumps(meta, indent=2), encoding="utf8"
        )
        jobs.append({
            "folder": sp["folder"],
            "slug": slug,
            "account": owner,
            "device": sp["device"],
            "kind": "exp26",
            "group": sp["group"],
            "variant": sp["variant"],
            "seed": sp["seed"],
            "models": sp["models"],
            "expected_eval_rows": sp["expected_eval_rows"],
            "status": "pending",
            "predicted_runtime_sec": sp["est_sec"],
        })

    (ROOT / "queue_exp26.json").write_text(
        json.dumps(jobs, indent=2, ensure_ascii=False), encoding="utf8"
    )
    print(f"Built {len(jobs)} Exp 26 notebooks -> queue_exp26.json")
    print("CPU load estimate (sec):", cpu_load)
    print("GPU load estimate (sec):", gpu_load)


if __name__ == "__main__":
    build_all()
