"""Build the 36 Kaggle notebooks and queue for Stage 1 (C3 Baseline 7 upgrades)."""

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
RUNNER_HELPERS = ROOT / "stage1_runner.py.txt"
ACCOUNTS_CFG = ROOT / "accounts.json"

XGB_TPE_PARAMS = {
    1: ROOT.parent / "22_C3_Optuna_TPE" / "results" / "resume-from-5" / "best_params.json",
    2: ROOT.parent / "23_C3_Optuna_TPE_Folds23" / "results" / "xgb-fold2" / "best_params.json",
    3: ROOT.parent / "23_C3_Optuna_TPE_Folds23" / "results" / "xgb-fold3" / "best_params.json",
}

DATASET_SOURCES = [
    "kienvo134/dataset-noaa-rtma-2025",
    "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng",
]
SEEDS = (42, 100, 999)
FOLDS = (1, 2, 3)

HOOK_BLOCK = '''        for m_name in pending_models:
            t_m = time.time()
            prefix = PREFIX_MAP[m_name]
            if m_name == "XGBoost":
                cal_p, ev_p, info = run_xgb_multi_curve(
                    x_fit, y_fit_tr, x_val_clean, y_vc_tr, x_val_cal, x_eval,
                    MODEL_PARAMS.get("XGBoost", {}), seed_val,
                )
            elif m_name == "LightGBM":
                cal_p, ev_p, info = run_lgb_multi_curve(
                    x_fit, y_fit_tr, x_val_clean, y_vc_tr, x_val_cal, x_eval,
                    MODEL_PARAMS.get("LightGBM", {}), seed_val,
                )
            elif m_name == "CatBoost":
                cal_p, ev_p, info = run_cat_multi_curve(
                    x_fit, y_fit_tr, x_val_clean, y_vc_tr, x_val_cal, x_eval,
                    MODEL_PARAMS.get("CatBoost", {}), seed_val,
                )
            else:
                cal_p, ev_p, info = run_dl_multi_curve(
                    m_name, dl_fold_cache, m6,
                    MODEL_PARAMS.get(m_name, {}), seed_val,
                    epochs=DL_EPOCHS, patience=DL_PATIENCE,
                )
            info["train_sec"] = round(time.time() - t_m, 2)
            evaluate_six_candidates(
                prefix, cal_p, ev_p, y_vcal_true, df_ev_4, y_eval_true,
                seed_val, f_name, info,
            )
            continue
'''


def read_nb(path: Path) -> dict[str, Any]:
    """Load notebook JSON."""
    return json.loads(path.read_text(encoding="utf8"))


def cell_src(nb: dict[str, Any], idx: int) -> str:
    """Return notebook cell source text."""
    return "".join(nb["cells"][idx]["source"])


def set_cell(nb: dict[str, Any], idx: int, code: str) -> None:
    """Compile-check and replace cell source."""
    compile(code, f"cell_{idx}", "exec")
    nb["cells"][idx].update(
        source=code.splitlines(keepends=True),
        outputs=[],
        execution_count=None,
    )


def build_base_notebook() -> dict[str, Any]:
    """Patch template Cell 2 and Cell 3 once with multi-model hook."""
    nb = read_nb(TEMPLATE)

    # Patch Cell 2: replace per-model body inside `for m_name in pending_models:`.
    c2 = cell_src(nb, 2)
    anchor_start = "        for m_name in pending_models:\n"
    anchor_end = "            # 1. Luu trong so mo hinh"
    i0 = c2.index(anchor_start)
    i1 = c2.index(anchor_end, i0)
    c2 = c2[:i0] + HOOK_BLOCK + "\n" + c2[i1:]
    set_cell(nb, 2, c2)

    # Patch Cell 3: inject stage1_runner helpers and generalize active_models.
    c3 = cell_src(nb, 3)
    c3 = c3.replace('active_models=["XGBoost"],', "active_models=ACTIVE_MODELS,")
    c3 = c3.replace(
        'variants = (\n    [("control_log", "log1p", False),\n'
        '     ("quantile_raw", "raw", True),\n'
        '     ("quantile_log", "log1p", True)]\n'
        '    if JOB == "objective" else\n'
        '    [("c3_baseline" if JOB == "calibration" else JOB, "log1p", False)]\n)',
        'variants = [(CANDIDATE_TAG, "log1p", False)]',
    )
    helpers = RUNNER_HELPERS.read_text(encoding="utf8")
    set_cell(nb, 3, helpers + "\n\n" + c3)
    return nb


