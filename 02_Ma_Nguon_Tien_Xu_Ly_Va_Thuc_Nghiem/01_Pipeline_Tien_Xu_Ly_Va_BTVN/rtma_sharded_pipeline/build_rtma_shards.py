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

AGGREGATOR_CELL_0 = """# DS317_05 Aggregator - Tổng hợp 15 Shards RTMA 2025 thành Sidecar 4 Quý (`q1..q4.parquet`)

- **Nguồn đầu vào:**
  1. Dataset nền tảng: `kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng` (`03_ban_tien_xu_ly_27_thuoc_tinh/q{1..4}.parquet`).
  2. Output của **15 shard kernels** (`q1`: 3 parts, `q2..q4`: mỗi quý 4 parts):
     - **3 shards trên `kienvo134`:** `q1-p00`, `q1-p01`, `q1-p02`.
     - **12 shards trên tài khoản thành viên:** `kinhunhch` (`q2-p00`, `q3-p01`), `trnhnglnh` (`q2-p01`, `q2-p03`), `locdovan211` (`q2-p02`, `q3-p03`, `q4-p03`), `liem2006` (`q3-p00`), `kienhuynh22` (`q3-p02`), `locdovan` (`q4-p00`), `tuankietquach` (`q4-p01`), `lcnguynhubo` (`q4-p02`).
- **Lưu ý gắn Input khi chạy thủ công trên `kienvo134/t-i-d-li-u-th-i-ti-t`:**
  - Vì 12 shards thành viên mặc định đang ở chế độ Private (`is_private: true`), trước khi gắn `Add Input -> Notebook` trên Kaggle cần chọn **một trong hai cách**:
    - **Cách A (Khuyên dùng):** Mỗi tài khoản thành viên mở kernel tương ứng -> **Share -> Can View cho `kienvo134`** (hoặc chuyển Public), sau đó gắn đủ 15 Notebook Outputs vào `t-i-d-li-u-th-i-ti-t`.
    - **Cách B:** Tải toàn bộ file `*_part*_of_*.parquet` và `*_part*_of_*_meta.json` từ 15 shards (hoặc 12 shards thành viên) gom vào 1 Kaggle Dataset rồi gắn vào notebook (code dùng `INPUT_ROOT.rglob(...)` nên tự nhận diện cả 2 cách mà không cần sửa code).
- **Đầu ra:** `weather_rtma_2025_sidecar/{q1,q2,q3,q4}.parquet` (16 cột chuẩn, `row_id` liên tục `0..N-1`) + `rtma_sidecar_manifest.json` đã đối chiếu 1-1 với `03_ban_tien_xu_ly_27_thuoc_tinh/q{1..4}.parquet`.
"""

AGGREGATOR_CELL_1 = '''"""Merge 15 RTMA shard outputs into weather_rtma_2025_sidecar/q1..q4.parquet."""

import glob
import json
import os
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
OUT_DIR = WORK_DIR / "weather_rtma_2025_sidecar"
OUT_DIR.mkdir(parents=True, exist_ok=True)

QUARTER_PLAN = {"q1": 3, "q2": 4, "q3": 4, "q4": 4}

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


def find_prep_quarter(split_name: str) -> Path:
    """Locate DS317_01 27-col quarter parquet for strict 1-1 verification."""
    fname = f"{split_name}.parquet"
    for p in sorted(INPUT_ROOT.rglob(fname)):
        if "03_ban_tien_xu_ly_27_thuoc_tinh" in p.as_posix():
            return p
    raise FileNotFoundError(
        f"Cannot locate 03_ban_tien_xu_ly_27_thuoc_tinh/{fname} in {INPUT_ROOT}"
    )


def find_quarter_parts(split_name: str, num_shards: int) -> list[tuple[Path, dict]]:
    """Locate and validate all part parquets and metas for a quarter."""
    parts: list[tuple[Path, dict]] = []
    for idx in range(num_shards):
        pat_pq = f"{split_name}_part{idx:02d}_of_{num_shards:02d}.parquet"
        pat_js = f"{split_name}_part{idx:02d}_of_{num_shards:02d}_meta.json"
        pq_hits = sorted(INPUT_ROOT.rglob(pat_pq))
        js_hits = sorted(INPUT_ROOT.rglob(pat_js))
        if not pq_hits or not js_hits:
            raise FileNotFoundError(
                f"Missing shard artifact {pat_pq} / {pat_js} under {INPUT_ROOT}"
            )
        meta = json.loads(js_hits[0].read_text(encoding="utf-8"))
        parts.append((pq_hits[0], meta))
    return parts


def merge_all_quarters() -> dict:
    """Validate contiguous row_id alignment, merge shards, and verify spots."""
    manifest: dict = {
        "schema_cols": [f.name for f in SCHEMA_WEATHER_SIDECAR],
        "splits": {},
    }
    for split_name, n_shards in QUARTER_PLAN.items():
        prep_path = find_prep_quarter(split_name)
        pf_prep = pq.ParquetFile(prep_path)
        n_expected = int(pf_prep.metadata.num_rows)
        parts = find_quarter_parts(split_name, n_shards)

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
                for batch in pf_p.iter_batches(batch_size=500_000, use_threads=True):
                    tbl = pa.Table.from_batches(
                        [batch], schema=SCHEMA_WEATHER_SIDECAR
                    )
                    writer.write_table(tbl)
                    written_rows += tbl.num_rows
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
        "enable_internet": "false",
        "dataset_sources": [DATASET_AIS],
        "competition_sources": [],
        "kernel_sources": shard_slugs,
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
