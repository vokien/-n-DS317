"""Download each finished Kaggle job once while the queue is active."""
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def collect(folder):
    metadata = json.loads((folder / "kernel-metadata.json").read_text(encoding="utf8"))
    slug = metadata["id"]
    env = os.environ.copy()
    if slug.startswith("kien1344/"):
        env["KAGGLE_API_TOKEN"] = env["KAGGLE_CPU_KERNEL_TOKEN"]
    dest = ROOT / "results" / folder.name
    if (dest / "metrics.csv").is_file():
        return True
    status = subprocess.run(
        ["kaggle", "kernels", "status", slug], capture_output=True,
        text=True, encoding="utf8", errors="replace", timeout=60, env=env,
    )
    if status.returncode:
        return False
    if "KernelWorkerStatus.COMPLETE" not in status.stdout:
        return False
    result = subprocess.run(
        ["kaggle", "kernels", "output", slug, "-p", str(dest), "--force"],
        capture_output=True, text=True, encoding="utf8", errors="replace",
        timeout=120, env=env,
    )
    if result.returncode == 0 and (dest / "metrics.csv").is_file():
        print(f"RESULT_READY {slug}", flush=True)
        return True
    return False

def main():
    start = time.monotonic()
    jobs = json.loads((ROOT / "queue.json").read_text(encoding="utf8"))["jobs"]
    pending = [Path(job["folder"]) for job in jobs]
    with ThreadPoolExecutor(max_workers=2) as pool:
        while pending:
            finished = list(pool.map(collect, pending))
            pending = [p for p, done in zip(pending, finished) if not done]
            elapsed = int(time.monotonic() - start)
            print(f"[{time.strftime('%H:%M:%S')}] PID={os.getpid()} "
                  f"pending_outputs={len(pending)} elapsed={elapsed}s "
                  "next=180s", flush=True)
            if elapsed >= 28800:
                raise SystemExit("Output collection deadline reached")
            if pending:
                time.sleep(180)

if __name__ == "__main__":
    main()
