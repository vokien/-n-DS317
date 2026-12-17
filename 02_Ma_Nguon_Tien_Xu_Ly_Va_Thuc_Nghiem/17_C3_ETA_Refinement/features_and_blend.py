"""Waiting features and calibration using only information available at prediction."""
import hashlib
from itertools import product


def short_hours(y_log, pred_log):
    y = np.rint(np.expm1(y_log) * 1e5) / 1e5
    pred = np.maximum(0, np.expm1(np.clip(pred_log, -20, 10)))
    error = np.abs(y - pred)
    return float(np.mean([error[(y >= 0) & (y <= 24)].mean(),
                          error[(y > 24) & (y <= 48)].mean()]))


def row_weights(y):
    actual = np.digitize(y, [24, 48, 72, 168], right=True)
    valid = (actual < 4) & (y >= 0)
    counts = np.bincount(actual[valid], minlength=4)
    if not np.all(counts):
        raise ValueError("Val_Cal has an empty ETA band")
    weights = np.zeros(len(y), dtype=np.float64)
    weights[valid] = 1 / (4 * counts[actual[valid]])
    return weights


def three_way(y, preds):
    bins = np.digitize(preds[:, 0], ETA_EDGES, right=True)
    weights = row_weights(y)
    grid = [(i/10, j/10, (10-i-j)/10)
            for i, j in product(range(11), repeat=2) if i+j <= 10]
    def choose(mask):
        x, target, w = preds[mask], y[mask], weights[mask]
        losses = [np.dot(w, np.abs(x @ a - target)) for a in grid]
        return grid[int(np.argmin(losses))]
    global_weight = choose(weights > 0)
    result = []
    for i in range(len(ETA_EDGES)+1):
        mask = (bins == i) & (weights > 0)
        result.append(choose(mask) if mask.sum() >= 100 else global_weight)
    return np.asarray(result)


def add_waiting_history(frame):
    columns = ["trip_id", "base_date_time", "Dist_To_Berth_NM", "sog"]
    points = frame[columns].copy()
    points["position"] = np.arange(len(points))
    points.sort_values(["trip_id", "base_date_time", "position"], inplace=True)
    timestamp = pd.to_datetime(points["base_date_time"], utc=True)
    time_s = timestamp.to_numpy(dtype="datetime64[s]").astype(np.int64)
    distance = points["Dist_To_Berth_NM"].to_numpy(dtype=float)
    speed = points["sog"].to_numpy(dtype=float)
    valid_time = timestamp.notna().to_numpy()
    result = np.full((len(points), 3), np.nan, dtype=np.float32)
    for indices in points.groupby("trip_id", sort=False).indices.values():
        i = indices[valid_time[indices]]
        if not len(i):
            continue
        t, d, s = time_s[i], distance[i], speed[i]
        pos = np.arange(len(i))
        near = np.isfinite(d) & (d >= 0) & (d <= 10)
        slow = near & np.isfinite(s) & (s <= 2)
        gap = np.r_[True, np.diff(t) > 3600]
        prev_near = np.r_[False, near[:-1]]
        prev_slow = np.r_[False, slow[:-1]]
        near_start = np.maximum.accumulate(np.where(gap | ~prev_near | ~near, pos, 0))
        slow_start = np.maximum.accumulate(np.where(gap | ~prev_slow | ~slow, pos, 0))
        starts = np.searchsorted(t, t - 21600, side="left")
        reaccelerated = ~gap & prev_slow & near & (s >= 3)
        total = np.r_[0, np.cumsum(reaccelerated)]
        result[i, 0] = np.where(near, (t - t[near_start]) / 3600, 0)
        result[i, 1] = np.where(slow, (t - t[slow_start]) / 3600, 0)
        result[i, 2] = total[1:] - total[starts]
    ordered = np.empty_like(result)
    ordered[points["position"].to_numpy()] = result
    frame[["wait_near_h", "wait_slow_h", "wait_recent_acceleration_count"]] = ordered


def alignment_hash(frame, target):
    order = np.lexsort((pd.to_datetime(frame["base_date_time"]).to_numpy(dtype="datetime64[ns]"),
                        frame["trip_id"].astype(str).to_numpy()))
    keys = pd.util.hash_pandas_object(
        frame[["trip_id", "base_date_time"]].reset_index(drop=True), index=False).to_numpy()
    return order, hashlib.sha256(keys[order].tobytes() + np.asarray(target, dtype=np.float64)[order].tobytes()).hexdigest()
