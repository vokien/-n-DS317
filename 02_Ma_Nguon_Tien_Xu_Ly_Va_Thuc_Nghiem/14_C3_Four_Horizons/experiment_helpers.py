"""Causal AIS features and Val_Cal-only checkpoint blending."""
import hashlib
import json

import numpy as np
import pandas as pd

ETA_EDGES = (24, 48, 72, 168)
BLEND_ROWS = []


def add_gps_history(frame):
    """Aggregate complete segments in [t - 60 minutes, t] within each trip."""
    cols = ["trip_id", "base_date_time", "latitude", "longitude", "Dist_To_Berth_NM"]
    points = frame[cols].copy()
    points["position"] = np.arange(len(points))
    points.sort_values(["trip_id", "base_date_time", "position"], inplace=True)
    time = pd.to_datetime(points["base_date_time"], utc=True)
    seconds = time.to_numpy(dtype="datetime64[s]").astype(np.int64)
    valid_time = time.notna().to_numpy()
    lat = pd.to_numeric(points["latitude"], errors="coerce").to_numpy(dtype=float)
    lon = pd.to_numeric(points["longitude"], errors="coerce").to_numpy(dtype=float)
    dist = pd.to_numeric(points["Dist_To_Berth_NM"], errors="coerce").to_numpy(dtype=float)
    speed = np.full(len(points), np.nan, dtype=np.float32)
    efficiency = speed.copy()
    for indices in points.groupby("trip_id", sort=False).indices.values():
        t = seconds[indices]
        x, y, d = lat[indices], lon[indices], dist[indices]
        dt = np.diff(t, prepend=t[0]) / 3600
        valid_pos = (np.abs(x) <= 90) & (np.abs(y) <= 180) & valid_time[indices]
        good = valid_pos & np.r_[False, valid_pos[:-1]] & (dt > 0) & (dt <= 1)
        lat_rad, lon_rad = np.deg2rad(x), np.deg2rad(y)
        arc = (np.sin(np.diff(lat_rad) / 2) ** 2
               + np.cos(lat_rad[1:]) * np.cos(lat_rad[:-1])
               * np.sin(np.diff(lon_rad) / 2) ** 2)
        length = np.r_[0, 2 * 3440.065 * np.arcsin(np.sqrt(np.clip(arc, 0, 1)))]
        good &= length <= 45 * dt
        progress = -np.diff(d, prepend=d[0])
        known = good & np.isfinite(progress)
        # NaT sorts last. It has no usable position and contributes no segment.
        left = np.searchsorted(t[valid_time[indices]],
                               t - 3600, side="left") + 1
        left = np.minimum(left, np.arange(len(t)) + 1)

        def window_sum(values):
            cumulative = np.r_[0, np.cumsum(values)]
            return cumulative[1:] - cumulative[left]

        hours = window_sum(np.where(good, dt, 0))
        path = window_sum(np.where(good, length, 0))
        known_path = window_sum(np.where(known, length, 0))
        gain = window_sum(np.where(known, progress, 0))
        speed[indices] = np.divide(path, hours, out=np.full(len(t), np.nan),
                                   where=(hours > 0) & valid_pos)
        ratio = np.divide(gain, known_path, out=np.full(len(t), np.nan),
                          where=(known_path > 0.01) & valid_pos)
        efficiency[indices] = np.clip(ratio, -1, 1)

    pos = points["position"].to_numpy()
    for name, values in (("gps_path_speed_60m", speed),
                         ("gps_berth_progress_per_nm_60m", efficiency)):
        ordered = np.empty_like(values)
        ordered[pos] = values
        frame[name] = ordered


def blend_weights(target, first, second):
    """Optimize equally weighted actual ETA bands using Val_Cal rows only."""
    actual_bin = np.digitize(target, ETA_EDGES, right=True)
    pred_bin = np.digitize(first, ETA_EDGES, right=True)
    scope = (target >= 0) & (actual_bin < len(ETA_EDGES))
    counts = np.bincount(actual_bin[scope], minlength=len(ETA_EDGES))
    if np.any(counts == 0):
        raise ValueError("Val_Cal is missing an ETA horizon")
    row_weights = 1.0 / counts[actual_bin.clip(max=len(ETA_EDGES) - 1)]
    grid = np.linspace(0, 1, 21)

    def choose(mask):
        base = first[mask]
        delta = second[mask] - base
        hours = target[mask]
        weights = row_weights[mask]
        losses = [np.dot(weights, np.abs(base + alpha * delta - hours))
                  for alpha in grid]
        return float(grid[np.argmin(losses)])

    global_weight = choose(scope)
    bins = [scope & (pred_bin == i) for i in range(len(ETA_EDGES) + 1)]
    weights = np.array([choose(mask) if mask.sum() >= 100 else global_weight
                        for mask in bins])
    return global_weight, weights


def eval_fingerprint(frame):
    columns = ["_eval_row_id", "trip_id", "base_date_time", "Target_Hours"]
    hashes = pd.util.hash_pandas_object(frame[columns], index=False)
    return hashlib.sha256(hashes.to_numpy().tobytes()).hexdigest()
