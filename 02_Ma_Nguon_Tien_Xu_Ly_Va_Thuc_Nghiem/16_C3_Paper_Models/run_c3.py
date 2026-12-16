"""Execute one fixed-parameter model group on the original C3 pipeline."""
import gc
import hashlib
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import RidgeCV
from sklearn.metrics import mean_absolute_error


def prepare_c3():
    set_global_seed(BENCH_SEED)
    spec = next(item for item in EXPANDING_FOLDS if item["fold"] == BENCH_FOLD)
    train_quarters, future = spec["train_quarters"], spec["eval_quarter"]
    data = load_quarter_cache(
        quarters=[*train_quarters, future], max_trips=MAX_TRIPS_PER_QUARTER,
        seed=BENCH_SEED, recover_q1_raw_nans=RECOVER_Q1_RAW_NANS,
    )
    train = pd.concat([data.pop(name) for name in train_quarters], ignore_index=True)
    evaluation = data.pop(future)
    evaluation["_eval_row_id"] = np.arange(len(evaluation), dtype=np.int64)
    fit, es, cal = split_train_inner_val_by_trip(train)
    del train
    m1 = Module1SpeedCap()
    frames = [m1.fit_transform_train(fit), m1.fit_transform_train(es),
              m1.transform_eval(cal), m1.transform_eval(evaluation)]
    del fit, es, cal, evaluation
    for cls in (Module2_V4_FullCombined, Module3_AllCombined, Module4RTMAWeatherEnricher):
        module = cls().fit(frames[0])
        frames = [module.transform(frame) for frame in frames]
        del module
    m8 = Module8_TH2b_C10()
    frames = [m8.fit_transform_train(frames[0]),
              *(m8.transform(frame) for frame in frames[1:])]
    transformer = make_m5_class(None, "log1p", "C3_Full_Log1p")().fit(frames[0])
    matrix = [transformer.transform_x(frame) for frame in frames]
    targets = [transformer.transform_y(frame["Target_Hours"]) for frame in frames[:2]]
    keep = ["trip_id", "base_date_time", "Target_Hours"]
    slim = [frame[keep + (["_eval_row_id"] if i == 3 else [])]
            for i, frame in enumerate(frames)]
    return slim, matrix, targets, transformer


(fit, es, cal, evaluation), (x_fit, x_es, x_cal, x_eval), (y_fit, y_es), m5 = prepare_c3()
y_cal = cal["Target_Hours"].to_numpy(dtype=np.float64)
y_eval = evaluation["Target_Hours"].to_numpy(dtype=np.float64)
common = np.ones(len(evaluation), dtype=bool)
fingerprints = dict(Eval=hash_rows(evaluation), Eval_C3=hash_rows(evaluation))
rows = []
print(f"READY {BENCH_SEED} {BENCH_FOLD} features={x_fit.shape[1]} Eval={len(y_eval)}", flush=True)

if BENCH_MODELS[0] in {"LightGBM", "RandomForest"}:
    cal_preds, eval_preds = [], []
    # Forest requires finite inputs on older sklearn builds. Learn replacements only on Fit.
    if BENCH_MODELS == ("RandomForest",):
        medians = x_fit.median().fillna(0)
        x_fit = x_fit.fillna(medians)
        x_es = x_es.fillna(medians)
        x_eval = x_eval.fillna(medians)
    for name in BENCH_MODELS:
        started = time.monotonic()
        if name == "Stacked_Ensemble_GBDT":
            meta = RidgeCV(alphas=np.logspace(-2, 4, 20))
            meta.fit(np.column_stack(cal_preds), y_cal)
            prediction = meta.predict(np.column_stack(eval_preds))
        else:
            fitted = fit_tabular(name, BEST_PARAMS[name], x_fit, y_fit, x_es, y_es)
            prediction = m5.inverse_transform_y(fitted.predict(x_eval))
            if name in {"LightGBM", "XGBoost", "CatBoost"}:
                cal_preds.append(m5.inverse_transform_y(fitted.predict(x_cal)))
                eval_preds.append(prediction)
            del fitted
            gc.collect()
        record(name, prediction, time.monotonic() - started)
else:
    from torch.utils.data import DataLoader

    if BENCH_DEVICE == "gpu" and not torch.cuda.is_available():
        raise RuntimeError("GPU notebook started without CUDA")
    DEVICE = torch.device("cuda" if BENCH_DEVICE == "gpu" else "cpu")
    # Fit-only median/scale; use the same causal windows as Engine v2.1.
    cache = _prepare_dl_fold_cache(fit, x_fit, y_fit, es, x_es, y_es,
                                   cal, x_cal, evaluation, x_eval)
    IN_DIM = cache["in_dim"]
    ds_fit = LazyCausalTripDataset(cache["xf_sorted"], cache["ts_f"],
                    np.arange(cache["n_fit"], dtype=np.int32), cache["y_fit_sorted"], SEQ_LEN)
    ds_es = LazyCausalTripDataset(cache["xvc_sorted"], cache["ts_vc"],
                    np.arange(cache["n_val_clean"], dtype=np.int32), cache["y_vc_sorted"], SEQ_LEN)
    ds_opt = LazyCausalTripDataset(cache["xe_sorted"], cache["ts_e"],
                    np.arange(cache["n_eval"], dtype=np.int32), seq_len=SEQ_LEN)
    inv_es, inv_opt = cache["inv_vc"], cache["inv_e"]
    name, = BENCH_MODELS
    started = time.monotonic()
    params = BEST_PARAMS[name]
    predicted_log = train_eval_dl_model(build_dl_from_params(name, params),
                                       params["lr"], params["weight_decay"], trial=None)
    record(name, m5.inverse_transform_y(predicted_log), time.monotonic() - started)

assert len(rows) == 2 * len(BENCH_MODELS)
