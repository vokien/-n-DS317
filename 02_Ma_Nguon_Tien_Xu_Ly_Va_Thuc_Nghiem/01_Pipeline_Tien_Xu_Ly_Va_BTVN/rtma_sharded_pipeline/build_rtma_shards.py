"""Build 15 RTMA 2025 shard notebooks and 1 Aggregator notebook for Kaggle."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
SOURCE_NB = (
    ROOT.parent / "DS317_05_Tich_Hop_Thoi_Tiet_RTMA_2025.ipynb"
)
OWNER = "kienvo134"
DATASET_AIS = "kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng"
AGGREGATOR_SLUG = "kienvo134/t-i-d-li-u-th-i-ti-t"
AGGREGATOR_TITLE = "Tải dữ liệu thời tiết"

# 15 shards = 3 full waves of 5 concurrent CPU Save Commits on kienvo134
QUARTER_SHARD_PLAN: list[tuple[str, int]] = [
    ("q1", 3),
    ("q2", 4),
    ("q3", 4),
    ("q4", 4),
]

SHARD_STREAM_CELL = '''"""Cell 6: Sharded RTMA streaming with LRU GRIB cache and exact row_id."""

from collections import OrderedDict

DOM_ID_TO_CFG = {
    dom_id: (dom_name, tpl) for dom_name, dom_id, tpl in DOMAIN_PRIORITY
}
MAX_LRU_GRIDS = 96


def _fetch_needed_weather_hours_cached(
    eccodes_mod: object,
    needed_pairs: list[tuple[int, int]],
    lru_cache: OrderedDict,
) -> tuple[dict, int]:
    """Fetch missing (hour_int, dom_id) grids while reusing LRU boundary hours."""
    to_fetch: list[tuple[int, int]] = []
    out: dict = {}
    for pair in needed_pairs:
        if pair in lru_cache:
            lru_cache.move_to_end(pair)
            out[pair] = lru_cache[pair]
        else:
            to_fetch.append(pair)

    if to_fetch:
        def worker(
            pair: tuple[int, int],
        ) -> tuple[tuple[int, int], dict | None]:
            hr_h, dom_id = pair
            dom_name, tpl = DOM_ID_TO_CFG[dom_id]
            hr_dt = dt.datetime(1970, 1, 1) + dt.timedelta(hours=int(hr_h))
            arrs = fetch_hour_domain_arrays(
                eccodes_mod, hr_dt, dom_name, tpl
            )
            return pair, arrs

        with ThreadPoolExecutor(max_workers=MAX_HTTP_WORKERS) as pool:
            futs = [pool.submit(worker, p) for p in to_fetch]
            for fut in as_completed(futs):
                pair, arrs = fut.result()
                out[pair] = arrs
                lru_cache[pair] = arrs
                lru_cache.move_to_end(pair)
                while len(lru_cache) > MAX_LRU_GRIDS:
                    lru_cache.popitem(last=False)

    return out, len(to_fetch)


def process_quarter_shard_streaming(
    split_name: str,
    shard_idx: int,
    num_shards: int,
    eccodes_mod: object,
    domain_gds: dict,
) -> dict:
    """Process contiguous batches [b_start, b_end) of q{1..4}.parquet."""
    src_path = find_split_path(split_name)
    if not os.path.exists(src_path):
        raise FileNotFoundError(
            f"Missing input Parquet for {split_name}: {src_path}"
        )

    parts_dir = os.path.join(OUTPUT_WEATHER_DIR, "parts")
    os.makedirs(parts_dir, exist_ok=True)
    part_tag = f"{split_name}_part{shard_idx:02d}_of_{num_shards:02d}"
    out_path = os.path.join(parts_dir, f"{part_tag}.parquet")
    meta_path = os.path.join(parts_dir, f"{part_tag}_meta.json")

    pf = pq.ParquetFile(src_path)
    expected_total_rows = int(pf.metadata.num_rows)
    batch_size = 500_000
    total_batches = max(
        1, (expected_total_rows + batch_size - 1) // batch_size
    )
    b_start = (total_batches * shard_idx) // num_shards
    b_end = (total_batches * (shard_idx + 1)) // num_shards

    print(
        f"[{part_tag}] src={src_path} | total_rows={expected_total_rows:,} | "
        f"batches=[{b_start}, {b_end}) / {total_batches}",
        flush=True,
    )

    row_offset = 0
    row_id_start: int | None = None
    row_id_end = 0
    shard_rows = 0
    missing_rows = 0
    dom_counts = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}
    lru_cache: OrderedDict = OrderedDict()

    tmp_out = out_path + ".writing"
    writer = pq.ParquetWriter(
        tmp_out, SCHEMA_WEATHER_SIDECAR, compression="zstd"
    )
    read_cols = list(COLS_AIS_NEEDED)
    try:
        for b_idx, batch in enumerate(
            pf.iter_batches(
                batch_size=batch_size, columns=read_cols, use_threads=True
            )
        ):
            raw_len = len(batch)
            if b_idx < b_start:
                row_offset += raw_len
                continue
            if b_idx >= b_end:
                break

            if row_id_start is None:
                row_id_start = int(row_offset)
            df_ais = normalize_ais_input_batch(
                pa.Table.from_batches([batch]), start_row_id=row_offset
            )
            row_offset += raw_len
            row_id_end = int(row_offset)

            lat = df_ais["latitude"].to_numpy(dtype=np.float64)
            lon = df_ais["longitude"].to_numpy(dtype=np.float64)
            dom_ids, grid_y, grid_x = assign_rtma_domain_and_cells(
                lat, lon, domain_gds
            )

            hours_h = (
                df_ais["base_date_time"]
                .dt.floor("1h")
                .to_numpy()
                .astype("datetime64[h]")
                .astype(np.int64)
            )
            unique_pairs = sorted(
                {
                    (int(h), int(d))
                    for h, d in zip(hours_h, dom_ids)
                    if d > 0
                }
            )
            w_cache, n_fetched = _fetch_needed_weather_hours_cached(
                eccodes_mod, unique_pairs, lru_cache
            )
            df_sidecar = extract_and_engineer_weather(
                df_ais, dom_ids, grid_y, grid_x, w_cache
            )
            tbl_side = pa.Table.from_pandas(
                df_sidecar, schema=SCHEMA_WEATHER_SIDECAR, preserve_index=False
            )
            writer.write_table(tbl_side)

            shard_rows += len(df_sidecar)
            missing_rows += int((df_sidecar["weather_missing_flag"] == 1).sum())
            for did in dom_counts:
                dom_counts[did] += int((df_sidecar["rtma_domain"] == did).sum())

            print(
                f"[{part_tag}] batch {b_idx}/{b_end - 1}: rows={len(df_sidecar):,} "
                f"| total={shard_rows:,} | grids={len(unique_pairs)} "
                f"(fetched={n_fetched})",
                flush=True,
            )
    finally:
        writer.close()

    os.replace(tmp_out, out_path)
    if row_id_start is None:
        row_id_start = expected_total_rows
        row_id_end = expected_total_rows

    meta = {
        "split": split_name,
        "shard_idx": int(shard_idx),
        "num_shards": int(num_shards),
        "b_start": int(b_start),
        "b_end": int(b_end),
        "total_batches": int(total_batches),
        "row_id_start": int(row_id_start),
        "row_id_end": int(row_id_end),
        "num_rows": int(shard_rows),
        "expected_total_rows": int(expected_total_rows),
        "missing_rows": int(missing_rows),
        "missing_pct": round(100.0 * missing_rows / max(1, shard_rows), 4),
        "domain_counts": {str(k): int(v) for k, v in dom_counts.items()},
        "parquet_file": os.path.basename(out_path),
    }
    with open(meta_path, "w", encoding="utf-8") as fp:
        json.dump(meta, fp, indent=2, ensure_ascii=False)
    return meta
'''

AGGREGATOR_CELL_0 = """# DS317_05 Aggregator - Tự kéo Output 15 Shards RTMA 2025 & Tổng hợp Sidecar 4 Quý (`q1..q4.parquet`)

