"""Tao bo 11 notebook Kaggle (6 SHAP + 5 Wilcoxon streaming) cho Engine v2.1.

Sinh tu dong:
- 6 notebook SHAP trong ``shap/`` (1 GPU XGBoost + 5 CPU CatBoost song song)
  tren toan bo ~3.48M dong Eval Fold 3 (Q4, Seed 42).
- 5 notebook Wilcoxon streaming trong ``wilcoxon/`` (5 shard CPU song song)
  doi chieu 35 cap (34 bien the vs B0 + baseline noi bo + M6/M7 dac thu)
  tren 7 mo hinh x 9 luot x 6 tang chan troi (Trip + Row Wilcoxon).
"""

# 1. Thu vien chuan
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
OUT_ROOT = REPO_ROOT / "05_Output_Cac_Notebook"
CPU04_NB = (
    REPO_ROOT
    / "02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem"
    / "05_Notebook_Xuat_Model_3Seeds"
    / "01_Võ Đình Kiên"
    / "DS317_Export_CPU04_Combined_C2_Plus_M4_M8_3Seeds.ipynb"
)
PULL_INV_MD = OUT_ROOT / "pull_inventory_49_notebooks.md"


def make_cell(cell_type: str, source: str) -> dict:
    """Tao o cell Jupyter chuan nbformat 4 sach outputs."""
    lines = source.splitlines(keepends=True)
    if lines and not lines[-1].endswith("\n"):
        pass
    base = {
        "cell_type": cell_type,
        "metadata": {},
        "source": lines,
    }
    if cell_type == "code":
        base["execution_count"] = None
        base["outputs"] = []
    return base


def write_notebook(path: Path, cells: list[dict]) -> None:
    """Ghi tep .ipynb chuan UTF-8 voi metadata Python 3."""
    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.10.0",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(nb, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def extract_engine_prep_core() -> str:
    """Trich loi Engine v2.1 (Module 1..8, khong kem PyTorch DL) tu CPU04."""
    nb = json.loads(CPU04_NB.read_text(encoding="utf-8"))
    lines = "".join(nb["cells"][2]["source"]).splitlines()
    cut_idx = next(
        i
        for i, ln in enumerate(lines)
        if "# 3 GBDT + 4 PYTORCH DL" in ln
    )
    return "\n".join(lines[:cut_idx]).rstrip() + "\n"


SHAP_CONFIGS_META = {
    "B0": {
        "slug": "00_baseline_b0",
        "title": "B0 Baseline (20 dac trung, raw)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": False,
        "use_m8": False,
    },
    "M3_EXP6_ALL": {
        "slug": "m3_features_exp6_all_combined",
        "title": "M3 EXP6_ALL_Combined (40 dac trung, raw)",
        "use_m1_cap": False,
        "use_m3": True,
        "use_m4": False,
        "use_m8": False,
    },
    "M4_RTMA_32": {
        "slug": "m4_rtma_rtma_32",
        "title": "M4 RTMA_32 (32 dac trung, raw)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": True,
        "use_m8": False,
    },
    "M5_T1": {
        "slug": "m5_selection_t1_all20_log1p",
        "title": "M5 T1_all20_log1p (20 dac trung, log1p)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": False,
        "use_m8": False,
    },
    "M5_ST2": {
        "slug": "m5_selection_st2_mi12_log1p",
        "title": "M5 ST2_mi12_log1p (12 dac trung, log1p)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": False,
        "use_m8": False,
    },
    "M6_V2": {
        "slug": "m6_asymloss_v2_a1.5",
        "title": "M6 V2_a1.5 (20 dac trung, Expectile alpha=1.5)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": False,
        "use_m8": False,
    },
    "M6_V3": {
        "slug": "m6_asymloss_v3_a2.5",
        "title": "M6 V3_a2.5 (20 dac trung, Expectile alpha=2.5)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": False,
        "use_m8": False,
    },
    "M8_EXP2_C10": {
        "slug": "m8_enrichment_exp2_th2b_c10",
        "title": "M8 EXP2_TH2b_C10 (25 dac trung, raw)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": False,
        "use_m8": True,
    },
    "M8_EXP4_Clean": {
        "slug": "m8_enrichment_exp4_cleantrain",
        "title": "M8 EXP4_CleanTrain (50 dac trung, raw)",
        "use_m1_cap": False,
        "use_m3": False,
        "use_m4": False,
        "use_m8": True,
    },
    "C1": {
        "slug": "combined_modules_c1_m1_m2_m3_m7",
        "title": "Combined C1_M1_M2_M3_M7 (40 dac trung, raw)",
        "use_m1_cap": True,
        "use_m3": True,
        "use_m4": False,
        "use_m8": False,
    },
    "C2": {
        "slug": "combined_modules_c2_plus_m4_m8",
        "title": "Combined C2_Plus_M4_M8 (57 dac trung, raw)",
        "use_m1_cap": True,
        "use_m3": True,
        "use_m4": True,
        "use_m8": True,
    },
    "C3": {
        "slug": "combined_modules_c3_full_log1p",
        "title": "Combined C3_Full_Log1p (57 dac trung, log1p)",
        "use_m1_cap": True,
        "use_m3": True,
        "use_m4": True,
        "use_m8": True,
    },
}

SHAP_NOTEBOOKS = [
    (
        "SHAP_00_GPU_XGBoost_All12_3M.ipynb",
        "GPU",
        "XGBoost",
        list(SHAP_CONFIGS_META.keys()),
    ),
    (
        "SHAP_01_CPU_CatBoost_B0_M3_M4_3M.ipynb",
        "CPU",
        "CatBoost",
        ["B0", "M3_EXP6_ALL", "M4_RTMA_32"],
    ),
    (
        "SHAP_02_CPU_CatBoost_M5_T1_ST2_3M.ipynb",
        "CPU",
        "CatBoost",
        ["M5_T1", "M5_ST2"],
    ),
    (
        "SHAP_03_CPU_CatBoost_M6_V2_V3_3M.ipynb",
        "CPU",
        "CatBoost",
        ["M6_V2", "M6_V3"],
    ),
    (
        "SHAP_04_CPU_CatBoost_M8_C10_Clean_3M.ipynb",
        "CPU",
        "CatBoost",
        ["M8_EXP2_C10", "M8_EXP4_Clean"],
    ),
    (
        "SHAP_05_CPU_CatBoost_C1_C2_C3_3M.ipynb",
        "CPU",
        "CatBoost",
        ["C1", "C2", "C3"],
    ),
]


