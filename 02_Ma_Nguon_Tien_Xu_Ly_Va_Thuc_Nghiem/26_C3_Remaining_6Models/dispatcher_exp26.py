"""Run the Exp 26 queue across all 10 Kaggle accounts using shared dispatcher."""

from __future__ import annotations

import msvcrt
import shutil
import sys
import tempfile
from pathlib import Path


EXP26_ROOT = Path(__file__).resolve().parent
DOT24_ROOT = EXP26_ROOT.parent / "24_C3_Baseline7_Upgrades"
sys.path.insert(0, str(DOT24_ROOT))

import dispatcher  # noqa: E402


def cleanup_temp_kaggle_homes() -> None:
    """Remove temporary isolated HOME directories after dispatching."""
    tmp_dir = Path(tempfile.gettempdir())
    for item in tmp_dir.glob("kaggle_home_*"):
        if item.is_dir():
            shutil.rmtree(item, ignore_errors=True)


def main() -> None:
    """Bind dispatcher to Exp 26 workspace and run queue_exp26.json."""
    lock_path = EXP26_ROOT / ".dispatcher_exp26.lock"
    with lock_path.open("a+b") as lock_file:
        lock_file.seek(0)
        try:
            msvcrt.locking(lock_file.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as exc:
            raise RuntimeError(
                "Another dispatcher_exp26.py instance is already running."
            ) from exc
        dispatcher.ROOT = EXP26_ROOT
        dispatcher.ACCOUNTS_FILE = DOT24_ROOT / "accounts.json"
        q_path = EXP26_ROOT / "queue_exp26.json"
        s_path = EXP26_ROOT / "dispatch_state_exp26.json"
        try:
            dispatcher.run_stage("exp26", q_path, s_path, auto_eval=False)
        finally:
            cleanup_temp_kaggle_homes()
            lock_file.seek(0)
            msvcrt.locking(lock_file.fileno(), msvcrt.LK_UNLCK, 1)


if __name__ == "__main__":
    main()
