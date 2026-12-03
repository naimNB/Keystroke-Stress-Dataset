"""Check selected paper metrics from aggregate CSVs, without training or private data."""
import csv
from pathlib import Path
from statistics import mean
from math import isclose

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "results/experiments/archived"

def load(stem, count, keys):
    with (ARCHIVE / (stem + "_results.csv")).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == count, (stem, len(rows))
    assert len({tuple(r[k] for k in keys) for r in rows}) == count, stem
    return rows

def one(rows, **fields):
    matches = [r for r in rows if all(r[k] == str(v) for k,v in fields.items())]
    assert len(matches) == 1, fields
    return matches[0]

def check(actual, expected):
    assert isclose(float(actual), expected, rel_tol=1e-8, abs_tol=1e-10), (actual, expected)

def main():
    reg = load("stress_benchmark", 60, ("features","protocol","model"))
    cls = load("stress_classification", 36, ("task","protocol","model"))
    aug = load("stress_augmentation", 21, ("augmentation","model"))
    adv = load("stress_final", 108, ("seed","augmentation","features","model"))
    check(one(reg, features="core", protocol="Random5", model="Dummy")["MAE"], 6.7974461389494065)
    check(one(reg, features="core", protocol="Random5", model="Random Forest")["MAE"], 6.650287944502801)
    check(one(reg, features="core", protocol="LOSO", model="Random Forest")["R2"], -0.07748759072601685)
    check(one(reg, features="core", protocol="LOSO", model="Random Forest")["MAE"], 7.125100219253237)
    check(one(reg, features="core", protocol="Group5", model="Dummy")["MAE"], 6.97669760466668)
    check(one(cls, task="binary50", protocol="group", model="Dummy")["accuracy"], 55/102)
    check(one(aug, augmentation="same_class_interp_2x", model="RF")["accuracy"], 60/102)
    for method in ("none", "mixup"):
        rows = [one(adv, seed=s, augmentation=method, features=8, model="RF") for s in (42,17,93)]
        metrics = {k: mean(float(r[k]) for r in rows) for k in ("accuracy","balanced_accuracy","auroc")}
        check(metrics["accuracy"], (178 if method == "none" else 182)/306)
        print(method, metrics)
    print("PASS: 225 aggregate rows and selected reported metrics; no training performed.")

if __name__ == "__main__":
    main()