SHAP_RUNNER_CODE = '''"""Cell 3: Tinh TreeSHAP full ~3.48M dong Eval Fold 3 (Q4, Seed 42)."""

import glob
import json
import os
import time
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


HORIZON_NAMES = (
    'All',
    'LE_168h',
    'H1_LE_24h',
    'H2_24_72h',
    'H3_72_168h',
    'H4_GT_168h',
)
PLOT_HORIZONS = ('H1_LE_24h', 'H2_24_72h', 'H3_72_168h', 'H4_GT_168h')


def resolve_bundle_file(slug: str, filename: str) -> Path:
    """Tim file trong thu muc weights hoac giai nen tu zip bundle."""
    cache_dir = Path(WORK_DIR) / '_weights_cache' / slug
    cached = cache_dir / filename
    if cached.is_file():
        return cached

    roots = ['/kaggle/input', '/kaggle/working', '.']
    for root in roots:
        if not os.path.isdir(root):
            continue
        hits = glob.glob(
            os.path.join(root, '**', filename), recursive=True
        )
        if hits:
            return Path(hits[0])

    for root in roots:
        if not os.path.isdir(root):
            continue
        zips = glob.glob(
            os.path.join(root, '**', 'ds317_shap_weights_fold3.zip'),
            recursive=True,
        )
        for zp in zips:
            with zipfile.ZipFile(zp, 'r') as zf:
                for member in zf.namelist():
                    if member.endswith(f'/{filename}') or member == filename:
                        if slug in member or filename.startswith(slug):
                            cache_dir.mkdir(parents=True, exist_ok=True)
                            with zf.open(member) as src, open(
                                cached, 'wb'
                            ) as dst:
                                dst.write(src.read())
                            return cached

    raise FileNotFoundError(f'Khong tim thay {slug}/{filename}')


def restore_state_obj(state: Dict[str, Any]) -> Any:
    """Khoi phuc Module2/Module8 da fit tu preprocessors.joblib."""
    cls_name = state['class_name']
    cls = globals()[cls_name]
    obj = cls.__new__(cls)
    for k, v in state.items():
        if k != 'class_name':
            setattr(obj, k, v)
    return obj


def _horizon_masks(y_true: np.ndarray) -> Dict[str, np.ndarray]:
    """Tao mat na 6 tang thoi gian."""
    return {
        'All': np.ones(len(y_true), dtype=bool),
        'LE_168h': y_true <= 168.0,
        'H1_LE_24h': y_true <= 24.0,
        'H2_24_72h': (y_true > 24.0) & (y_true <= 72.0),
        'H3_72_168h': (y_true > 72.0) & (y_true <= 168.0),
        'H4_GT_168h': y_true > 168.0,
    }


def _select_stratified_indices(
    y_true: np.ndarray, per_group: int = 7500, seed: int = 42
) -> np.ndarray:
    """Lay mau phan tang deu 4 nhom H1..H4 (30,000 diem) de ve Beeswarm."""
    rng = np.random.default_rng(seed)
    masks = _horizon_masks(y_true)
    chosen = []
    for hz in PLOT_HORIZONS:
        idx = np.where(masks[hz])[0]
        take = min(per_group, len(idx))
        if take > 0:
            chosen.append(rng.choice(idx, size=take, replace=False))
    return np.sort(np.concatenate(chosen))


def _load_model_and_predict_fn(
    model_family: str, weight_path: Path, feature_cols: List[str]
) -> Tuple[Any, bool]:
    """Nap CatBoost/XGBoost va bat CUDA cho XGBoost neu co."""
    if model_family == 'CatBoost':
        from catboost import CatBoostRegressor

        cb = CatBoostRegressor()
        cb.load_model(str(weight_path))
        return cb, False

    if model_family == 'XGBoost':
        xm = xgb.Booster()
        xm.load_model(str(weight_path))
        use_cuda = False
        if HAS_CUDA:
            for cuda_params in (
                {'device': 'cuda'},
                {'predictor': 'gpu_predictor'},
            ):
                try:
                    xm.set_param(cuda_params)
                    use_cuda = True
                    break
                except Exception:
                    continue
        return xm, use_cuda

    raise ValueError(f'Unsupported model_family: {model_family}')


def _chunk_shap_and_raw_pred(
    model_obj: Any,
    model_family: str,
    x_chunk: pd.DataFrame,
    use_cuda: bool,
) -> Tuple[np.ndarray, np.ndarray]:
    """Tinh (shap_raw [n, P+1], model_raw_pred [n]) cho 1 chunk."""
    if model_family == 'CatBoost':
        from catboost import Pool

        pool = Pool(x_chunk)
        y_raw = np.asarray(model_obj.predict(pool), dtype=np.float64)
        sh_raw = np.asarray(
            model_obj.get_feature_importance(
                pool, type='ShapValues', thread_count=-1
            ),
            dtype=np.float64,
        )
        return sh_raw, y_raw

    dmat = xgb.DMatrix(x_chunk)
    try:
        y_raw = np.asarray(model_obj.predict(dmat), dtype=np.float64)
        sh_raw = np.asarray(
            model_obj.predict(dmat, pred_contribs=True), dtype=np.float64
        )
        return sh_raw, y_raw
    except Exception as exc:
        if use_cuda:
            print(f'[WARN] XGB CUDA contribs fallback CPU: {exc}')
            model_obj.set_param({'device': 'cpu'})
            dmat = xgb.DMatrix(x_chunk)
            y_raw = np.asarray(model_obj.predict(dmat), dtype=np.float64)
            sh_raw = np.asarray(
                model_obj.predict(dmat, pred_contribs=True),
                dtype=np.float64,
            )
            return sh_raw, y_raw
        raise


def _to_hours(
    z_raw: np.ndarray,
    target_mode: str,
    smear: float,
    init_score: float,
    is_custom: bool,
    model_family: str,
) -> np.ndarray:
    """Chuyen du bao raw cua mo hinh ve don vi gio thuc te."""
    if is_custom and model_family != 'XGBoost':
        pred = z_raw + init_score
    else:
        pred = z_raw
    if target_mode in ('log1p', 'log1p_smearing'):
        return np.maximum(np.expm1(pred) * smear, 0.0)
    return np.maximum(pred, 0.0)


def _plot_shap_figures(
    rank_df: pd.DataFrame,
    shap_sub: np.ndarray,
    x_sub: pd.DataFrame,
    tag: str,
    title: str,
    unit_label: str,
    n_total: int,
) -> None:
    """Xuat Bar (100% 3.48M) va Beeswarm (30k phan tang) PNG 300 DPI + PDF."""
    cols = list(x_sub.columns)
    top_k = min(15, len(rank_df))
    top_df = rank_df.head(top_k)

    fig, ax = plt.subplots(figsize=(9.8, 6.4))
    y_pos = np.arange(top_k)
    ax.barh(
        y_pos,
        top_df['mean_abs_shap'],
        color='#0284C7',
        edgecolor='#1E293B',
        height=0.65,
    )
    ax.set_yticks(y_pos)
    ax.set_yticklabels(top_df['feature'], fontsize=9.2)
    ax.invert_yaxis()
    ax.set_xlabel(f'Trung binh |SHAP| ({unit_label}) - toan tap {n_total:,} dong')
    ax.set_title(f'SHAP Summary (Bar): {title}', fontsize=11.0, fontweight='bold')
    ax.grid(axis='x', linestyle='--', alpha=0.45)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    vmax = max(float(top_df['mean_abs_shap'].max()), 1e-9)
    for idx_v, val in enumerate(top_df['mean_abs_shap']):
        ax.text(val + vmax * 0.015, idx_v, f'{val:.3f}', va='center', fontsize=8.4)
    fig.tight_layout()
    fig.savefig(
        OUT_DIR / f'shap_summary_bar_{tag}.png',
        dpi=300,
        bbox_inches='tight',
        facecolor='white',
    )
    fig.savefig(
        OUT_DIR / f'shap_summary_bar_{tag}.pdf',
        bbox_inches='tight',
        facecolor='white',
    )
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10.4, 6.8))
    rng_j = np.random.default_rng(42)
    sc = None
    for rank_i, feat in enumerate(top_df['feature']):
        col_i = cols.index(feat)
        sv = shap_sub[:, col_i]
        fv = pd.to_numeric(x_sub[feat], errors='coerce').to_numpy(dtype=np.float64)
        fin = np.isfinite(fv)
        if np.any(fin):
            p5, p95 = np.percentile(fv[fin], [5, 95])
        else:
            p5, p95 = 0.0, 1.0
        denom = max(p95 - p5, 1e-9)
        f_norm = np.where(fin, np.clip((fv - p5) / denom, 0.0, 1.0), 0.5)
        jitter = rng_j.uniform(-0.26, 0.26, size=len(sv))
        sc = ax.scatter(
            sv,
            np.full(len(sv), rank_i) + jitter,
            c=f_norm,
            cmap='coolwarm',
            s=4,
            alpha=0.48,
            linewidths=0,
        )
    ax.axvline(0.0, color='#0F172A', linestyle='--', linewidth=1.1)
    ax.set_yticks(np.arange(top_k))
    ax.set_yticklabels(top_df['feature'], fontsize=9.2)
    ax.invert_yaxis()
    ax.set_xlabel(f'Gia tri SHAP ({unit_label}) - mau phan tang {len(x_sub):,} diem')
    ax.set_title(
        f'SHAP Beeswarm (Top {top_k}): {title}',
        fontsize=11.0,
        fontweight='bold',
    )
    ax.grid(axis='x', linestyle='--', alpha=0.4)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    if sc is not None:
        cbar = fig.colorbar(sc, ax=ax, pad=0.02, aspect=30)
        cbar.set_ticks([0.0, 1.0])
        cbar.set_ticklabels(['Thap', 'Cao'])
        cbar.set_label('Gia tri dac trung (p5-p95)', fontsize=8.8)
    fig.tight_layout()
    fig.savefig(
        OUT_DIR / f'shap_beeswarm_{tag}.png',
        dpi=300,
        bbox_inches='tight',
        facecolor='white',
    )
    fig.savefig(
        OUT_DIR / f'shap_beeswarm_{tag}.pdf',
        bbox_inches='tight',
        facecolor='white',
    )
    plt.close(fig)


def run_shap_pipeline(configs: List[Dict[str, Any]]) -> None:
    """Chay pipeline SHAP chunked tren 100% Eval Q4 cho danh sach cau hinh."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    need_m4 = any(c['use_m4'] for c in configs)

    if need_m4:
        q_cache = load_quarter_cache(
            quarters=['Q1', 'Q2', 'Q3', 'Q4'],
            max_trips=2500,
            seed=42,
            recover_q1_raw_nans=True,
        )
        df_tr_raw = pd.concat(
            [q_cache['Q1'], q_cache['Q2'], q_cache['Q3']], ignore_index=True
        )
        df_fit_raw = split_train_inner_val_by_trip(df_tr_raw)[0]
        del df_tr_raw
        q4_raw = q_cache['Q4'].copy()
        del q_cache
        gc.collect()
        Module4RTMAWeatherEnricher.warm_cache_from_quarters(
            {'fit': df_fit_raw, 'Q4': q4_raw}
        )
    else:
        q4_raw = load_quarter_df(
            quarter_name='Q4',
            max_trips=2500,
            seed=42,
            recover_q1_raw_nans=True,
        )
        df_fit_raw = None

    m4_cache: Dict[bool, Module4RTMAWeatherEnricher] = {}
    if need_m4 and df_fit_raw is not None:
        for use_cap in sorted({bool(c['use_m1_cap']) for c in configs if c['use_m4']}):
            m1_f = Module1SpeedCap() if use_cap else Module1OutlierFilter()
            df_f1 = m1_f.fit_transform_train(df_fit_raw)
            m4_obj = Module4RTMAWeatherEnricher().fit(df_f1)
            m4_cache[use_cap] = m4_obj
            del df_f1
        del df_fit_raw
        gc.collect()

    ev_m1_cache: Dict[bool, pd.DataFrame] = {}
    for use_cap in sorted({bool(c['use_m1_cap']) for c in configs}):
        m1_e = Module1SpeedCap() if use_cap else Module1OutlierFilter()
        ev_m1_cache[use_cap] = m1_e.transform_eval(q4_raw)
    del q4_raw
    gc.collect()

    audit_rows: List[Dict[str, Any]] = []
    for cfg in configs:
        t0 = time.perf_counter()
        slug = cfg['slug']
        tag = f"{cfg['key']}_{MODEL_FAMILY.lower()}"
        chk_csv = OUT_DIR / f'shap_additivity_check_{tag}.csv'
        rank_csv = OUT_DIR / f'shap_feature_ranking_{tag}.csv'
        if RESUME_FROM_DISK and chk_csv.is_file() and rank_csv.is_file():
            print(f'[RESUME] Da co {tag}, bo qua.')
            audit_rows.append(pd.read_csv(chk_csv).iloc[0].to_dict())
            continue

        meta_name = f'{slug}_Fold_3_{MODEL_FAMILY}_meta.json'
        w_ext = '.cbm' if MODEL_FAMILY == 'CatBoost' else '.json'
        w_name = f'{slug}_Fold_3_{MODEL_FAMILY}{w_ext}'
        pp_name = f'{slug}_Fold_3_preprocessors.joblib'

        meta = json.loads(
            resolve_bundle_file(slug, meta_name).read_text(encoding='utf-8')
        )
        pp_bundle = joblib.load(resolve_bundle_file(slug, pp_name))
        w_path = resolve_bundle_file(slug, w_name)

        feature_cols = list(meta['feature_cols'])
        target_mode = str(meta.get('target_mode', 'raw'))
        smear = float(meta.get('smearing_factor', 1.0))
        init_score = float(meta.get('init_score_base', 0.0))
        is_custom = bool(meta.get('is_custom_objective', False))
        ref_mae = meta.get('sanity_metrics', {}).get('All_MAE_hours')

        m2 = restore_state_obj(pp_bundle['m2_state'])
        df_cur = m2.transform(ev_m1_cache[bool(cfg['use_m1_cap'])])
        if cfg['use_m3']:
            df_cur = Module3_AllCombined().fit(df_cur.iloc[:10]).transform(df_cur)
        if cfg['use_m4']:
            df_cur = m4_cache[bool(cfg['use_m1_cap'])].transform(df_cur)
        if cfg['use_m8']:
            m8 = restore_state_obj(pp_bundle['m8_state'])
            df_cur = m8.transform(df_cur)

        y_true = df_cur['Target_Hours'].to_numpy(dtype=np.float64)
        x_full = df_cur[feature_cols].copy()
        for col in feature_cols:
            x_full[col] = pd.to_numeric(x_full[col], errors='coerce').astype(
                np.float32
            )
        del df_cur
        gc.collect()

        n_rows = len(x_full)
        n_feats = len(feature_cols)
        sel_idx = _select_stratified_indices(
            y_true, per_group=BEESWARM_PER_HORIZON, seed=SEED
        )
        shap_sub = np.zeros((len(sel_idx), n_feats), dtype=np.float32)

        model_obj, use_cuda = _load_model_and_predict_fn(
            MODEL_FAMILY, w_path, feature_cols
        )

        sum_abs = np.zeros(n_feats, dtype=np.float64)
        sum_signed = np.zeros(n_feats, dtype=np.float64)
        sum_sq = np.zeros(n_feats, dtype=np.float64)
        sum_abs_adh = np.zeros(n_feats, dtype=np.float64)
        sum_adh = np.zeros(n_feats, dtype=np.float64)

        hz_n = {h: 0 for h in HORIZON_NAMES}
        hz_abs = {h: np.zeros(n_feats, dtype=np.float64) for h in HORIZON_NAMES}
        hz_sgn = {h: np.zeros(n_feats, dtype=np.float64) for h in HORIZON_NAMES}
        hz_adh_abs = {h: np.zeros(n_feats, dtype=np.float64) for h in HORIZON_NAMES}

        abs_err_sum = 0.0
        abs_err_le_sum = 0.0
        n_le = 0
        max_add_err = 0.0
        sum_add_err = 0.0
        base_val_ref = None

        is_log = target_mode in ('log1p', 'log1p_smearing')
        for start in range(0, n_rows, CHUNK_SIZE):
            end = min(n_rows, start + CHUNK_SIZE)
            x_chunk = x_full.iloc[start:end]
            y_chunk = y_true[start:end]

            sh_raw, y_raw = _chunk_shap_and_raw_pred(
                model_obj, MODEL_FAMILY, x_chunk, use_cuda
            )
            sh_vals = sh_raw[:, :-1]
            base_vals = sh_raw[:, -1]
            if base_val_ref is None:
                base_val_ref = float(base_vals[0])

            add_diff = np.abs((base_vals + np.sum(sh_vals, axis=1)) - y_raw)
            max_add_err = max(max_add_err, float(np.max(add_diff)))
            sum_add_err += float(np.sum(add_diff))

            y_hrs = _to_hours(
                y_raw, target_mode, smear, init_score, is_custom, MODEL_FAMILY
            )
            ae = np.abs(y_hrs - y_chunk)
            abs_err_sum += float(np.sum(ae))
            le_m = y_chunk <= 168.0
            abs_err_le_sum += float(np.sum(ae[le_m]))
            n_le += int(np.sum(le_m))

            sum_abs += np.sum(np.abs(sh_vals), axis=0)
            sum_signed += np.sum(sh_vals, axis=0)
            sum_sq += np.sum(sh_vals * sh_vals, axis=0)

            if is_log:
                y0_h = np.maximum(np.expm1(base_vals) * smear, 0.0)
                dz = y_raw - base_vals
                scale = np.where(
                    np.abs(dz) > 1e-9, (y_hrs - y0_h) / dz, 0.0
                )
                adh = sh_vals * scale[:, None]
                sum_abs_adh += np.sum(np.abs(adh), axis=0)
                sum_adh += np.sum(adh, axis=0)
            else:
                adh = sh_vals

            c_masks = _horizon_masks(y_chunk)
            for h in HORIZON_NAMES:
                hm = c_masks[h]
                cnt = int(np.sum(hm))
                if cnt == 0:
                    continue
                hz_n[h] += cnt
                hz_abs[h] += np.sum(np.abs(sh_vals[hm]), axis=0)
                hz_sgn[h] += np.sum(sh_vals[hm], axis=0)
                if is_log:
                    hz_adh_abs[h] += np.sum(np.abs(adh[hm]), axis=0)

            lo_pos = int(np.searchsorted(sel_idx, start, side='left'))
            hi_pos = int(np.searchsorted(sel_idx, end, side='left'))
            if hi_pos > lo_pos:
                shap_sub[lo_pos:hi_pos] = sh_vals[
                    sel_idx[lo_pos:hi_pos] - start
                ].astype(np.float32)

        mean_abs = sum_abs / n_rows
        mean_sgn = sum_signed / n_rows
        std_sh = np.sqrt(np.maximum(0.0, sum_sq / n_rows - mean_sgn * mean_sgn))

        rank_data = {
            'feature': feature_cols,
            'mean_abs_shap': mean_abs,
            'mean_shap': mean_sgn,
            'std_shap': std_sh,
            'unit': 'log1p_hours' if is_log else 'hours',
        }
        if is_log:
            rank_data['approx_mean_abs_delta_hours'] = sum_abs_adh / n_rows
            rank_data['approx_mean_delta_hours'] = sum_adh / n_rows
        rank_df = (
            pd.DataFrame(rank_data)
            .sort_values('mean_abs_shap', ascending=False)
            .reset_index(drop=True)
        )
        rank_df.insert(0, 'rank', np.arange(1, len(rank_df) + 1))
        rank_df.to_csv(rank_csv, index=False, encoding='utf-8-sig')

        hz_rows = []
        for h in HORIZON_NAMES:
            cnt = max(1, hz_n[h])
            hdf = pd.DataFrame({
                'config': cfg['key'],
                'model': MODEL_FAMILY,
                'horizon': h,
                'n_rows': hz_n[h],
                'feature': feature_cols,
                'mean_abs_shap': hz_abs[h] / cnt,
                'mean_shap': hz_sgn[h] / cnt,
                'unit': 'log1p_hours' if is_log else 'hours',
            }).sort_values('mean_abs_shap', ascending=False).reset_index(
                drop=True
            )
            if is_log:
                idx_map = [feature_cols.index(f) for f in hdf['feature']]
                hdf['approx_mean_abs_delta_hours'] = (
                    hz_adh_abs[h][idx_map] / cnt
                )
            hdf.insert(3, 'rank', np.arange(1, len(hdf) + 1))
            hz_rows.append(hdf)
        pd.concat(hz_rows, ignore_index=True).to_csv(
            OUT_DIR / f'shap_stratified_horizons_{tag}.csv',
            index=False,
            encoding='utf-8-sig',
        )

        x_sub = x_full.iloc[sel_idx].reset_index(drop=True)
        unit_lbl = 'ln(1 + gio)' if is_log else 'gio'
        _plot_shap_figures(
            rank_df=rank_df,
            shap_sub=shap_sub,
            x_sub=x_sub,
            tag=tag,
            title=f"{cfg['title']} - {MODEL_FAMILY}",
            unit_label=unit_lbl,
            n_total=n_rows,
        )

        repro_all = abs_err_sum / n_rows
        repro_le = abs_err_le_sum / max(1, n_le)
        audit = {
            'config': cfg['key'],
            'slug': slug,
            'model': MODEL_FAMILY,
            'num_features': n_feats,
            'target_mode': target_mode,
            'unit': 'log1p_hours' if is_log else 'hours',
            'fold3_n': n_rows,
            'repro_mae_all_hours': round(repro_all, 6),
            'meta_mae_all_hours': ref_mae,
            'mae_diff_hours': (
                round(abs(repro_all - float(ref_mae)), 6)
                if ref_mae is not None
                else np.nan
            ),
            'repro_mae_le168_hours': round(repro_le, 6),
            'beeswarm_n': len(sel_idx),
            'base_value_raw': base_val_ref,
            'max_additivity_err': max_add_err,
            'mean_additivity_err': sum_add_err / n_rows,
            'additivity_pass': max_add_err < 1e-4,
            'elapsed_sec': round(time.perf_counter() - t0, 1),
            'top3_features': ', '.join(rank_df['feature'].head(3).tolist()),
        }
        pd.DataFrame([audit]).to_csv(
            chk_csv, index=False, encoding='utf-8-sig'
        )
        audit_rows.append(audit)
        print(
            f"[OK] {tag}: N={n_rows:,} | MAE={repro_all:.4f}h "
            f"(ref={ref_mae}) | max_add={max_add_err:.2e} | "
            f"t={audit['elapsed_sec']}s | top3={audit['top3_features']}"
        )
        del x_full, y_true, shap_sub, x_sub, model_obj
        gc.collect()

    df_all = pd.DataFrame(audit_rows)
    df_all.to_csv(
        OUT_DIR / f'shap_additivity_summary_{NOTEBOOK_ID}.csv',
        index=False,
        encoding='utf-8-sig',
    )
    zip_out = Path(WORK_DIR).parent / f'shap_{NOTEBOOK_ID}_outputs.zip'
    with zipfile.ZipFile(zip_out, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(OUT_DIR.rglob('*')):
            if fp.is_file():
                zf.write(fp, arcname=fp.name)
    print(f'[DONE] {NOTEBOOK_ID} -> {zip_out} ({zip_out.stat().st_size/1e6:.2f} MB)')


run_shap_pipeline(CONFIG_LIST)
'''


