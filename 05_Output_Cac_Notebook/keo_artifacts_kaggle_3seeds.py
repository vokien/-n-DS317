"""Keo chon loc artifacts 49 notebook 3-seed tu Kaggle va kiem ke parity.

Script doc danh sach link trong Danh sach link notebook.md, truy van
Kaggle API (ep IPv4 tranh ConnectTimeout tren Windows), tu dong quet
cac phien ban cua tuankietquach/help-kien, dinh tuyen file theo
export_manifest.json (tu sua nhan CPU13 <-> CPU15), tai chon loc 3
tang artifacts va xuat bang tong hop tham so + doi chieu parity.
"""

# 1. Thu vien chuan
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import socket
import sys
import time
import urllib.request
import zipfile

# 2. Thu vien ben thu ba
import pandas as pd
import urllib3.util.connection as urllib3_cn

urllib3_cn.allowed_gai_family = lambda: socket.AF_INET
_ORIG_GETADDRINFO = socket.getaddrinfo


def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    """Ep phan giai DNS ve IPv4 tranh loi ConnectTimeout WinError 10060."""
    return _ORIG_GETADDRINFO(
        host, port, socket.AF_INET, type, proto, flags
    )


socket.getaddrinfo = _ipv4_getaddrinfo
socket.setdefaulttimeout(20)

from kaggle.api.kaggle_api_extended import KaggleApi  # noqa: E402
from kagglesdk.kernels.types.kernels_api_service import (  # noqa: E402
    ApiListKernelSessionOutputRequest,
)


WORKSPACE_ROOT = Path(
    r"d:\Workspace\DS317 Khai phá dữ liệu trong doanh nghiệp"
)
LINKS_MD_PATH = WORKSPACE_ROOT / "Danh sách link notebook.md"
ASSIGNMENT_MD_PATH = (
    WORKSPACE_ROOT
    / "Notebook xuất model và dự đoán 3 seed"
    / "Bảng phân công 49 notebook xuất model 3 seed.md"
)
OUTPUT_ROOT = (
    WORKSPACE_ROOT
    / "DS317_DoAn_Nhom03_TongHop"
    / "05_Output_Cac_Notebook"
)
MOD09_ROOT = OUTPUT_ROOT / "09_Notebook_Tach_Le_Tung_Module"
COMB10_ROOT = OUTPUT_ROOT / "10_Ket_Hop_Module_Va_Lam_Giau_3Seeds"
TMP_ZIP_DIR = OUTPUT_ROOT / "_tmp_zip_extract"

MIN_FREE_GB_FOR_ZIP = 12.0

EXP_TO_DIR = {
    "00_Baseline": MOD09_ROOT / "00_Baseline",
    "M1_Outlier": MOD09_ROOT / "M1_Loc_Ngoai_Lai",
    "M2_Impute": MOD09_ROOT / "M2_Dien_Khuyet",
    "M3_Features": MOD09_ROOT / "M3_Tao_Dac_Trung",
    "M4_RTMA": MOD09_ROOT / "M4_Thoi_Tiet_RTMA",
    "M5_Selection": MOD09_ROOT / "M5_Chon_Loc_Dac_Trung",
    "M6_AsymLoss": MOD09_ROOT / "M6_Mat_Mat_Bat_Doi_Xung",
    "M7_Intervals": MOD09_ROOT / "M7_Gom_Cum_Khoang_Sai_So",
    "M8_Enrichment": MOD09_ROOT / "M8_Lam_Giau_Cum_Chuoi_Thoi_Gian",
    "Combined_Modules": COMB10_ROOT / "Ket_Hop_Module_3Seeds",
}

EXP_TO_RESULTS_PATTERNS = {
    "00_Baseline": (
        MOD09_ROOT / "00_Baseline" / "results",
        "00_baseline_*_folds.csv",
    ),
    "M1_Outlier": (
        MOD09_ROOT / "M1_Loc_Ngoai_Lai" / "results",
        "m1_outlier_*_folds.csv",
    ),
    "M2_Impute": (
        MOD09_ROOT / "M2_Dien_Khuyet" / "results",
        "m2_impute_*_folds.csv",
    ),
    "M3_Features": (
        MOD09_ROOT / "M3_Tao_Dac_Trung" / "results",
        "m3_features_*_folds.csv",
    ),
    "M4_RTMA": (
        MOD09_ROOT / "M4_Thoi_Tiet_RTMA" / "results",
        "m4_rtma_*_folds.csv",
    ),
    "M5_Selection": (
        MOD09_ROOT / "M5_Chon_Loc_Dac_Trung" / "results",
        "m5_selection_*_folds.csv",
    ),
    "M6_AsymLoss": (
        MOD09_ROOT / "M6_Mat_Mat_Bat_Doi_Xung" / "results",
        "m6_asymloss_*_folds.csv",
    ),
    "M7_Intervals": (
        MOD09_ROOT / "M7_Gom_Cum_Khoang_Sai_So" / "results",
        "m7_intervals_*_folds.csv",
    ),
    "M8_Enrichment": (
        MOD09_ROOT / "M8_Lam_Giau_Cum_Chuoi_Thoi_Gian" / "results",
        "m8_enrichment_*_folds.csv",
    ),
    "Combined_Modules": (
        COMB10_ROOT / "Ket_Hop_Module_3Seeds" / "results",
        "combined_modules_*_folds.csv",
    ),
}

TIER2_SLUGS = {
    "00_baseline_b0",
    "m4_rtma_rtma_32",
    "m5_selection_t1_all20_log1p",
    "m5_selection_st2_mi12_log1p",
    "m6_asymloss_v2_a1.5",
    "m6_asymloss_v3_a2.5",
    "m7_intervals_m7_multi",
    "m7_intervals_m7_adaptive",
    "m8_enrichment_exp2_th2b_c10",
    "m8_enrichment_exp4_cleantrain",
    "combined_modules_c1_m1_m2_m3_m7",
    "combined_modules_c2_plus_m4_m8",
    "combined_modules_c3_full_log1p",
}

