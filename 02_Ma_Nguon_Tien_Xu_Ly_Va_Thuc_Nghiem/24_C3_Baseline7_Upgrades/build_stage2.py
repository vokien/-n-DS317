"""Build Stage 2 Optuna TPE (18 NB) and Stage 2 Eval (27 NB) notebooks + queues."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from build_stage1 import (
    ACCOUNTS_CFG,
    DATASET_SOURCES,
    FOLDS,
    SEEDS,
    build_base_notebook,
    cell_src,
    make_job_notebook,
    read_nb,
    set_cell,
)


ROOT = Path(__file__).resolve().parent
TEMPLATE = (
    ROOT.parent
    / "17_C3_ETA_Refinement"
    / "checkpoints-f1-s42"
    / "experiment.ipynb"
)
STAGE1_HELPERS = ROOT / "stage1_runner.py.txt"
TPE_HELPERS = ROOT / "tpe_stage2_runner.py.txt"

TPE_SPECS = [
    ("LightGBM", "lgb", "GBDT", "cpu", 2600),
    ("CatBoost", "cat", "GBDT", "cpu", 3200),
    ("Bi-LSTM", "bilstm", "DL", "gpu", 3200),
    ("PatchTST", "patchtst", "DL", "gpu", 3200),
    ("TFT", "tft", "DL", "gpu", 3200),
    ("ST-GNN", "stgnn", "DL", "gpu", 3200),
]

TPE_HOOK_BLOCK = '''        target_valid = df_val_clean_4["Target_Hours"].to_numpy(dtype=float)
        _, fit_hash = alignment_hash(
            df_fit_4, df_fit_4["Target_Hours"].to_numpy(dtype=float)
        )
        _, val_hash = alignment_hash(df_val_clean_4, target_valid)
        tune_stage2_with_checkpoint(
            pending_models[0],
            x_fit,
            y_fit_tr,
            x_val_clean,
            y_vc_tr,
            target_valid,
            seed_val,
            f_name,
            (fit_hash, val_hash),
            dl_fold_cache=dl_fold_cache,
            m6_loss_mod=m6,
        )
        return
'''


def build_tpe_base() -> dict[str, Any]:
    """Patch template Cell 2 and Cell 3 for single-model Stage 2 TPE."""
    nb = read_nb(TEMPLATE)

    c2 = cell_src(nb, 2)
    anchor = "        for m_name in pending_models:\n"
    idx = c2.index(anchor)
    c2 = c2[:idx] + TPE_HOOK_BLOCK + "\n" + c2[idx:]
    set_cell(nb, 2, c2)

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
    tail_anchor = '\n    stage = Path("/kaggle/working/metrics.partial.csv")'
    if tail_anchor in c3:
        c3 = c3[: c3.index(tail_anchor)] + "\n"

    combined_helpers = (
        STAGE1_HELPERS.read_text(encoding="utf8")
        + "\n\n"
        + TPE_HELPERS.read_text(encoding="utf8")
    )
    set_cell(nb, 3, combined_helpers + "\n\n" + c3)
    return nb


def build_tpe_phase() -> None:
    """Build 18 Optuna TPE notebooks (3 LGB CPU + 3 CAT CPU + 12 DL GPU)."""
    acc_data = json.loads(ACCOUNTS_CFG.read_text(encoding="utf8"))["accounts"]
    cpu_owners = [a["owner"] for a in acc_data if a.get("enabled", True) and a["cpu_slots"] > 0]
    gpu_owners = [a["owner"] for a in acc_data if a.get("enabled", True) and a["gpu_slots"] > 0]
    if not cpu_owners or not gpu_owners:
        raise ValueError("Missing CPU or GPU accounts in accounts.json")

    base_nb = build_tpe_base()
    cpu_load = dict.fromkeys(cpu_owners, 0)
    gpu_load = dict.fromkeys(gpu_owners, 0)
    jobs: list[dict[str, Any]] = []

    raw_items: list[tuple[str, str, str, str, int, int]] = []
    for fold in (3, 2, 1):
        for model_name, short_tag, run_mode, device, base_sec in TPE_SPECS:
            raw_items.append(
                (model_name, short_tag, run_mode, device, fold, base_sec + 500 * fold)
            )
    raw_items.sort(key=lambda it: (0 if it[3] == "gpu" else 1, -it[4]))

    for model_name, short_tag, run_mode, device, fold, est_sec in raw_items:
        if device == "gpu":
            owner = min(gpu_owners, key=gpu_load.get)
            gpu_load[owner] += est_sec
        else:
            owner = min(cpu_owners, key=cpu_load.get)
            cpu_load[owner] += est_sec

        folder = f"stage2_tpe/{short_tag}-tpe-f{fold}"
        slug_tail = f"ds317-b7-s2-{short_tag}-tpe-f{fold}"
        title = f"DS317 B7 S2 {short_tag.upper()} TPE Fold {fold}"
        study_name = f"c3-{short_tag}-fold{fold}-tpe"

        nb = json.loads(json.dumps(base_nb))
        nb["cells"][0]["source"] = [f"# {title}\n"]
        c1 = cell_src(nb, 1)
        c1 = c1.replace("RUN_MODE = 'GBDT'", f"RUN_MODE = {run_mode!r}")
        c1 = c1.replace('ACTIVE_MODELS = ["XGBoost"]', f"ACTIVE_MODELS = [{model_name!r}]")
        c1 = c1.replace("ONE_FOLD = 'Fold_1'", f"ONE_FOLD = 'Fold_{fold}'")
        c1 = c1.replace("JOB = 'c10-42'", f"JOB = '{short_tag}_tpe'")
        c1 += (
            f"\nCANDIDATE_TAG = '{short_tag}_tpe_f{fold}'\n"
            f"STUDY_NAME = {study_name!r}\n"
            "TOTAL_TRIALS = 30\n"
            "MAX_TRIALS_THIS_RUN = 30\n"
            "TPE_SEED = 317\n"
            "TPE_STARTUP_TRIALS = 10\n"
            "RESUME_CHECKPOINT = None\n"
            "if IS_KAGGLE:\n"
            "    from pathlib import Path\n"
            "    _ckpts = list(Path('/kaggle/input').rglob('optuna_checkpoint.sqlite3'))\n"
            "    if len(_ckpts) == 1:\n"
            "        RESUME_CHECKPOINT = str(_ckpts[0])\n"
        )
        set_cell(nb, 1, c1)

        nb_dir = ROOT / folder
        nb_dir.mkdir(parents=True, exist_ok=True)
        (nb_dir / "experiment.ipynb").write_text(
            json.dumps(nb, ensure_ascii=False), encoding="utf8"
        )
        slug = f"{owner}/{slug_tail}"
        meta = {
            "id": slug,
            "title": title,
            "code_file": "experiment.ipynb",
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": device == "gpu",
            "enable_internet": False,
            "dataset_sources": DATASET_SOURCES,
            "kernel_sources": [],
            "competition_sources": [],
        }
        (nb_dir / "kernel-metadata.json").write_text(
            json.dumps(meta, indent=2), encoding="utf8"
        )
        jobs.append({
            "folder": folder,
            "slug": slug,
            "account": owner,
            "device": device,
            "kind": "tpe",
            "fold": fold,
            "seed": 42,
            "models": [model_name],
            "study_name": study_name,
            "status": "pending",
            "predicted_runtime_sec": est_sec,
        })

    (ROOT / "queue_stage2_tpe.json").write_text(
        json.dumps(jobs, indent=2, ensure_ascii=False), encoding="utf8"
    )
    print(f"Built {len(jobs)} Stage 2 TPE notebooks -> queue_stage2_tpe.json")
    print("CPU TPE load estimate (sec):", cpu_load)
    print("GPU TPE load estimate (sec):", gpu_load)


def _load_tpe_best(short_tag: str, fold: int) -> dict[str, Any]:
    path = ROOT / "results" / "stage2_tpe" / f"{short_tag}-tpe-f{fold}" / "best_params.json"
    if not path.is_file():
        raise FileNotFoundError(f"Missing TPE best_params.json: {path}")
    data = json.loads(path.read_text(encoding="utf8"))
    if int(data.get("completed_trials", 0)) != 30:
        raise ValueError(f"Expected 30/30 trials in {path}, got {data.get('completed_trials')}")
    return dict(data["params"])


def _verify_nb_compile(nb: dict[str, Any], label: str) -> None:
    """Verify every code cell compiles cleanly."""
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            compile("".join(cell["source"]), f"{label}:cell{idx}", "exec")


def _write_eval_spec(
    base_nb: dict[str, Any],
    sp: dict[str, Any],
    owner: str,
) -> dict[str, Any]:
    """Write one Stage 2 Eval notebook + metadata and return its queue entry."""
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
    _verify_nb_compile(nb, sp["folder"])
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
    return {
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
    }


def _eligible_owners(device: str) -> list[str]:
    acc_data = json.loads(ACCOUNTS_CFG.read_text(encoding="utf8"))["accounts"]
    slot_key = "gpu_slots" if device == "gpu" else "cpu_slots"
    owners = [
        a["owner"] for a in acc_data
        if a.get("enabled", True) and int(a.get(slot_key, 0)) > 0
    ]
    if not owners:
        raise ValueError(f"No enabled {device.upper()} accounts in accounts.json")
    return owners


def build_gbdt_eval_for_fold(
    model_name: str, short_tag: str, fold: int, base_nb: dict[str, Any] | None = None
) -> list[dict[str, Any]]:
    """Build 3 CPU Eval notebooks (seeds 42, 100, 999) for one tuned GBDT fold."""
    if model_name not in ("LightGBM", "CatBoost"):
        raise ValueError(f"Unsupported GBDT model: {model_name}")
    best_p = _load_tpe_best(short_tag, fold)
    if model_name == "LightGBM":
        m_params = dict(
            best_p, subsample_for_bin=50000, subsample_freq=1, feature_pre_filter=False
        )
        est = 2000 + 350 * fold
    else:
        m_params = dict(best_p, iterations=1000, bootstrap_type="Bernoulli")
        est = 2200 + 450 * fold

    nb_tpl = base_nb if base_nb is not None else build_base_notebook()
    owners = _eligible_owners("cpu")
    jobs: list[dict[str, Any]] = []
    for idx, seed in enumerate(SEEDS):
        sp = {
            "folder": f"stage2_eval/{short_tag}-tpe-eval-f{fold}-s{seed}",
            "slug_tail": f"ds317-b7-s2-{short_tag}-eval-f{fold}-s{seed}",
            "title": f"DS317 B7 S2 {short_tag.upper()} TPE Eval f{fold}-s{seed}",
            "device": "cpu",
            "run_mode": "GBDT",
            "models": [model_name],
            "prefix_map": {model_name: f"{short_tag}_tpe"},
            "model_params": {model_name: m_params},
            "candidate_tag": f"{short_tag}_tpe_eval",
            "fold": fold,
            "seed": seed,
            "est_sec": est,
        }
        jobs.append(_write_eval_spec(nb_tpl, sp, owners[(fold + idx) % len(owners)]))
    return jobs


def build_dl4_eval_for_fold(
    fold: int, base_nb: dict[str, Any] | None = None
) -> list[dict[str, Any]]:
    """Build 3 GPU Eval notebooks (seeds 42, 100, 999) for 4 tuned DL models on a fold."""
    dl_models = (
        ("Bi-LSTM", "bilstm"),
        ("PatchTST", "patchtst"),
        ("TFT", "tft"),
        ("ST-GNN", "stgnn"),
    )
    dl_params = {
        m_name: _load_tpe_best(short_tag, fold)
        for m_name, short_tag in dl_models
    }
    nb_tpl = base_nb if base_nb is not None else build_base_notebook()
    owners = _eligible_owners("gpu")
    jobs: list[dict[str, Any]] = []
    for idx, seed in enumerate(SEEDS):
        sp = {
            "folder": f"stage2_eval/dl4-tpe-eval-f{fold}-s{seed}",
            "slug_tail": f"ds317-b7-s2-dl4-eval-f{fold}-s{seed}",
            "title": f"DS317 B7 S2 DL4 TPE Eval f{fold}-s{seed}",
            "device": "gpu",
            "run_mode": "DL",
            "models": [m for m, _ in dl_models],
            "prefix_map": {m: f"{tag}_tpe" for m, tag in dl_models},
            "model_params": dl_params,
            "candidate_tag": "dl4_tpe_eval",
            "fold": fold,
            "seed": seed,
            "est_sec": 2500 + 450 * fold,
        }
        jobs.append(_write_eval_spec(nb_tpl, sp, owners[(fold + idx) % len(owners)]))
    return jobs


def build_eval_phase() -> None:
    """Build all 27 Stage 2 Eval notebooks using completed 30-trial TPE best_params."""
    base_nb = build_base_notebook()
    jobs: list[dict[str, Any]] = []
    for fold in (3, 2, 1):
        jobs.extend(build_dl4_eval_for_fold(fold, base_nb=base_nb))
    for fold in (3, 2, 1):
        jobs.extend(build_gbdt_eval_for_fold("LightGBM", "lgb", fold, base_nb=base_nb))
        jobs.extend(build_gbdt_eval_for_fold("CatBoost", "cat", fold, base_nb=base_nb))

    (ROOT / "queue_stage2_eval.json").write_text(
        json.dumps(jobs, indent=2, ensure_ascii=False), encoding="utf8"
    )
    print(f"Built {len(jobs)} Stage 2 Eval notebooks -> queue_stage2_eval.json")


def main() -> None:
    """CLI entrypoint."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("tpe", "eval"), required=True)
    args = parser.parse_args()
    if args.phase == "tpe":
        build_tpe_phase()
    else:
        build_eval_phase()


if __name__ == "__main__":
    main()