- **Cơ chế tự động kéo output (không cần gắn tay 15 Notebook Inputs):**
  - Với mỗi quý (`q1`: 3 parts, `q2..q4`: mỗi quý 4 parts), notebook kiểm tra `/kaggle/input` trước; phần nào chưa gắn sẵn sẽ **tự gọi Kaggle API (`kaggle kernels output <slug>`)** tải về thư mục tạm, ghép thành `weather_rtma_2025_sidecar/q{1..4}.parquet`, đối chiếu 1-1 với `03_ban_tien_xu_ly_27_thuoc_tinh/q{1..4}.parquet`, rồi **xóa ngay thư mục tạm của quý đó** để không tràn 20 GB `/kaggle/working`.
- **Điều kiện chạy trên Kaggle (`kienvo134/t-i-d-li-u-th-i-ti-t`):**
  1. Bật **Internet ON** trong Notebook Settings và gắn Dataset `kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng`.
  2. Khai báo **Add-ons -> Secrets** trên Kaggle (khuyên dùng `KAGGLE_API_TOKEN`, hoặc cặp `KAGGLE_USERNAME` + `KAGGLE_KEY`; có thể gắn dataset chứa `kaggle.json` vào `/kaggle/input`). Nếu có shard chưa share cho `kienvo134` (ví dụ `lcnguynhubo/ds317-rtma-2025-q4-p02-04`), hãy share `Can View` cho `kienvo134` hoặc thêm Secret `KAGGLE_KEY_<TEN_ACC_IN_HOA>`.