def make_job_notebook(
    base_nb: dict[str, Any],
    title: str,
    run_mode: str,
    active_models: list[str],
    prefix_map: dict[str, str],
    model_params: dict[str, Any],
    candidate_tag: str,
    fold: int,
    seed: int,
) -> dict[str, Any]:
    """Customize Cell 0 and Cell 1 for a specific Stage 1 job."""
    nb = json.loads(json.dumps(base_nb))
    nb["cells"][0]["source"] = [f"# {title}\n"]

    c1 = cell_src(nb, 1)
    c1 = c1.replace("RUN_MODE = 'GBDT'", f"RUN_MODE = {run_mode!r}")
    c1 = c1.replace('ACTIVE_MODELS = ["XGBoost"]', f"ACTIVE_MODELS = {active_models!r}")
    c1 = c1.replace("SEEDS = [42]", f"SEEDS = [{seed}]")
    c1 = c1.replace("ONE_FOLD = 'Fold_1'", f"ONE_FOLD = 'Fold_{fold}'")
    c1 = c1.replace("JOB = 'c10-42'", f"JOB = {candidate_tag!r}")
    c1 += (
        f"\nCANDIDATE_TAG = {candidate_tag!r}\n"
        f"PREFIX_MAP = {prefix_map!r}\n"
        f"MODEL_PARAMS = {model_params!r}\n"
        "DL_EPOCHS = 25\n"
        "DL_PATIENCE = 5\n"
    )
    set_cell(nb, 1, c1)
    return nb


def load_xgb_tpe_params() -> dict[int, dict[str, Any]]:
    """Load completed 30-trial XGBoost TPE hyperparameters for Folds 1-3."""
    out: dict[int, dict[str, Any]] = {}
    for fold, path in XGB_TPE_PARAMS.items():
        data = json.loads(path.read_text(encoding="utf8"))
        if int(data.get("completed_trials", 0)) != 30:
            raise ValueError(f"Expected 30 trials in {path}")
        out[fold] = dict(data["params"])
    return out