def build_shap_notebooks(engine_core: str) -> list[Path]:
    """Sinh 6 notebook SHAP (1 GPU XGBoost + 5 CPU CatBoost)."""
    created = []
    for fname, dev, model_fam, keys in SHAP_NOTEBOOKS:
        nb_id = fname.replace(".ipynb", "")
        cfg_list = [{"key": k, **SHAP_CONFIGS_META[k]} for k in keys]
        cfg_json = json.dumps(cfg_list, indent=4, ensure_ascii=False)
        cfg_json = cfg_json.replace(": false", ": False").replace(": true", ": True")

        md = (
            f"# DS317 Engine v2.1 - {nb_id}\n\n"
            f"- **Accelerator Kaggle:** `{dev}` (`{'GPU T4/P100' if dev == 'GPU' else 'None (CPU)'}`)\n"
            f"- **Mo hinh:** `{model_fam}` tren **100% dong Eval Fold 3 (Q4, Seed 42)**\n"
            f"- **So cau hinh ({len(keys)}):** `{', '.join(keys)}`\n"
            f"- **Input Dataset bat buoc tren Kaggle:**\n"
            f"  1. `kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng`\n"
            f"  2. `kienvo134/dataset-noaa-rtma-2025`\n"
            f"  3. `kienvo134/ds317-shap-weights-fold3` (chua `ds317_shap_weights_fold3.zip`)\n"
        )
        cell1 = (
            f'"""Cell 1: Cau hinh {nb_id} ({dev} - {model_fam})."""\n\n'
            "import os\n"
            "from pathlib import Path\n\n"
            f"NOTEBOOK_ID = {nb_id!r}\n"
            f"MODEL_FAMILY = {model_fam!r}\n"
            "SEED = 42\n"
            "CHUNK_SIZE = 200_000\n"
            "BEESWARM_PER_HORIZON = 7_500\n"
            "IS_KAGGLE = os.path.exists('/kaggle')\n"
            "WORK_DIR = f'/kaggle/working/{NOTEBOOK_ID}' if IS_KAGGLE else f'./local_{NOTEBOOK_ID}'\n"
            "OUT_DIR = Path(WORK_DIR) / 'shap_outputs'\n"
            "OUT_DIR.mkdir(parents=True, exist_ok=True)\n\n"
            f"CONFIG_LIST = {cfg_json}\n"
        )
        cells = [
            make_cell("markdown", md),
            make_cell("code", cell1),
            make_cell("code", engine_core),
            make_cell("code", SHAP_RUNNER_CODE),
        ]
        out_path = HERE / "shap" / fname
        write_notebook(out_path, cells)
        created.append(out_path)
    return created


