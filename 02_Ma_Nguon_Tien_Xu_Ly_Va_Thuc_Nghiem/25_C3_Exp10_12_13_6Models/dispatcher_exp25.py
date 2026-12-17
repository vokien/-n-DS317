"""Run the Exp 25 queue across all 10 Kaggle accounts using shared dispatcher."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path


EXP25_ROOT = Path(__file__).resolve().parent
DOT24_ROOT = EXP25_ROOT.parent / "24_C3_Baseline7_Upgrades"
sys.path.insert(0, str(DOT24_ROOT))

import dispatcher  # noqa: E402


def cleanup_temp_kaggle_homes() -> None:
    """Remove temporary isolated HOME directories after dispatching."""
    tmp_dir = Path(tempfile.gettempdir())
    for item in tmp_dir.glob("kaggle_home_*"):
        if item.is_dir():
            shutil.rmtree(item, ignore_errors=True)


def main() -> None:
    """Bind dispatcher to Exp 25 workspace and run queue_exp25.json."""
    dispatcher.ROOT = EXP25_ROOT
    dispatcher.ACCOUNTS_FILE = DOT24_ROOT / "accounts.json"
    q_path = EXP25_ROOT / "queue_exp25.json"
    s_path = EXP25_ROOT / "dispatch_state_exp25.json"
    try:
        dispatcher.run_stage("exp25", q_path, s_path, auto_eval=False)
    finally:
        cleanup_temp_kaggle_homes()


if __name__ == "__main__":
    main()
