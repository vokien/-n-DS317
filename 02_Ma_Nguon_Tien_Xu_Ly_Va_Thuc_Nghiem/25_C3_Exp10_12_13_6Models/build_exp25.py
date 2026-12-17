"""Build the 87 Kaggle notebooks and queue for Experiment 25 (Dot 25)."""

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
RUNNER_PATH = ROOT / "exp25_runner.py.txt"
ACCOUNTS_CFG = ROOT.parent / "24_C3_Baseline7_Upgrades" / "accounts.json"

DATASET_SOURCES = [
    "kienvo134/dataset-noaa-rtma-2025",
    "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng",
]
SEEDS = (42, 100, 999)
FOLDS = (1, 2, 3)
CPU_MODELS = ("LightGBM", "CatBoost")
DL_MODELS = ["Bi-LSTM", "PatchTST", "TFT", "ST-GNN"]
PRIORITY_GPU_OWNERS = {"kinhunhch", "kienhuynh22"}

MODEL_SLUGS = {
    "LightGBM": "lgb",
    "CatBoost": "cat",
}

VARIANTS: dict[str, dict[str, Any]] = {
    "m8_full": {
        "group": "10_C3_Parallel",
        "m8_cls": "Module8_TH2_Full",
        "m3_cls": "M3Candidate",
        "include_approach": False,
        "history_hours": 0,
        "est_cpu": 1800,
        "est_gpu": 2500,
    },
    "m8_off": {
        "group": "10_C3_Parallel",
        "m8_cls": "Module8ClusterEnrichment",
        "m3_cls": "M3Candidate",
        "include_approach": False,
        "history_hours": 0,
        "est_cpu": 1200,
        "est_gpu": 1800,
    },
    "m8_c10": {
        "group": "10_C3_Parallel",
        "m8_cls": "Module8_TH2b_C10",
        "m3_cls": "M3Candidate",
        "include_approach": False,
        "history_hours": 0,
        "est_cpu": 2100,
        "est_gpu": 2700,
    },
    "physical": {
        "group": "12_C3_ETA",
        "m8_cls": "Module8_TH2b_C10",
        "m3_cls": "M3WithApproach5Msg",
        "include_approach": False,
        "history_hours": 0,
        "est_cpu": 2200,
        "est_gpu": 3800,
    },
    "hist1h": {
        "group": "12_C3_ETA",
        "m8_cls": "Module8_TH2b_C10",
        "m3_cls": "M3WithApproachTimed",
        "include_approach": True,
        "history_hours": 1,
        "est_cpu": 1700,
        "est_gpu": 2400,
    },
    "ordinal": {
        "group": "12_C3_ETA",
        "m8_cls": "Module8_TH2b_C10",
        "m3_cls": "M3Candidate",
        "include_approach": False,
        "history_hours": 0,
        "est_cpu": 3600,
        "est_gpu_fold": {1: 2800, 2: 4200, 3: 5800},
    },
    "hist3h": {
        "group": "13_C3_History",
        "m8_cls": "Module8_TH2b_C10",
        "m3_cls": "M3WithApproachTimed",
        "include_approach": True,
        "history_hours": 3,
        "est_cpu": 1700,
        "est_gpu": 2400,
    },
    "hist6h": {
        "group": "13_C3_History",
        "m8_cls": "Module8_TH2b_C10",
        "m3_cls": "M3WithApproachTimed",
        "include_approach": True,
        "history_hours": 6,
        "est_cpu": 1700,
        "est_gpu": 2400,
    },
    "hist12h": {
        "group": "13_C3_History",
        "m8_cls": "Module8_TH2b_C10",
        "m3_cls": "M3WithApproachTimed",
        "include_approach": True,
        "history_hours": 12,
        "est_cpu": 1700,
        "est_gpu": 2400,
    },
}

APPROACH_FILTER_BLOCK = '''        if not globals().get("INCLUDE_APPROACH_FEATURES", False):
            m5.selected_features = [
                col for col in m5.selected_features
                if col not in APPROACH_COLUMNS
            ]
        else:
            for col in APPROACH_COLUMNS:
                if (
                    col in df_fit_4.columns
                    and col not in m5.selected_features
                ):
                    m5.selected_features.append(col)
'''

