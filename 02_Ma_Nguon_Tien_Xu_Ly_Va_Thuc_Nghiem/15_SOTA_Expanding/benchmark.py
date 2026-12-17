"""Refit the archived Q1 model configurations on one expanding fold."""
import gc
import hashlib
from pathlib import Path

from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import RidgeCV
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import StandardScaler


def prepare_fold():
    set_global_seed(BENCH_SEED)
    fold = next(item for item in EXPANDING_FOLDS if item["fold"] == BENCH_FOLD)
    train_quarters, future = fold["train_quarters"], fold["eval_quarter"]
    quarters = load_quarter_cache(
        quarters=[*train_quarters, future], max_trips=MAX_TRIPS_PER_QUARTER,
        seed=BENCH_SEED, recover_q1_raw_nans=RECOVER_Q1_RAW_NANS,
    )
    train = pd.concat([quarters.pop(q) for q in train_quarters], ignore_index=True)
    evaluation = quarters.pop(future)
    evaluation["_eval_row_id"] = np.arange(len(evaluation), dtype=np.int64)
    fit, es, cal = split_train_inner_val_by_trip(train)
    del train
    baseline = Module1OutlierFilter()
    fit = baseline.fit_transform_train(fit)
    es = baseline.fit_transform_train(es)
    cal = baseline.transform_eval(cal)
    common_ids = Module1SpeedCap().transform_eval(evaluation)["_eval_row_id"].to_numpy()
    evaluation = baseline.transform_eval(evaluation)
    common = evaluation["_eval_row_id"].isin(common_ids).to_numpy()
    assert common.sum() == len(common_ids)
    assert not set(evaluation.trip_id) & (set(fit.trip_id) | set(es.trip_id) | set(cal.trip_id))
    return fit, es, cal, evaluation, common


def fit_tabular(name, params, x_fit, y_fit, x_es, y_es):
    if name == "LightGBM":
        model = lgb.LGBMRegressor(**params, n_estimators=1200, subsample_freq=1,
                                  random_state=BENCH_SEED, n_jobs=-1, verbosity=-1)
        return model.fit(x_fit, y_fit, eval_set=[(x_es, y_es)], eval_metric="l1",
                         callbacks=[lgb.early_stopping(50, verbose=False)])
    if name == "XGBoost":
        model = xgb.XGBRegressor(**params, n_estimators=1200, tree_method="hist",
                                 device="cpu", random_state=BENCH_SEED, n_jobs=-1,
                                 early_stopping_rounds=50, eval_metric="mae")
        return model.fit(x_fit, y_fit, eval_set=[(x_es, y_es)], verbose=False)
    if name == "CatBoost":
        model = CatBoostRegressor(**params, iterations=1200, loss_function="RMSE",
                                  eval_metric="MAE", random_seed=BENCH_SEED,
                                  task_type="CPU", verbose=0, thread_count=-1)
        return model.fit(x_fit, y_fit, eval_set=(x_es, y_es),
                         early_stopping_rounds=50, verbose=False)
    return RandomForestRegressor(**params, random_state=BENCH_SEED,
                                 n_jobs=-1).fit(x_fit, y_fit)


def sequence_dataset(frame, matrix, labels=None):
    order, inverse, starts = build_causal_window_indices(frame)
    values = matrix.to_numpy(dtype=np.float32, copy=False)[order]
    y_sorted = None if labels is None else np.asarray(labels, dtype=np.float32)[order]
    dataset = LazyCausalTripDataset(values, starts, np.arange(len(frame), dtype=np.int32),
                                    y_sorted=y_sorted, seq_len=SEQ_LEN)
    return dataset, inverse


def hash_rows(frame):
    keys = frame[["_eval_row_id", "trip_id", "base_date_time", "Target_Hours"]]
    return hashlib.sha256(pd.util.hash_pandas_object(
        keys, index=False).to_numpy().tobytes()).hexdigest()