TIER3_PARQUETS = {
    "00_baseline_b0": {
        "eval_meta": True,
        "models": {"CatBoost", "XGBoost", "LightGBM", "TFT"},
    },
    "m5_selection_t1_all20_log1p": {
        "eval_meta": False,
        "models": {"XGBoost", "CatBoost"},
    },
    "m6_asymloss_v3_a2.5": {
        "eval_meta": False,
        "models": {"LightGBM", "CatBoost"},
    },
    "combined_modules_c3_full_log1p": {
        "eval_meta": True,
        "models": {"LightGBM", "XGBoost", "CatBoost"},
    },
}

CSV_RESULT_LINKS = [
    (
        "M3_CSV",
        "lcnguynhubo",
        "ds317-m3-tao-dac-trung-3seeds",
        MOD09_ROOT / "M3_Tao_Dac_Trung" / "results",
        "m3_v2_master_summary_mean_std.csv",
    ),
    (
        "M5_CSV",
        "lekiman1902",
        "ds317-m5-chon-loc-dac-trung-3seeds",
        MOD09_ROOT / "M5_Chon_Loc_Dac_Trung" / "results",
        "m5_v2_master_summary_mean_std.csv",
    ),
]


def retry_call(fn, retries: int = 6, base_wait: float = 1.5):
    """Thuc thi ham voi co che thu lai khi gap loi mang tam thoi.

    Args:
        fn (Callable): Ham khong tham so can thuc thi.
        retries (int): So lan thu toi da.
        base_wait (float): Thoi gian cho co so (giay).

    Returns:
        Any: Ket qua tra ve cua ham fn.
    """
    last_err = None
    for idx in range(retries):
        try:
            return fn()
        except Exception as exc:
            last_err = exc
            msg = str(exc)
            if any(
                tok in msg
                for tok in ("Permission", "403", "404", "Not Found")
            ):
                raise
            if idx < retries - 1:
                time.sleep(base_wait * (idx + 1))
    raise last_err


def load_assignment_table(path: Path) -> dict[str, dict[str, str]]:
    """Doc bang phan cong 49 notebook de lay danh sach chuan.

    Args:
        path (Path): Duong dan file Bang phan cong 49 notebook.

    Returns:
        dict[str, dict[str, str]]: Anh xa ma notebook sang thong tin.
    """
    text = path.read_text(encoding="utf-8")
    rows: dict[str, dict[str, str]] = {}
    pat = re.compile(
        r"^\|\s*\d+\s*\|\s*([^|]+)\|\s*`((?:CPU|GPU)\d+)`\s*\|\s*"
        r"([^|]+)\|\s*`([^`]+)`\s*\|\s*([^|]+)\|\s*([^|]+)\|"
    )
    for line in text.splitlines():
        m = pat.match(line.strip())
        if not m:
            continue
        nb_id = m.group(2).strip()
        rows[nb_id] = {
            "notebook_id": nb_id,
            "member": m.group(1).strip(),
            "device": m.group(3).strip(),
            "filename": m.group(4).strip(),
            "variants": m.group(5).strip(),
        }
    return rows


def extract_kaggle_refs(path: Path) -> list[tuple[str, str]]:
    """Trich xuat tat ca cap (user, slug) duy nhat tu file link.

    Args:
        path (Path): Duong dan Danh sach link notebook.md.

    Returns:
        list[tuple[str, str]]: Danh sach (user, slug) khong trung lap.
    """
    text = path.read_text(encoding="utf-8")
    matches = re.findall(
        r"https?://(?:www\.)?kaggle\.com/code/"
        r"([A-Za-z0-9_-]+)/([A-Za-z0-9_-]+)",
        text,
    )
    seen: list[tuple[str, str]] = []
    for user, slug in matches:
        if (user, slug) not in seen:
            seen.append((user, slug))
    return seen


def normalize_rel_path(raw_name: str, manifest_rel_name: str | None) -> str:
    """Chuan hoa duong dan tuong doi ben trong WORK_DIR notebook.

    Args:
        raw_name (str): Ten file tren Kaggle hoac trong ZIP.
        manifest_rel_name (str | None): Duong dan cua export_manifest.json.

    Returns:
        str: Duong dan tuong doi bat dau tu parameters/saved_models/...
    """
    norm = raw_name.replace("\\", "/").lstrip("/")
    if manifest_rel_name:
        m_norm = manifest_rel_name.replace("\\", "/").lstrip("/")
        prefix = m_norm[: -len("export_manifest.json")]
        if prefix and norm.startswith(prefix):
            return norm[len(prefix) :]
    for anchor in (
        "export_manifest.json",
        "parameters/",
        "saved_models/",
        "detailed_predictions/",
        "execution_flags/",
    ):
        pos = norm.find(anchor)
        if pos >= 0:
            return norm[pos:]
    return norm


def should_select_file(
    rel_path: str,
    allow_tier2: bool = True,
    allow_tier3: bool = True,
) -> tuple[bool, str]:
    """Quyet dinh co keo file theo 3 tang chon loc hay khong.

    Args:
        rel_path (str): Duong dan tuong doi trong notebook output.
        allow_tier2 (bool): Co lay saved_models va preprocessors.joblib.
        allow_tier3 (bool): Co lay detailed_predictions/*.parquet.

    Returns:
        tuple[bool, str]: (True/False, ten tang tuong ung).
    """
    if rel_path == "export_manifest.json":
        return True, "tier1_manifest"
    if rel_path.startswith("parameters/") and rel_path.endswith("_meta.json"):
        return True, "tier1_meta"

    if allow_tier2 and rel_path.startswith("parameters/seed_42/"):
        if rel_path.endswith("_Fold_3_preprocessors.joblib"):
            fname = rel_path.rsplit("/", 1)[-1]
            slug = fname[: -len("_Fold_3_preprocessors.joblib")]
            if slug in TIER2_SLUGS:
                return True, "tier2_preprocessors"

    if allow_tier2 and rel_path.startswith("saved_models/seed_42/"):
        fname = rel_path.rsplit("/", 1)[-1]
        if "_Fold_3_" in fname:
            slug = fname.split("_Fold_3_", 1)[0]
            if slug in TIER2_SLUGS:
                return True, "tier2_model"

    if allow_tier3 and rel_path.startswith("detailed_predictions/seed_42/"):
        fname = rel_path.rsplit("/", 1)[-1]
        if fname.endswith(".parquet") and "_Fold_3" in fname:
            if fname.startswith("eval_meta_"):
                slug = fname[len("eval_meta_") :].split("_Fold_3", 1)[0]
                cfg = TIER3_PARQUETS.get(slug)
                if cfg and cfg["eval_meta"]:
                    return True, "tier3_eval_meta"
            elif "_Fold_3_" in fname:
                slug, rest = fname.split("_Fold_3_", 1)
                model = rest[: -len(".parquet")]
                cfg = TIER3_PARQUETS.get(slug)
                if cfg and model in cfg["models"]:
                    return True, "tier3_prediction"

    return False, "skip"