def load_wilcoxon_sources() -> dict:
    """Doc danh sach 49 notebook va anh xa tung bien the tu manifest."""
    inv_txt = PULL_INV_MD.read_text(encoding="utf-8")
    nb_to_ref = {}
    for line in inv_txt.splitlines():
        m = re.match(
            r"^\|\s*`((?:CPU|GPU)\d+)`\s*\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|\s*`([^`]+)`\s*\|",
            line.strip(),
        )
        if m:
            nb_id, raw_ref = m.group(1), m.group(2).strip()
            ver = None
            if " (" in raw_ref:
                raw_ref, vp = raw_ref.split(" (", 1)
                ver = vp.rstrip(")")
            user, slug = raw_ref.split("/", 1)
            nb_to_ref[nb_id] = {"user": user, "slug": slug, "ver": ver}

    # Anh xa tung (experiment, variant) sang CPU nb + GPU nb
    var_map: dict[tuple[str, str], dict] = {}
    for mf in sorted(OUT_ROOT.rglob("export_manifest_*.json")):
        d = json.loads(mf.read_text(encoding="utf-8"))
        nb_id = d["notebook_id"]
        dev = d["device_group"]
        for exp, var in d["variants"]:
            k = (exp, var)
            entry = var_map.setdefault(
                k,
                {"experiment": exp, "variant": var, "cpu_nb": None, "gpu_nb": None},
            )
            entry[f"{dev}_nb"] = nb_id
    return {"nb_to_ref": nb_to_ref, "var_map": var_map}


