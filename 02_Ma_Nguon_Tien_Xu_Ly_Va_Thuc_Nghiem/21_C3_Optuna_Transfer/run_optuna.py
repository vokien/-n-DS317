"""Dispatch search shards; release transfer jobs when all 30 trials are available."""
import argparse
import csv
import json
import math
import msvcrt
from statistics import mean

from build_optuna import ACCOUNTS, ROOT, SEEDS, base, build_job
import dispatch as d


def collect(job):
    name="trials.json" if job["kind"]=="tune" else "metrics.csv"
    folder=ROOT/"results"/job["folder"]
    if not (folder/name).is_file():
        d.api.api(job["account"],"output",d.ref(job),"-p",str(folder),
                  "--file-pattern","^"+name.replace(".","[.]")+"$")
    if not (folder/name).is_file():
        raise RuntimeError(f"Missing {name} for {job['slug']}")


def release_transfer(jobs):
    tune=[j for j in jobs if j["kind"]=="tune"]
    if len(tune)!=6 or any(j["status"]!="collected" for j in tune):
        return []
    trials=[row for j in tune for row in base.load(ROOT/"results"/j["folder"]/"trials.json")]
    expected={(s,t) for s in range(6) for t in range(5)}
    if len(trials)!=30 or {(r["shard"],r["trial"]) for r in trials}!=expected or not all(
        math.isfinite(r["score"]) for r in trials
    ):
        raise ValueError("Expected 30 distinct, finite validation trial scores")
    sorted_trials=sorted(trials,key=lambda r:(r["score"],r["shard"],r["trial"]))
    (ROOT/"results"/"all_trials.json").write_text(json.dumps(sorted_trials,indent=2),encoding="utf8")
    winner=sorted_trials[0]
    (ROOT/"results"/"winner.json").write_text(json.dumps(winner,indent=2),encoding="utf8")
    return [build_job("eval",fold,seed,ACCOUNTS[i%len(ACCOUNTS)],winner=winner["params"])
            for i,(fold,seed) in enumerate((f,s) for f in (1,2,3) for s in SEEDS)]


def report(jobs):
    values={}
    for job in jobs:
        if job["kind"]!="eval" or job["status"]!="collected":
            continue
        with (ROOT/"results"/job["folder"]/"metrics.csv").open(encoding="utf-8-sig",newline="") as f:
            for row in csv.DictReader(f):
                values[job["fold"],job["seed"],row["candidate"]]=tuple(float(row[col]) for col in d.SCORES)
    if not any(j["kind"]=="eval" for j in jobs):
        return
    lines=["# C3 XGBoost Optuna Fold 1","",
           "MAE (giờ) trên Eval, trung bình đều theo seed 42, 100, 999."]
    for fold in (1,2,3):
        lines+=["",f"## Fold {fold}","",
                "| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |",
                "|---|---:|---:|---:|---:|---:|"]
        for name in ("C3 XGB baseline","C3 XGB Optuna Fold 1"):
            keys=[(fold,seed,name) for seed in SEEDS]
            missing=[str(key[1]) for key in keys if key not in values]
            label=name+(" · thiếu seed "+", ".join(missing) if missing else "")
            cells=(["Chưa đủ dữ liệu"]*5 if missing else
                   [f"{mean(col):.3f}".replace(".",",") for col in zip(*(values[k] for k in keys))])
            lines.append("| "+" | ".join([label,*cells])+" |")
    dest=ROOT/"results"/"tong_hop_mae.md"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text("\n".join(lines)+"\n",encoding="utf8")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--submit-only",action="store_true")
    args=parser.parse_args()
    if (ROOT/"BATCH_SUSPENDED").exists():
        raise SystemExit("RandomSampler batch suspended.")
    d.ROOT=d.api.ROOT=ROOT
    d.api.STATE=ROOT/"dispatch_state.json"
    d.ACCOUNTS=ACCOUNTS
    d.SLOTS=dict.fromkeys(ACCOUNTS,2)
    d.collect=collect
    d.merge_rf=lambda jobs: None
    d.write_report=report
    fill=d.fill

    def predictive_fill(jobs,blocked):
        pending={j["folder"] for j in jobs if j["status"]=="pending"}
        sent=fill(jobs,blocked)
        for job in jobs:
            if job["folder"] in pending and job["status"]=="submitted":
                job["check_at"]=job["pushed_at"]+job["predicted_runtime_sec"]
        if sent:
            d.api.manifest_save(jobs)
        return sent

    d.fill=predictive_fill
    with (ROOT/".dispatch.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        jobs=base.load(d.api.STATE if d.api.STATE.exists() else ROOT/"queue.json")
        d.api.command=d.command_for(d.credentials(ACCOUNTS))
        d.api.manifest_save(jobs)
        if args.submit_only:
            blocked={}
            while d.fill(jobs,blocked):
                pass
            return
        d.watch(jobs)
        if not any(j["kind"]=="eval" for j in jobs):
            next_jobs=release_transfer(jobs)
            if next_jobs:
                jobs.extend(next_jobs)
                d.api.manifest_save(jobs)
                d.watch(jobs)


if __name__=="__main__":
    main()