def sha256_file(path: Path) -> str:
    """Tinh SHA-256 cho mot tep tren dia.

    Args:
        path (Path): Duong dan tep can bam.

    Returns:
        str: Chuoi hex SHA-256 chu thuong.
    """
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def download_url_to_path(
    url: str,
    dest: Path,
    expected_bytes: int | None = None,
    expected_sha256: str | None = None,
) -> bool:
    """Tai file tu signed URL theo tung khoi va kiem tra toan ven.

    Args:
        url (str): Duong dan tai xuong.
        dest (Path): Tep dich tren dia.
        expected_bytes (int | None): Kich thuoc ky vong theo byte.
        expected_sha256 (str | None): Ma bam SHA-256 ky vong.

    Returns:
        bool: True neu da ton tai hop le hoac tai thanh cong.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        size_ok = (
            expected_bytes is None or dest.stat().st_size == expected_bytes
        )
        sha_ok = (
            expected_sha256 is None
            or sha256_file(dest).lower() == expected_sha256.lower()
        )
        if size_ok and sha_ok:
            return False

    tmp_path = dest.with_suffix(dest.suffix + ".part")

    def _fetch() -> None:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=60) as resp:
            with tmp_path.open("wb") as out_f:
                while True:
                    buf = resp.read(1024 * 1024)
                    if not buf:
                        break
                    out_f.write(buf)

    try:
        retry_call(_fetch, retries=4, base_wait=2.0)
        if expected_bytes is not None:
            got_bytes = tmp_path.stat().st_size
            if got_bytes != expected_bytes:
                raise ValueError(
                    f"Size mismatch for {dest.name}: "
                    f"{got_bytes} != {expected_bytes}"
                )
        if expected_sha256:
            got_sha = sha256_file(tmp_path).lower()
            if got_sha != expected_sha256.lower():
                raise ValueError(f"SHA mismatch for {dest.name}")
        if dest.exists():
            dest.unlink()
        tmp_path.replace(dest)
        return True
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def fetch_json_from_url(url: str) -> dict:
    """Tai va giai ma JSON tu signed URL.

    Args:
        url (str): Duong dan signed URL cua file JSON.

    Returns:
        dict: Doi tuong dictionary da parse.
    """
    def _get() -> dict:
        with urllib.request.urlopen(url, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))

    return retry_call(_get, retries=4, base_wait=1.5)


def list_all_session_files(
    client,
    user: str,
    slug: str,
    version_label: str | None = None,
) -> list:
    """Liet ke toan bo file output cua mot notebook session co phan trang.

    Args:
        client: Kaggle SDK kernels_api_client.
        user (str): Ten tai khoan so huu kernel.
        slug (str): Kernel slug.
        version_label (str | None): Nhan phien ban (vd 'v1').

    Returns:
        list: Danh sach doi tuong file tra ve tu Kaggle.
    """
    all_files = []
    token = None
    seen_tokens: set[str] = set()
    for _ in range(30):
        req = ApiListKernelSessionOutputRequest()
        req.user_name = user
        req.kernel_slug = slug
        req.page_size = 200
        if version_label is not None:
            req.version_label = version_label
        if token is not None:
            req.page_token = token
        resp = retry_call(
            lambda r=req: client.list_kernel_session_output(r),
            retries=4,
            base_wait=1.5,
        )
        batch = resp.files or []
        all_files.extend(batch)
        nxt = getattr(resp, "next_page_token", None) or getattr(
            resp, "nextPageToken", None
        )
        if not nxt or nxt in seen_tokens:
            break
        seen_tokens.add(nxt)
        token = nxt
    return all_files


def target_root_for_manifest(manifest: dict) -> Path:
    """Xac dinh thu muc module dich tu thong tin export_manifest.json.

    Args:
        manifest (dict): Noi dung export_manifest.json.

    Returns:
        Path: Duong dan thu muc dich trong 09_... hoac 10_...
    """
    variants = manifest.get("variants") or []
    exps = sorted({v[0] for v in variants if isinstance(v, list) and v})
    if len(exps) == 1 and exps[0] in EXP_TO_DIR:
        return EXP_TO_DIR[exps[0]]
    raise ValueError(
        f"Unsupported or multi-experiment manifest: {exps} "
        f"(nb={manifest.get('notebook_id')})"
    )


def build_target_map(
    manifest: dict,
    files: list,
) -> tuple[dict[str, dict], Path]:
    """Xay dung ban do anh xa file trong manifest va chuan hoa duong dan.

    Args:
        manifest (dict): Noi dung export_manifest.json.
        files (list): Danh sach doi tuong file tu Kaggle API.

    Returns:
        tuple[dict[str, dict], Path]: (thong tin theo rel_path, thu muc dich).
    """
    default_root = None
    try:
        default_root = target_root_for_manifest(manifest)
    except ValueError:
        pass

    manifest_map: dict[str, dict] = {}
    for entry in manifest.get("files") or []:
        rel = str(entry.get("path", "")).replace("\\", "/").lstrip("/")
        if rel:
            manifest_map[rel] = {
                "bytes": entry.get("bytes"),
                "sha256": entry.get("sha256"),
            }

    return manifest_map, default_root


def resolve_dest_path(rel_path: str, manifest: dict) -> Path:
    """Tim duong dan luu file cu the ho tro notebook gop 2 experiment.

    Args:
        rel_path (str): Duong dan tuong doi (parameters/.../foo_meta.json).
        manifest (dict): Noi dung export_manifest.json.

    Returns:
        Path: Duong dan day du tren dia local.
    """
    variants = manifest.get("variants") or []
    exps = sorted({v[0] for v in variants if isinstance(v, list) and v})
    if len(exps) == 1:
        base_dir = EXP_TO_DIR[exps[0]]
    else:
        matched_exp = None
        for exp, var in variants:
            slug = f"{exp}_{var}".lower()
            if slug in rel_path:
                matched_exp = exp
                break
        if matched_exp is None:
            matched_exp = exps[0]
        base_dir = EXP_TO_DIR[matched_exp]

    if rel_path == "export_manifest.json":
        nb_id = str(manifest.get("notebook_id", "unknown"))
        return base_dir / "manifests" / f"export_manifest_{nb_id}.json"
    return base_dir / rel_path


def inspect_sources(
    api: KaggleApi,
    refs: list[tuple[str, str]],
) -> list[dict]:
    """Quet toan bo link Kaggle va cac version cua tuankietquach/help-kien.

    Args:
        api (KaggleApi): Phien lam viec KaggleApi da xac thuc.
        refs (list[tuple[str, str]]): Danh sach (user, slug) tu file link.

    Returns:
        list[dict]: Danh sach mo ta tung nguon notebook da dinh danh.
    """
    csv_pairs = {(u, s) for _, u, s, _, _ in CSV_RESULT_LINKS}
    sources_by_nb: dict[str, dict] = {}
    unidentified: list[dict] = []

    def _probe_one(
        user: str,
        slug: str,
        version_label: str | None = None,
    ) -> dict:
        ref = f"{user}/{slug}"
        label_tag = f"@{version_label}" if version_label else ""
        info: dict = {
            "ref": ref,
            "user": user,
            "slug": slug,
            "version_label": version_label,
            "status": "UNKNOWN",
            "error": "",
            "files": [],
            "manifest": None,
            "manifest_file": None,
            "zip_only": False,
            "zip_file": None,
        }
        try:
            with api.build_kaggle_client() as kaggle_cli:
                k_cli = kaggle_cli.kernels.kernels_api_client
                if version_label is None:
                    st = retry_call(
                        lambda: api.kernels_status(ref),
                        retries=6,
                        base_wait=1.5,
                    )
                    info["status"] = (
                        str(getattr(st, "status", st)).split(".")[-1]
                    )
                files = list_all_session_files(
                    k_cli, user, slug, version_label=version_label
                )
            info["files"] = files
            mans = [
                f
                for f in files
                if f.file_name.endswith("export_manifest.json")
            ]
            zips = [
                f
                for f in files
                if f.file_name.endswith("_artifacts.zip")
            ]
            if mans and getattr(mans[0], "url", None):
                info["manifest_file"] = mans[0]
                info["manifest"] = fetch_json_from_url(mans[0].url)
                if version_label is not None:
                    info["status"] = "COMPLETE"
            elif zips and len(files) <= 2:
                info["zip_only"] = True
                info["zip_file"] = zips[0]
                zname = zips[0].file_name.lower()
                m_id = re.search(
                    r"(?:export|seeds)[_-]([cg]pu\d+)", zname
                )
                if m_id:
                    info["inferred_nb_id"] = m_id.group(1).upper()
            if not info.get("manifest") and not info.get("inferred_nb_id"):
                m_slug = re.search(
                    r"(?:export|seeds)[_-]([cg]pu\d+)", slug.lower()
                )
                if m_slug:
                    info["inferred_nb_id"] = m_slug.group(1).upper()
                elif slug == "m2-v4-and-m3-g1-g2":
                    info["inferred_nb_id"] = "GPU12"
            nb_lbl = (
                info["manifest"].get("notebook_id")
                if info["manifest"]
                else info.get("inferred_nb_id", "?")
            )
            print(
                f"[SCAN] {ref}{label_tag:4s} | status={info['status']} "
                f"| files={len(files)} | nb={nb_lbl}",
                flush=True,
            )
        except Exception as exc:
            info["status"] = "ACCESS_ERR"
            info["error"] = f"{type(exc).__name__}: {str(exc)[:120]}"
            print(
                f"[SCAN] {ref}{label_tag:4s} | ERR {info['error']}",
                flush=True,
            )
        return info

    tasks = []
    for user, slug in refs:
        if (user, slug) in csv_pairs:
            continue
        if user == "tuankietquach" and slug == "help-kien":
            for ver in list(range(1, 10)) + [None]:
                lbl = f"v{ver}" if ver else None
                tasks.append((user, slug, lbl))
        else:
            tasks.append((user, slug, None))

    probed: list[dict] = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = [pool.submit(_probe_one, u, s, lbl) for u, s, lbl in tasks]
        for fut in as_completed(futs):
            probed.append(fut.result())

    for item in probed:
        man = item.get("manifest")
        nb_id = None
        if man and man.get("notebook_id"):
            nb_id = man["notebook_id"]
        elif item.get("inferred_nb_id"):
            nb_id = item["inferred_nb_id"]
        if nb_id:
            sources_by_nb[nb_id] = item
        else:
            unidentified.append(item)

    result = list(sources_by_nb.values()) + unidentified
    return result


def pull_direct_notebook(
    source: dict,
    dry_run: bool,
    allow_tier2: bool,
    allow_tier3: bool,
) -> dict:
    """Keo cac file chon loc tu output roi tren Kaggle cua 1 notebook.

    Args:
        source (dict): Thong tin nguon tu inspect_sources().
        dry_run (bool): Neu True chi thong ke khong tai xuong.
        allow_tier2 (bool): Cho phep keo Tầng 2.
        allow_tier3 (bool): Cho phep keo Tầng 3.

    Returns:
        dict: Bao cao ket qua keo cua notebook.
    """
    man = source["manifest"]
    nb_id = man["notebook_id"]
    files = source["files"]
    man_file = source["manifest_file"]
    man_rel_prefix = man_file.file_name if man_file else None
    manifest_map, _ = build_target_map(man, files)

    selected = []
    for f_obj in files:
        rel = normalize_rel_path(f_obj.file_name, man_rel_prefix)
        keep, tier = should_select_file(
            rel, allow_tier2=allow_tier2, allow_tier3=allow_tier3
        )
        if not keep:
            continue
        meta = manifest_map.get(rel, {})
        dest = resolve_dest_path(rel, man)
        selected.append((f_obj, rel, tier, dest, meta))

    stats = {
        "notebook_id": nb_id,
        "ref": source["ref"]
        + (f" ({source['version_label']})" if source["version_label"] else ""),
        "status": source["status"],
        "selected_files": len(selected),
        "downloaded": 0,
        "skipped_existing": 0,
        "bytes_total": 0,
        "bytes_by_tier": {},
    }

    if dry_run:
        for f_obj, _rel, tier, _dest, meta in selected:
            sz = int(
                meta.get("bytes")
                or getattr(f_obj, "size", 0)
                or 0
            )
            stats["bytes_total"] += sz
            stats["bytes_by_tier"][tier] = (
                stats["bytes_by_tier"].get(tier, 0) + sz
            )
        return stats

    def _worker(task):
        f_obj, _rel, tier, dest, meta = task
        url = getattr(f_obj, "url", None)
        if not url:
            raise ValueError(f"Missing signed URL for {f_obj.file_name}")
        did_dl = download_url_to_path(
            url=url,
            dest=dest,
            expected_bytes=meta.get("bytes"),
            expected_sha256=meta.get("sha256"),
        )
        sz = dest.stat().st_size
        return did_dl, tier, sz

    with ThreadPoolExecutor(max_workers=3) as pool:
        futs = [pool.submit(_worker, item) for item in selected]
        for fut in as_completed(futs):
            did_dl, tier, sz = fut.result()
            if did_dl:
                stats["downloaded"] += 1
            else:
                stats["skipped_existing"] += 1
            stats["bytes_total"] += sz
            stats["bytes_by_tier"][tier] = (
                stats["bytes_by_tier"].get(tier, 0) + sz
            )

    return stats


class HttpRangeFile(io.RawIOBase):
    """Doc file ZIP tu xa qua HTTP Range (tranh tai 7 GB/notebook)."""

    def __init__(self, url: str, total_size: int) -> None:
        self.url = url
        self.size = total_size
        self.pos = 0
        self._buf = b""
        self._buf_start = 0

    def readable(self) -> bool:
        """Cho biet stream co ho tro doc."""
        return True

    def seekable(self) -> bool:
        """Cho biet stream co ho tro seek."""
        return True

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        """Di chuyen con tro doc ben trong tep tu xa."""
        if whence == io.SEEK_SET:
            self.pos = offset
        elif whence == io.SEEK_CUR:
            self.pos += offset
        elif whence == io.SEEK_END:
            self.pos = self.size + offset
        self.pos = max(0, min(self.size, self.pos))
        return self.pos

    def tell(self) -> int:
        """Tra ve vi tri con tro hien tai."""
        return self.pos

    def _fetch_range(self, start: int, end: int) -> bytes:
        def _get() -> bytes:
            req = urllib.request.Request(
                self.url, headers={"Range": f"bytes={start}-{end}"}
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()

        return retry_call(_get, retries=4, base_wait=2.0)

    def read(self, n: int = -1) -> bytes:
        """Doc n byte tai vi tri con tro, co cua so dem 512 KB."""
        if n == 0 or self.pos >= self.size:
            return b""
        if n is None or n < 0:
            n = self.size - self.pos
        end_pos = min(self.size, self.pos + n)
        if not (
            self._buf_start <= self.pos
            and end_pos <= self._buf_start + len(self._buf)
        ):
            fetch_len = max(n, 524288)
            fetch_end = min(self.size - 1, self.pos + fetch_len - 1)
            self._buf_start = self.pos
            self._buf = self._fetch_range(self.pos, fetch_end)
        start_idx = self.pos - self._buf_start
        end_idx = min(len(self._buf), start_idx + n)
        out = self._buf[start_idx:end_idx]
        self.pos += len(out)
        return out


def pull_zip_only_notebook(
    source: dict,
    dry_run: bool,
    allow_tier2: bool,
    allow_tier3: bool,
) -> dict:
    """Doc chon loc ZIP (GPU05/GPU06) tu xa qua HTTP Range (khong tai 7 GB).

    Args:
        source (dict): Thong tin nguon tu inspect_sources().
        dry_run (bool): Neu True chi thong ke thong tin ZIP.
        allow_tier2 (bool): Cho phep trich Tầng 2.
        allow_tier3 (bool): Cho phep trich Tầng 3.

    Returns:
        dict: Bao cao ket qua keo/trich xuat.
    """
    nb_id = source.get("inferred_nb_id", "UNKNOWN")
    zip_obj = source["zip_file"]
    zname = zip_obj.file_name
    stats = {
        "notebook_id": nb_id,
        "ref": source["ref"],
        "status": f"{source['status']} (RANGE-ZIP)",
        "selected_files": 0,
        "downloaded": 0,
        "skipped_existing": 0,
        "bytes_total": 0,
        "bytes_by_tier": {},
    }

    if dry_run:
        return stats

    def _probe_size() -> int:
        req = urllib.request.Request(
            zip_obj.url, headers={"Range": "bytes=0-0"}
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            cr = resp.headers.get("Content-Range", "")
            return int(cr.split("/")[-1])

    total_size = retry_call(_probe_size, retries=4, base_wait=2.0)
    print(
        f"[ZIP-RANGE] Opening {nb_id} ({zname}, "
        f"{total_size / 1048576:.1f} MB) via HTTP Range...",
        flush=True,
    )

    with zipfile.ZipFile(HttpRangeFile(zip_obj.url, total_size), "r") as zf:
        members = [m for m in zf.infolist() if not m.is_dir()]
        man_entry = next(
            (
                m
                for m in members
                if m.filename.replace("\\", "/").endswith(
                    "export_manifest.json"
                )
            ),
            None,
        )
        if man_entry is None:
            raise RuntimeError(f"Missing export_manifest.json in {zname}")
        man = json.loads(zf.read(man_entry).decode("utf-8"))
        stats["notebook_id"] = man.get("notebook_id", nb_id)
        manifest_map, _ = build_target_map(man, [])
        man_prefix = man_entry.filename.replace("\\", "/")

        for info in members:
            rel = normalize_rel_path(info.filename, man_prefix)
            keep, tier = should_select_file(
                rel, allow_tier2=allow_tier2, allow_tier3=allow_tier3
            )
            if not keep:
                continue
            stats["selected_files"] += 1
            dest = resolve_dest_path(rel, man)
            dest.parent.mkdir(parents=True, exist_ok=True)
            meta = manifest_map.get(rel, {})
            exp_sha = meta.get("sha256")
            exp_sz = meta.get("bytes")
            if dest.exists():
                sz_ok = exp_sz is None or dest.stat().st_size == exp_sz
                sha_ok = (
                    exp_sha is None
                    or sha256_file(dest).lower() == exp_sha.lower()
                )
                if sz_ok and sha_ok:
                    stats["skipped_existing"] += 1
                    sz_ex = dest.stat().st_size
                    stats["bytes_total"] += sz_ex
                    stats["bytes_by_tier"][tier] = (
                        stats["bytes_by_tier"].get(tier, 0) + sz_ex
                    )
                    continue
            data = zf.read(info)
            if exp_sha:
                got_sha = hashlib.sha256(data).hexdigest().lower()
                if got_sha != exp_sha.lower():
                    raise ValueError(f"ZIP SHA mismatch for {rel}")
            dest.write_bytes(data)
            stats["downloaded"] += 1
            sz = len(data)
            stats["bytes_total"] += sz
            stats["bytes_by_tier"][tier] = (
                stats["bytes_by_tier"].get(tier, 0) + sz
            )

    mb = stats["bytes_total"] / (1024 * 1024)
    print(
        f"[ZIP-RANGE] {stats['notebook_id']:6s} | "
        f"files={stats['selected_files']:3d} | new={stats['downloaded']:3d} "
        f"skip={stats['skipped_existing']:3d} | {mb:6.2f} MB",
        flush=True,
    )
    return stats


def check_m3_m5_csv_sources(api: KaggleApi) -> list[dict]:
    """Doi chieu 2 nguon CSV 3-seed M3 va M5 tren Kaggle voi ban local.

    Args:
        api (KaggleApi): Phien KaggleApi da xac thuc.

    Returns:
        list[dict]: Ket qua doi chieu tung nguon CSV.
    """
    reports = []
    with api.build_kaggle_client() as kaggle_cli:
        k_cli = kaggle_cli.kernels.kernels_api_client
        for tag, user, slug, local_dir, key_csv in CSV_RESULT_LINKS:
            ref = f"{user}/{slug}"
            rec = {
                "tag": tag,
                "ref": ref,
                "status": "UNKNOWN",
                "match_local": None,
                "note": "",
            }
            try:
                st = retry_call(lambda: api.kernels_status(ref))
                rec["status"] = str(getattr(st, "status", st)).split(".")[-1]
                files = list_all_session_files(k_cli, user, slug)
                match_f = [
                    f for f in files if f.file_name.endswith(key_csv)
                ]
                local_file = local_dir / key_csv
                if match_f and local_file.exists():
                    def _fetch_csv() -> bytes:
                        with urllib.request.urlopen(
                            match_f[0].url, timeout=20
                        ) as r:
                            return r.read()

                    remote_bytes = retry_call(_fetch_csv, retries=4)
                    r_sha = hashlib.sha256(remote_bytes).hexdigest()
                    l_sha = sha256_file(local_file)
                    rec["match_local"] = r_sha == l_sha
                    rec["note"] = (
                        "Identical SHA-256"
                        if r_sha == l_sha
                        else f"Diff SHA: remote={len(remote_bytes)}B "
                        f"vs local={local_file.stat().st_size}B"
                    )
                elif not local_file.exists():
                    rec["note"] = "Missing local file"
                else:
                    rec["note"] = "Missing remote key CSV"
            except Exception as exc:
                rec["status"] = "ERR"
                rec["note"] = f"{type(exc).__name__}: {str(exc)[:100]}"
            reports.append(rec)
    return reports


def build_parameters_and_parity_tables() -> tuple[int, int]:
    """Tong hop tat ca *_meta.json thanh CSV tham so va doi chieu parity.

    Returns:
        tuple[int, int]: (so dong parameters_summary, so dong parity_audit).
    """
    meta_files = []
    for base_dir in set(EXP_TO_DIR.values()):
        p_dir = base_dir / "parameters"
        if p_dir.exists():
            meta_files.extend(sorted(p_dir.rglob("*_meta.json")))

    param_rows = []
    parity_rows = []

    fold_csv_cache: dict[str, pd.DataFrame] = {}
    for exp_name, (res_dir, pattern) in EXP_TO_RESULTS_PATTERNS.items():
        if not res_dir.exists():
            continue
        frames = []
        for csv_path in sorted(res_dir.glob(f"seed_*/{pattern}")):
            seed_part = csv_path.parent.name
            seed_val = int(seed_part.replace("seed_", ""))
            df = pd.read_csv(csv_path)
            df["_seed"] = seed_val
            frames.append(df)
        if frames:
            fold_csv_cache[exp_name] = pd.concat(frames, ignore_index=True)

    for mf in meta_files:
        data = json.loads(mf.read_text(encoding="utf-8"))
        q90 = data.get("conformal_q90") or {}
        sm = data.get("sanity_metrics") or {}
        exp = str(data.get("experiment", ""))
        var = str(data.get("variant", ""))
        fold = str(data.get("fold", ""))
        model = str(data.get("model", ""))
        seed_val = int(data.get("seed", 0))
        dev = str(data.get("device_used", ""))

        q_low = q90.get("q_low", q90.get("global_q_low", ""))
        q_high = q90.get("q_high", q90.get("global_q_high", ""))
        row = {
            "seed": seed_val,
            "experiment": exp,
            "variant": var,
            "slug": data.get("slug", ""),
            "fold": fold,
            "model": model,
            "device_used": dev,
            "num_features": data.get("num_features", ""),
            "target_mode": data.get("target_mode", ""),
            "smearing_factor": data.get("smearing_factor", ""),
            "init_score_base": data.get("init_score_base", ""),
            "loss_type": data.get("loss_type", ""),
            "asym_alpha": data.get("asym_alpha", ""),
            "best_iteration": data.get("best_iteration", ""),
            "train_sec": data.get("train_sec", ""),
            "m7_class": q90.get("m7_class", ""),
            "q_low": q_low,
            "q_high": q_high,
            "All_MAE_hours": sm.get("All_MAE_hours", ""),
            "All_RMSE_hours": sm.get("All_RMSE_hours", ""),
            "LE168_MAE_hours": sm.get("LE168_MAE_hours", ""),
            "LE168_R2": sm.get("LE168_R2", ""),
            "LE168_PICP_90_pct": sm.get("LE168_PICP_90_pct", ""),
            "LE168_MPIW_hours": sm.get("LE168_MPIW_hours", ""),
            "LE168_Underprediction_pct": sm.get(
                "LE168_Underprediction_pct", ""
            ),
            "GT168_MAE_hours": sm.get("GT168_MAE_hours", ""),
            "meta_relpath": str(mf.relative_to(OUTPUT_ROOT)).replace(
                "\\", "/"
            ),
        }
        param_rows.append(row)

        df_csv = fold_csv_cache.get(exp)
        if df_csv is None:
            continue
        sub = df_csv[
            (df_csv["_seed"] == seed_val)
            & (df_csv["Fold"].astype(str) == fold)
            & (df_csv["Model"].astype(str) == model)
        ]
        # Match variant tolerantly across export vs 3-seed CSV names
        exact = sub[sub["Variant"].astype(str) == var]
        if exact.empty:
            var_map = {
                "EXP1_TH2a_C8": "EXP1_TH2a_C8_Cluster",
                "EXP2_TH2b_C10": "EXP2_TH2b_C10_Series",
                "EXP4_CleanTrain": "EXP4_TH2_CleanTrain",
                "B0": "C0_Baseline",
            }
            mapped = var_map.get(var)
            if mapped:
                exact = sub[sub["Variant"].astype(str) == mapped]
            elif var == "B0":
                exact = sub[
                    sub["Variant"].astype(str).str.contains("Baseline")
                ]
        if exact.empty:
            continue
        r0 = exact.iloc[0]
        exp_all = sm.get("All_MAE_hours")
        exp_le = sm.get("LE168_MAE_hours")
        exp_picp = sm.get("LE168_PICP_90_pct")
        csv_all = float(r0["MAE_hours"])
        csv_le = float(r0["LE168_MAE_hours"])
        csv_picp = float(r0["LE168_PICP_90_pct"])
        parity_rows.append(
            {
                "seed": seed_val,
                "experiment": exp,
                "variant": var,
                "fold": fold,
                "model": model,
                "device_used": dev,
                "export_All_MAE": exp_all,
                "csv_All_MAE": csv_all,
                "diff_All_MAE": (
                    round(float(exp_all) - csv_all, 6)
                    if exp_all is not None
                    else ""
                ),
                "abs_diff_All_MAE": (
                    round(abs(float(exp_all) - csv_all), 6)
                    if exp_all is not None
                    else ""
                ),
                "export_LE168_MAE": exp_le,
                "csv_LE168_MAE": csv_le,
                "diff_LE168_MAE": (
                    round(float(exp_le) - csv_le, 6)
                    if exp_le is not None
                    else ""
                ),
                "export_LE168_PICP": exp_picp,
                "csv_LE168_PICP": csv_picp,
                "diff_LE168_PICP": (
                    round(float(exp_picp) - csv_picp, 6)
                    if exp_picp is not None
                    else ""
                ),
            }
        )

    param_out = OUTPUT_ROOT / "parameters_summary_3seeds.csv"
    parity_out = OUTPUT_ROOT / "parity_audit_cpu_vs_gpu_3seeds.csv"

    if param_rows:
        df_p = pd.DataFrame(param_rows).sort_values(
            ["experiment", "variant", "seed", "fold", "model"]
        )
        df_p.to_csv(param_out, index=False, encoding="utf-8-sig")
    if parity_rows:
        df_a = pd.DataFrame(parity_rows).sort_values(
            ["experiment", "variant", "seed", "fold", "model"]
        )
        df_a.to_csv(parity_out, index=False, encoding="utf-8-sig")

    return len(param_rows), len(parity_rows)


def write_pull_inventory_md(
    assignment: dict[str, dict[str, str]],
    pull_stats: dict[str, dict],
    csv_reports: list[dict],
    missing_sources: dict[str, dict],
) -> None:
    """Xuat bao cao kiem ke pull_inventory_49_notebooks.md.

    Args:
        assignment (dict): Bang phan cong 49 notebook.
        pull_stats (dict): Thong ke ket qua keo theo notebook_id.
        csv_reports (list[dict]): Ket qua doi chieu M3/M5 CSV.
        missing_sources (dict): Thong tin cac notebook chua COMPLETE.
    """
    lines = [
        "# Kiểm Kê Kéo Artifacts 49 Notebook Xuất 3-Seed (Kaggle -> Local)",
        "",
        "## 1. Tổng hợp trạng thái 49 Notebook",
        "",
        "| Mã NB | Thành viên | Biến thể | Trạng thái | File đã chọn | Tổng MB | Ghi chú |",
        "| :---: | :--- | :--- | :---: | :---: | :---: | :--- |",
    ]
    missing_ids = []
    tot_mb = 0.0
    for nb_id in sorted(assignment.keys()):
        meta = assignment[nb_id]
        st = pull_stats.get(nb_id)
        if st:
            mb = st["bytes_total"] / (1024 * 1024)
            tot_mb += mb
            note = st["ref"]
            lines.append(
                f"| `{nb_id}` | {meta['member']} | `{meta['variants']}` | "
                f"{st['status']} | {st['selected_files']} | {mb:.2f} | `{note}` |"
            )
        else:
            miss = missing_sources.get(nb_id, {})
            status = miss.get("status", "MISSING")
            note = miss.get("error") or miss.get("ref", "Chưa có dữ liệu")
            missing_ids.append(nb_id)
            lines.append(
                f"| `{nb_id}` | {meta['member']} | `{meta['variants']}` | "
                f"**{status}** | 0 | 0.00 | `{note}` |"
            )

    lines.extend(
        [
            "",
            f"- **Tổng số notebook đã kéo được artifacts:** `{len(pull_stats)}/49`",
            f"- **Tổng dung lượng dữ liệu chọn lọc đã kéo:** `{tot_mb:.2f} MB`",
            f"- **Danh sách còn thiếu:** `{', '.join(missing_ids) if missing_ids else 'Không có'}`",
            "",
            "## 2. Đối chiếu 2 nguồn CSV 3-seed (`M3`, `M5`) trên Kaggle",
            "",
            "| Nguồn | Link Kaggle | Trạng thái | Khớp bản local? | Ghi chú |",
            "| :---: | :--- | :---: | :---: | :--- |",
        ]
    )
    for rec in csv_reports:
        lines.append(
            f"| `{rec['tag']}` | `{rec['ref']}` | {rec['status']} | "
            f"{rec['match_local']} | {rec['note']} |"
        )

    if missing_ids:
        only_arg = ",".join(missing_ids)
        lines.extend(
            [
                "",
                "## 3. Lệnh kéo bổ sung khi các notebook còn thiếu hoàn tất",
                "",
                "```bash",
                f"python 05_Output_Cac_Notebook/keo_artifacts_kaggle_3seeds.py --only {only_arg}",
                "```",
            ]
        )

    inv_path = OUTPUT_ROOT / "pull_inventory_49_notebooks.md"
    inv_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Phan tich tham so dong lenh.

    Args:
        argv (list[str]): Danh sach tham so CLI.

    Returns:
        argparse.Namespace: Tham so da phan tich.
    """
    parser = argparse.ArgumentParser(
        description="Keo chon loc artifacts 49 notebook 3-seed tu Kaggle."
    )
    parser.add_argument(
        "--only",
        type=str,
        default="",
        help="Chi keo cac ma notebook (phan cach boi dau phay, vd GPU08,GPU11).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Chi quet va thong ke du kien, khong tai xuong.",
    )
    parser.add_argument(
        "--skip-zips",
        action="store_true",
        help="Bo qua cac notebook chi co file ZIP lon (GPU05/GPU06).",
    )
    parser.add_argument(
        "--skip-tier2",
        action="store_true",
        help="Khong tai saved_models va preprocessors.joblib.",
    )
    parser.add_argument(
        "--skip-tier3",
        action="store_true",
        help="Khong tai detailed_predictions/*.parquet.",
    )
    return parser.parse_args(argv)