HOOK_BLOCK = '''        for m_name in pending_models:
            run_exp25_model(
                m_name=m_name,
                variant=EXP25_VARIANT,
                df_fit_4=df_fit_4,
                x_fit=x_fit,
                y_fit_tr=y_fit_tr,
                df_val_clean_4=df_val_clean_4,
                x_val_clean=x_val_clean,
                y_vc_tr=y_vc_tr,
                val_y=df_val_clean_4["Target_Hours"].to_numpy(),
                df_ev_4=df_ev_4,
                x_eval=x_eval,
                y_eval_true=y_eval_true,
                dl_fold_cache=dl_fold_cache,
                m6_loss_mod=m6,
                seed_val=seed_val,
                f_name=f_name,
            )
            _stage_path = Path(
                "/kaggle/working/metrics.partial.csv"
                if IS_KAGGLE
                else os.path.join(work_dir, "metrics.partial.csv")
            )
            pd.DataFrame(SCORE_ROWS).to_csv(_stage_path, index=False)
            continue
'''

CELL3_METRICS_AND_LOOP = '''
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
    "M3WithApproach5Msg": M3WithApproach5Msg,
    "M3WithApproachTimed": M3WithApproachTimed,
}
_M8_MAP = {
    "Module8ClusterEnrichment": Module8ClusterEnrichment,
    "Module8_TH2b_C10": Module8_TH2b_C10,
    "Module8_TH2_Full": Module8_TH2_Full,
}

for seed in SEEDS:
    set_global_seed(seed)
    if FOLD_MODE == "single":
        sel_fold = next(f for f in EXPANDING_FOLDS if f["fold"] == ONE_FOLD)
        fold_specs = [sel_fold]
        quarters = [*sel_fold["train_quarters"], sel_fold["eval_quarter"]]
    else:
        fold_specs = EXPANDING_FOLDS
        quarters = ["Q1", "Q2", "Q3", "Q4"]

    quarter_cache = load_quarter_cache(
        quarters=quarters,
        max_trips=MAX_TRIPS_PER_QUARTER,
        seed=seed,
        recover_q1_raw_nans=RECOVER_Q1_RAW_NANS,
    )
    run_export_artifacts_experiment(
        seed_val=seed,
        experiment_name=f"Exp25_{EXP25_VARIANT}",
        variant_name=EXP25_VARIANT,
        active_models=ACTIVE_MODELS,
        quarter_cache=quarter_cache,
        work_dir=WORK_DIR,
        resume_from_disk=False,
        fold_specs=fold_specs,
        m1_cls=Module1SpeedCap,
        m2_cls=Module2_V4_FullCombined,
        m3_cls=_M3_MAP[EXP25_M3_CLASS],
        m4_cls=Module4RTMAWeatherEnricher,
        m5_cls=make_m5_class(None, "log1p", EXP25_VARIANT),
        m7_cls=Module7AdaptiveClusteringIntervals,
        m8_cls=_M8_MAP[EXP25_M8_CLASS],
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
    eval_rows.groupby(["model", "variant", "stop_metric"])[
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


def build_base_notebook() -> dict[str, Any]:
    """Patch template Cell 2 and Cell 3 once for Exp 25."""
    nb = read_nb(TEMPLATE)
    nb["cells"] = nb["cells"][:4]

    c2 = cell_src(nb, 2)
    fn_pos = c2.index("def run_export_artifacts_experiment(")
    c2_head, c2_tail = c2[:fn_pos], c2[fn_pos:]
    xfit_anchor = "        x_fit = m5.transform_x(df_fit_4)"
    assert c2_tail.count(xfit_anchor) == 1
    c2_tail = c2_tail.replace(xfit_anchor, APPROACH_FILTER_BLOCK + xfit_anchor, 1)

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
        CELL3_METRICS_AND_LOOP + "\n" + runner_code + "\n" + CELL3_RUN,
    )
    return nb


def make_job_notebook(
    base_nb: dict[str, Any],
    spec: dict[str, Any],
) -> dict[str, Any]:
    """Customize Cell 0 and Cell 1 for a single Exp 25 job."""
    nb = json.loads(json.dumps(base_nb))
    nb["cells"][0]["source"] = [f"# {spec['title']}\n"]

    vcfg = VARIANTS[spec["variant"]]
    c1 = cell_src(nb, 1)
    c1 = c1.replace("RUN_MODE = 'GBDT'", f"RUN_MODE = {spec['run_mode']!r}")
    c1 = c1.replace(
        'ACTIVE_MODELS = ["XGBoost"]', f"ACTIVE_MODELS = {spec['models']!r}"
    )
    c1 = c1.replace("SEEDS = [42]", f"SEEDS = [{spec['seed']}]")
    c1 = c1.replace("ONE_FOLD = 'Fold_1'", f"ONE_FOLD = {spec['one_fold']!r}")
    c1 = c1.replace("JOB = 'c10-42'", f"JOB = {spec['job_tag']!r}")
    c1 += (
        f"\nEXP25_VARIANT = {spec['variant']!r}\n"
        f"EXP25_M8_CLASS = {vcfg['m8_cls']!r}\n"
        f"EXP25_M3_CLASS = {vcfg['m3_cls']!r}\n"
        f"INCLUDE_APPROACH_FEATURES = {bool(vcfg['include_approach'])!r}\n"
        f"APPROACH_HISTORY_HOURS = {int(vcfg['history_hours'])!r}\n"
        f"FOLD_MODE = {spec['fold_mode']!r}\n"
        f"EXPECTED_EVAL_ROWS = {int(spec['expected_eval_rows'])!r}\n"
    )
    set_cell(nb, 1, c1)
    return nb


def build_all() -> None:
    """Generate all 87 Exp 25 notebooks and queue_exp25.json."""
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
    # 54 CPU jobs: 2 GBDT x 9 variants x 3 seeds (all 3 expanding folds)
    for variant, vcfg in VARIANTS.items():
        n_curves = 3 if variant == "m8_c10" else 1
        for model in CPU_MODELS:
            mslug = MODEL_SLUGS[model]
            vslug = variant.replace("_", "-")
            for seed in SEEDS:
                specs.append({
                    "folder": f"jobs/cpu-{mslug}-{variant}-s{seed}",
                    "slug_tail": f"ds317-e25-{mslug}-{vslug}-s{seed}",
                    "title": f"DS317 E25 {mslug} {variant} s{seed}",
                    "job_tag": f"{mslug}-{variant}-s{seed}",
                    "device": "cpu",
                    "run_mode": "GBDT",
                    "models": [model],
                    "variant": variant,
                    "group": vcfg["group"],
                    "fold_mode": "all",
                    "one_fold": "Fold_1",
                    "fold": 0,
                    "seed": seed,
                    "expected_eval_rows": 3 * n_curves,
                    "est_sec": int(vcfg["est_cpu"]),
                })

    # 24 GPU multi-fold jobs: 8 non-ordinal variants x 3 seeds (4 DL x 3 folds)
    for variant, vcfg in VARIANTS.items():
        if variant == "ordinal":
            continue
        n_curves = 3 if variant == "m8_c10" else 1
        vslug = variant.replace("_", "-")
        for seed in SEEDS:
            specs.append({
                "folder": f"jobs/dl4-{variant}-s{seed}",
                "slug_tail": f"ds317-e25-dl4-{vslug}-s{seed}",
                "title": f"DS317 E25 DL4 {variant} s{seed}",
                "job_tag": f"dl4-{variant}-s{seed}",
                "device": "gpu",
                "run_mode": "DL",
                "models": DL_MODELS,
                "variant": variant,
                "group": vcfg["group"],
                "fold_mode": "all",
                "one_fold": "Fold_1",
                "fold": 0,
                "seed": seed,
                "expected_eval_rows": 4 * 3 * n_curves,
                "est_sec": int(vcfg["est_gpu"]),
            })

    # 9 GPU ordinal jobs split by (fold, seed): 3 folds x 3 seeds
    ord_cfg = VARIANTS["ordinal"]
    for fold in FOLDS:
        for seed in SEEDS:
            specs.append({
                "folder": f"jobs/dl4-ordinal-f{fold}-s{seed}",
                "slug_tail": f"ds317-e25-dl4-ord-f{fold}-s{seed}",
                "title": f"DS317 E25 DL4 ord f{fold} s{seed}",
                "job_tag": f"dl4-ord-f{fold}-s{seed}",
                "device": "gpu",
                "run_mode": "DL",
                "models": DL_MODELS,
                "variant": "ordinal",
                "group": ord_cfg["group"],
                "fold_mode": "single",
                "one_fold": f"Fold_{fold}",
                "fold": fold,
                "seed": seed,
                "expected_eval_rows": 4,
                "est_sec": int(ord_cfg["est_gpu_fold"][fold]),
            })

    assert len(specs) == 87, f"Expected 87 jobs, got {len(specs)}"

    # Put GPU and heaviest jobs first so weekly GPU slots finish early.
    specs.sort(
        key=lambda s: (
            0 if s["device"] == "gpu" else 1,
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
            "kind": "exp25",
            "group": sp["group"],
            "variant": sp["variant"],
            "fold_mode": sp["fold_mode"],
            "fold": sp["fold"],
            "seed": sp["seed"],
            "models": sp["models"],
            "expected_eval_rows": sp["expected_eval_rows"],
            "status": "pending",
            "predicted_runtime_sec": sp["est_sec"],
        })

    (ROOT / "queue_exp25.json").write_text(
        json.dumps(jobs, indent=2, ensure_ascii=False), encoding="utf8"
    )
    print(f"Built {len(jobs)} Exp 25 notebooks -> queue_exp25.json")
    print("CPU load estimate (sec):", cpu_load)
    print("GPU load estimate (sec):", gpu_load)


if __name__ == "__main__":
    build_all()
