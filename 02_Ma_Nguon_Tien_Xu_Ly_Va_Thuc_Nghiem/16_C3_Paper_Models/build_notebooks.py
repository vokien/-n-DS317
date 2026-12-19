"""Build private C3 paper-model notebooks, split by seed, fold and model group."""
import ast
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRIOR = ROOT.parent / "15_SOTA_Expanding"
sys.path.insert(0, str(PRIOR))
import build_notebooks as former

CPU = {"kienvo134": 5, "kien1344": 4, "tuankietquach": 5,
       "locdovan211": 5, "locdovan": 5, "liem2006": 5}
GPU = ("tuankietquach", "kienvo134", "locdovan211")
PROFILES = {
    "gbdt": ("LightGBM", "XGBoost", "CatBoost", "Stacked_Ensemble_GBDT"),
    "rf": ("RandomForest",),
    "vatp": ("VATP_CNN_Attn_LSTM",),
    "gru": ("GRU",),
    "tcn": ("TCN",),
    "bilstm": ("BiLSTM_Attention",),
}
TABULAR = {"gbdt", "rf"}


def build_runner():
    source = (PRIOR / "benchmark.py").read_text(encoding="utf8")
    definitions = ast.parse(source).body
    keep = {"fit_tabular", "sequence_dataset", "hash_rows", "record"}
    code = "\n\n".join(ast.get_source_segment(source, node) for node in definitions
                       if getattr(node, "name", None) in keep)
    return code + "\n\n" + (ROOT / "run_c3.py").read_text(encoding="utf8")


def main():
    original = json.loads(former.ORIGINAL.read_text(encoding="utf8"))
    engine = json.loads(former.ENGINE.read_text(encoding="utf8"))
    params_file, = former.ARCHIVE.rglob("best_hyperparams_sota_q1.json")
    best = json.loads(params_file.read_text(encoding="utf8"))
    dl = former.source(original, 6)
    keep = {"VATPCNNAttnLSTM", "BiLSTMAttention", "TCNBlock", "TCNRegressor",
            "GRURegressor", "train_eval_dl_model", "build_dl_from_params"}
    model_code = "\n\n".join(ast.get_source_segment(dl, node) for node in ast.parse(dl).body
                             if getattr(node, "name", None) in keep)
    # Preserve Q1's SmoothL1 objective and epoch budget. Log ETA stays signed here.
    model_code = model_code.replace("np.maximum(0.0, np.concatenate(es_preds)[inv_es])",
                                    "np.concatenate(es_preds)[inv_es]")
    model_code = model_code.replace("np.maximum(0.0, np.concatenate(opt_preds)[inv_opt])",
                                    "np.concatenate(opt_preds)[inv_opt]")
    reference = {}
    for path in (PRIOR / "results").glob("*/metrics.csv"):
        with path.open(encoding="utf8", newline="") as handle:
            for row in csv.DictReader(handle):
                if row["split"] == "Eval_C3":
                    reference[row["fold"], int(row["seed"]), row["candidate"]] = float(row["fit_predict_sec"])
    runner = build_runner()
    jobs = []
    cpu_load = dict.fromkeys(CPU, 0.0)
    gpu_load = dict.fromkeys(GPU, 0.0)
    for fold in (3, 2, 1):
        for profile, models in PROFILES.items():
            for index, seed in enumerate((42, 100, 999)):
                device = "gpu" if profile not in TABULAR and index == fold - 1 else "cpu"
                timings = {name: reference[(f"Fold_{fold}", seed, name)] for name in models}
                estimate = round(sum(timings.values()) * 1.30 + 1800)
                if device == "gpu":
                    account = min(GPU, key=gpu_load.get)
                    gpu_load[account] += estimate
                else:
                    account = min(CPU, key=lambda name: cpu_load[name] / CPU[name])
                    cpu_load[account] += estimate
                name = f"{profile}-f{fold}-s{seed}"
                dest = ROOT / name
                dest.mkdir(exist_ok=True)
                config = former.source(engine, 1) + (
                    f"\nBENCH_SEED = {seed}\nBENCH_FOLD = 'Fold_{fold}'\nBENCH_DEVICE = {device!r}\n"
                    f"BENCH_MODELS = {models!r}\nBEST_PARAMS = {best!r}\n"
                    f"DL_EPOCHS = 15\nDL_PATIENCE = 3\nSEQ_LEN = 12\n"
                )
                parts = [former.cell(
                    f"# DS317 paper models on C3 | {name}\n"
                    "Preprocessing and log1p target from C3. Fixed Optuna Q1 parameters.\n",
                    "markdown"), former.cell(config), former.cell(former.source(engine, 2)),
                    former.cell(model_code), former.cell(runner)]
                notebook = dict(cells=parts, metadata=engine["metadata"], nbformat=4, nbformat_minor=4)
                (dest / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
                slug = f"{account}/ds317-c3-paper-{name}"
                metadata = dict(id=slug, title=f"DS317 C3 Paper {name}", code_file="experiment.ipynb",
                                language="python", kernel_type="notebook", is_private=True,
                                enable_gpu=device == "gpu", enable_internet=False,
                                dataset_sources=["kienvo134/dataset-noaa-rtma-2025",
                                    "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng"],
                                kernel_sources=[], competition_sources=[])
                (dest / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf8")
                jobs.append(dict(folder=name, slug=slug, account=account, device=device,
                                 fold=fold, seed=seed, models=models, profile=profile,
                                 dependency=[], status="pending", predicted_runtime_sec=estimate,
                                 source_evidence={"prior_sota_fit_predict_sec": timings,
                                                  "rule": "1.30 × archived model time plus 1800s C3 prep"},
                                 pushed_at=None, check_at=None, last_api_check=None, retries=0))
    (ROOT / "queue.json").write_text(json.dumps(jobs, indent=2), encoding="utf8")
    print(f"Compiled {len(jobs)} notebooks")


if __name__ == "__main__":
    main()
