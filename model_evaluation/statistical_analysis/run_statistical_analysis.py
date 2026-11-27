#!/usr/bin/env python3
"""Run statistical significance testing and baseline comparison for SpeechAI.

CPU-only analysis. No retraining, no Wav2Vec2 inference, no dataset download.
"""
from __future__ import annotations

import argparse, json, math, os, time, hashlib, warnings, sys
from pathlib import Path
from datetime import datetime, timezone

import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore", category=RuntimeWarning)

PARAMS = ["wpm", "filler_count", "stammer_count", "pause_count", "clarity", "wer"]
LABELS = {
    "wpm": "Speech rate", "filler_count": "Filler count", "stammer_count": "Stammer count",
    "pause_count": "Pause count", "clarity": "Clarity proxy", "wer": "WER proxy",
}
UNITS = {
    "wpm": "words/min", "filler_count": "count", "stammer_count": "count",
    "pause_count": "count", "clarity": "score", "wer": "proxy ratio",
}
CLS_PARAMS = ["filler_count", "stammer_count", "pause_count"]
CLS_THRESHOLD = 0.5
ALPHA = 0.05


def load_config(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_dirs(out: Path):
    for p in [out, out / "results", out / "figures", out / "reports"]:
        p.mkdir(parents=True, exist_ok=True)


def finite_p(count_ge: int, n_perm: int) -> float:
    # Appropriate finite-resampling p-value: (b+1)/(m+1)
    return (count_ge + 1.0) / (n_perm + 1.0)


def holm_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = np.argsort(pvals)
    adj = [1.0] * m
    prev = 0.0
    for rank, idx in enumerate(order):
        val = (m - rank) * pvals[idx]
        val = max(val, prev)
        val = min(val, 1.0)
        adj[idx] = val
        prev = val
    return adj


def save_csv(df: pd.DataFrame, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def save_json(obj, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, default=_json_default)


def _json_default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        v = float(o)
        if math.isnan(v) or math.isinf(v):
            return None
        return v
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    return str(o)


def fmt_p(p: float) -> str:
    if p is None or (isinstance(p, float) and math.isnan(p)):
        return "N/A"
    if p == 0:
        return "<1e-300"
    if p < 0.001:
        return f"{p:.3e}"
    return f"{p:.6f}"


def fmt_ci(lo, hi, digits=4):
    if lo is None or hi is None or any(isinstance(x, float) and (math.isnan(x) or math.isinf(x)) for x in [lo, hi]):
        return "N/A"
    return f"[{lo:.{digits}f}, {hi:.{digits}f}]"


def safe_div(num, den):
    if den == 0 or (isinstance(den, float) and math.isnan(den)):
        return np.nan
    return num / den

def load_data(cfg: dict):
    eval_dir = Path(cfg["evaluation_dir"])
    res = eval_dir / "results"
    meta = pd.read_csv(cfg["dataset_metadata"])
    pred = pd.read_csv(res / "predictions.csv")
    manifest = pd.read_csv(res / "validation_split_manifest.csv")
    cls = pd.read_csv(res / "classification_metrics.csv")
    reg = pd.read_csv(res / "regression_metrics.csv")
    dsw = pd.read_csv(res / "dataset_wise_metrics.csv")
    with open(res / "confusion_matrices.json", "r", encoding="utf-8") as f:
        cm = json.load(f)
    with open(res / "evaluation_summary.json", "r", encoding="utf-8") as f:
        summary = json.load(f)
    prov_path = res / "report_provenance.json"
    prov = json.load(open(prov_path, "r", encoding="utf-8")) if prov_path.exists() else {}
    scaler_path = Path(cfg.get("scaler_path", ""))
    scaler = json.load(open(scaler_path, "r", encoding="utf-8")) if scaler_path.exists() else {}
    # optional files
    leakage = {}
    for name in ["leakage_filtered_classification_metrics.csv","leakage_filtered_regression_metrics.csv","leakage_filtered_dataset_wise_metrics.csv","leakage_excluded_samples.csv","leakage_filtered_confusion_matrices.json","ground_truth_analysis.csv","ground_truth_audit.csv","subset_counts.csv"]:
        p = res / name
        leakage[name] = str(p) if p.exists() else None
    return {"meta": meta, "pred": pred, "manifest": manifest, "cls": cls, "reg": reg, "dsw": dsw, "cm": cm, "summary": summary, "prov": prov, "scaler": scaler, "leakage": leakage, "res_dir": res}


def verify_data(data: dict) -> dict:
    meta, pred, manifest = data["meta"], data["pred"], data["manifest"]
    report = {"checks": [], "warnings": [], "errors": []}
    def ok(name, cond, detail=""):
        report["checks"].append({"name": name, "ok": bool(cond), "detail": detail})
        if not cond:
            report["errors"].append(f"{name}: {detail}")
    ok("pred_rows_7474", len(pred)==7474, f"rows={len(pred)}")
    ok("manifest_rows_7474", len(manifest)==7474, f"rows={len(manifest)}")
    ok("pred_manifest_same_ids", set(pred.sample_id.astype(int))==set(manifest.sample_id.astype(int)), "sample_id set mismatch")
    # alignment by sample_id == metadata index
    val_ids = set(manifest.sample_id.astype(int))
    all_idx = set(range(len(meta)))
    train_idx = sorted(all_idx - val_ids)
    val_idx = sorted(val_ids)
    ok("train_count_29896", len(train_idx)==29896, f"train={len(train_idx)}")
    ok("val_count_7474", len(val_idx)==7474, f"val={len(val_idx)}")
    ok("no_overlap", len(set(train_idx)&set(val_idx))==0, "overlap")
    ok("covers_all", len(train_idx)+len(val_idx)==len(meta), "coverage")
    # actual/predicted present
    for p in PARAMS:
        ok(f"has_actual_{p}", f"actual_{p}" in pred.columns, "missing")
        ok(f"has_pred_{p}", f"predicted_{p}" in pred.columns, "missing")
    # alignment of actual values to manifest
    man = manifest.set_index("sample_id")
    mismatches = 0
    for sid in val_idx:
        for p in PARAMS:
            a = float(pred.loc[pred.sample_id==sid, f"actual_{p}"].iloc[0])
            b = float(man.loc[sid, p])
            if not (np.isclose(a,b,equal_nan=True)):
                mismatches += 1
    ok("actual_matches_manifest", mismatches==0, f"mismatches={mismatches}")
    # alignment to metadata
    meta_mismatch = 0
    for sid in val_idx[:500]:
        for p in PARAMS:
            a = float(meta.iloc[sid][p])
            b = float(man.loc[sid, p])
            if not np.isclose(a,b,equal_nan=True):
                meta_mismatch += 1
    ok("manifest_matches_metadata_sample", meta_mismatch==0, f"mismatches_in_500={meta_mismatch}")
    # missing/invalid
    miss = pred[[f"actual_{p}" for p in PARAMS]+[f"predicted_{p}" for p in PARAMS]].isna().sum().to_dict()
    report["missing_values"] = miss
    ok("no_missing_actual_pred", sum(miss.values())==0, str(miss))
    # speaker/recording
    rec_valid = pred["recording_id"].notna() & (pred["recording_id"].astype(str).str.strip()!="")
    sp_valid = pred["speaker_id"].notna() & (pred["speaker_id"].astype(str).str.strip()!="") & (pred["speaker_id"].astype(str).str.lower()!="nan")
    report["recording_valid"] = int(rec_valid.sum())
    report["recording_unique"] = int(pred.loc[rec_valid,"recording_id"].nunique())
    report["speaker_valid"] = int(sp_valid.sum())
    report["speaker_unique"] = int(pred.loc[sp_valid,"speaker_id"].nunique())
    report["train_idx"] = train_idx
    report["val_idx"] = val_idx
    report["speaker_by_dataset"] = {}
    for ds in sorted(pred["dataset"].unique()):
        sub = pred[pred["dataset"]==ds]
        sv = sub["speaker_id"].notna() & (sub["speaker_id"].astype(str).str.strip()!="") & (sub["speaker_id"].astype(str).str.lower()!="nan")
        rv = sub["recording_id"].notna() & (sub["recording_id"].astype(str).str.strip()!="")
        report["speaker_by_dataset"][ds] = {
            "n": int(len(sub)), "speaker_valid": int(sv.sum()), "speaker_unique": int(sub.loc[sv,"speaker_id"].nunique()),
            "recording_valid": int(rv.sum()), "recording_unique": int(sub.loc[rv,"recording_id"].nunique()),
        }
    # leakage files status
    report["leakage_files"] = data.get("leakage", {})
    report["provenance_subset_counts"] = data.get("prov",{}).get("subset_counts")
    return report


def build_baselines(meta: pd.DataFrame, train_idx: list[int], val_n: int) -> dict:
    train = meta.iloc[train_idx]
    baselines = {}
    for p in PARAMS:
        vals = train[p].astype(float).values
        baselines[p] = {
            "mean": float(np.mean(vals)),
            "median": float(np.median(vals)),
            "std": float(np.std(vals, ddof=1)),
            "n_train": int(len(vals)),
        }
    # majority class baselines for classification params
    for p in CLS_PARAMS:
        actual_pos = (train[p].astype(float).values > 0)
        pos = int(actual_pos.sum())
        neg = int(len(actual_pos) - pos)
        majority = 1 if pos >= neg else 0  # tie -> positive? rare; document
        baselines[p]["majority_class"] = int(majority)
        baselines[p]["train_pos"] = pos
        baselines[p]["train_neg"] = neg
    return baselines


def baseline_predictions(baselines: dict, val_n: int) -> pd.DataFrame:
    rows = {}
    for p in PARAMS:
        rows[f"mean_pred_{p}"] = np.full(val_n, baselines[p]["mean"], dtype=float)
        rows[f"median_pred_{p}"] = np.full(val_n, baselines[p]["median"], dtype=float)
    for p in CLS_PARAMS:
        rows[f"majority_pred_{p}"] = np.full(val_n, baselines[p]["majority_class"], dtype=int)
    return pd.DataFrame(rows)


def regression_metrics(actual: np.ndarray, predicted: np.ndarray) -> dict:
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)
    mask = np.isfinite(actual) & np.isfinite(predicted)
    a = actual[mask]; pr = predicted[mask]
    n = len(a)
    if n == 0:
        return {k: np.nan for k in ["n","mae","mse","rmse","r2","median_ae","mean_signed_error"]}
    err = pr - a
    ae = np.abs(err)
    mae = float(np.mean(ae))
    mse = float(np.mean(err**2))
    rmse = float(np.sqrt(mse))
    ss_res = float(np.sum(err**2))
    ss_tot = float(np.sum((a - np.mean(a))**2))
    r2 = float(1 - ss_res/ss_tot) if ss_tot > 0 else np.nan
    return {
        "n": n, "mae": mae, "mse": mse, "rmse": rmse, "r2": r2,
        "median_ae": float(np.median(ae)), "mean_signed_error": float(np.mean(err)),
    }


def classification_metrics(actual_pos: np.ndarray, pred_pos: np.ndarray) -> dict:
    a = np.asarray(actual_pos, dtype=int)
    p = np.asarray(pred_pos, dtype=int)
    n = len(a)
    tp = int(((a==1)&(p==1)).sum())
    tn = int(((a==0)&(p==0)).sum())
    fp = int(((a==0)&(p==1)).sum())
    fn = int(((a==1)&(p==0)).sum())
    acc = (tp+tn)/n if n else np.nan
    prec = tp/(tp+fp) if (tp+fp)>0 else np.nan
    rec = tp/(tp+fn) if (tp+fn)>0 else np.nan
    f1 = 2*prec*rec/(prec+rec) if (np.isfinite(prec) and np.isfinite(rec) and (prec+rec)>0) else np.nan
    spec = tn/(tn+fp) if (tn+fp)>0 else np.nan
    sens = rec
    bal_acc = (sens+spec)/2 if (np.isfinite(sens) and np.isfinite(spec)) else np.nan
    return {
        "n": n, "tp": tp, "tn": tn, "fp": fp, "fn": fn,
        "accuracy": float(acc), "precision": float(prec) if np.isfinite(prec) else np.nan,
        "recall": float(rec) if np.isfinite(rec) else np.nan,
        "f1": float(f1) if np.isfinite(f1) else np.nan,
        "balanced_accuracy": float(bal_acc) if np.isfinite(bal_acc) else np.nan,
        "specificity": float(spec) if np.isfinite(spec) else np.nan,
        "positive_support": int((a==1).sum()), "negative_support": int((a==0).sum()),
    }


def cluster_signflip_permutation(diff: np.ndarray, groups: np.ndarray, n_perm: int, seed: int) -> dict:
    """Two-sided cluster sign-flip permutation test on mean(diff).
    Positive diff favors proposed model. Groups are cluster labels.
    """
    rng = np.random.default_rng(seed)
    d = np.asarray(diff, dtype=float)
    g = np.asarray(groups)
    # map groups to indices
    unique, inv = np.unique(g, return_inverse=True)
    G = len(unique)
    # cluster sums
    cluster_sums = np.zeros(G, dtype=float)
    np.add.at(cluster_sums, inv, d)
    obs = float(cluster_sums.sum() / len(d))
    # permutations: flip signs of cluster sums
    signs = rng.choice(np.array([-1.0, 1.0]), size=(n_perm, G))
    perm_means = (signs @ cluster_sums) / len(d)
    count_ge = int(np.sum(np.abs(perm_means) >= abs(obs) - 1e-15))
    p = finite_p(count_ge, n_perm)
    return {
        "observed_mean_diff": obs, "p_value": p, "n_perm": n_perm, "n_clusters": G,
        "method": "cluster_sign_flip_permutation", "count_ge": count_ge,
    }


def clip_permutation(diff: np.ndarray, n_perm: int, seed: int) -> dict:
    rng = np.random.default_rng(seed)
    d = np.asarray(diff, dtype=float)
    obs = float(np.mean(d))
    signs = rng.choice(np.array([-1.0, 1.0]), size=(n_perm, len(d)))
    perm_means = signs @ d / len(d)
    count_ge = int(np.sum(np.abs(perm_means) >= abs(obs) - 1e-15))
    p = finite_p(count_ge, n_perm)
    return {"observed_mean_diff": obs, "p_value": p, "n_perm": n_perm, "n_clusters": len(d), "method": "clip_sign_flip_permutation", "count_ge": count_ge}


def wilcoxon_test(baseline_err: np.ndarray, proposed_err: np.ndarray) -> dict:
    d = np.asarray(baseline_err, dtype=float) - np.asarray(proposed_err, dtype=float)
    # Wilcoxon signed-rank on differences (or two related samples)
    try:
        stat, p = stats.wilcoxon(baseline_err, proposed_err, alternative="two-sided", zero_method="wilcox")
    except Exception as e:
        return {"statistic": np.nan, "p_value": np.nan, "method": "wilcoxon_signed_rank", "error": str(e)}
    # rank-biserial correlation for paired samples: r_rb = (W+ - W-) / (n*(n+1)/2) over nonzero diffs
    nz = d[d != 0]
    n_nz = len(nz)
    if n_nz > 0:
        ranks = stats.rankdata(np.abs(nz))
        w_pos = float(np.sum(ranks[nz > 0]))
        w_neg = float(np.sum(ranks[nz < 0]))
        r_rb = (w_pos - w_neg) / (n_nz * (n_nz + 1) / 2)
    else:
        r_rb = np.nan
    return {"statistic": float(stat), "p_value": float(p), "method": "wilcoxon_signed_rank", "n_nonzero": int(n_nz), "rank_biserial": float(r_rb) if np.isfinite(r_rb) else np.nan}


def paired_ttest(baseline_err: np.ndarray, proposed_err: np.ndarray) -> dict:
    try:
        stat, p = stats.ttest_rel(baseline_err, proposed_err, alternative="two-sided")
    except Exception as e:
        return {"statistic": np.nan, "p_value": np.nan, "method": "paired_t_test", "error": str(e)}
    return {"statistic": float(stat), "p_value": float(p), "method": "paired_t_test"}


def mcnemar_exact(b_correct: np.ndarray, p_correct: np.ndarray) -> dict:
    b = np.asarray(b_correct, dtype=int)
    p = np.asarray(p_correct, dtype=int)
    b_only = int(((b==1)&(p==0)).sum())  # baseline correct, proposed wrong
    p_only = int(((b==0)&(p==1)).sum())  # proposed correct, baseline wrong
    both_c = int(((b==1)&(p==1)).sum())
    both_w = int(((b==0)&(p==0)).sum())
    discordant = b_only + p_only
    if discordant == 0:
        pval = 1.0
    else:
        # exact binomial two-sided
        k = min(b_only, p_only)
        # p = 2 * binom.cdf(k, n, 0.5) capped at 1
        pval = float(min(1.0, 2 * stats.binom.cdf(k, discordant, 0.5)))
    return {
        "method": "mcnemar_exact", "b_only": b_only, "p_only": p_only,
        "both_correct": both_c, "both_wrong": both_w, "discordant": discordant,
        "p_value": pval, "statistic": float(min(b_only,p_only)),
    }


def cluster_accuracy_permutation(b_correct: np.ndarray, p_correct: np.ndarray, groups: np.ndarray, n_perm: int, seed: int) -> dict:
    # d_i = 1 if proposed correct & baseline wrong, -1 if baseline correct & proposed wrong, 0 else
    b = np.asarray(b_correct, dtype=int)
    p = np.asarray(p_correct, dtype=int)
    d = (p - b).astype(float)  # 1, -1, or 0
    return cluster_signflip_permutation(d, groups, n_perm, seed) | {"metric": "accuracy_difference_proxy"}


def cluster_bootstrap_indices(groups: np.ndarray, n_boot: int, seed: int):
    rng = np.random.default_rng(seed)
    unique, inv = np.unique(groups, return_inverse=True)
    G = len(unique)
    cluster_to_idx = [np.where(inv == i)[0] for i in range(G)]
    for b in range(n_boot):
        sampled = rng.integers(0, G, size=G)
        idx = np.concatenate([cluster_to_idx[i] for i in sampled])
        yield idx


def percentile_ci(values: np.ndarray, alpha: float = 0.05):
    v = np.asarray(values, dtype=float)
    v = v[np.isfinite(v)]
    if len(v) == 0:
        return (np.nan, np.nan)
    lo = float(np.percentile(v, 100*alpha/2))
    hi = float(np.percentile(v, 100*(1-alpha/2)))
    return (lo, hi)


def bootstrap_regression(actual, pred, baseline_mean, baseline_median, groups, n_boot, seed, bench=False):
    actual = np.asarray(actual, dtype=float); pred = np.asarray(pred, dtype=float)
    bm = np.asarray(baseline_mean, dtype=float); bmed = np.asarray(baseline_median, dtype=float)
    # metrics: proposed mae/rmse/r2, mean baseline mae/rmse/r2, median baseline mae/rmse/r2, abs mae reduction vs median, pct mae reduction vs median
    keys = ["proposed_mae","proposed_rmse","proposed_r2","mean_baseline_mae","mean_baseline_rmse","mean_baseline_r2","median_baseline_mae","median_baseline_rmse","median_baseline_r2","mae_reduction_abs_vs_median","mae_reduction_pct_vs_median","mae_reduction_abs_vs_mean","mae_reduction_pct_vs_mean"]
    out = {k: [] for k in keys}
    n_iter = n_boot
    t0 = time.time()
    for bi, idx in enumerate(cluster_bootstrap_indices(groups, n_iter, seed)):
        a = actual[idx]; p = pred[idx]; mm = bm[idx]; md = bmed[idx]
        mp = regression_metrics(a,p); mmm = regression_metrics(a,mm); mmd = regression_metrics(a,md)
        out["proposed_mae"].append(mp["mae"]); out["proposed_rmse"].append(mp["rmse"]); out["proposed_r2"].append(mp["r2"])
        out["mean_baseline_mae"].append(mmm["mae"]); out["mean_baseline_rmse"].append(mmm["rmse"]); out["mean_baseline_r2"].append(mmm["r2"])
        out["median_baseline_mae"].append(mmd["mae"]); out["median_baseline_rmse"].append(mmd["rmse"]); out["median_baseline_r2"].append(mmd["r2"])
        abs_red_med = mmd["mae"] - mp["mae"]
        pct_red_med = safe_div(abs_red_med, mmd["mae"]) * 100 if np.isfinite(mmd["mae"]) else np.nan
        abs_red_mean = mmm["mae"] - mp["mae"]
        pct_red_mean = safe_div(abs_red_mean, mmm["mae"]) * 100 if np.isfinite(mmm["mae"]) else np.nan
        out["mae_reduction_abs_vs_median"].append(abs_red_med)
        out["mae_reduction_pct_vs_median"].append(pct_red_med)
        out["mae_reduction_abs_vs_mean"].append(abs_red_mean)
        out["mae_reduction_pct_vs_mean"].append(pct_red_mean)
        if bench and bi+1 == n_iter:
            pass
        if (bi+1) % 2000 == 0:
            print(f"  bootstrap regression {bi+1}/{n_iter} ({time.time()-t0:.1f}s)")
    cis = {k: percentile_ci(np.array(v)) for k,v in out.items()}
    return cis, {k: np.array(v) for k,v in out.items()}


def bootstrap_classification(actual_pos, pred_pos, base_pos, groups, n_boot, seed):
    a = np.asarray(actual_pos, dtype=int); p = np.asarray(pred_pos, dtype=int); b = np.asarray(base_pos, dtype=int)
    keys = ["proposed_accuracy","proposed_precision","proposed_recall","proposed_f1","proposed_balanced_accuracy","baseline_accuracy","baseline_precision","baseline_recall","baseline_f1","baseline_balanced_accuracy","accuracy_improvement","f1_improvement","balanced_accuracy_improvement"]
    out = {k: [] for k in keys}
    t0=time.time()
    for bi, idx in enumerate(cluster_bootstrap_indices(groups, n_boot, seed)):
        aa=a[idx]; pp=p[idx]; bb=b[idx]
        mp = classification_metrics(aa,pp); mb = classification_metrics(aa,bb)
        for mname in ["accuracy","precision","recall","f1","balanced_accuracy"]:
            out[f"proposed_{mname}"].append(mp[mname])
            out[f"baseline_{mname}"].append(mb[mname])
        out["accuracy_improvement"].append(mp["accuracy"] - mb["accuracy"])
        out["f1_improvement"].append((mp["f1"] if np.isfinite(mp["f1"]) else np.nan) - (mb["f1"] if np.isfinite(mb["f1"]) else np.nan))
        out["balanced_accuracy_improvement"].append((mp["balanced_accuracy"] if np.isfinite(mp["balanced_accuracy"]) else np.nan) - (mb["balanced_accuracy"] if np.isfinite(mb["balanced_accuracy"]) else np.nan))
        if (bi+1) % 2000 == 0:
            print(f"  bootstrap classification {bi+1}/{n_boot} ({time.time()-t0:.1f}s)")
    cis = {k: percentile_ci(np.array(v)) for k,v in out.items()}
    return cis


def compute_regression_analysis(pred: pd.DataFrame, baselines: dict, groups: np.ndarray, cfg: dict):
    rows = []
    details = {}
    n_perm = int(cfg["n_permutations"])
    seed = int(cfg["random_seed"])
    for i, p in enumerate(PARAMS):
        actual = pred[f"actual_{p}"].astype(float).values
        proposed = pred[f"predicted_{p}"].astype(float).values
        mean_b = np.full(len(actual), baselines[p]["mean"])
        median_b = np.full(len(actual), baselines[p]["median"])
        m_prop = regression_metrics(actual, proposed)
        m_mean = regression_metrics(actual, mean_b)
        m_med = regression_metrics(actual, median_b)
        # paired errors vs median (primary)
        b_err = np.abs(actual - median_b)
        p_err = np.abs(actual - proposed)
        diff = b_err - p_err  # positive = proposed better
        perm = cluster_signflip_permutation(diff, groups, n_perm, seed + i)
        clip_perm = clip_permutation(diff, n_perm, seed + 100 + i)
        wil = wilcoxon_test(b_err, p_err)
        tt = paired_ttest(b_err, p_err)
        # effect sizes
        mean_red = float(np.mean(diff))
        pct_red = float(safe_div(mean_red, float(np.mean(b_err))) * 100)
        sd_diff = float(np.std(diff, ddof=1))
        dz = float(mean_red / sd_diff) if sd_diff > 0 else np.nan
        details[p] = {
            "proposed": m_prop, "mean_baseline": m_mean, "median_baseline": m_med,
            "perm_primary": perm, "clip_perm_diagnostic": clip_perm,
            "wilcoxon": wil, "paired_t": tt,
            "mean_paired_ae_reduction": mean_red, "pct_mae_reduction_vs_median": pct_red,
            "cohens_dz": dz, "rank_biserial": wil.get("rank_biserial", np.nan),
            "n": len(actual),
        }
        rows.append({
            "parameter": p, "label": LABELS[p], "units": UNITS[p], "n": len(actual),
            "mean_baseline_mae": m_mean["mae"], "mean_baseline_rmse": m_mean["rmse"], "mean_baseline_r2": m_mean["r2"],
            "median_baseline_mae": m_med["mae"], "median_baseline_rmse": m_med["rmse"], "median_baseline_r2": m_med["r2"],
            "proposed_mae": m_prop["mae"], "proposed_mse": m_prop["mse"], "proposed_rmse": m_prop["rmse"], "proposed_r2": m_prop["r2"],
            "proposed_median_ae": m_prop["median_ae"], "proposed_mean_signed_error": m_prop["mean_signed_error"],
            "mae_reduction_pct_vs_median": pct_red,
            "mae_reduction_abs_vs_median": mean_red,
            "rmse_reduction_pct_vs_median": float(safe_div(m_med["rmse"]-m_prop["rmse"], m_med["rmse"]) * 100),
            "mae_reduction_pct_vs_mean": float(safe_div(m_mean["mae"]-m_prop["mae"], m_mean["mae"]) * 100),
            "rmse_reduction_pct_vs_mean": float(safe_div(m_mean["rmse"]-m_prop["rmse"], m_mean["rmse"]) * 100),
            "primary_test": perm["method"], "primary_p_raw": perm["p_value"],
            "primary_n_perm": perm["n_perm"], "primary_n_clusters": perm["n_clusters"],
            "clip_perm_p_raw": clip_perm["p_value"],
            "wilcoxon_p_raw": wil.get("p_value", np.nan), "wilcoxon_stat": wil.get("statistic", np.nan),
            "paired_t_p_raw": tt.get("p_value", np.nan), "paired_t_stat": tt.get("statistic", np.nan),
            "cohens_dz": dz, "rank_biserial": wil.get("rank_biserial", np.nan),
            "direction_favors_proposed": bool(mean_red > 0),
        })
    df = pd.DataFrame(rows)
    # Holm correction on primary regression family
    adj = holm_adjust(df["primary_p_raw"].tolist())
    df["primary_p_holm"] = adj
    df["significant_holm_0_05"] = [bool(pv < ALPHA and fav) for pv, fav in zip(adj, df["direction_favors_proposed"])]
    for p, a in zip(PARAMS, adj):
        details[p]["primary_p_holm"] = a
        details[p]["significant_holm_0_05"] = bool(a < ALPHA and details[p]["mean_paired_ae_reduction"] > 0)
    return df, details


def paired_label_swap_permutation_f1(actual_pos, base_pos, prop_pos, groups, n_perm, seed):
    rng = np.random.default_rng(seed)
    a = np.asarray(actual_pos, dtype=int)
    b = np.asarray(base_pos, dtype=int)
    p = np.asarray(prop_pos, dtype=int)
    unique, inv = np.unique(groups, return_inverse=True)
    G = len(unique)
    # precompute cluster indices
    clusters = [np.where(inv==i)[0] for i in range(G)]
    def f1_diff(bb, pp):
        mb = classification_metrics(a, bb); mp = classification_metrics(a, pp)
        f1b = mb["f1"] if np.isfinite(mb["f1"]) else np.nan
        f1p = mp["f1"] if np.isfinite(mp["f1"]) else np.nan
        return f1p - f1b
    obs = f1_diff(b,p)
    count_ge = 0; valid=0
    for _ in range(n_perm):
        bb = b.copy(); pp = p.copy()
        for idx in clusters:
            if rng.random() < 0.5:
                bb[idx], pp[idx] = p[idx].copy(), b[idx].copy()
        val = f1_diff(bb,pp)
        if np.isfinite(val) and np.isfinite(obs):
            valid += 1
            if abs(val) >= abs(obs) - 1e-15:
                count_ge += 1
    pval = finite_p(count_ge, valid) if valid>0 else np.nan
    return {"observed_f1_diff": float(obs) if np.isfinite(obs) else np.nan, "p_value": float(pval) if np.isfinite(pval) else np.nan, "n_perm": n_perm, "valid_perm": valid, "method": "cluster_paired_label_swap_permutation_f1"}


def compute_classification_analysis(pred: pd.DataFrame, baselines: dict, groups: np.ndarray, cfg: dict):
    rows = []
    details = {}
    n_perm = int(cfg["n_permutations"])
    seed = int(cfg["random_seed"])
    for i, p in enumerate(CLS_PARAMS):
        actual_pos = (pred[f"actual_{p}"].astype(float).values > 0).astype(int)
        prop_pos = (pred[f"predicted_{p}"].astype(float).values >= CLS_THRESHOLD).astype(int)
        base_pos = np.full(len(actual_pos), baselines[p]["majority_class"], dtype=int)
        m_prop = classification_metrics(actual_pos, prop_pos)
        m_base = classification_metrics(actual_pos, base_pos)
        mcn = mcnemar_exact((base_pos==actual_pos).astype(int), (prop_pos==actual_pos).astype(int))
        acc_perm = cluster_accuracy_permutation((base_pos==actual_pos).astype(int), (prop_pos==actual_pos).astype(int), groups, n_perm, seed + 200 + i)
        f1_perm = paired_label_swap_permutation_f1(actual_pos, base_pos, prop_pos, groups, min(n_perm, 2000), seed + 300 + i)  # F1 swap is more expensive; 2000 ok
        details[p] = {
            "proposed": m_prop, "baseline": m_base, "mcnemar_exact": mcn,
            "accuracy_cluster_permutation": acc_perm, "f1_cluster_permutation": f1_perm,
            "n": len(actual_pos),
        }
        acc_imp_pp = (m_prop["accuracy"] - m_base["accuracy"]) * 100
        f1_diff = (m_prop["f1"] if np.isfinite(m_prop["f1"]) else np.nan) - (m_base["f1"] if np.isfinite(m_base["f1"]) else np.nan)
        bal_diff = (m_prop["balanced_accuracy"] if np.isfinite(m_prop["balanced_accuracy"]) else np.nan) - (m_base["balanced_accuracy"] if np.isfinite(m_base["balanced_accuracy"]) else np.nan)
        rows.append({
            "parameter": p, "label": LABELS[p], "n": len(actual_pos),
            "baseline_accuracy": m_base["accuracy"], "baseline_precision": m_base["precision"], "baseline_recall": m_base["recall"], "baseline_f1": m_base["f1"], "baseline_balanced_accuracy": m_base["balanced_accuracy"],
            "proposed_accuracy": m_prop["accuracy"], "proposed_precision": m_prop["precision"], "proposed_recall": m_prop["recall"], "proposed_f1": m_prop["f1"], "proposed_balanced_accuracy": m_prop["balanced_accuracy"],
            "accuracy_improvement_pp": acc_imp_pp,
            "f1_difference": f1_diff,
            "balanced_accuracy_difference": bal_diff,
            "mcnemar_p_raw": mcn["p_value"], "mcnemar_b_only": mcn["b_only"], "mcnemar_p_only": mcn["p_only"], "mcnemar_discordant": mcn["discordant"],
            "accuracy_perm_p_raw": acc_perm["p_value"], "accuracy_perm_n_perm": acc_perm["n_perm"], "accuracy_perm_n_clusters": acc_perm["n_clusters"],
            "f1_perm_p_raw": f1_perm["p_value"], "f1_perm_n_perm": f1_perm["n_perm"],
            "direction_favors_proposed": bool(acc_perm["observed_mean_diff"] > 0),
        })
    df = pd.DataFrame(rows)
    adj = holm_adjust(df["accuracy_perm_p_raw"].tolist())
    df["accuracy_perm_p_holm"] = adj
    df["significant_holm_0_05"] = [bool(pv < ALPHA and fav) for pv, fav in zip(adj, df["direction_favors_proposed"])]
    for p, a in zip(CLS_PARAMS, adj):
        details[p]["accuracy_perm_p_holm"] = a
        details[p]["significant_holm_0_05"] = bool(a < ALPHA and details[p]["accuracy_cluster_permutation"]["observed_mean_diff"] > 0)
    return df, details


def compute_dataset_wise(pred: pd.DataFrame, baselines: dict, groups: np.ndarray, cfg: dict):
    rows = []
    for ds in ["UCLASS", "LibriStutter", "SEP-28k", "Combined"]:
        sub = pred[pred["dataset"]==ds].copy() if ds != "Combined" else pred.copy()
        sub_groups = sub["recording_id"].astype(str).values
        sp_valid = sub["speaker_id"].notna() & (sub["speaker_id"].astype(str).str.strip()!="") & (sub["speaker_id"].astype(str).str.lower()!="nan")
        sp_unique = int(sub.loc[sp_valid,"speaker_id"].nunique())
        rec_unique = int(sub["recording_id"].nunique())
        for p in PARAMS:
            actual = sub[f"actual_{p}"].astype(float).values
            proposed = sub[f"predicted_{p}"].astype(float).values
            median_b = np.full(len(actual), baselines[p]["median"])
            m_prop = regression_metrics(actual, proposed)
            m_med = regression_metrics(actual, median_b)
            mae_red_pct = float(safe_div(m_med["mae"]-m_prop["mae"], m_med["mae"])*100)
            rmse_red_pct = float(safe_div(m_med["rmse"]-m_prop["rmse"], m_med["rmse"])*100)
            rows.append({
                "dataset": ds, "parameter": p, "label": LABELS[p], "n": len(sub),
                "speaker_groups": sp_unique, "recording_groups": rec_unique,
                "median_baseline_mae": m_med["mae"], "median_baseline_rmse": m_med["rmse"], "median_baseline_r2": m_med["r2"],
                "proposed_mae": m_prop["mae"], "proposed_rmse": m_prop["rmse"], "proposed_r2": m_prop["r2"],
                "mae_reduction_pct": mae_red_pct, "rmse_reduction_pct": rmse_red_pct,
                "analysis_type": "regression",
            })
        for p in CLS_PARAMS:
            actual_pos = (sub[f"actual_{p}"].astype(float).values > 0).astype(int)
            prop_pos = (sub[f"predicted_{p}"].astype(float).values >= CLS_THRESHOLD).astype(int)
            base_pos = np.full(len(actual_pos), baselines[p]["majority_class"], dtype=int)
            m_prop = classification_metrics(actual_pos, prop_pos)
            m_base = classification_metrics(actual_pos, base_pos)
            rows.append({
                "dataset": ds, "parameter": p, "label": LABELS[p], "n": len(sub),
                "speaker_groups": sp_unique, "recording_groups": rec_unique,
                "baseline_accuracy": m_base["accuracy"], "baseline_f1": m_base["f1"], "baseline_balanced_accuracy": m_base["balanced_accuracy"],
                "proposed_accuracy": m_prop["accuracy"], "proposed_f1": m_prop["f1"], "proposed_balanced_accuracy": m_prop["balanced_accuracy"],
                "accuracy_improvement_pp": (m_prop["accuracy"]-m_base["accuracy"])*100,
                "f1_difference": (m_prop["f1"] if np.isfinite(m_prop["f1"]) else np.nan) - (m_base["f1"] if np.isfinite(m_base["f1"]) else np.nan),
                "analysis_type": "classification",
            })
    return pd.DataFrame(rows)


def compute_correlations(pred: pd.DataFrame):
    rows = []
    for p in PARAMS:
        a = pred[f"actual_{p}"].astype(float).values
        pr = pred[f"predicted_{p}"].astype(float).values
        mask = np.isfinite(a) & np.isfinite(pr)
        a=a[mask]; pr=pr[mask]
        err = pr-a; ae = np.abs(err)
        pearson = stats.pearsonr(a,pr) if len(a)>2 else (np.nan,np.nan)
        spearman = stats.spearmanr(a,pr) if len(a)>2 else (np.nan,np.nan)
        rows.append({
            "parameter": p, "label": LABELS[p], "n": int(len(a)),
            "pearson_r": float(pearson[0]), "pearson_p": float(pearson[1]),
            "spearman_r": float(spearman[0]), "spearman_p": float(spearman[1]),
            "mean_residual": float(np.mean(err)), "std_residual": float(np.std(err, ddof=1)),
            "median_ae": float(np.median(ae)),
            "p10_ae": float(np.percentile(ae,10)), "p25_ae": float(np.percentile(ae,25)),
            "p75_ae": float(np.percentile(ae,75)), "p90_ae": float(np.percentile(ae,90)),
            "p95_ae": float(np.percentile(ae,95)),
            "overprediction_pct": float((err>0).mean()*100),
            "underprediction_pct": float((err<0).mean()*100),
            "exact_pct": float((err==0).mean()*100),
        })
    return pd.DataFrame(rows)


def run_analysis(cfg_path: Path):
    t_start = time.time()
    cfg = load_config(cfg_path)
    out = Path(cfg["output_dir"])
    ensure_dirs(out)
    data = load_data(cfg)
    print("Verifying data...")
    verification = verify_data(data)
    save_json(verification, out / "results" / "verification_report.json")
    if verification["errors"]:
        print("VERIFICATION ERRORS:")
        for e in verification["errors"]:
            print(" -", e)
        # continue only if core data is usable; sample alignment errors are fatal
        fatal = [e for e in verification["errors"] if "rows" in e.lower() or "ids" in e.lower() or "overlap" in e.lower() or "covers" in e.lower()]
        if fatal:
            raise RuntimeError("Fatal verification errors: " + "; ".join(fatal))
    else:
        print("Verification passed.")

    pred = data["pred"].copy()
    meta = data["meta"].copy()
    train_idx = verification["train_idx"]
    val_idx = verification["val_idx"]
    groups = pred["recording_id"].astype(str).values
    n_perm = int(cfg.get("n_permutations", 10000))
    n_boot = int(cfg.get("n_bootstrap", 10000))
    seed = int(cfg.get("random_seed", 42))

    print("Computing baselines from training partition only...")
    baselines = build_baselines(meta, train_idx, len(pred))
    save_json(baselines, out / "results" / "baseline_values.json")

    # baseline predictions table
    bp = baseline_predictions(baselines, len(pred))
    bp.insert(0, "sample_id", pred["sample_id"].values)
    bp.insert(1, "dataset", pred["dataset"].values)
    save_csv(bp, out / "results" / "baseline_predictions.csv")

    # baseline regression metrics
    breg_rows = []
    for p in PARAMS:
        actual = pred[f"actual_{p}"].astype(float).values
        for bname, bpred in [("mean", np.full(len(actual), baselines[p]["mean"])), ("median", np.full(len(actual), baselines[p]["median"]))]:
            m = regression_metrics(actual, bpred)
            breg_rows.append({"parameter": p, "label": LABELS[p], "baseline": bname, **m})
    save_csv(pd.DataFrame(breg_rows), out / "results" / "baseline_regression_metrics.csv")

    # baseline classification metrics
    bcls_rows = []
    for p in CLS_PARAMS:
        actual_pos = (pred[f"actual_{p}"].astype(float).values > 0).astype(int)
        base_pos = np.full(len(actual_pos), baselines[p]["majority_class"], dtype=int)
        m = classification_metrics(actual_pos, base_pos)
        bcls_rows.append({"parameter": p, "label": LABELS[p], "baseline": "majority_class", "majority_class": baselines[p]["majority_class"], "train_pos": baselines[p]["train_pos"], "train_neg": baselines[p]["train_neg"], **m})
    save_csv(pd.DataFrame(bcls_rows), out / "results" / "baseline_classification_metrics.csv")

    print("Running regression analysis...")
    reg_df, reg_details = compute_regression_analysis(pred, baselines, groups, cfg)
    print("Running classification analysis...")
    cls_df, cls_details = compute_classification_analysis(pred, baselines, groups, cfg)

    # Benchmark bootstraps
    bench_n = int(cfg.get("benchmark_resamples", 200))
    print(f"Benchmarking bootstrap/permutation with {bench_n} resamples...")
    t_bench = time.time()
    _ = cluster_signflip_permutation(np.random.default_rng(0).normal(size=100), np.repeat(np.arange(20),5), bench_n, 0)
    _ = list(cluster_bootstrap_indices(np.repeat(np.arange(20),5), bench_n, 0))
    print(f"Benchmark small resample check: {time.time()-t_bench:.2f}s")

    # Bootstrap CIs
    print(f"Computing bootstrap CIs ({n_boot} replicates)...")
    reg_ci_rows = []
    cls_ci_rows = []
    for i, p in enumerate(PARAMS):
        print(f" Bootstrap regression: {p}")
        actual = pred[f"actual_{p}"].astype(float).values
        proposed = pred[f"predicted_{p}"].astype(float).values
        mean_b = np.full(len(actual), baselines[p]["mean"])
        median_b = np.full(len(actual), baselines[p]["median"])
        cis, _ = bootstrap_regression(actual, proposed, mean_b, median_b, groups, n_boot, seed + 1000 + i)
        row = {"parameter": p, "label": LABELS[p], "n": len(actual)}
        for k,(lo,hi) in cis.items():
            row[f"{k}_ci_low"] = lo; row[f"{k}_ci_high"] = hi
        reg_ci_rows.append(row)
    reg_ci_df = pd.DataFrame(reg_ci_rows)

    for i, p in enumerate(CLS_PARAMS):
        print(f" Bootstrap classification: {p}")
        actual_pos = (pred[f"actual_{p}"].astype(float).values > 0).astype(int)
        prop_pos = (pred[f"predicted_{p}"].astype(float).values >= CLS_THRESHOLD).astype(int)
        base_pos = np.full(len(actual_pos), baselines[p]["majority_class"], dtype=int)
        cis = bootstrap_classification(actual_pos, prop_pos, base_pos, groups, n_boot, seed + 2000 + i)
        row = {"parameter": p, "label": LABELS[p], "n": len(actual_pos)}
        for k,(lo,hi) in cis.items():
            row[f"{k}_ci_low"] = lo; row[f"{k}_ci_high"] = hi
        cls_ci_rows.append(row)
    cls_ci_df = pd.DataFrame(cls_ci_rows)

    # Confidence intervals combined
    ci_rows = []
    for _, r in reg_ci_df.iterrows():
        ci_rows.append({
            "analysis":"regression","parameter":r["parameter"],"label":r["label"],"n":r["n"],
            "proposed_mae": reg_df.loc[reg_df.parameter==r["parameter"],"proposed_mae"].iloc[0],
            "proposed_mae_ci_low": r["proposed_mae_ci_low"], "proposed_mae_ci_high": r["proposed_mae_ci_high"],
            "proposed_rmse_ci_low": r["proposed_rmse_ci_low"], "proposed_rmse_ci_high": r["proposed_rmse_ci_high"],
            "proposed_r2_ci_low": r["proposed_r2_ci_low"], "proposed_r2_ci_high": r["proposed_r2_ci_high"],
            "median_baseline_mae_ci_low": r["median_baseline_mae_ci_low"], "median_baseline_mae_ci_high": r["median_baseline_mae_ci_high"],
            "mean_baseline_mae_ci_low": r["mean_baseline_mae_ci_low"], "mean_baseline_mae_ci_high": r["mean_baseline_mae_ci_high"],
            "mae_reduction_abs_vs_median_ci_low": r["mae_reduction_abs_vs_median_ci_low"], "mae_reduction_abs_vs_median_ci_high": r["mae_reduction_abs_vs_median_ci_high"],
            "mae_reduction_pct_vs_median_ci_low": r["mae_reduction_pct_vs_median_ci_low"], "mae_reduction_pct_vs_median_ci_high": r["mae_reduction_pct_vs_median_ci_high"],
        })
    for _, r in cls_ci_df.iterrows():
        ci_rows.append({
            "analysis":"classification","parameter":r["parameter"],"label":r["label"],"n":r["n"],
            "proposed_accuracy_ci_low": r["proposed_accuracy_ci_low"], "proposed_accuracy_ci_high": r["proposed_accuracy_ci_high"],
            "proposed_precision_ci_low": r["proposed_precision_ci_low"], "proposed_precision_ci_high": r["proposed_precision_ci_high"],
            "proposed_recall_ci_low": r["proposed_recall_ci_low"], "proposed_recall_ci_high": r["proposed_recall_ci_high"],
            "proposed_f1_ci_low": r["proposed_f1_ci_low"], "proposed_f1_ci_high": r["proposed_f1_ci_high"],
            "proposed_balanced_accuracy_ci_low": r["proposed_balanced_accuracy_ci_low"], "proposed_balanced_accuracy_ci_high": r["proposed_balanced_accuracy_ci_high"],
            "accuracy_improvement_ci_low": r["accuracy_improvement_ci_low"], "accuracy_improvement_ci_high": r["accuracy_improvement_ci_high"],
            "f1_improvement_ci_low": r["f1_improvement_ci_low"], "f1_improvement_ci_high": r["f1_improvement_ci_high"],
        })
    ci_df = pd.DataFrame(ci_rows)
    save_csv(ci_df, out / "results" / "confidence_intervals.csv")
    save_csv(reg_ci_df, out / "results" / "regression_confidence_intervals.csv")
    save_csv(cls_ci_df, out / "results" / "classification_confidence_intervals.csv")


    # Effect sizes
    es_rows = []
    for p in PARAMS:
        d = reg_details[p]
        es_rows.append({
            "parameter": p, "label": LABELS[p], "n": d["n"],
            "mean_paired_ae_reduction": d["mean_paired_ae_reduction"],
            "pct_mae_reduction_vs_median": d["pct_mae_reduction_vs_median"],
            "cohens_dz": d["cohens_dz"],
            "rank_biserial_wilcoxon": d["rank_biserial"],
            "direction": "proposed_better" if d["mean_paired_ae_reduction"]>0 else ("baseline_better" if d["mean_paired_ae_reduction"]<0 else "equal"),
        })
    es_df = pd.DataFrame(es_rows)
    save_csv(es_df, out / "results" / "effect_sizes.csv")

    # Regression significance table
    reg_sig = reg_df[["parameter","label","units","n","median_baseline_mae","proposed_mae","mae_reduction_pct_vs_median","primary_test","primary_p_raw","primary_p_holm","significant_holm_0_05","wilcoxon_p_raw","paired_t_p_raw","cohens_dz","rank_biserial","direction_favors_proposed"]].copy()
    save_csv(reg_sig, out / "results" / "regression_significance.csv")

    # Classification significance table
    cls_sig = cls_df[["parameter","label","n","baseline_accuracy","proposed_accuracy","accuracy_improvement_pp","baseline_f1","proposed_f1","f1_difference","mcnemar_p_raw","accuracy_perm_p_raw","accuracy_perm_p_holm","significant_holm_0_05","f1_perm_p_raw","direction_favors_proposed"]].copy()
    save_csv(cls_sig, out / "results" / "classification_significance.csv")

    # Regression comparison table
    reg_cmp = reg_df.copy()
    save_csv(reg_cmp, out / "results" / "regression_comparison.csv")
    cls_cmp = cls_df.copy()
    save_csv(cls_cmp, out / "results" / "classification_comparison.csv")

    # Dataset-wise
    print("Computing dataset-wise analysis...")
    dsw_df = compute_dataset_wise(pred, baselines, groups, cfg)
    save_csv(dsw_df, out / "results" / "dataset_wise_comparison.csv")

    # Correlations / residuals
    print("Computing correlations and residuals...")
    corr_df = compute_correlations(pred)
    save_csv(corr_df, out / "results" / "correlation_metrics.csv")

    # Paired error differences
    ped_rows = []
    for p in PARAMS:
        actual = pred[f"actual_{p}"].astype(float).values
        proposed = pred[f"predicted_{p}"].astype(float).values
        median_b = np.full(len(actual), baselines[p]["median"])
        mean_b = np.full(len(actual), baselines[p]["mean"])
        b_err_med = np.abs(actual-median_b)
        p_err = np.abs(actual-proposed)
        b_err_mean = np.abs(actual-mean_b)
        for i in range(len(actual)):
            ped_rows.append({
                "sample_id": int(pred["sample_id"].iloc[i]), "dataset": pred["dataset"].iloc[i],
                "recording_id": pred["recording_id"].iloc[i], "parameter": p,
                "actual": float(actual[i]), "proposed_pred": float(proposed[i]),
                "median_baseline_pred": float(median_b[i]), "mean_baseline_pred": float(mean_b[i]),
                "proposed_abs_error": float(p_err[i]), "median_baseline_abs_error": float(b_err_med[i]),
                "mean_baseline_abs_error": float(b_err_mean[i]),
                "error_diff_vs_median": float(b_err_med[i]-p_err[i]),
                "error_diff_vs_mean": float(b_err_mean[i]-p_err[i]),
            })
    ped_df = pd.DataFrame(ped_rows)
    save_csv(ped_df, out / "results" / "paired_error_differences.csv")

    print("Generating figures...")
    fig_files = generate_figures(out, pred, baselines, reg_df, cls_df, reg_ci_df, cls_ci_df, dsw_df)
    print(f"Generated {len(fig_files)} figure files.")

    print("Generating reports...")
    summary, table_a, table_b, table_c, table_d = generate_reports(out, cfg, verification, baselines, reg_df, cls_df, reg_ci_df, cls_ci_df, es_df, dsw_df, corr_df, data, time.time()-t_start, fig_files)
    elapsed = time.time() - t_start
    summary["elapsed_seconds"] = elapsed
    save_json(summary, out / "results" / "statistical_summary.json")
    prov_path = out / "results" / "analysis_provenance.json"
    if prov_path.exists():
        prov_obj = json.load(open(prov_path, "r", encoding="utf-8"))
        prov_obj["config_path"] = str(cfg_path)
        save_json(prov_obj, prov_path)

    # README
    readme = f"""# SpeechAI Statistical Analysis

## Purpose
CPU-only statistical significance testing and baseline comparison for the existing SpeechAI validation predictions. No retraining, no Wav2Vec2 inference, no dataset download.

## Run
From `E:\\Speech_ML`:

```powershell
C:\\Users\\omkin\\AppData\\Local\\Programs\\Python\\Python312\\python.exe -m model_evaluation.statistical_analysis.run_statistical_analysis
```

Or:

```powershell
C:\\Users\\omkin\\AppData\\Local\\Programs\\Python\\Python312\\python.exe E:\\Speech_ML\\model_evaluation\\statistical_analysis\\run_statistical_analysis.py --config E:\\Speech_ML\\model_evaluation\\statistical_analysis\\config.json
```

## Inputs (read-only)
- `dataset/metadata.csv`
- `checkpoints/scaler.json`
- `model_evaluation/results/predictions.csv`
- `model_evaluation/results/validation_split_manifest.csv`
- existing evaluation metrics/provenance files

## Outputs
- `results/*.csv`, `results/*.json`
- `figures/*.png`, `figures/*.pdf`
- `reports/*.md`

## Notes
- Primary regression test: cluster sign-flip permutation vs median baseline (Holm-adjusted).
- Primary classification test: cluster sign-flip permutation on accuracy difference (Holm-adjusted).
- Bootstrap CIs: 10,000 cluster bootstrap replicates.
- Results are validation-set proxy-target evidence, not independent test-set or clinical validation.
"""
    (out/"README.md").write_text(readme, encoding="utf-8")

    print("\n=== COMPLETE ===")
    print(f"Elapsed: {elapsed:.1f}s")
    print(f"Outputs: {out}")
    return {
        "summary": summary, "table_a": table_a, "table_b": table_b, "table_c": table_c, "table_d": table_d,
        "reg_df": reg_df, "cls_df": cls_df, "reg_ci_df": reg_ci_df, "cls_ci_df": cls_ci_df, "es_df": es_df,
        "verification": verification, "fig_files": fig_files, "elapsed": elapsed, "out": out,
    }


def generate_figures(out: Path, pred: pd.DataFrame, baselines: dict, reg_df: pd.DataFrame, cls_df: pd.DataFrame, reg_ci_df: pd.DataFrame, cls_ci_df: pd.DataFrame, dsw_df: pd.DataFrame):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figdir = out / "figures"
    figdir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
        "font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10, "legend.fontsize": 9,
        "xtick.labelsize": 9, "ytick.labelsize": 9,
    })
    colors = {"mean":"#9aa5b1","median":"#4c78a8","proposed":"#1b9e77","baseline":"#e45756"}
    labels = [LABELS[p] for p in PARAMS]

    # Figure 1: Regression baseline comparison (MAE and RMSE separate panels)
    fig, axes = plt.subplots(2, 1, figsize=(10, 8), constrained_layout=True)
    x = np.arange(len(PARAMS)); w=0.25
    for ax, metric, title in [(axes[0],"mae","Mean Absolute Error (MAE)"), (axes[1],"rmse","Root Mean Squared Error (RMSE)")]:
        ax.bar(x-w, reg_df[f"mean_baseline_{metric}"], width=w, label="Mean baseline", color=colors["mean"])
        ax.bar(x, reg_df[f"median_baseline_{metric}"], width=w, label="Median baseline", color=colors["median"])
        ax.bar(x+w, reg_df[f"proposed_{metric}"], width=w, label="Proposed model", color=colors["proposed"])
        ax.set_xticks(x); ax.set_xticklabels(labels, rotation=20, ha="right")
        ax.set_title(title); ax.set_ylabel(metric.upper())
        ax.grid(axis="y", alpha=0.3)
    axes[0].legend(ncol=3, loc="upper right")
    fig.suptitle("Figure 1. Regression Baseline Comparison Across Speech Parameters", fontsize=12)
    fig.savefig(figdir/"figure_1_regression_baseline_comparison.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_1_regression_baseline_comparison.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 2: Percentage MAE improvement vs median baseline
    fig, ax = plt.subplots(figsize=(8, 4.5))
    vals = reg_df["mae_reduction_pct_vs_median"].values
    y = np.arange(len(PARAMS))
    bar_colors = ["#1b9e77" if v>=0 else "#d73027" for v in vals]
    ax.barh(y, vals, color=bar_colors)
    ax.axvline(0, color="black", linewidth=1)
    ax.set_yticks(y); ax.set_yticklabels(labels)
    ax.set_xlabel("MAE reduction vs median baseline (%)")
    ax.set_title("Figure 2. Percentage MAE Improvement vs Median Baseline")
    for i,v in enumerate(vals): ax.text(v + (1 if v>=0 else -1), i, f"{v:.1f}%", va="center", ha="left" if v>=0 else "right", fontsize=8)
    ax.grid(axis="x", alpha=0.3)
    fig.savefig(figdir/"figure_2_mae_improvement.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_2_mae_improvement.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 3: Forest plot - MAE reduction % with 95% CI and adjusted p-values
    fig, ax = plt.subplots(figsize=(9, 5))
    y = np.arange(len(PARAMS))[::-1]
    est=[]; lo=[]; hi=[]; ptxt=[]
    for p in PARAMS:
        r = reg_df[reg_df.parameter==p].iloc[0]
        c = reg_ci_df[reg_ci_df.parameter==p].iloc[0]
        est.append(r["mae_reduction_pct_vs_median"]); lo.append(c["mae_reduction_pct_vs_median_ci_low"]); hi.append(c["mae_reduction_pct_vs_median_ci_high"])
        ptxt.append(f"p_adj={r['primary_p_holm']:.3g}")
    ax.errorbar(est, y, xerr=[np.array(est)-np.array(lo), np.array(hi)-np.array(est)], fmt='o', color='#1b9e77', ecolor='#4c78a8', capsize=4)
    ax.axvline(0, color='black', linewidth=1)
    ax.set_yticks(y); ax.set_yticklabels([LABELS[p] for p in PARAMS][::-1])
    ax.set_xlabel("MAE reduction vs median baseline (%) with 95% CI")
    ax.set_title("Figure 3. Regression Effect Sizes and 95% Confidence Intervals")
    for i,(e,pt) in enumerate(zip(est,ptxt)):
        ax.text(max(hi)+1, y[i], pt, va='center', fontsize=8)
    ax.grid(axis='x', alpha=0.3)
    fig.savefig(figdir/"figure_3_forest_plot.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_3_forest_plot.pdf", bbox_inches="tight")
    plt.close(fig)


    # Figure 4: Classification baseline comparison
    fig, axes = plt.subplots(1, 5, figsize=(16, 4.5), constrained_layout=True)
    cls_labels = [LABELS[p] for p in CLS_PARAMS]
    x = np.arange(len(CLS_PARAMS)); w=0.35
    metrics = [("accuracy","Accuracy"),("precision","Precision"),("recall","Recall"),("f1","F1-score"),("balanced_accuracy","Balanced accuracy")]
    for ax,(m,title) in zip(axes, metrics):
        bvals = cls_df[f"baseline_{m}"].values.astype(float)
        pvals = cls_df[f"proposed_{m}"].values.astype(float)
        ax.bar(x-w/2, np.nan_to_num(bvals,nan=0.0), width=w, label="Majority baseline", color=colors["baseline"])
        ax.bar(x+w/2, np.nan_to_num(pvals,nan=0.0), width=w, label="Proposed model", color=colors["proposed"])
        for i,(bv,pv) in enumerate(zip(bvals,pvals)):
            if np.isnan(bv): ax.text(i-w/2, 0.02, "N/A", ha='center', va='bottom', fontsize=7, rotation=90)
        ax.set_xticks(x); ax.set_xticklabels(cls_labels, rotation=25, ha='right')
        ax.set_ylim(0,1.05); ax.set_title(title); ax.grid(axis='y', alpha=0.3)
    axes[0].legend(loc='upper left', fontsize=8)
    fig.suptitle("Figure 4. Classification Baseline Comparison", fontsize=12)
    fig.savefig(figdir/"figure_4_classification_baseline_comparison.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_4_classification_baseline_comparison.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 5: Classification metrics with CIs
    fig, axes = plt.subplots(1, 4, figsize=(14, 4.5), constrained_layout=True)
    for ax,(m,title) in zip(axes, [("accuracy","Accuracy"),("precision","Precision"),("recall","Recall"),("f1","F1-score")]):
        for i,p in enumerate(CLS_PARAMS):
            r = cls_df[cls_df.parameter==p].iloc[0]
            c = cls_ci_df[cls_ci_df.parameter==p].iloc[0]
            val = r[f"proposed_{m}"]; lo=c[f"proposed_{m}_ci_low"]; hi=c[f"proposed_{m}_ci_high"]
            if np.isfinite(val):
                ax.errorbar(i, val, yerr=[[val-lo],[hi-val]], fmt='o', color='#1b9e77', capsize=4)
            else:
                ax.text(i, 0.5, "N/A", ha='center')
        ax.set_xticks(range(len(CLS_PARAMS))); ax.set_xticklabels(cls_labels, rotation=25, ha='right')
        ax.set_ylim(0,1.05); ax.set_title(title); ax.grid(axis='y', alpha=0.3)
    fig.suptitle("Figure 5. Classification Metrics with 95% Confidence Intervals", fontsize=12)
    fig.savefig(figdir/"figure_5_classification_confidence_intervals.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_5_classification_confidence_intervals.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 6: Regression metrics with CIs (separate panels)
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), constrained_layout=True)
    for ax,(m,title) in zip(axes, [("mae","MAE"),("rmse","RMSE"),("r2","R?")]):
        for i,p in enumerate(PARAMS):
            r = reg_df[reg_df.parameter==p].iloc[0]
            c = reg_ci_df[reg_ci_df.parameter==p].iloc[0]
            val = r[f"proposed_{m}"]; lo=c[f"proposed_{m}_ci_low"]; hi=c[f"proposed_{m}_ci_high"]
            ax.errorbar(i, val, yerr=[[val-lo],[hi-val]], fmt='o', color='#4c78a8', capsize=4)
        ax.set_xticks(range(len(PARAMS))); ax.set_xticklabels(labels, rotation=25, ha='right')
        ax.set_title(f"Proposed {title} (95% CI)"); ax.grid(axis='y', alpha=0.3)
    fig.suptitle("Figure 6. Regression Metrics with 95% Confidence Intervals", fontsize=12)
    fig.savefig(figdir/"figure_6_regression_confidence_intervals.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_6_regression_confidence_intervals.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 7: Dataset-wise performance comparison
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), constrained_layout=True)
    ds_order = ["UCLASS","LibriStutter","SEP-28k"]
    # regression MAE reduction % avg? Or show MAE per dataset for a key metric; better show proposed vs median baseline MAE averaged is bad (different units). Instead show MAE reduction % by param grouped by dataset.
    ax = axes[0]
    x = np.arange(len(ds_order)); width=0.12
    for j,p in enumerate(PARAMS):
        vals = []
        for ds in ds_order:
            row = dsw_df[(dsw_df.dataset==ds)&(dsw_df.parameter==p)&(dsw_df.analysis_type=="regression")]
            vals.append(float(row["mae_reduction_pct"].iloc[0]) if len(row) else np.nan)
        ax.bar(x + (j-2.5)*width, vals, width=width, label=LABELS[p])
    ax.axhline(0,color='black',linewidth=1)
    ax.set_xticks(x); ax.set_xticklabels(ds_order)
    ax.set_ylabel("MAE reduction vs median baseline (%)")
    ax.set_title("Dataset-wise regression improvement")
    ax.legend(fontsize=7, ncol=2); ax.grid(axis='y', alpha=0.3)
    ax2 = axes[1]
    x = np.arange(len(ds_order)); width=0.25
    for j,p in enumerate(CLS_PARAMS):
        vals=[]
        for ds in ds_order:
            row = dsw_df[(dsw_df.dataset==ds)&(dsw_df.parameter==p)&(dsw_df.analysis_type=="classification")]
            vals.append(float(row["proposed_f1"].iloc[0]) if len(row) else np.nan)
        ax2.bar(x + (j-1)*width, vals, width=width, label=LABELS[p])
    ax2.set_xticks(x); ax2.set_xticklabels(ds_order); ax2.set_ylim(0,1.05)
    ax2.set_ylabel("Proposed F1-score"); ax2.set_title("Dataset-wise classification F1")
    ax2.legend(fontsize=8); ax2.grid(axis='y', alpha=0.3)
    fig.suptitle("Figure 7. Dataset-Wise Performance", fontsize=12)
    fig.savefig(figdir/"figure_7_dataset_wise_performance.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_7_dataset_wise_performance.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 8: Paired error difference distributions
    fig, axes = plt.subplots(2, 3, figsize=(14, 7), constrained_layout=True)
    axes = axes.flatten()
    for ax, p in zip(axes, PARAMS):
        actual = pred[f"actual_{p}"].astype(float).values
        proposed = pred[f"predicted_{p}"].astype(float).values
        median_b = np.full(len(actual), baselines[p]["median"])
        diff = np.abs(actual-median_b) - np.abs(actual-proposed)
        ax.hist(diff, bins=60, color="#4c78a8", alpha=0.8, edgecolor='none')
        ax.axvline(0, color='black', linewidth=1)
        ax.axvline(np.mean(diff), color='#d73027', linestyle='--', linewidth=1, label=f"mean={np.mean(diff):.3g}")
        ax.set_title(LABELS[p])
        ax.set_xlabel("AE(median)-AE(proposed)")
        ax.legend(fontsize=7)
    for ax in axes[len(PARAMS):]: ax.axis('off')
    fig.suptitle("Figure 8. Paired Absolute-Error Difference Distributions (positive = proposed better)", fontsize=12)
    fig.savefig(figdir/"figure_8_paired_error_differences.png", dpi=600, bbox_inches="tight")
    fig.savefig(figdir/"figure_8_paired_error_differences.pdf", bbox_inches="tight")
    plt.close(fig)
    return sorted([p.name for p in figdir.glob("*")])


def md_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"]*len(headers)) + " |"]
    for r in rows:
        lines.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(lines)


def generate_reports(out: Path, cfg: dict, verification: dict, baselines: dict, reg_df, cls_df, reg_ci_df, cls_ci_df, es_df, dsw_df, corr_df, data, elapsed_s, fig_files):
    rep = out / "reports"; rep.mkdir(parents=True, exist_ok=True)
    pred = data["pred"]
    n = len(pred)
    n_rec = verification.get("recording_unique")
    n_sp = verification.get("speaker_unique")
    sp_cov = verification.get("speaker_by_dataset", {})
    prov = data.get("prov", {})

    # Table A rows
    table_a = []
    for _, r in reg_df.iterrows():
        table_a.append([LABELS[r.parameter], f"{r.median_baseline_mae:.4f}", f"{r.proposed_mae:.4f}", f"{r.mae_reduction_pct_vs_median:.2f}%", fmt_p(r.primary_p_raw), fmt_p(r.primary_p_holm), "Yes" if r.significant_holm_0_05 else "No"])
    # Table B
    table_b = []
    for _, r in reg_df.iterrows():
        ci = reg_ci_df[reg_ci_df.parameter==r.parameter].iloc[0]
        table_b.append([LABELS[r.parameter], f"{r.proposed_mae:.4f}", fmt_ci(ci.proposed_mae_ci_low, ci.proposed_mae_ci_high), f"{r.mae_reduction_abs_vs_median:.4f}", fmt_ci(ci.mae_reduction_abs_vs_median_ci_low, ci.mae_reduction_abs_vs_median_ci_high), f"dz={r.cohens_dz:.3f}, r_rb={r.rank_biserial:.3f}" if np.isfinite(r.rank_biserial) else f"dz={r.cohens_dz:.3f}"])
    # Table C
    table_c = []
    for _, r in cls_df.iterrows():
        table_c.append([LABELS[r.parameter], f"{r.baseline_accuracy*100:.2f}%", f"{r.proposed_accuracy*100:.2f}%", f"{r.accuracy_improvement_pp:.2f} pp", fmt_p(r.accuracy_perm_p_holm), "Yes" if r.significant_holm_0_05 else "No"])
    # Table D
    table_d = []
    for _, r in cls_df.iterrows():
        ci = cls_ci_df[cls_ci_df.parameter==r.parameter].iloc[0]
        table_d.append([LABELS[r.parameter], fmt_ci(ci.proposed_accuracy_ci_low, ci.proposed_accuracy_ci_high), fmt_ci(ci.proposed_precision_ci_low, ci.proposed_precision_ci_high), fmt_ci(ci.proposed_recall_ci_low, ci.proposed_recall_ci_high), fmt_ci(ci.proposed_f1_ci_low, ci.proposed_f1_ci_high)])

    sig_reg = reg_df[reg_df.significant_holm_0_05]
    nonsig_reg = reg_df[~reg_df.significant_holm_0_05]

    methodology = f"""# Statistical Methodology

## Objective
Assess whether the proposed SpeechAI Wav2Vec2-based multi-output regression model performs better than simple training-set baselines on the original reconstructed validation set, with uncertainty quantification and multiple-comparison control.

## Data and Split
- Source metadata: `{cfg['dataset_metadata']}`
- Predictions: `{cfg['evaluation_dir']}/results/predictions.csv`
- Validation manifest: `{cfg['evaluation_dir']}/results/validation_split_manifest.csv`
- Total metadata samples: {verification['checks'][0]['detail'] if verification['checks'] else 'N/A'} (metadata rows={len(data['meta'])})
- Training samples: {len(verification['train_idx'])}
- Validation samples: {len(verification['val_idx'])}
- Evaluated samples: {n}
- Excluded samples: 0
- Split reconstruction: original algorithm/order, seed 42, 80/20; corroborative checks passed (not cryptographic proof).
- Sample alignment: predictions and validation manifest sample IDs identical; actual values match manifest and metadata index mapping on verified samples.

## Grouping / Dependence
- Recording IDs valid: {verification.get('recording_valid')} / {n}; unique recording groups: {n_rec}
- Speaker IDs valid: {verification.get('speaker_valid')} / {n}; unique speaker groups: {n_sp}
- Speaker coverage by dataset: {json.dumps(sp_cov)}
- Primary grouping for cluster-aware inference: `recording_id` (available for all validation samples). Speaker IDs are unavailable for SEP-28k; recording-level clustering is a conservative dependence control but may not capture all speaker-level dependence.

## Baselines
- Mean baseline: per-parameter mean of training targets (n={len(verification['train_idx'])}), applied as constant prediction to all validation samples.
- Median baseline: per-parameter median of training targets, primary baseline for MAE-based regression significance tests.
- Majority-class baseline: per-parameter training majority of binary target (actual > 0), same threshold rule as existing evaluation (predicted >= 0.5).
- No validation targets used for baseline fitting. No threshold optimization.

## Hypotheses (Regression, primary family)
- H0: no difference in expected absolute prediction error between median baseline and proposed model.
- H1: difference exists (two-sided, alpha={ALPHA}).
- Improvement concluded only when observed error difference favors proposed model and Holm-adjusted p < {ALPHA}.

## Tests
- Primary regression: cluster sign-flip permutation test on mean paired absolute-error difference, {cfg['n_permutations']} permutations, seed {cfg['random_seed']}, clustered by recording_id.
- Supplementary regression: Wilcoxon signed-rank (clip-level, independence assumption may be violated by clustering), paired t-test (sensitivity only).
- Primary classification accuracy: cluster sign-flip permutation on per-sample correctness difference, {cfg['n_permutations']} permutations.
- Supplementary classification: exact McNemar test (clip-level independence assumption; reported as diagnostic), cluster paired label-swap permutation for F1 difference (2000 permutations due F1 recomputation cost).
- Bootstrap CIs: {cfg['n_bootstrap']} cluster bootstrap replicates by recording_id, paired resampling, percentile 95% CI.

## Multiple Comparisons
- Holm-Bonferroni correction within predefined families: 6 primary regression comparisons; 3 primary classification accuracy comparisons.
- Dataset-wise and supplementary tests reported as exploratory/diagnostic.

## Limitations
See LIMITATIONS.md.
"""
    (rep/"STATISTICAL_METHODOLOGY.md").write_text(methodology, encoding="utf-8")


    baseline_report = f"""# Baseline Comparison Report

## Baselines
- Mean baseline: training-set mean per parameter (n=29896).
- Median baseline: training-set median per parameter (primary for MAE significance).
- Majority-class baseline: training-set majority for binary proxy-target (actual > 0).

## Regression Comparison (vs Median Baseline)
{md_table(["Parameter","Mean Baseline MAE","Median Baseline MAE","Proposed MAE","MAE Reduction %","RMSE Reduction %"], [[LABELS[r.parameter],f"{r.mean_baseline_mae:.4f}",f"{r.median_baseline_mae:.4f}",f"{r.proposed_mae:.4f}",f"{r.mae_reduction_pct_vs_median:.2f}%",f"{r.rmse_reduction_pct_vs_median:.2f}%"] for _,r in reg_df.iterrows()])}

## Classification Comparison (Majority-Class Baseline)
{md_table(["Parameter","Baseline Acc","Proposed Acc","Acc Imp (pp)","Baseline F1","Proposed F1","F1 Diff"], [[LABELS[r.parameter],f"{r.baseline_accuracy*100:.2f}%",f"{r.proposed_accuracy*100:.2f}%",f"{r.accuracy_improvement_pp:.2f}",("N/A" if not np.isfinite(r.baseline_f1) else f"{r.baseline_f1:.4f}"),("N/A" if not np.isfinite(r.proposed_f1) else f"{r.proposed_f1:.4f}"),("N/A" if not np.isfinite(r.f1_difference) else f"{r.f1_difference:.4f}")] for _,r in cls_df.iterrows()])}

## Notes
- Classification uses proxy-target nonzero agreement (actual > 0; prediction >= 0.5), not independently verified speech-event detection.
- No validated classification thresholds for wpm/clarity/wer were forced.
- Negative improvements, if any, are preserved.
"""
    (rep/"BASELINE_COMPARISON_REPORT.md").write_text(baseline_report, encoding="utf-8")

    stat_report = f"""# Statistical Analysis Report

## Objectives
Address reviewer comments requesting more thorough quantitative analysis and statistical significance testing for the SpeechAI validation-set evaluation.

## Dataset
- Training: 29896 samples; Validation: 7474 samples; Evaluated: {n}; Excluded: 0.
- Datasets: UCLASS, LibriStutter, SEP-28k.
- Grouping: recording_id available for all 7474 samples ({n_rec} unique groups); speaker_id available for {verification.get('speaker_valid')} samples ({n_sp} unique groups). SEP-28k lacks speaker IDs.

## Regression Significance (Primary: cluster sign-flip permutation, median baseline, Holm-adjusted)
{md_table(["Parameter","Median Baseline MAE","Proposed MAE","Reduction %","Raw p","Holm p","Significant"], table_a)}

## Regression Confidence Intervals and Effect Sizes
{md_table(["Parameter","Proposed MAE","95% CI","Paired MAE Reduction","Reduction 95% CI","Effect Size"], table_b)}

## Classification Significance (Primary: cluster sign-flip accuracy permutation, Holm-adjusted)
{md_table(["Parameter","Baseline Accuracy","Proposed Accuracy","Improvement (pp)","Holm p","Significant"], table_c)}

## Classification Confidence Intervals
{md_table(["Parameter","Accuracy (95% CI)","Precision (95% CI)","Recall (95% CI)","F1-score (95% CI)"], table_d)}

## Dataset-Wise Summary
See `results/dataset_wise_comparison.csv` and Figure 7. Dataset-wise hypothesis tests are exploratory.

## Correlation / Residual Summary
See `results/correlation_metrics.csv`.

## Interpretation
- Parameters with Holm-significant MAE improvement (p < 0.05, positive direction): {', '.join(LABELS[p] for p in sig_reg.parameter) if len(sig_reg) else 'None'}.
- Parameters not Holm-significant: {', '.join(LABELS[p] for p in nonsig_reg.parameter) if len(nonsig_reg) else 'None'}.
- Statistical significance does not imply practical/clinical importance; effect sizes and CIs should be interpreted with unit/domain context.
- Results are on the original reconstructed validation set with proxy targets; not an independent test set and not clinical validation.
"""
    (rep/"STATISTICAL_ANALYSIS_REPORT.md").write_text(stat_report, encoding="utf-8")


    research = f"""# Research Paper Results

## Statistical Significance and Comparative Performance Analysis

### Experimental methodology
The proposed Wav2Vec2-based multi-output regression model was evaluated on the original reconstructed validation set (n=7474) after 80:20 split (seed 42) from 37,370 samples. No retraining or Wav2Vec2 inference was repeated. Baselines were fitted using only the training partition (n=29896). The primary regression comparison used paired absolute-error differences against the median baseline, with cluster sign-flip permutation testing by recording_id ({n_rec} groups). Bootstrap 95% confidence intervals used {cfg['n_bootstrap']} cluster-bootstrap replicates. Holm-Bonferroni correction was applied within predefined primary families.

### Baseline predictor definitions
- **Mean baseline:** $\\hat{{y}}_{{i,p}}^{{mean}} = \\frac{{1}}{{N_{{train}}}}\\sum_{{j\\in train}} y_{{j,p}}$
- **Median baseline:** $\\hat{{y}}_{{i,p}}^{{median}} = \\operatorname{{median}}(\\{{y_{{j,p}} : j\\in train\\}})$
- **Majority-class baseline:** $\\hat{{c}}_{{i,p}} = \\arg\\max_{{c\\in\\{{0,1\\}}}} \\sum_{{j\\in train}} \\mathbb{{1}}[y_{{j,p}}>0 = c]$

### Error and improvement equations
- $AE_{{i,p}} = |y_{{i,p}} - \\hat{{y}}_{{i,p}}|$
- $\\Delta AE_{{i,p}} = AE_{{i,p}}^{{baseline}} - AE_{{i,p}}^{{proposed}}$
- $MAE\\ Reduction\\ (\\%) = 100 \\times \\frac{{MAE_{{baseline}} - MAE_{{proposed}}}}{{MAE_{{baseline}}}}$

### Table A: Regression Statistical Significance
{md_table(["Parameter","Baseline MAE","Proposed MAE","Reduction (%)","Raw p-value","Adjusted p-value","Significant"], table_a)}

### Table B: Regression Confidence Intervals and Effect Sizes
{md_table(["Parameter","Proposed MAE","95% CI","Paired MAE Reduction","Reduction 95% CI","Effect Size"], table_b)}

### Table C: Classification Statistical Significance
{md_table(["Parameter","Baseline Accuracy","Proposed Accuracy","Improvement (pp)","Adjusted p-value","Significant"], table_c)}

### Table D: Classification Confidence Intervals
{md_table(["Parameter","Accuracy (95% CI)","Precision (95% CI)","Recall (95% CI)","F1-score (95% CI)"], table_d)}

### Figure captions
- **Figure 1.** Regression baseline comparison for mean baseline, median baseline, and proposed model across six speech parameters (MAE and RMSE panels).
- **Figure 2.** Percentage MAE reduction of the proposed model relative to the median baseline; zero reference indicates no improvement.
- **Figure 3.** Forest plot of percentage MAE reduction with 95% cluster-bootstrap confidence intervals and Holm-adjusted permutation p-values.
- **Figure 4.** Classification comparison between majority-class baseline and proposed model for proxy-target nonzero agreement tasks.
- **Figure 5.** Proposed-model classification metrics with 95% cluster-bootstrap confidence intervals.
- **Figure 6.** Proposed-model regression metrics (MAE, RMSE, R?) with 95% cluster-bootstrap confidence intervals.
- **Figure 7.** Dataset-wise baseline/proposed comparison across UCLASS, LibriStutter, and SEP-28k.
- **Figure 8.** Paired absolute-error difference distributions (median baseline minus proposed); positive values favor the proposed model.

### Evidence-based discussion
The proposed model showed Holm-significant MAE improvements over the median baseline for: {', '.join(LABELS[p] for p in sig_reg.parameter) if len(sig_reg) else 'no parameters'}. Non-significant or inconclusive parameters: {', '.join(LABELS[p] for p in nonsig_reg.parameter) if len(nonsig_reg) else 'none'}. Classification accuracy improvements over the majority-class baseline were Holm-significant for: {', '.join(LABELS[p] for p in cls_df[cls_df.significant_holm_0_05].parameter) if (cls_df.significant_holm_0_05).any() else 'no parameters'}.

These results indicate validation-set proxy-target predictive performance relative to simple training-set baselines. Statistical significance is reported separately from practical importance. Results are based on the original reconstructed validation set and partially constructed proxy targets; they should not be interpreted as independent test-set generalization, clinical validity, or superiority over published models not experimentally compared under identical conditions.
"""
    (rep/"RESEARCH_PAPER_RESULTS.md").write_text(research, encoding="utf-8")

    reviewer = f"""# Reviewer Response

## Reviewer Comment
"Statistical significance testing should be included to validate the reported improvements."

## Response
We thank the reviewer for this important comment. We added a dedicated statistical analysis using the existing validation predictions (no retraining, no repeated Wav2Vec2 inference) to compare the proposed model against simple training-set baselines and quantify uncertainty.

### Experiments added
- Training-only mean, median, and majority-class baselines computed from 29,896 training samples.
- Baseline vs proposed comparison on the same 7,474 validation samples for all six regression outputs and three valid proxy-target classification tasks.
- Paired statistical significance tests, bootstrap confidence intervals, effect sizes, Holm-Bonferroni correction, dataset-wise analysis, and residual/correlation analysis.

### Baselines evaluated
- Mean regression baseline (all six parameters).
- Median regression baseline (primary for MAE significance).
- Majority-class classification baseline (filler, stammer, pause proxy-target tasks).
- Rule-based Whisper comparison: not executed as a new inference run; available/comparable saved outputs were inspected and documented where applicable.

### Statistical tests performed
- Primary regression: cluster sign-flip permutation test on paired absolute-error differences vs median baseline (10,000 permutations, recording_id clusters).
- Supplementary: Wilcoxon signed-rank and paired t-test (clip-level diagnostics/sensitivity).
- Classification: cluster sign-flip permutation for accuracy difference (10,000 permutations); exact McNemar as supplementary clip-level diagnostic; paired label-swap permutation for F1 difference (2,000 permutations).

### Confidence intervals
- 95% cluster bootstrap confidence intervals with 10,000 replicates, paired resampling by recording_id, for MAE/RMSE/R?, baseline/proposed MAE, absolute/percentage MAE reduction, and classification metrics/improvements.

### Multiple comparisons
- Holm-Bonferroni correction applied within predefined families: 6 primary regression tests and 3 primary classification accuracy tests.

### Actual statistical results
- Regression Holm-significant MAE improvements vs median baseline: {', '.join([f"{LABELS[p]} (adj p={fmt_p(reg_df.loc[reg_df.parameter==p,'primary_p_holm'].iloc[0])}, reduction={reg_df.loc[reg_df.parameter==p,'mae_reduction_pct_vs_median'].iloc[0]:.2f}%)" for p in sig_reg.parameter]) if len(sig_reg) else 'None'}.
- Regression not Holm-significant: {', '.join([f"{LABELS[p]} (adj p={fmt_p(reg_df.loc[reg_df.parameter==p,'primary_p_holm'].iloc[0])})" for p in nonsig_reg.parameter]) if len(nonsig_reg) else 'None'}.
- Classification Holm-significant accuracy improvements vs majority baseline: {', '.join([f"{LABELS[p]} (adj p={fmt_p(cls_df.loc[cls_df.parameter==p,'accuracy_perm_p_holm'].iloc[0])})" for p in cls_df[cls_df.significant_holm_0_05].parameter]) if (cls_df.significant_holm_0_05).any() else 'None'}.

### Limitations
Results remain limited by the original reconstructed validation split, proxy/constructed targets, partial speaker-ID availability (SEP-28k missing speaker IDs), possible recording/speaker dependence, lack of independent test set, and lack of clinical validation. Statistical significance is not interpreted as clinical or practical superiority.
"""
    (rep/"REVIEWER_RESPONSE.md").write_text(reviewer, encoding="utf-8")

    limitations = f"""# Limitations

- **Original split/checkpoint selection:** Results are on the original reconstructed 80:20 validation split (seed 42). Checkpoint selection (best epoch 10) may introduce selection bias relative to unseen data.
- **No independent test set:** Validation-set results are not independent test-set evidence.
- **Dependence/overlap risk:** Speaker IDs are unavailable for SEP-28k; recording_id was used for cluster-aware inference. Residual speaker/recording/near-duplicate leakage risk cannot be fully excluded.
- **Proxy/constructed targets:** Classification uses proxy-target nonzero agreement (actual > 0; prediction >= 0.5), not independently verified speech-event detection. WER is a proxy, not conventional ASR WER. Clarity is a proxy score.
- **Constant baselines:** Mean/median/majority baselines are simple references; they do not represent strong published clinical/ASR baselines.
- **Statistical assumptions:** Cluster sign-flip permutation assumes exchangeability of pair labels within clusters under H0; cluster bootstrap assumes clusters are approximately independent. Wilcoxon/paired t-test are supplementary and may be affected by dependence.
- **Multiple comparisons:** Holm correction controls family-wise error within predefined families; exploratory dataset-wise analyses increase multiplicity risk.
- **No clinical validation:** No clinical raters, patient outcomes, or clinical deployment validation were performed.
- **Rule-based/strong baseline:** Whisper/rule-based comparison not rerun due cost and comparability constraints; stronger external baselines were not experimentally compared.
"""
    (rep/"LIMITATIONS.md").write_text(limitations, encoding="utf-8")

    # Statistical summary JSON
    reg_sig_out = reg_df[["parameter","label","units","n","median_baseline_mae","proposed_mae","mae_reduction_pct_vs_median","primary_test","primary_p_raw","primary_p_holm","significant_holm_0_05","wilcoxon_p_raw","paired_t_p_raw","cohens_dz","rank_biserial","direction_favors_proposed"]].copy()
    cls_sig_out = cls_df[["parameter","label","n","baseline_accuracy","proposed_accuracy","accuracy_improvement_pp","baseline_f1","proposed_f1","f1_difference","mcnemar_p_raw","accuracy_perm_p_raw","accuracy_perm_p_holm","significant_holm_0_05","f1_perm_p_raw","direction_favors_proposed"]].copy()
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "config": cfg,
        "verification": {k:v for k,v in verification.items() if k not in ["train_idx","val_idx"]},
        "baselines": baselines,
        "regression_significance": reg_sig_out.to_dict(orient="records"),
        "classification_significance": cls_sig_out.to_dict(orient="records"),
        "n_permutations": int(cfg.get("n_permutations",10000)), "n_bootstrap": int(cfg.get("n_bootstrap",10000)), "alpha": ALPHA,
        "primary_regression_test": "cluster_sign_flip_permutation_on_mean_abs_error_diff_vs_median_baseline",
        "primary_classification_test": "cluster_sign_flip_permutation_on_accuracy_difference",
        "multiple_testing_correction": "Holm-Bonferroni within predefined families",
        "elapsed_seconds": elapsed_s,
        "figures": fig_files,
    }
    save_json(summary, out / "results" / "statistical_summary.json")

    provenance = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "script": "model_evaluation/statistical_analysis/run_statistical_analysis.py",
        "config_path": str(cfg_path) if 'cfg_path' in locals() else None,
        "input_hashes": {
            "predictions.csv": sha256_file(Path(cfg["evaluation_dir"])/"results"/"predictions.csv"),
            "validation_split_manifest.csv": sha256_file(Path(cfg["evaluation_dir"])/"results"/"validation_split_manifest.csv"),
            "metadata.csv": sha256_file(Path(cfg["dataset_metadata"])),
        },
        "python": sys.version, "platform": sys.platform,
        "numpy": np.__version__, "pandas": pd.__version__, "scipy": __import__("scipy").__version__,
        "n_permutations": int(cfg.get("n_permutations",10000)), "n_bootstrap": int(cfg.get("n_bootstrap",10000)), "seed": int(cfg.get("random_seed",42)),
        "grouping": "recording_id",
    }
    save_json(provenance, out / "results" / "analysis_provenance.json")
    return summary, table_a, table_b, table_c, table_d




def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default=str(Path(__file__).resolve().parent / "config.json"))
    args = parser.parse_args()
    return run_analysis(Path(args.config))


if __name__ == "__main__":
    main()
