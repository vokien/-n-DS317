"""Build six validation-only search shards and nine transfer notebooks."""
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
TEMPLATE=ROOT.parent/"17_C3_ETA_Refinement"
sys.path.insert(0,str(TEMPLATE))
import build as base

ACCOUNTS=(*base.ACCOUNTS,"trnhnglnh")
SEEDS=(42,100,999)


def build_job(phase,fold,seed,owner,shard=None,winner=None):
    nb=base.xgb_notebook(fold,seed,"checkpoints")
    stem=f"tune-{shard}" if phase=="tune" else f"eval-f{fold}-s{seed}"
    slug=f"{owner}/ds317-c3-optuna30-{stem}"
    path=ROOT/stem
    path.mkdir(exist_ok=True)
    cfg=f"\nPHASE={phase!r}\nSHARD={shard!r}\nWINNER={winner!r}\n"
    base.write_cell(nb,1,base.source(nb,1)+cfg)
    code=base.source(nb,2)
    anchor='        for m_name in pending_models:\n'
    hook='''        if PHASE == "tune":
            run_optuna_fold(x_fit, y_fit_tr, x_val_clean, y_vc_tr,
                            df_val_clean_4["Target_Hours"].to_numpy(dtype=float),
                            None, None, seed_val, f_name)
        else:
            run_optuna_fold(x_fit, y_fit_tr, x_val_clean, y_vc_tr,
                            df_val_clean_4["Target_Hours"].to_numpy(dtype=float),
                            x_eval, df_ev_4["Target_Hours"].to_numpy(dtype=float), seed_val, f_name)
        return

'''
    base.write_cell(nb,2,base.edit(code,anchor,hook+anchor))
    run=base.source(nb,3)
    run=run[:run.index('    stage = Path("/kaggle/working/metrics.partial.csv")')]
    handler=(ROOT/"fold_runner.py.txt").read_text(encoding="utf-8-sig")
    base.write_cell(nb,3,handler+"\n"+run)
    nb["cells"][0]["source"]=[f"# C3 XGBoost Optuna · {stem}\n"]
    (path/"experiment.ipynb").write_text(json.dumps(nb,ensure_ascii=False),encoding="utf8")
    meta=base.load(TEMPLATE/f"checkpoints-f{fold}-s{seed}"/"kernel-metadata.json")
    meta.update(id=slug,title=f"DS317 C3 Optuna30 {stem}")
    (path/"kernel-metadata.json").write_text(json.dumps(meta,indent=2),encoding="utf8")
    runtime=(2400+1400*fold)*(4 if phase=="tune" else 2)
    return dict(folder=stem,slug=slug,account=owner,kind=phase,fold=fold,seed=seed,
                status="pending",device="cpu",dependency=[] if phase=="tune" else [f"tune-{i}" for i in range(6)],
                predicted_runtime_sec=runtime,
                source_evidence="C3 checkpoints fold runtime scaled by number of XGBoost fits")


def build_search():
    jobs=[build_job("tune",1,42,ACCOUNTS[i],shard=i) for i in range(6)]
    (ROOT/"queue.json").write_text(json.dumps(jobs,indent=2),encoding="utf8")
    return jobs


if __name__=="__main__":
    build_search()