def build_all() -> None:
    """Generate all 36 Stage 1 notebooks and queue_stage1.json."""
    acc_data = json.loads(ACCOUNTS_CFG.read_text(encoding="utf8"))["accounts"]
    cpu_owners = [a["owner"] for a in acc_data if a.get("enabled", True) and a["cpu_slots"] > 0]
    gpu_owners = [a["owner"] for a in acc_data if a.get("enabled", True) and a["gpu_slots"] > 0]
    if not cpu_owners or not gpu_owners:
        raise ValueError("Missing CPU or GPU accounts in accounts.json")

    base_nb = build_base_notebook()
    xgb_tpe = load_xgb_tpe_params()

    jobs: list[dict[str, Any]] = []
    cpu_load = dict.fromkeys(cpu_owners, 0)
    gpu_load = dict.fromkeys(gpu_owners, 0)

    specs: list[dict[str, Any]] = []
    for fold in FOLDS:
        for seed in SEEDS:
            specs.append({
                "folder": f"stage1/xgb-tpe-eval-f{fold}-s{seed}",
                "slug_tail": f"ds317-b7-s1-xgb-tpe-f{fold}-s{seed}",
                "title": f"DS317 B7 S1 XGB TPE f{fold}-s{seed}",
                "device": "cpu",
                "run_mode": "GBDT",
                "models": ["XGBoost"],
                "prefix_map": {"XGBoost": "xgb_tpe"},
                "model_params": {"XGBoost": xgb_tpe[fold]},
                "candidate_tag": "xgb_tpe_eval",
                "fold": fold,
                "seed": seed,
                "est_sec": 2000 + 400 * fold,
            })
            specs.append({
                "folder": f"stage1/lgb-c3-f{fold}-s{seed}",
                "slug_tail": f"ds317-b7-s1-lgb-c3-f{fold}-s{seed}",
                "title": f"DS317 B7 S1 LGB C3 f{fold}-s{seed}",
                "device": "cpu",
                "run_mode": "GBDT",
                "models": ["LightGBM"],
                "prefix_map": {"LightGBM": "lgb_c3"},
                "model_params": {
                    "LightGBM": {
                        "learning_rate": 0.05,
                        "num_leaves": 31,
                        "subsample_for_bin": 50000,
                    }
                },
                "candidate_tag": "lgb_c3_eval",
                "fold": fold,
                "seed": seed,
                "est_sec": 1900 + 300 * fold,
            })
            specs.append({
                "folder": f"stage1/cat-c3-f{fold}-s{seed}",
                "slug_tail": f"ds317-b7-s1-cat-c3-f{fold}-s{seed}",
                "title": f"DS317 B7 S1 CAT C3 f{fold}-s{seed}",
                "device": "cpu",
                "run_mode": "GBDT",
                "models": ["CatBoost"],
                "prefix_map": {"CatBoost": "cat_c3"},
                "model_params": {
                    "CatBoost": {
                        "iterations": 1000,
                        "learning_rate": 0.05,
                        "depth": 6,
                    }
                },
                "candidate_tag": "cat_c3_eval",
                "fold": fold,
                "seed": seed,
                "est_sec": 2100 + 450 * fold,
            })
            specs.append({
                "folder": f"stage1/dl4-c3-f{fold}-s{seed}",
                "slug_tail": f"ds317-b7-s1-dl4-c3-f{fold}-s{seed}",
                "title": f"DS317 B7 S1 DL4 C3 f{fold}-s{seed}",
                "device": "gpu",
                "run_mode": "DL",
                "models": ["Bi-LSTM", "PatchTST", "TFT", "ST-GNN"],
                "prefix_map": {
                    "Bi-LSTM": "bilstm_c3",
                    "PatchTST": "patchtst_c3",
                    "TFT": "tft_c3",
                    "ST-GNN": "stgnn_c3",
                },
                "model_params": {},
                "candidate_tag": "dl4_c3_eval",
                "fold": fold,
                "seed": seed,
                "est_sec": 2400 + 450 * fold,
            })

    # Place GPU jobs and heaviest folds first so they finish early.
    specs.sort(key=lambda s: (0 if s["device"] == "gpu" else 1, -s["fold"], s["seed"]))

    for sp in specs:
        if sp["device"] == "gpu":
            owner = min(gpu_owners, key=gpu_load.get)
            gpu_load[owner] += sp["est_sec"]
        else:
            owner = min(cpu_owners, key=cpu_load.get)
            cpu_load[owner] += sp["est_sec"]

        nb_dir = ROOT / sp["folder"]
        nb_dir.mkdir(parents=True, exist_ok=True)
        nb = make_job_notebook(
            base_nb,
            sp["title"],
            sp["run_mode"],
            sp["models"],
            sp["prefix_map"],
            sp["model_params"],
            sp["candidate_tag"],
            sp["fold"],
            sp["seed"],
        )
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
            "kind": "eval",
            "fold": sp["fold"],
            "seed": sp["seed"],
            "models": sp["models"],
            "status": "pending",
            "predicted_runtime_sec": sp["est_sec"],
        })

    (ROOT / "queue_stage1.json").write_text(
        json.dumps(jobs, indent=2, ensure_ascii=False), encoding="utf8"
    )
    print(f"Built {len(jobs)} Stage 1 notebooks -> queue_stage1.json")
    print("CPU load estimate (sec):", cpu_load)
    print("GPU load estimate (sec):", gpu_load)


if __name__ == "__main__":
    build_all()