def main() -> int:
    """Diem vao chinh cua chuong trinh keo artifacts.

    Returns:
        int: Ma thoat he thong.
    """
    args = parse_args(sys.argv[1:])
    only_set = {
        tok.strip().upper()
        for tok in args.only.split(",")
        if tok.strip()
    }

    api = KaggleApi()
    retry_call(api.authenticate, retries=4, base_wait=1.5)

    assignment = load_assignment_table(ASSIGNMENT_MD_PATH)
    refs = extract_kaggle_refs(LINKS_MD_PATH)
    sources = inspect_sources(api, refs)

    pull_stats: dict[str, dict] = {}
    missing_sources: dict[str, dict] = {}

    for src in sources:
        man = src.get("manifest")
        nb_id = (
            man.get("notebook_id") if man else src.get("inferred_nb_id")
        )
        if not nb_id:
            continue
        if only_set and nb_id not in only_set:
            continue
        if man is None and not (src.get("zip_only") and not args.skip_zips):
            missing_sources[nb_id] = src
            continue

        if src.get("zip_only"):
            if args.skip_zips:
                missing_sources[nb_id] = src
                continue
            st = pull_zip_only_notebook(
                src,
                dry_run=args.dry_run,
                allow_tier2=not args.skip_tier2,
                allow_tier3=not args.skip_tier3,
            )
            pull_stats[st["notebook_id"]] = st
        else:
            st = pull_direct_notebook(
                src,
                dry_run=args.dry_run,
                allow_tier2=not args.skip_tier2,
                allow_tier3=not args.skip_tier3,
            )
            pull_stats[st["notebook_id"]] = st
            mb = st["bytes_total"] / (1024 * 1024)
            print(
                f"[PULL] {st['notebook_id']:6s} | files={st['selected_files']:3d} "
                f"| new={st['downloaded']:3d} skip={st['skipped_existing']:3d} "
                f"| {mb:6.2f} MB",
                flush=True,
            )

    # Ghi nhan cac ma nam ngoai danh sach link / bi loi khi chua --only
    if not only_set:
        for nb_id in assignment:
            if nb_id not in pull_stats and nb_id not in missing_sources:
                missing_sources[nb_id] = {
                    "status": "NO_OUTPUT",
                    "ref": "Chưa có output trên Kaggle",
                }

    csv_reports = check_m3_m5_csv_sources(api)
    for rec in csv_reports:
        print(
            f"[CSV] {rec['tag']:6s} | {rec['ref']} | status={rec['status']} "
            f"| match={rec['match_local']} | {rec['note']}",
            flush=True,
        )
    if not args.dry_run:
        n_param, n_parity = build_parameters_and_parity_tables()
        if not only_set:
            write_pull_inventory_md(
                assignment, pull_stats, csv_reports, missing_sources
            )
        print(
            f"\n[DONE] parameters_summary_3seeds={n_param} rows | "
            f"parity_audit={n_parity} rows",
            flush=True,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
