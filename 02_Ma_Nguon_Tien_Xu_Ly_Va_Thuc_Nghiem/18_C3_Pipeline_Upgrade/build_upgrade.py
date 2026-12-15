"""Build the 27 private single-fold C3 upgrade notebooks."""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREVIOUS = ROOT.parent / "17_C3_ETA_Refinement"
sys.path.insert(0, str(PREVIOUS))
import build as c3

ACCOUNTS = ("kienvo134", "kien1344", "tuankietquach", "locdovan211",
            "locdovan", "trnhnglnh", "liem2006")
ASSIGNMENT = (
    ("11 12", "21", "31"),
    ("13", "22 23", "32"),
    ("21", "31", "33 11"),
    ("22 23", "32", "12"),
    ("31", "33 11", "13"),
    ("32", "12", "21 22"),
    ("33", "13", "23"),
)


def build_notebook(kind, fold, seed):
    notebook = c3.xgb_notebook(fold, seed, kind)
    engine = c3.source(notebook, 2)
    run = c3.source(notebook, 3)
    helpers = (ROOT / "upgrade_features.py.txt").read_text(encoding="utf-8-sig")
    if kind == "weighted":
        engine = c3.edit(engine, "train = xgb.DMatrix(x_fit, label=y_fit)",
                         "train = xgb.DMatrix(x_fit, label=y_fit, weight=training_weights(y_fit))")
    elif kind == "ais":
        run = c3.edit(run, "if REFINEMENT == 'waiting':\n            add_waiting_history(transformed)",
                      "if REFINEMENT == 'ais':\n            add_approach_quality(transformed)")
    else:
        engine = c3.edit(engine, 'if REFINEMENT == "checkpoints":',
                         'if REFINEMENT == "disagreement":')
        start = engine.index('                    candidates += [("three_checkpoint"')
        end = engine.index("                for name, pred in candidates:", start)
        engine = engine[:start] + """                    alternate_cal = np.einsum("ij,ij->i", cal_pred, weights[bins_cal])
                    alternate_eval = np.einsum("ij,ij->i", ev_pred, weights[bins_ev])
                    global_mix, grouped_mix = disagreement_blend(
                        y_vcal_true, control_cal, alternate_cal, control, alternate_eval)
                    candidates += [("three_checkpoint", alternate_eval),
                                   ("disagreement_global_mix", global_mix),
                                   ("disagreement_grouped_mix", grouped_mix)]
""" + engine[end:]
    c3.write_cell(notebook, 2, engine)
    c3.write_cell(notebook, 3, helpers + "\n\n" + run)
    return notebook


def main():
    previous_jobs = c3.load(PREVIOUS / "dispatch_state.json")
    reference = {(j["kind"], j["fold"], j["seed"]): j for j in previous_jobs
                 if j["kind"] != "rf"}
    jobs = []
    for owner, groups in zip(ACCOUNTS, ASSIGNMENT):
        for kind, combos in zip(("weighted", "ais", "disagreement"), groups):
            for combo in combos.split():
                fold = int(combo[0])
                seed = (42, 100, 999)[int(combo[1]) - 1]
                ref = reference["waiting" if kind == "ais" else "checkpoints", fold, seed]
                folder = f"{kind}-f{fold}-s{seed}"
                dest = ROOT / folder
                dest.mkdir(exist_ok=True)
                notebook = build_notebook(kind, fold, seed)
                notebook["cells"][0]["source"] = [f"# DS317 C3 upgrade {folder}\n"]
                (dest / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
                slug = f"{owner}/ds317-c3-upgrade-{folder}"
                meta = c3.load(PREVIOUS / ref["folder"] / "kernel-metadata.json")
                meta.update(id=slug, title=f"DS317 C3 Upgrade {folder}")
                (dest / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf8")
                job = copy.copy(ref)
                job.update(folder=folder, slug=slug, account=owner, kind=kind, status="pending",
                           pushed_at=None, check_at=None, last_api_check=None, version=None,
                           source_evidence=f"Prior C3 CPU run {ref['slug']}")
                jobs.append(job)
    assert len({(j["kind"], j["fold"], j["seed"]) for j in jobs}) == len(jobs) == 27
    (ROOT / "queue.json").write_text(json.dumps(jobs, indent=2), encoding="utf8")
    print(f"Compiled {len(jobs)} notebooks")


if __name__ == "__main__":
    main()
