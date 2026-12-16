"""Build four standalone Kaggle notebooks from the C3 Fold 1 TPE notebook."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "22_C3_Optuna_TPE"
BASE = SOURCE / "C3_XGBoost_Optuna_TPE_Fold1.ipynb"
OWNERS = {("XGBoost", 2): "kienvo134", ("XGBoost", 3): "kien1344",
          ("RandomForest", 2): "kienvo134", ("RandomForest", 3): "kien1344"}


def write_cell(notebook, index, code):
    compile(code, f"cell {index}", "exec")
    notebook["cells"][index].update(source=code.splitlines(keepends=True),
                                    outputs=[], execution_count=None)


def replace(code, old, new):
    if code.count(old) != 1:
        raise ValueError(f"Expected one source anchor: {old}")
    return code.replace(old, new)


def build(model, fold):
    notebook = json.loads(BASE.read_text(encoding="utf8"))
    kind = "xgb" if model == "XGBoost" else "rf"
    stem = f"{kind}-fold{fold}"
    batch_size = 30
    folder = ROOT / stem
    folder.mkdir(exist_ok=True)
    config = "".join(notebook["cells"][1]["source"])
    config = replace(config, "ONE_FOLD = 'Fold_1'", f"ONE_FOLD = 'Fold_{fold}'")
    config = replace(config, "MAX_TRIALS_THIS_RUN = 5", f"MAX_TRIALS_THIS_RUN = {batch_size}")
    config += f"\nSTUDY_NAME = 'c3-{kind}-fold{fold}-tpe'\n"
    config += '''
# An explicit path takes precedence. With one attached prior notebook, discover
# that notebook's SQLite output automatically.
if IS_KAGGLE and not RESUME_CHECKPOINT:
    from pathlib import Path
    checkpoints = list(Path("/kaggle/input").rglob("optuna_checkpoint.sqlite3"))
    if len(checkpoints) > 1:
        raise ValueError("Multiple checkpoints found. Set RESUME_CHECKPOINT explicitly.")
    if checkpoints:
        RESUME_CHECKPOINT = str(checkpoints[0])
'''
    write_cell(notebook, 1, config)
    runner = "".join(notebook["cells"][3]["source"])
    runner = replace(runner, 'study_name="c3-xgboost-fold1-tpe"', "study_name=STUDY_NAME")
    # Checkpoints contain exactly one study. Reject a foreign fold/model before
    # create_study could initialize a second study inside that restored database.
    anchor = "    storage = optuna.storages.RDBStorage"
    before, after = runner.split(anchor, 1)
    runner = before + '''    if live_db.exists():
        with closing(sqlite3.connect(live_db)) as source:
            names = {row[0] for row in source.execute("SELECT study_name FROM studies")}
        if names != {STUDY_NAME}:
            raise ValueError(f"Checkpoint contains {sorted(names)}, expected {STUDY_NAME}")
''' + anchor + after
    if model == "RandomForest":
        engine = "".join(notebook["cells"][2]["source"])
        engine = replace(engine, '''        tune_with_checkpoint(x_fit, y_fit_tr, x_val_clean, y_vc_tr, target_valid,
                             seed_val, f_name, (fit_hash, val_hash))
''', '''        tune_rf_with_checkpoint(x_fit, y_fit_tr, x_val_clean, target_valid,
                                seed_val, f_name, (fit_hash, val_hash))
''')
        write_cell(notebook, 2, engine)
        runner = replace(runner, 'best_iteration=t.user_attrs["best_iteration"]',
                         'best_iteration=t.user_attrs.get("best_iteration")')
        start = runner.index("def tune_with_checkpoint(")
        end = runner.index('"""Waiting features', start)
        handler = (ROOT / "rf_tpe_runner.py.txt").read_text(encoding="utf-8-sig")
        runner = runner[:start] + handler + "\n\n" + runner[end:]
    write_cell(notebook, 3, runner)
    notebook["cells"][0]["source"] = [
        f"# C3 + {model} · Optuna TPE Fold {fold}\n", "\n",
        f"Tìm 30 cấu hình theo macro MAE giờ trên Val_ES, tối đa {batch_size} trial mỗi phiên.\n",
        "Gắn output của phiên trước để khôi phục SQLite và tiếp tục cùng study.\n",
    ]
    file = f"C3_{model}_Optuna_TPE_Fold{fold}.ipynb"
    (folder / file).write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
    metadata = json.loads((SOURCE / "kernel-metadata.json").read_text(encoding="utf8"))
    metadata.update(id=f"{OWNERS[model,fold]}/ds317-c3-{kind}-tpe-fold-{fold}",
                    title=f"DS317 C3 {kind.upper()} TPE Fold {fold}", code_file=file)
    (folder / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf8")
    print(folder.name, file)


if __name__ == "__main__":
    for model, fold in OWNERS:
        build(model, fold)
