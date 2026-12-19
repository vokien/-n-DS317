"""Generate the standalone Kaggle notebook from the validated C3 engine."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "21_C3_Optuna_Transfer"

notebook = json.loads((SOURCE / "tune-0" / "experiment.ipynb").read_text(encoding="utf8"))


def write_cell(i, source):
    compile(source, f"cell {i}", "exec")
    notebook["cells"][i].update(source=source.splitlines(keepends=True), outputs=[], execution_count=None)


config = "".join(notebook["cells"][1]["source"])
config = config[:config.index("\nPHASE =")] if "\nPHASE =" in config else config[:config.index("\nPHASE=")]
write_cell(1, config + '''
TOTAL_TRIALS = 30
MAX_TRIALS_THIS_RUN = 5
TPE_SEED = 317
TPE_STARTUP_TRIALS = 10
# On a new Kaggle runtime, set the exact path to the attached checkpoint.
# Example: "/kaggle/input/notebooks/<owner>/<notebook>/optuna_checkpoint.sqlite3"
RESUME_CHECKPOINT = ""
''')
engine = "".join(notebook["cells"][2]["source"])
start = engine.index('        if PHASE == "tune":')
stop = engine.index("        for m_name in pending_models:", start)
hook = '''        target_valid = df_val_clean_4["Target_Hours"].to_numpy(dtype=float)
        _, fit_hash = alignment_hash(df_fit_4, df_fit_4["Target_Hours"].to_numpy(dtype=float))
        _, val_hash = alignment_hash(df_val_clean_4, target_valid)
        tune_with_checkpoint(x_fit, y_fit_tr, x_val_clean, y_vc_tr, target_valid,
                             seed_val, f_name, (fit_hash, val_hash))
        return

'''
write_cell(2, engine[:start] + hook + engine[stop:])
run = "".join(notebook["cells"][3]["source"])
run = run[run.index('"""Waiting features'):]
handler = (ROOT / "tpe_runner.py.txt").read_text(encoding="utf-8-sig")
write_cell(3, handler + "\n" + run)
notebook["cells"][0]["source"] = [
    "# C3 + XGBoost · Optuna TPE trên Fold 1\n",
    "\n",
    "Một study tuần tự, seed 42, mục tiêu macro MAE giờ trên Val_ES.\n",
    "Mỗi lượt Kaggle chạy tối đa 5 trial mặc định, tới tổng cộng 30 trial thành công.\n",
    "Để tiếp tục trên máy Kaggle mới, gắn output đã lưu của lượt trước và đặt RESUME_CHECKPOINT.\n",
    "Checkpoint khôi phục study giữa các trial. Trial dang dở được ghi lỗi và chạy trial thay thế.\n",
]
filename = "C3_XGBoost_Optuna_TPE_Fold1.ipynb"
(ROOT / filename).write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
meta = json.loads((SOURCE / "tune-0" / "kernel-metadata.json").read_text(encoding="utf8"))
meta.update(id="kienvo134/ds317-c3-optuna-tpe-fold1", title="DS317 C3 Optuna TPE Fold 1", code_file=filename)
(ROOT / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf8")
print(filename)
