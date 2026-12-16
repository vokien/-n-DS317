"""Generate fold/seed Kaggle jobs from the archived Optuna Q1 notebook."""
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGINAL = ROOT.parent / "07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1" / "run-kichbang.ipynb"
ENGINE = next(ROOT.parent.glob("04_*/*ket-hop-cac*.ipynb"))
ARCHIVE = next((ROOT.parents[1] / "05_Output_Cac_Notebook").glob("12_Tai_Lap*"))
PROFILES = {
    "tabular": ("LightGBM", "XGBoost", "CatBoost", "RandomForest", "Stacked_Ensemble_GBDT"),
    "dl-a": ("VATP_CNN_Attn_LSTM", "GRU"),
    "dl-b": ("TCN", "BiLSTM_Attention"),
}


def source(notebook, index):
    return "".join(notebook["cells"][index]["source"])


def cell(code, kind="code"):
    result = {"cell_type": kind, "metadata": {}, "source": code.splitlines(keepends=True)}
    if kind == "code":
        compile(code, "generated_notebook", "exec")
        result.update(execution_count=None, outputs=[])
    return result


def main():
    original = json.loads(ORIGINAL.read_text(encoding="utf8"))
    engine = json.loads(ENGINE.read_text(encoding="utf8"))
    params_file, = ARCHIVE.rglob("best_hyperparams_sota_q1.json")
    best = json.loads(params_file.read_text(encoding="utf8"))
    assert set(best) == {name for models in PROFILES.values() for name in models
                         if name != "Stacked_Ensemble_GBDT"}
    dl = source(original, 6)
    nodes = ast.parse(dl).body
    keep = {"VATPCNNAttnLSTM", "BiLSTMAttention", "TCNBlock", "TCNRegressor",
            "GRURegressor", "train_eval_dl_model", "build_dl_from_params"}
    model_code = "\n\n".join(ast.get_source_segment(dl, node) for node in nodes
                             if getattr(node, "name", None) in keep)
    run = (ROOT / "benchmark.py").read_text(encoding="utf8")
    jobs = []
    for fold in (1, 2, 3):
        for profile, models in PROFILES.items():
            for seed in (42, 100, 999):
                job = f"{profile}-f{fold}-s{seed}"
                owner = "tuankietquach"
                device = "gpu" if (profile, seed) in {("dl-a", 42), ("dl-b", 100)} else "cpu"
                folder = ROOT / job
                folder.mkdir(exist_ok=True)
                config = source(engine, 1) + (
                    f"\nBENCH_SEED = {seed}\nBENCH_FOLD = 'Fold_{fold}'\n"
                    f"BENCH_MODELS = {models!r}\n"
                    f"BEST_PARAMS = {best!r}\nDL_EPOCHS = 15\nDL_PATIENCE = 3\nSEQ_LEN = 12\n"
                )
                parts = [cell(
                    f"# DS317 paper-model benchmark | {job}\n"
                    "Fixed Q1 Optuna parameters. Future-quarter Eval with full and C3-common rows.\n",
                    "markdown"),
                    cell(config), cell(source(engine, 2)),
                    cell(model_code), cell(run)]
                notebook = dict(cells=parts, metadata=engine["metadata"],
                                nbformat=4, nbformat_minor=4)
                (folder / "experiment.ipynb").write_text(
                    json.dumps(notebook, ensure_ascii=False), encoding="utf8")
                slug = f"{owner}/ds317-sota-exp-{job}"
                metadata = dict(
                    id=slug, title=f"DS317 SOTA Exp {job}", code_file="experiment.ipynb",
                    language="python", kernel_type="notebook", is_private=True,
                    enable_gpu=device == "gpu", enable_internet=False,
                    dataset_sources=[
                        "kienvo134/dataset-noaa-rtma-2025",
                        "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng",
                    ],
                    kernel_sources=[], competition_sources=[],
                )
                (folder / "kernel-metadata.json").write_text(
                    json.dumps(metadata, indent=2), encoding="utf8")
                jobs.append(dict(folder=job, slug=slug, account=owner, dependency=[],
                                 status="pending", fold=fold, seed=seed, profile=profile,
                                 models=models, device=device))
    (ROOT / "queue.json").write_text(json.dumps(jobs, indent=2), encoding="utf8")
    print(f"Compiled {len(jobs)} notebook jobs")


if __name__ == "__main__":
    main()