WILCOXON_SHARDS = [
    (
        "Wilcoxon_01_CPU_M1_M2.ipynb",
        "Shard 1 (M1 + M2)",
        [
            ("M1_Outlier", "m1_a"),
            ("M1_Outlier", "m1_b"),
            ("M2_Impute", "V0_Baseline"),
            ("M2_Impute", "V1_Solo_Goc"),
            ("M2_Impute", "V2_Solo_NoiSuy"),
            ("M2_Impute", "V3_Solo_HinhHoc"),
            ("M2_Impute", "V4_Full_Combined"),
        ],
    ),
    (
        "Wilcoxon_02_CPU_M3_M4.ipynb",
        "Shard 2 (M3 + M4)",
        [
            ("M3_Features", "EXP1_G1_Berth"),
            ("M3_Features", "EXP2_G2_Hydrodynamics"),
            ("M3_Features", "EXP3_G3_NonlinearETA"),
            ("M3_Features", "EXP4_G4_Differentials"),
            ("M3_Features", "EXP5_G5_RollingStats"),
            ("M3_Features", "EXP6_ALL_Combined"),
            ("M4_RTMA", "RTMA_32"),
        ],
    ),
    (
        "Wilcoxon_03_CPU_M5.ipynb",
        "Shard 3 (M5 Feature Selection & Log1p)",
        [
            ("M5_Selection", "S1_mi16_raw"),
            ("M5_Selection", "S2_mi12_raw"),
            ("M5_Selection", "ST1_mi16_log1p"),
            ("M5_Selection", "ST2_mi12_log1p"),
            ("M5_Selection", "T1_all20_log1p"),
            ("M5_Selection", "T1_all20_log1p_smear"),
        ],
    ),
    (
        "Wilcoxon_04_CPU_M6.ipynb",
        "Shard 4 (M6 AsymLoss)",
        [
            ("M6_AsymLoss", "V0c_a0.0"),
            ("M6_AsymLoss", "A0.5_a0.5"),
            ("M6_AsymLoss", "V1_a1.0"),
            ("M6_AsymLoss", "V2_a1.5"),
            ("M6_AsymLoss", "A2.0_a2.0"),
            ("M6_AsymLoss", "V3_a2.5"),
        ],
    ),
    (
        "Wilcoxon_05_CPU_M7_M8_Combined.ipynb",
        "Shard 5 (M7 + M8 + Combined)",
        [
            ("M7_Intervals", "M7_Multi"),
            ("M8_Enrichment", "EXP1_TH2a_C8"),
            ("M8_Enrichment", "EXP2_TH2b_C10"),
            ("M8_Enrichment", "EXP3_TH2_Full"),
            ("M8_Enrichment", "EXP4_CleanTrain"),
            ("Combined_Modules", "C1_M1_M2_M3_M7"),
            ("Combined_Modules", "C2_Plus_M4_M8"),
            ("Combined_Modules", "C3_Full_Log1p"),
        ],
    ),
]