def record(name, prediction, seconds):
    prediction = np.maximum(0.0, np.asarray(prediction, dtype=np.float64))
    if len(prediction) != len(y_eval) or not np.isfinite(prediction).all():
        raise ValueError(f"Invalid predictions for {name}")
    error = np.abs(y_eval - prediction)
    eta = y_eval
    horizons = ((eta >= 0) & (eta <= 24), (eta > 24) & (eta <= 48),
                (eta > 48) & (eta <= 72), (eta > 72) & (eta <= 168))
    for subset, scope in (("Eval", np.ones(len(eta), dtype=bool)), ("Eval_C3", common)):
        result = dict(seed=BENCH_SEED, fold=BENCH_FOLD, split=subset,
                      candidate=name, fit_predict_sec=seconds,
                      eval_sha256=fingerprints[subset], n_all=int(scope.sum()))
        for i, band in enumerate(horizons, 1):
            selected = scope & band
            if not selected.any():
                raise ValueError(f"{subset} horizon {i} is empty")
            result.update({f"mae_h{i}": error[selected].mean(), f"n_h{i}": int(selected.sum())})
        pooled = scope & (eta >= 0) & (eta <= 168)
        result["pooled_mae"] = error[pooled].mean()
        result["mae_all"] = error[scope].mean()
        rows.append(result)
    temp = Path("/kaggle/working/metrics.partial.csv")
    pd.DataFrame(rows).to_csv(temp, index=False)
    temp.replace(temp.with_name("metrics.csv"))
    print(f"DONE {BENCH_SEED} {BENCH_FOLD} {name} {seconds:.1f}s", flush=True)


fit, es, cal, evaluation, common = prepare_fold()
features = list(BASELINE_20_FEATURES)
assert_no_leakage_in_features(features)
target = lambda frame: frame["Target_Hours"].to_numpy(dtype=np.float64)
y_fit, y_es, y_cal, y_eval = map(target, (fit, es, cal, evaluation))
fingerprints = {"Eval": hash_rows(evaluation), "Eval_C3": hash_rows(evaluation.loc[common])}
imputer = SimpleImputer(strategy="median", keep_empty_features=True)
imputer.fit(fit[features])
x_fit, x_es, x_cal, x_eval = [
    pd.DataFrame(imputer.transform(frame[features]), dtype=np.float32, columns=features)
    for frame in (fit, es, cal, evaluation)
]
rows = []
print(f"READY {BENCH_SEED} {BENCH_FOLD}: Fit={len(fit)} ES={len(es)} "
      f"Cal={len(cal)} Eval={len(evaluation)} C3={common.sum()}", flush=True)

if "Stacked_Ensemble_GBDT" in BENCH_MODELS:
    stack_names = ("LightGBM", "XGBoost", "CatBoost")
    stack_cal, stack_eval = [], []
    for name in BENCH_MODELS:
        started = time.monotonic()
        if name == "Stacked_Ensemble_GBDT":
            meta = RidgeCV(alphas=np.logspace(-2, 4, 20))
            meta.fit(np.column_stack(stack_cal), y_cal)
            prediction = meta.predict(np.column_stack(stack_eval))
            print(f"STACK alphas={meta.alpha_} coefficients={meta.coef_}", flush=True)
        else:
            model = fit_tabular(name, BEST_PARAMS[name], x_fit, y_fit, x_es, y_es)
            prediction = model.predict(x_eval)
            if name in stack_names:
                stack_cal.append(model.predict(x_cal))
                stack_eval.append(prediction)
            del model
            gc.collect()
        record(name, prediction, time.monotonic() - started)
else:
    from torch.utils.data import DataLoader

    DEVICE = torch.device("cuda" if HAS_CUDA else "cpu")
    scaler = StandardScaler().fit(x_fit)
    x_fit, x_es, x_eval = [
        pd.DataFrame(scaler.transform(matrix), dtype=np.float32, columns=features)
        for matrix in (x_fit, x_es, x_eval)
    ]
    ds_fit, _ = sequence_dataset(fit, x_fit, y_fit)
    ds_es, inv_es = sequence_dataset(es, x_es, y_es)
    ds_opt, inv_opt = sequence_dataset(evaluation, x_eval)
    IN_DIM = len(features)
    for name in BENCH_MODELS:
        started = time.monotonic()
        set_global_seed(BENCH_SEED)
        params = BEST_PARAMS[name]
        prediction = train_eval_dl_model(
            build_dl_from_params(name, params), lr=params["lr"],
            weight_decay=params["weight_decay"], trial=None,
        )
        record(name, prediction, time.monotonic() - started)
assert len(rows) == 2 * len(BENCH_MODELS)