- **Đầu ra:** `weather_rtma_2025_sidecar/{q1,q2,q3,q4}.parquet` (16 cột chuẩn, `row_id` liên tục `0..N-1`) + `rtma_sidecar_manifest.json`.
"""

AGGREGATOR_CELL_1 = '''"""Auto-pull 15 RTMA shard outputs via Kaggle API and merge into q1..q4.parquet."""

import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq


IS_KAGGLE = os.path.exists("/kaggle")
WORK_DIR = Path(
    os.environ.get(
        "RTMA_AGG_WORK_DIR",
        "/kaggle/working" if IS_KAGGLE else "./kaggle_work_rtma_agg",
    )
)
INPUT_ROOT = Path(
    os.environ.get("RTMA_AGG_INPUT_ROOT", "/kaggle/input")
)
DOWNLOAD_DIR = WORK_DIR / "_tmp_shard_downloads"
OUT_DIR = WORK_DIR / "weather_rtma_2025_sidecar"
OUT_DIR.mkdir(parents=True, exist_ok=True)

AUTO_PULL_MISSING = os.environ.get("RTMA_AGG_AUTO_PULL", "1") != "0"
CLEANUP_DOWNLOADS = os.environ.get("RTMA_AGG_KEEP_DOWNLOADS", "0") != "1"

QUARTER_PLAN = {"q1": 3, "q2": 4, "q3": 4, "q4": 4}

SHARD_SLUGS: dict[tuple[str, int], str] = {
    ("q1", 0): "kienvo134/ds317-rtma-2025-q1-p00-03",
    ("q1", 1): "kienvo134/ds317-rtma-2025-q1-p01-03",
    ("q1", 2): "kienvo134/ds317-rtma-2025-q1-p02-03",
    ("q2", 0): "kinhunhch/ds317-rtma-2025-q2-p00-04",
    ("q2", 1): "trnhnglnh/ds317-rtma-2025-q2-p01-04",
    ("q2", 2): "locdovan211/ds317-rtma-2025-q2-p02-04",
    ("q2", 3): "trnhnglnh/ds317-rtma-2025-q2-p03-04",
    ("q3", 0): "liem2006/ds317-rtma-2025-q3-p00-04",
    ("q3", 1): "kinhunhch/ds317-rtma-2025-q3-p01-04",
    ("q3", 2): "kienhuynh22/ds317-rtma-2025-q3-p02-04",
    ("q3", 3): "locdovan211/ds317-rtma-2025-q3-p03-04",
    ("q4", 0): "locdovan/ds317-rtma-2025-q4-p00-04",
    ("q4", 1): "tuankietquach/ds317-rtma-2025-q4-p01-04",
    ("q4", 2): "lcnguynhubo/ds317-rtma-2025-q4-p02-04",
    ("q4", 3): "locdovan211/ds317-rtma-2025-q4-p03-04",
}

SCHEMA_WEATHER_SIDECAR = pa.schema([
    ("row_id", pa.int64()),
    ("mmsi", pa.int64()),
    ("trip_id", pa.string()),
    ("base_date_time", pa.timestamp("us")),
    ("rtma_domain", pa.int8()),
    ("weather_missing_flag", pa.int8()),
    ("rtma_TMP_C", pa.float32()),
    ("rtma_DPT_C", pa.float32()),
    ("rtma_PRES_hpa", pa.float32()),
    ("rtma_VIS_nm", pa.float32()),
    ("rtma_WIND_knots", pa.float32()),
    ("rtma_GUST_knots", pa.float32()),
    ("rtma_wdir_sin", pa.float32()),
    ("rtma_wdir_cos", pa.float32()),
    ("rtma_headwind_knots", pa.float32()),
    ("rtma_crosswind_knots", pa.float32()),
])


def _read_kaggle_secret(client: object, name: str) -> str | None:
    """Safely read one Kaggle UserSecret without failing if absent."""
    if client is None:
        return None
    try:
        val = client.get_secret(name)
        return str(val).strip() if val else None
    except Exception:
        return None


def setup_kaggle_auth() -> dict:
    """Resolve default and optional per-owner Kaggle auth cleanly."""
    secrets_client = None
    if IS_KAGGLE:
        try:
            from kaggle_secrets import UserSecretsClient
            secrets_client = UserSecretsClient()
        except Exception:
            secrets_client = None

    token = _read_kaggle_secret(secrets_client, "KAGGLE_API_TOKEN") or os.environ.get(
        "KAGGLE_API_TOKEN", ""
    ).strip()
    user = _read_kaggle_secret(secrets_client, "KAGGLE_USERNAME") or os.environ.get(
        "KAGGLE_USERNAME", ""
    ).strip()
    key = _read_kaggle_secret(secrets_client, "KAGGLE_KEY") or os.environ.get(
        "KAGGLE_KEY", ""
    ).strip()

    kaggle_json_path: Path | None = None
    default_kj = Path.home() / ".kaggle" / "kaggle.json"
    if default_kj.is_file():
        kaggle_json_path = default_kj
    elif INPUT_ROOT.exists():
        found_kj = sorted(INPUT_ROOT.rglob("kaggle.json"))
        if found_kj:
            kaggle_json_path = found_kj[0]

    if kaggle_json_path and not (user and key) and not token:
        cfg = json.loads(kaggle_json_path.read_text(encoding="utf-8"))
        user = str(cfg.get("username", "")).strip()
        key = str(cfg.get("key", "")).strip()

    per_owner: dict[str, dict[str, str]] = {}
    raw_acc_json = _read_kaggle_secret(secrets_client, "KAGGLE_ACCOUNTS_JSON") or os.environ.get(
        "KAGGLE_ACCOUNTS_JSON", ""
    ).strip()
    if raw_acc_json:
        parsed = json.loads(raw_acc_json)
        if isinstance(parsed, dict):
            for owner_k, info in parsed.items():
                if isinstance(info, dict):
                    per_owner[owner_k] = {str(k): str(v) for k, v in info.items()}

    owners = sorted({slug.split("/", 1)[0] for slug in SHARD_SLUGS.values()})
    for owner in owners:
        sec_key = f"KAGGLE_KEY_{owner.upper()}"
        sec_tok = f"KAGGLE_TOKEN_{owner.upper()}"
        o_key = _read_kaggle_secret(secrets_client, sec_key) or os.environ.get(sec_key, "").strip()
        o_tok = _read_kaggle_secret(secrets_client, sec_tok) or os.environ.get(sec_tok, "").strip()
        if o_key or o_tok:
            per_owner[owner] = {"username": owner, "key": o_key, "api_token": o_tok}

    return {
        "username": user,
        "key": key,
        "api_token": token,
        "per_owner": per_owner,
    }


def _run_kaggle_cmd(args: list[str], auth: dict, owner: str | None = None, timeout: int = 1800) -> subprocess.CompletedProcess:
    """Execute kaggle CLI with isolated temp config directory."""
    ov = (auth.get("per_owner") or {}).get(owner or "", {})
    api_token = ov.get("api_token") or ("" if ov.get("key") else auth.get("api_token", ""))
    username = ov.get("username") or auth.get("username", "")
    key = ov.get("key") or auth.get("key", "")

    if not api_token and not (username and key):
        raise RuntimeError(
            "Chưa có thông tin xác thực Kaggle! Trên Kaggle Notebook, hãy vào "
            "Add-ons -> Secrets và thêm 'KAGGLE_API_TOKEN' (hoặc 'KAGGLE_USERNAME' + 'KAGGLE_KEY'), "
            "hoặc gắn một Private Dataset chứa tệp kaggle.json."
        )

    cfg_dir = Path(tempfile.mkdtemp(prefix="kcfg_"))
    try:
        env = os.environ.copy()
        env["KAGGLE_CONFIG_DIR"] = str(cfg_dir)
        if api_token:
            env["KAGGLE_API_TOKEN"] = api_token
            env.pop("KAGGLE_KEY", None)
        else:
            env.pop("KAGGLE_API_TOKEN", None)
            env["KAGGLE_USERNAME"] = username
            env["KAGGLE_KEY"] = key
            kj = cfg_dir / "kaggle.json"
            kj.write_text(
                json.dumps({"username": username, "key": key}),
                encoding="utf-8",
            )
            os.chmod(kj, 0o600)
        return subprocess.run(
            ["kaggle", *args],
            env=env,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    finally:
        shutil.rmtree(cfg_dir, ignore_errors=True)


def _locate_local_artifact(split_name: str, idx: int, num_shards: int, extra_dir: Path | None = None) -> tuple[Path, dict] | None:
    """Find shard parquet + meta under INPUT_ROOT or optional download folder."""
    pat_pq = f"{split_name}_part{idx:02d}_of_{num_shards:02d}.parquet"
    pat_js = f"{split_name}_part{idx:02d}_of_{num_shards:02d}_meta.json"
    roots = [r for r in (extra_dir, INPUT_ROOT) if r is not None and r.exists()]
    for root in roots:
        pq_hits = sorted(root.rglob(pat_pq))
        js_hits = sorted(root.rglob(pat_js))
        if pq_hits and js_hits:
            meta = json.loads(js_hits[0].read_text(encoding="utf-8"))
            return pq_hits[0], meta
    return None


def preflight_check_missing_shards(auth: dict) -> list[tuple[str, int, str]]:
    """Verify fast access (0 bytes) to all shards not yet in INPUT_ROOT."""
    missing_items: list[tuple[str, int, str]] = []
    for split_name, n_shards in QUARTER_PLAN.items():
        for idx in range(n_shards):
            if _locate_local_artifact(split_name, idx, n_shards, extra_dir=DOWNLOAD_DIR) is None:
                missing_items.append((split_name, idx, SHARD_SLUGS[(split_name, idx)]))

    if not missing_items:
        print("[PREFLIGHT] Đủ 15/15 shards tại chỗ, không cần tải từ Kaggle API.", flush=True)
        return []

    if not AUTO_PULL_MISSING:
        raise FileNotFoundError(
            f"Thiếu {len(missing_items)} shard và AUTO_PULL_MISSING đang tắt."
        )

    print(f"[PREFLIGHT] Cần tự kéo {len(missing_items)}/15 shards qua Kaggle API; đang kiểm tra quyền...", flush=True)
    denied: list[str] = []
    for _, _, slug in missing_items:
        owner = slug.split("/", 1)[0]
        proc = _run_kaggle_cmd(["kernels", "status", slug], auth=auth, owner=owner, timeout=60)
        msg = (proc.stdout + " " + proc.stderr).strip()
        if proc.returncode != 0 or "COMPLETE" not in msg.upper():
            denied.append(f"{slug} -> {msg[-160:]}")
    if denied:
        joined = "\\n  - ".join(denied)
        raise PermissionError(
            "Không thể truy cập một số shard từ Kaggle API (cần Share Can View cho kienvo134 "
            "hoặc bổ sung KAGGLE_KEY_<OWNER> trong Secrets):\\n  - " + joined
        )
    print(f"[PREFLIGHT OK] Xác nhận đủ quyền tải {len(missing_items)}/15 shards.", flush=True)
    return missing_items


def download_shard_output(split_name: str, idx: int, num_shards: int, auth: dict) -> tuple[Path, dict, Path]:
    """Download one shard output with retry into DOWNLOAD_DIR."""
    slug = SHARD_SLUGS[(split_name, idx)]
    owner = slug.split("/", 1)[0]
    part_dir = DOWNLOAD_DIR / f"{split_name}_p{idx:02d}"
    part_dir.mkdir(parents=True, exist_ok=True)

    last_err = ""
    for attempt in range(1, 4):
        print(f"[PULL] ({attempt}/3) {slug} -> {part_dir}", flush=True)
        proc = _run_kaggle_cmd(
            ["kernels", "output", slug, "-p", str(part_dir), "--force"],
            auth=auth,
            owner=owner,
            timeout=1800,
        )
        found = _locate_local_artifact(split_name, idx, num_shards, extra_dir=part_dir)
        if proc.returncode == 0 and found is not None:
            pq_path, meta = found
            print(
                f"[PULL OK] {slug} | rows={meta['num_rows']:,} | bytes={pq_path.stat().st_size:,}",
                flush=True,
            )
            return pq_path, meta, part_dir
        last_err = (proc.stdout + "\\n" + proc.stderr).strip()[-300:]
        time.sleep(5 * attempt)

    raise RuntimeError(f"Tải thất bại shard {slug} sau 3 lần thử: {last_err}")


def find_prep_quarter(split_name: str) -> Path:
    """Locate DS317_01 27-col quarter parquet for strict 1-1 verification."""
    fname = f"{split_name}.parquet"
    for p in sorted(INPUT_ROOT.rglob(fname)):
        if "03_ban_tien_xu_ly_27_thuoc_tinh" in p.as_posix():
            return p
    raise FileNotFoundError(
        f"Cannot locate 03_ban_tien_xu_ly_27_thuoc_tinh/{fname} in {INPUT_ROOT}"
    )


def find_or_pull_quarter_parts(
    split_name: str, num_shards: int, auth: dict | None
) -> tuple[list[tuple[Path, dict]], list[Path]]:
    """Locate all parts for one quarter, downloading missing parts if needed."""
    parts: list[tuple[Path, dict]] = []
    downloaded_dirs: list[Path] = []
    for idx in range(num_shards):
        found = _locate_local_artifact(split_name, idx, num_shards, extra_dir=DOWNLOAD_DIR)
        if found is not None:
            parts.append(found)
            continue
        if not AUTO_PULL_MISSING or auth is None:
            pat = f"{split_name}_part{idx:02d}_of_{num_shards:02d}.parquet"
            raise FileNotFoundError(f"Missing shard artifact {pat} under {INPUT_ROOT}")
        pq_path, meta, dl_dir = download_shard_output(split_name, idx, num_shards, auth)
        parts.append((pq_path, meta))
        downloaded_dirs.append(dl_dir)
    return parts, downloaded_dirs


def merge_all_quarters() -> dict:
    """Auto-pull missing shards quarter-by-quarter, merge, verify, and clean temp."""
    auth: dict | None = None
    missing_local = [
        (sp, idx)
        for sp, n_sh in QUARTER_PLAN.items()
        for idx in range(n_sh)
        if _locate_local_artifact(sp, idx, n_sh, extra_dir=DOWNLOAD_DIR) is None
    ]
    if missing_local and AUTO_PULL_MISSING:
        auth = setup_kaggle_auth()
        preflight_check_missing_shards(auth)

    manifest: dict = {
        "schema_cols": [f.name for f in SCHEMA_WEATHER_SIDECAR],
        "splits": {},
    }
    try:
        for split_name, n_shards in QUARTER_PLAN.items():
            prep_path = find_prep_quarter(split_name)
            pf_prep = pq.ParquetFile(prep_path)
            n_expected = int(pf_prep.metadata.num_rows)
            parts, dl_dirs = find_or_pull_quarter_parts(split_name, n_shards, auth)

            cursor = 0
            for idx, (_, meta) in enumerate(parts):
                if int(meta["expected_total_rows"]) != n_expected:
                    raise AssertionError(
                        f"{split_name} part {idx} expected_total_rows={meta['expected_total_rows']} != {n_expected}"
                    )
                if int(meta["row_id_start"]) != cursor:
                    raise AssertionError(
                        f"{split_name} part {idx} gap/overlap: start={meta['row_id_start']} != cursor={cursor}"
                    )
                cursor = int(meta["row_id_end"])
            if cursor != n_expected:
                raise AssertionError(
                    f"{split_name} final row_id_end={cursor} != n_expected={n_expected}"
                )

            out_path = OUT_DIR / f"{split_name}.parquet"
            tmp_path = OUT_DIR / f"{split_name}.parquet.writing"
            writer = pq.ParquetWriter(
                str(tmp_path), SCHEMA_WEATHER_SIDECAR, compression="zstd"
            )
            written_rows = 0
            missing_rows = 0
            dom_counts = {str(d): 0 for d in range(5)}
            try:
                for part_pq, meta in parts:
                    pf_p = pq.ParquetFile(part_pq)
                    try:
                        for batch in pf_p.iter_batches(batch_size=500_000, use_threads=True):
                            tbl = pa.Table.from_batches(
                                [batch], schema=SCHEMA_WEATHER_SIDECAR
                            )
                            writer.write_table(tbl)
                            written_rows += tbl.num_rows
                    finally:
                        del pf_p
                    missing_rows += int(meta["missing_rows"])
                    for k, v in meta["domain_counts"].items():
                        dom_counts[str(k)] = dom_counts.get(str(k), 0) + int(v)
            finally:
                writer.close()

            os.replace(tmp_path, out_path)
            pf_out = pq.ParquetFile(out_path)
            assert pf_out.metadata.num_rows == n_expected

            # Spot-check first 5,000 rows 1-1 identity vs DS317_01 Prep 27
            b_prep = next(
                pf_prep.iter_batches(
                    batch_size=5000, columns=["mmsi", "trip_id", "base_date_time"]
                )
            ).to_pandas()
            b_side = next(
                pf_out.iter_batches(
                    batch_size=5000,
                    columns=["row_id", "mmsi", "trip_id", "base_date_time"],
                )
            ).to_pandas()
            assert np.array_equal(
                b_side["row_id"].to_numpy(), np.arange(len(b_prep), dtype=np.int64)
            )
            assert np.array_equal(
                b_side["mmsi"].to_numpy(dtype=np.int64),
                b_prep["mmsi"].to_numpy(dtype=np.int64),
            )
            assert list(b_side["trip_id"].astype(str)) == list(
                b_prep["trip_id"].astype(str)
            )

            if CLEANUP_DOWNLOADS:
                for ddir in dl_dirs:
                    shutil.rmtree(ddir, ignore_errors=True)

            miss_pct = round(100.0 * missing_rows / max(1, written_rows), 4)
            manifest["splits"][split_name] = {
                "num_shards": n_shards,
                "total_rows": int(written_rows),
                "missing_rows": int(missing_rows),
                "missing_pct": miss_pct,
                "domain_counts": dom_counts,
                "file_bytes": out_path.stat().st_size,
            }
            print(
                f"[AGG OK {split_name}] rows={written_rows:,} | "
                f"missing={miss_pct:.3f}% | bytes={out_path.stat().st_size:,}",
                flush=True,
            )
    finally:
        if CLEANUP_DOWNLOADS and DOWNLOAD_DIR.exists():
            shutil.rmtree(DOWNLOAD_DIR, ignore_errors=True)

    man_path = OUT_DIR / "rtma_sidecar_manifest.json"
    man_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"[MANIFEST SAVED] {man_path}", flush=True)
    return manifest


if __name__ == "__main__":
    merge_all_quarters()
'''


def _src_lines(text: str) -> list[str]:
    lines = text.splitlines(keepends=True)
    if lines and not lines[-1].endswith("\n"):
        lines[-1] += "\n"
    return lines


def make_shard_notebook(
    base_nb: dict[str, Any], split_name: str, shard_idx: int, num_shards: int
) -> dict[str, Any]:
    """Create one shard notebook overriding Cell 1, 6, 7 cleanly."""
    nb = json.loads(json.dumps(base_nb))
    nb["cells"][0]["source"] = _src_lines(
        f"# DS317_05 Shard {split_name.upper()} "
        f"({shard_idx + 1}/{num_shards})\n"
    )

    c1 = "".join(nb["cells"][1]["source"])
    c1 = c1.replace("MAX_HTTP_WORKERS = 8", "MAX_HTTP_WORKERS = 16")
    c1 += (
        f"\nTARGET_SPLIT = {split_name!r}\n"
        f"SHARD_IDX = {int(shard_idx)}\n"
        f"NUM_SHARDS = {int(num_shards)}\n"
    )
    compile(c1, "shard_c1", "exec")
    nb["cells"][1]["source"] = _src_lines(c1)

    compile(SHARD_STREAM_CELL, "shard_c6", "exec")
    nb["cells"][6]["source"] = _src_lines(SHARD_STREAM_CELL)

    c7 = '''"""Cell 7: Self-Test + Run Single RTMA Quarter Shard."""


def run_shard_pipeline(execute_full_run: bool = False) -> None:
    """Verify projection & NaN safety, then export one RTMA shard."""
    run_self_verification_tests()
    if not execute_full_run:
        print(
            f"[INFO] Shard {TARGET_SPLIT} {SHARD_IDX}/{NUM_SHARDS} ready."
        )
        return

    eccodes_mod = ensure_eccodes()
    domain_gds = discover_domain_gds()
    stats = process_quarter_shard_streaming(
        TARGET_SPLIT, SHARD_IDX, NUM_SHARDS, eccodes_mod, domain_gds
    )
    print(f"[SHARD DONE] {json.dumps(stats)}", flush=True)


if __name__ == "__main__":
    run_shard_pipeline(execute_full_run=IS_KAGGLE)
'''
    compile(c7, "shard_c7", "exec")
    nb["cells"][7]["source"] = _src_lines(c7)

    for cell in nb["cells"]:
        if cell["cell_type"] == "code":
            cell["outputs"] = []
            cell["execution_count"] = None
    return nb


def make_aggregator_notebook(base_nb: dict[str, Any]) -> dict[str, Any]:
    """Create the clean Kaggle Aggregator notebook targeting t-i-d-li-u-th-i-ti-t."""
    compile(AGGREGATOR_CELL_1, "agg_c1", "exec")
    return {
        "cells": [
            {
                "cell_type": "markdown",
                "id": "agg_md",
                "metadata": {},
                "source": _src_lines(AGGREGATOR_CELL_0),
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "id": "agg_code",
                "metadata": {},
                "outputs": [],
                "source": _src_lines(AGGREGATOR_CELL_1),
            },
        ],
        "metadata": base_nb.get("metadata", {}),
        "nbformat": base_nb.get("nbformat", 4),
        "nbformat_minor": base_nb.get("nbformat_minor", 5),
    }


def build_all() -> None:
    """Generate 15 RTMA shard notebooks, queue, and Aggregator notebook."""
    base_nb = json.loads(SOURCE_NB.read_text(encoding="utf-8"))
    queue: list[dict[str, Any]] = []
    shard_slugs: list[str] = []

    for split_name, n_shards in QUARTER_SHARD_PLAN:
        for idx in range(n_shards):
            job_name = f"rtma-{split_name}-p{idx:02d}"
            slug_tail = (
                f"ds317-rtma-2025-{split_name}-p{idx:02d}-{n_shards:02d}"
            )
            slug = f"{OWNER}/{slug_tail}"
            shard_slugs.append(slug)

            job_dir = ROOT / "jobs" / job_name
            job_dir.mkdir(parents=True, exist_ok=True)
            nb = make_shard_notebook(base_nb, split_name, idx, n_shards)
            (job_dir / "experiment.ipynb").write_text(
                json.dumps(nb, indent=1, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            meta = {
                "id": slug,
                "title": slug_tail,
                "code_file": "experiment.ipynb",
                "language": "python",
                "kernel_type": "notebook",
                "is_private": "true",
                "enable_gpu": "false",
                "enable_internet": "true",
                "dataset_sources": [DATASET_AIS],
                "competition_sources": [],
                "kernel_sources": [],
                "model_sources": [],
            }
            (job_dir / "kernel-metadata.json").write_text(
                json.dumps(meta, indent=2),
                encoding="utf-8",
            )
            queue.append(
                {
                    "folder": f"jobs/{job_name}",
                    "slug": slug,
                    "account": OWNER,
                    "split": split_name,
                    "shard_idx": idx,
                    "num_shards": n_shards,
                    "status": "pending",
                }
            )

    (ROOT / "queue_rtma.json").write_text(
        json.dumps(queue, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    agg_dir = ROOT / "aggregator"
    agg_dir.mkdir(parents=True, exist_ok=True)
    agg_nb = make_aggregator_notebook(base_nb)
    (agg_dir / "experiment.ipynb").write_text(
        json.dumps(agg_nb, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    agg_meta = {
        "id": AGGREGATOR_SLUG,
        "title": AGGREGATOR_TITLE,
        "code_file": "experiment.ipynb",
        "language": "python",
        "kernel_type": "notebook",
        "is_private": "true",
        "enable_gpu": "false",
        "enable_internet": "true",
        "dataset_sources": [DATASET_AIS],
        "competition_sources": [],
        "kernel_sources": [],
        "model_sources": [],
    }
    (agg_dir / "kernel-metadata.json").write_text(
        json.dumps(agg_meta, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(
        f"Built {len(queue)} RTMA shard notebooks + 1 Aggregator ({AGGREGATOR_SLUG})."
    )


if __name__ == "__main__":
    build_all()