WILCOXON_RUNNER_CODE = '''"""Cell 2: Streaming parquet tu Kaggle API, tinh Trip + Row Wilcoxon 6 tang."""

from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
import gc
import io
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time
from typing import Any, Dict, List, Optional, Tuple
import urllib.request
import zipfile

import numpy as np
import pandas as pd
from scipy import stats

try:
    from kaggle.api.kaggle_api_extended import KaggleApi
    from kagglesdk.kernels.types.kernels_api_service import (
        ApiListKernelSessionOutputRequest,
    )
except Exception:
    subprocess.check_call(
        [sys.executable, '-m', 'pip', 'install', '-q', '-U', 'kaggle', 'kagglesdk']
    )
    from kaggle.api.kaggle_api_extended import KaggleApi
    from kagglesdk.kernels.types.kernels_api_service import (
        ApiListKernelSessionOutputRequest,
    )

import urllib3.util.connection as urllib3_cn

urllib3_cn.allowed_gai_family = lambda: socket.AF_INET


SEEDS = (42, 100, 999)
FOLDS = ('Fold_1', 'Fold_2', 'Fold_3')
MODELS = (
    'LightGBM',
    'XGBoost',
    'CatBoost',
    'Bi-LSTM',
    'PatchTST',
    'TFT',
    'ST-GNN',
)
GBDT_MODELS = {'LightGBM', 'XGBoost', 'CatBoost'}
HORIZONS = (
    'All',
    'LE_168h',
    'H1_LE_24h',
    'H2_24_72h',
    'H3_72_168h',
    'H4_GT_168h',
)

OUT_DIR = Path(WORK_DIR)
CACHE_DIR = OUT_DIR / '_cache_parquet'
CSV_OUT = OUT_DIR / f'{SHARD_ID}_wilcoxon_raw.csv'
CHK_PATH = OUT_DIR / f'{SHARD_ID}_checkpoint.json'


def setup_kaggle_auth() -> KaggleApi:
    """Doc KAGGLE_USERNAME/KAGGLE_KEY tu Kaggle Secrets hoac moi truong."""
    if not os.environ.get('KAGGLE_USERNAME') or not os.environ.get('KAGGLE_KEY'):
        try:
            from kaggle_secrets import UserSecretsClient

            sec = UserSecretsClient()
            os.environ['KAGGLE_USERNAME'] = sec.get_secret('KAGGLE_USERNAME')
            os.environ['KAGGLE_KEY'] = sec.get_secret('KAGGLE_KEY')
            print('[AUTH] Da nap KAGGLE_USERNAME/KAGGLE_KEY tu Kaggle Secrets.')
        except Exception as exc:
            print(f'[AUTH] Khong doc duoc Kaggle Secrets ({exc}), thu ~/.kaggle.')
    api = KaggleApi()
    api.authenticate()
    return api


def retry_call(fn, retries: int = 5, base_wait: float = 1.5):
    """Thu lai khi gap loi mang tam thoi."""
    last_err = None
    for idx in range(retries):
        try:
            return fn()
        except Exception as exc:
            last_err = exc
            if idx < retries - 1:
                time.sleep(base_wait * (idx + 1))
    raise last_err


class HttpRangeFile(io.RawIOBase):
    """Doc file trong ZIP tu xa qua HTTP Range (ho tro GPU05/GPU06)."""

    def __init__(self, url: str, total_size: int) -> None:
        self.url = url
        self.size = total_size
        self.pos = 0
        self._buf = b''
        self._buf_start = 0

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        if whence == io.SEEK_SET:
            self.pos = offset
        elif whence == io.SEEK_CUR:
            self.pos += offset
        elif whence == io.SEEK_END:
            self.pos = self.size + offset
        self.pos = max(0, min(self.size, self.pos))
        return self.pos

    def tell(self) -> int:
        return self.pos

    def _fetch_range(self, start: int, end: int) -> bytes:
        def _get() -> bytes:
            req = urllib.request.Request(
                self.url, headers={'Range': f'bytes={start}-{end}'}
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()

        return retry_call(_get, retries=4, base_wait=2.0)

    def read(self, n: int = -1) -> bytes:
        if n == 0 or self.pos >= self.size:
            return b''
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
        s_i = self.pos - self._buf_start
        e_i = min(len(self._buf), s_i + n)
        out = self._buf[s_i:e_i]
        self.pos += len(out)
        return out


def list_nb_outputs(api: KaggleApi, nb_id: str) -> Dict[str, Any]:
    """Liet ke output Kaggle cua 1 notebook (ho tro file roi hoac zip-only)."""
    ref = NB_REFS[nb_id]
    with api.build_kaggle_client() as cli:
        kcli = cli.kernels.kernels_api_client
        files = []
        token = None
        seen = set()
        for _ in range(30):
            req = ApiListKernelSessionOutputRequest()
            req.user_name = ref['user']
            req.kernel_slug = ref['slug']
            req.page_size = 200
            if ref['ver']:
                req.version_label = ref['ver']
            if token:
                req.page_token = token
            resp = retry_call(
                lambda r=req: kcli.list_kernel_session_output(r), retries=5
            )
            files.extend(resp.files or [])
            nxt = getattr(resp, 'next_page_token', None) or getattr(
                resp, 'nextPageToken', None
            )
            if not nxt or nxt in seen:
                break
            seen.add(nxt)
            token = nxt

    direct_map = {}
    zip_obj = None
    for fobj in files:
        fn = (fobj.file_name or '').replace('\\\\', '/')
        if '/detailed_predictions/' in fn or fn.startswith('detailed_predictions/'):
            rel = 'detailed_predictions/' + fn.split('detailed_predictions/', 1)[1]
            direct_map[rel] = fobj.url
        elif fn.endswith('_artifacts.zip'):
            zip_obj = fobj
    return {'direct': direct_map, 'zip_obj': zip_obj}


def fetch_rel_bytes(nb_out: Dict[str, Any], rel_path: str) -> bytes:
    """Tai dung 1 file parquet theo rel_path tu direct URL hoac RANGE-ZIP."""
    url = nb_out['direct'].get(rel_path)
    if url:
        def _dl() -> bytes:
            with urllib.request.urlopen(url, timeout=90) as r:
                return r.read()

        return retry_call(_dl, retries=5, base_wait=2.0)

    zobj = nb_out.get('zip_obj')
    if zobj is not None and zobj.url:
        req_h = urllib.request.Request(
            zobj.url, headers={'Range': 'bytes=0-1'}, method='GET'
        )
        with urllib.request.urlopen(req_h, timeout=20) as r:
            cr = r.headers.get('Content-Range', '')
            total_sz = int(cr.split('/')[-1]) if '/' in cr else int(
                getattr(zobj, 'total_bytes', 0) or getattr(zobj, 'size', 0)
            )
        rf = HttpRangeFile(zobj.url, total_sz)
        with zipfile.ZipFile(rf, 'r') as zf:
            for name in zf.namelist():
                norm = name.replace('\\\\', '/').lstrip('/')
                if norm == rel_path or norm.endswith('/' + rel_path):
                    return zf.read(name)
    raise FileNotFoundError(f'Khong tim thay {rel_path} trong output Kaggle.')


def ensure_notebook_cached(
    api: KaggleApi, nb_id: str, needed_rels: List[str]
) -> Path:
    """Tai tap con parquet can thiet cua 1 notebook vao CACHE_DIR/nb_id."""
    nb_dir = CACHE_DIR / nb_id
    missing = [r for r in needed_rels if not (nb_dir / r).is_file()]
    if not missing:
        return nb_dir
    nb_out = list_nb_outputs(api, nb_id)

    def _dl_one(rel: str) -> None:
        dest = nb_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = fetch_rel_bytes(nb_out, rel)
        tmp = dest.with_suffix('.part')
        tmp.write_bytes(data)
        tmp.replace(dest)

    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = [pool.submit(_dl_one, r) for r in missing]
        for f in as_completed(futs):
            f.result()
    return nb_dir


def _slice_mask(y_true: np.ndarray, horizon: str) -> np.ndarray:
    if horizon == 'All':
        return np.ones(len(y_true), dtype=bool)
    if horizon == 'LE_168h':
        return y_true <= 168.0
    if horizon == 'H1_LE_24h':
        return y_true <= 24.0
    if horizon == 'H2_24_72h':
        return (y_true > 24.0) & (y_true <= 72.0)
    if horizon == 'H3_72_168h':
        return (y_true > 72.0) & (y_true <= 168.0)
    if horizon == 'H4_GT_168h':
        return y_true > 168.0
    raise ValueError(horizon)


def _asym_cost_w2_5(y_true: np.ndarray, y_pred: np.ndarray) -> np.ndarray:
    err = y_pred - y_true
    return np.where(err < 0.0, 2.5 * np.abs(err), err)


def _wilcoxon_pair(diff: np.ndarray) -> Tuple[float, float, float]:
    """Tra ve (win_rate_pct, stat, p_value) cho vector diff = cand - base."""
    if len(diff) == 0:
        return np.nan, np.nan, np.nan
    win_pct = float(np.mean(diff < 0.0) * 100.0)
    nz = diff[diff != 0.0]
    if len(nz) < 10:
        return win_pct, np.nan, np.nan
    stat_v, p_v = stats.wilcoxon(nz, alternative='two-sided')
    return win_pct, float(stat_v), float(p_v)


def _eval_one_model_worker(args: Tuple) -> List[Dict[str, Any]]:
    """Worker song song tinh Trip + Row Wilcoxon 6 tang cho 1 model."""
    (
        ref_label,
        cand_label,
        seed,
        fold,
        model,
        metric_mode,
        y_true,
        trip_codes,
        m_base,
        m_cand,
    ) = args

    rows = []
    for hz in HORIZONS:
        mask = _slice_mask(y_true, hz)
        n_rows = int(np.sum(mask))
        if n_rows == 0:
            continue
        vb = m_base[mask]
        vc = m_cand[mask]
        tc = trip_codes[mask]

        # Trip-level aggregation bằng np.bincount (nhanh gap 20x pandas groupby)
        _, inv_t = np.unique(tc, return_inverse=True)
        n_trips = int(inv_t.max()) + 1
        cnt_t = np.bincount(inv_t, minlength=n_trips).astype(np.float64)
        tb = np.bincount(inv_t, weights=vb, minlength=n_trips) / cnt_t
        tc_m = np.bincount(inv_t, weights=vc, minlength=n_trips) / cnt_t
        diff_trip = tc_m - tb
        t_win, t_stat, t_p = _wilcoxon_pair(diff_trip)

        diff_row = vc - vb
        r_win, r_stat, r_p = _wilcoxon_pair(diff_row)

        base_m = float(np.mean(vb))
        cand_m = float(np.mean(vc))
        rows.append({
            'Ref_Baseline': ref_label,
            'Cand_Variant': cand_label,
            'Metric_Mode': metric_mode,
            'Seed': int(seed),
            'Fold': fold,
            'Model': model,
            'Horizon': hz,
            'N_Common_Rows': n_rows,
            'N_Common_Trips': n_trips,
            'Base_Mean': round(base_m, 6),
            'Cand_Mean': round(cand_m, 6),
            'Delta': round(cand_m - base_m, 6),
            'Trip_Win_Rate_pct': round(t_win, 4) if np.isfinite(t_win) else np.nan,
            'Trip_Wilcoxon_stat': round(t_stat, 2) if np.isfinite(t_stat) else np.nan,
            'Trip_p_wilcoxon': t_p,
            'Row_Win_Rate_pct': round(r_win, 4) if np.isfinite(r_win) else np.nan,
            'Row_Wilcoxon_stat': round(r_stat, 2) if np.isfinite(r_stat) else np.nan,
            'Row_p_wilcoxon': r_p,
        })
    return rows


def _load_aligned_pair(
    base_dir: Path,
    base_slug: str,
    cand_dir: Path,
    cand_pred_slug: str,
    cand_meta_slug: str,
    seed: int,
    fold: str,
    model: str,
    base_meta_slug: Optional[str] = None,
) -> Tuple[np.ndarray, np.ndarray, pd.DataFrame, pd.DataFrame]:
    """Doc va can chinh dong chung giua Baseline va Variant."""
    st = f'seed_{seed}'
    b_mslug = base_meta_slug or base_slug
    bm_p = base_dir / f'detailed_predictions/{st}/eval_meta_{b_mslug}_{fold}.parquet'
    cm_p = cand_dir / f'detailed_predictions/{st}/eval_meta_{cand_meta_slug}_{fold}.parquet'
    bp_p = base_dir / f'detailed_predictions/{st}/{base_slug}_{fold}_{model}.parquet'
    cp_p = cand_dir / f'detailed_predictions/{st}/{cand_pred_slug}_{fold}_{model}.parquet'

    bm = pd.read_parquet(bm_p, columns=['row_id', 'trip_id', 'base_date_time', 'Target_Hours'])
    cm = pd.read_parquet(cm_p, columns=['row_id', 'trip_id', 'base_date_time', 'Target_Hours'])
    bp = pd.read_parquet(bp_p, columns=['row_id', 'y_true', 'y_pred', 'lower', 'upper'])
    cp = pd.read_parquet(cp_p, columns=['row_id', 'y_true', 'y_pred', 'lower', 'upper'])

    b_full = bm.merge(bp, on='row_id', how='inner')
    c_full = cm.merge(cp, on='row_id', how='inner')

    if len(b_full) == len(c_full) and np.allclose(
        b_full['Target_Hours'].to_numpy(dtype=np.float64),
        c_full['Target_Hours'].to_numpy(dtype=np.float64),
        atol=1e-3,
    ):
        y_t = b_full['Target_Hours'].to_numpy(dtype=np.float64)
        t_codes = pd.factorize(b_full['trip_id'], sort=False)[0].astype(np.int32)
        return y_t, t_codes, b_full, c_full

    b_full['dt_norm'] = pd.to_datetime(b_full['base_date_time'])
    c_full['dt_norm'] = pd.to_datetime(c_full['base_date_time'])
    b_full['_dup'] = b_full.groupby(['trip_id', 'dt_norm'], sort=False).cumcount()
    c_full['_dup'] = c_full.groupby(['trip_id', 'dt_norm'], sort=False).cumcount()
    paired = b_full.merge(
        c_full[['trip_id', 'dt_norm', '_dup', 'y_pred', 'lower', 'upper']],
        on=['trip_id', 'dt_norm', '_dup'],
        suffixes=('_base', '_cand'),
        how='inner',
    )
    y_t = paired['Target_Hours'].to_numpy(dtype=np.float64)
    t_codes = pd.factorize(paired['trip_id'], sort=False)[0].astype(np.int32)
    b_df = paired[['y_pred_base', 'lower_base', 'upper_base']].rename(
        columns={
            'y_pred_base': 'y_pred',
            'lower_base': 'lower',
            'upper_base': 'upper',
        }
    )
    c_df = paired[['y_pred_cand', 'lower_cand', 'upper_cand']].rename(
        columns={
            'y_pred_cand': 'y_pred',
            'lower_cand': 'lower',
            'upper_cand': 'upper',
        }
    )
    return y_t, t_codes, b_df, c_df


def _needed_rels_for_slug(
    pred_slug: str, meta_slug: str, models: List[str]
) -> List[str]:
    rels = []
    for s in SEEDS:
        for f in FOLDS:
            rels.append(
                f'detailed_predictions/seed_{s}/eval_meta_{meta_slug}_{f}.parquet'
            )
            for m in models:
                rels.append(
                    f'detailed_predictions/seed_{s}/{pred_slug}_{f}_{m}.parquet'
                )
    return rels


def run_wilcoxon_shard() -> None:
    """Thuc thi streaming va tinh Wilcoxon cho toan bo bien the trong shard."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    api = setup_kaggle_auth()

    done_keys = set()
    if CHK_PATH.is_file():
        done_keys = set(json.loads(CHK_PATH.read_text(encoding='utf-8')))

    # 1. Cache Baseline B0 (CPU01 + GPU01)
    b0_rels_cpu = _needed_rels_for_slug(
        '00_baseline_b0', '00_baseline_b0', ['LightGBM', 'XGBoost', 'CatBoost']
    )
    b0_rels_gpu = _needed_rels_for_slug(
        '00_baseline_b0',
        '00_baseline_b0',
        ['Bi-LSTM', 'PatchTST', 'TFT', 'ST-GNN'],
    )
    print('[CACHE B0] Dang dam bao cache Baseline B0 (CPU01 + GPU01)...')
    ensure_notebook_cached(api, 'CPU01', b0_rels_cpu)
    ensure_notebook_cached(api, 'GPU01', b0_rels_gpu)

    # 2. Cache them internal ref neu Shard 1 (M2 V0) hoac Shard 4 (M6 V0c) can
    internal_refs_cached = {}
    for exp, var in TARGET_ITEMS:
        if exp == 'M2_Impute' and 'M2_V0' not in internal_refs_cached:
            v0 = VARIANT_META[('M2_Impute', 'V0_Baseline')]
            ensure_notebook_cached(
                api, v0['cpu_nb'],
                _needed_rels_for_slug(v0['slug'], v0['slug'], ['LightGBM', 'XGBoost', 'CatBoost'])
            )
            ensure_notebook_cached(
                api, v0['gpu_nb'],
                _needed_rels_for_slug(v0['slug'], v0['slug'], ['Bi-LSTM', 'PatchTST', 'TFT', 'ST-GNN'])
            )
            internal_refs_cached['M2_V0'] = v0
        if exp == 'M6_AsymLoss' and 'M6_V0c' not in internal_refs_cached:
            v0c = VARIANT_META[('M6_AsymLoss', 'V0c_a0.0')]
            ensure_notebook_cached(
                api, v0c['cpu_nb'],
                _needed_rels_for_slug(v0c['slug'], v0c['slug'], ['LightGBM', 'XGBoost', 'CatBoost'])
            )
            ensure_notebook_cached(
                api, v0c['gpu_nb'],
                _needed_rels_for_slug(v0c['slug'], v0c['slug'], ['Bi-LSTM', 'PatchTST', 'TFT', 'ST-GNN'])
            )
            internal_refs_cached['M6_V0c'] = v0c

    for exp, var in TARGET_ITEMS:
        info = VARIANT_META[(exp, var)]
        is_m7_multi = exp == 'M7_Intervals' and var == 'M7_Multi'
        sub_specs = (
            [
                ('M7_Global', 'm7_intervals_m7_global', 'm7_intervals_m7_multi'),
                ('M7_Adaptive', 'm7_intervals_m7_adaptive', 'm7_intervals_m7_multi'),
            ]
            if is_m7_multi
            else [(var, info['slug'], info['slug'])]
        )

        # Bo qua tai neu tat ca task cua bien the da xong trong checkpoint
        all_done = all(
            f'{exp}|{sv}|{s}|{f}' in done_keys
            for sv, _, _ in sub_specs
            for s in SEEDS
            for f in FOLDS
        )
        if all_done:
            print(f'[SKIP] {exp}/{var} da xong tu checkpoint.')
            continue

        t0 = time.perf_counter()
        print(f'[PULL] Dang tai tam {exp}/{var} ({info["cpu_nb"]} + {info["gpu_nb"]})...')
        for nb_col, mods in (
            ('cpu_nb', ['LightGBM', 'XGBoost', 'CatBoost']),
            ('gpu_nb', ['Bi-LSTM', 'PatchTST', 'TFT', 'ST-GNN']),
        ):
            nb_id = info[nb_col]
            rels = []
            for _sv, pslug, mslug in sub_specs:
                rels.extend(_needed_rels_for_slug(pslug, mslug, mods))
            ensure_notebook_cached(api, nb_id, sorted(set(rels)))

        for sub_var, pslug, mslug in sub_specs:
            cand_label = f'{exp}/{sub_var}'
            for s in SEEDS:
                for f in FOLDS:
                    ckey = f'{exp}|{sub_var}|{s}|{f}'
                    if ckey in done_keys:
                        continue
                    tasks = []
                    for m in MODELS:
                        b_nb = 'CPU01' if m in GBDT_MODELS else 'GPU01'
                        c_nb = info['cpu_nb'] if m in GBDT_MODELS else info['gpu_nb']
                        y_t, t_c, b_df, c_df = _load_aligned_pair(
                            CACHE_DIR / b_nb,
                            '00_baseline_b0',
                            CACHE_DIR / c_nb,
                            pslug,
                            mslug,
                            s,
                            f,
                            m,
                        )
                        yb = b_df['y_pred'].to_numpy(dtype=np.float64)
                        yc = c_df['y_pred'].to_numpy(dtype=np.float64)
                        tasks.append((
                            '00_Baseline/B0',
                            cand_label,
                            s,
                            f,
                            m,
                            'abs_err',
                            y_t,
                            t_c,
                            np.abs(yb - y_t),
                            np.abs(yc - y_t),
                        ))
                        if exp == 'M6_AsymLoss':
                            tasks.append((
                                '00_Baseline/B0',
                                cand_label,
                                s,
                                f,
                                m,
                                'asym_cost_w2_5',
                                y_t,
                                t_c,
                                _asym_cost_w2_5(y_t, yb),
                                _asym_cost_w2_5(y_t, yc),
                            ))
                            if sub_var != 'V0c_a0.0':
                                v0c = internal_refs_cached['M6_V0c']
                                r_nb = v0c['cpu_nb'] if m in GBDT_MODELS else v0c['gpu_nb']
                                y2, t2, r_df, c2_df = _load_aligned_pair(
                                    CACHE_DIR / r_nb,
                                    v0c['slug'],
                                    CACHE_DIR / c_nb,
                                    pslug,
                                    mslug,
                                    s,
                                    f,
                                    m,
                                )
                                yr = r_df['y_pred'].to_numpy(dtype=np.float64)
                                yc2 = c2_df['y_pred'].to_numpy(dtype=np.float64)
                                tasks.append((
                                    'M6_AsymLoss/V0c_a0.0',
                                    cand_label,
                                    s,
                                    f,
                                    m,
                                    'abs_err',
                                    y2,
                                    t2,
                                    np.abs(yr - y2),
                                    np.abs(yc2 - y2),
                                ))
                                tasks.append((
                                    'M6_AsymLoss/V0c_a0.0',
                                    cand_label,
                                    s,
                                    f,
                                    m,
                                    'asym_cost_w2_5',
                                    y2,
                                    t2,
                                    _asym_cost_w2_5(y2, yr),
                                    _asym_cost_w2_5(y2, yc2),
                                ))
                        if exp == 'M2_Impute' and sub_var != 'V0_Baseline':
                            v0 = internal_refs_cached['M2_V0']
                            r_nb = v0['cpu_nb'] if m in GBDT_MODELS else v0['gpu_nb']
                            y2, t2, r_df, c2_df = _load_aligned_pair(
                                CACHE_DIR / r_nb,
                                v0['slug'],
                                CACHE_DIR / c_nb,
                                pslug,
                                mslug,
                                s,
                                f,
                                m,
                            )
                            tasks.append((
                                'M2_Impute/V0_Baseline',
                                cand_label,
                                s,
                                f,
                                m,
                                'abs_err',
                                y2,
                                t2,
                                np.abs(r_df['y_pred'].to_numpy(dtype=np.float64) - y2),
                                np.abs(c2_df['y_pred'].to_numpy(dtype=np.float64) - y2),
                            ))
                        if exp == 'M7_Intervals':
                            wb = (
                                b_df['upper'].to_numpy(dtype=np.float64)
                                - b_df['lower'].to_numpy(dtype=np.float64)
                            )
                            wc = (
                                c_df['upper'].to_numpy(dtype=np.float64)
                                - c_df['lower'].to_numpy(dtype=np.float64)
                            )
                            tasks.append((
                                '00_Baseline/B0',
                                cand_label,
                                s,
                                f,
                                m,
                                'mpiw_hours',
                                y_t,
                                t_c,
                                wb,
                                wc,
                            ))
                            if sub_var == 'M7_Adaptive':
                                y2, t2, g_df, a_df = _load_aligned_pair(
                                    CACHE_DIR / c_nb,
                                    'm7_intervals_m7_global',
                                    CACHE_DIR / c_nb,
                                    'm7_intervals_m7_adaptive',
                                    mslug,
                                    s,
                                    f,
                                    m,
                                    base_meta_slug=mslug,
                                )
                                wg = (
                                    g_df['upper'].to_numpy(dtype=np.float64)
                                    - g_df['lower'].to_numpy(dtype=np.float64)
                                )
                                wa = (
                                    a_df['upper'].to_numpy(dtype=np.float64)
                                    - a_df['lower'].to_numpy(dtype=np.float64)
                                )
                                tasks.append((
                                    'M7_Intervals/M7_Global',
                                    cand_label,
                                    s,
                                    f,
                                    m,
                                    'mpiw_hours',
                                    y2,
                                    t2,
                                    wg,
                                    wa,
                                ))

                    batch_rows = []
                    with ProcessPoolExecutor(max_workers=4) as pool:
                        for res in pool.map(_eval_one_model_worker, tasks):
                            batch_rows.extend(res)

                    df_b = pd.DataFrame(batch_rows)
                    df_b.to_csv(
                        CSV_OUT,
                        mode='a',
                        header=not CSV_OUT.is_file(),
                        index=False,
                        encoding='utf-8-sig',
                    )
                    done_keys.add(ckey)
                    CHK_PATH.write_text(
                        json.dumps(sorted(done_keys)), encoding='utf-8'
                    )
                    del tasks, batch_rows, df_b
                    gc.collect()

        # Xoa ngay cache parquet cua bien the vua xong (giu lai B0 va internal ref)
        keep_nbs = {'CPU01', 'GPU01'}
        for ref_inf in internal_refs_cached.values():
            keep_nbs.add(ref_inf['cpu_nb'])
            keep_nbs.add(ref_inf['gpu_nb'])
        for nb_id in (info['cpu_nb'], info['gpu_nb']):
            if nb_id not in keep_nbs:
                shutil.rmtree(CACHE_DIR / nb_id, ignore_errors=True)
        print(f'[OK] Xong {exp}/{var} trong {time.perf_counter()-t0:.1f}s')

    shutil.rmtree(CACHE_DIR, ignore_errors=True)
    print(f'[DONE] {SHARD_ID} -> {CSV_OUT}')


run_wilcoxon_shard()
'''


