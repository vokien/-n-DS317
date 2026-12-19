import os
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SLUG = "kienvo134/ds317-ensemble-c3-q4"
OUTPUT = ROOT / "results"

def call(*args):
    return subprocess.run(
        ["kaggle", *args], text=True, encoding="utf8",
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120,
    )

def main():
    start = time.monotonic()
    failures = 0
    while True:
        result = call("kernels", "status", SLUG)
        elapsed = round(time.monotonic() - start)
        status = result.stdout.strip()
        print(
            f"[{time.strftime('%H:%M:%S')}] PID={os.getpid()} "
            f"{SLUG} {status} elapsed={elapsed}s next=20s",
            flush=True,
        )
        if result.returncode == 0:
            failures = 0
            if re.search(r"\bcomplete\b", status, re.I):
                OUTPUT.mkdir(exist_ok=True)
                download = call("kernels", "output", SLUG, "-p", str(OUTPUT))
                print(download.stdout)
                if download.returncode or not all(
                    (OUTPUT / name).is_file()
                    for name in ("ensemble_metrics.csv", "ensemble_trip_tests.csv")
                ):
                    raise SystemExit("Expected outputs missing")
                return
            if re.search(r"\b(error|cancelled|failed)\b", status, re.I):
                raise SystemExit(status)
        else:
            failures += 1
            if failures >= 4 or re.search(r"\b(401|403|404)\b", status):
                raise SystemExit(status)
        if elapsed >= 3600:
            raise SystemExit("Timed out")
        time.sleep(20)

if __name__ == "__main__":
    main()