def build_wilcoxon_notebooks() -> list[Path]:
    """Sinh 5 notebook Wilcoxon CPU streaming song song."""
    src = load_wilcoxon_sources()
    nb_refs = src["nb_to_ref"]
    var_map = src["var_map"]

    # Gan slug chuan cho tung (exp, var) uu tien manifest don bien the (CPU*)
    slug_map: dict[tuple[str, str], str] = {}
    for mf in sorted(OUT_ROOT.rglob("export_manifest_*.json")):
        d = json.loads(mf.read_text(encoding="utf-8"))
        if len(d.get("variants") or []) != 1:
            continue
        key = tuple(d["variants"][0])
        for f in d.get("files", []):
            p = f["path"]
            if p.startswith("detailed_predictions/") and "eval_meta_" in p:
                fname = p.rsplit("/", 1)[-1]
                slug_map[key] = fname[len("eval_meta_") :].split("_Fold_", 1)[0]
                break

    meta_full: dict[str, dict] = {}
    for (exp, var), info in var_map.items():
        slug = slug_map.get((exp, var), f"{exp}_{var}".lower())
        meta_full[f"{exp}|{var}"] = {
            "experiment": exp,
            "variant": var,
            "slug": slug,
            "cpu_nb": info["cpu_nb"],
            "gpu_nb": info["gpu_nb"],
        }

    created = []
    for fname, desc, items in WILCOXON_SHARDS:
        shard_id = fname.replace(".ipynb", "")
        needed_nbs = {"CPU01", "GPU01"}
        sub_meta = {}
        for exp, var in items:
            k = f"{exp}|{var}"
            sub_meta[k] = meta_full[k]
            needed_nbs.update([meta_full[k]["cpu_nb"], meta_full[k]["gpu_nb"]])
        if any(e == "M2_Impute" for e, _ in items):
            k2 = "M2_Impute|V0_Baseline"
            sub_meta[k2] = meta_full[k2]
            needed_nbs.update([meta_full[k2]["cpu_nb"], meta_full[k2]["gpu_nb"]])
        if any(e == "M6_AsymLoss" for e, _ in items):
            k6 = "M6_AsymLoss|V0c_a0.0"
            sub_meta[k6] = meta_full[k6]
            needed_nbs.update([meta_full[k6]["cpu_nb"], meta_full[k6]["gpu_nb"]])

        nb_sub_refs = {nb: nb_refs[nb] for nb in sorted(needed_nbs)}
        md = (
            f"# DS317 Engine v2.1 - {shard_id} ({desc})\n\n"
            f"- **Accelerator Kaggle:** `None (CPU)` | **Internet:** `On`\n"
            f"- **Kaggle Secrets bat buoc:** `KAGGLE_USERNAME`, `KAGGLE_KEY`\n"
            f"- **Bien the trong shard ({len(items)}):** "
            + ", ".join(f"`{e}/{v}`" for e, v in items)
            + "\n"
        )
        cfg_code = (
            f'"""Cell 1: Cau hinh {shard_id}."""\n\n'
            "import os\n\n"
            f"SHARD_ID = {shard_id!r}\n"
            "IS_KAGGLE = os.path.exists('/kaggle')\n"
            "WORK_DIR = f'/kaggle/working/{SHARD_ID}' if IS_KAGGLE else f'./local_{SHARD_ID}'\n"
            f"TARGET_ITEMS = {items!r}\n"
            "VARIANT_META = {\n"
            + "\n".join(
                f"    ({v['experiment']!r}, {v['variant']!r}): {v!r},"
                for v in sub_meta.values()
            )
            + "\n}\n"
            f"NB_REFS = {nb_sub_refs!r}\n"
        )
        cells = [
            make_cell("markdown", md),
            make_cell("code", cfg_code),
            make_cell("code", WILCOXON_RUNNER_CODE),
        ]
        out_path = HERE / "wilcoxon" / fname
        write_notebook(out_path, cells)
        created.append(out_path)
    return created


def main() -> int:
    """Sinh dong bo 6 notebook SHAP va 5 notebook Wilcoxon."""
    engine_core = extract_engine_prep_core()
    shap_nbs = build_shap_notebooks(engine_core)
    wil_nbs = build_wilcoxon_notebooks()
    print(f"[OK] Generated {len(shap_nbs)} SHAP notebooks:")
    for p in shap_nbs:
        print(f"  - {p.relative_to(HERE)} ({p.stat().st_size / 1e3:.1f} KB)")
    print(f"[OK] Generated {len(wil_nbs)} Wilcoxon notebooks:")
    for p in wil_nbs:
        print(f"  - {p.relative_to(HERE)} ({p.stat().st_size / 1e3:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
