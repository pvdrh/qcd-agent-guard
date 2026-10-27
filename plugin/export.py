"""Xuất marketplace qcd-monitor ra một thư mục (repo plugin riêng): plugin/, module qcd đã vendor, model gọn và ngưỡng đóng gói.

  python -I -X utf8 plugin/export.py <thư mục ra> --train results/p5-train/<run> --rq4 results/p5-rq4/<run> [--seed 0]
"""
import argparse
import hashlib
import json
import pathlib
import shutil
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
VENDOR = ("__init__.py", "adapters.py", "textops.py", "features.py", "gbdt.py", "detect.py", "claude_code.py")


def shipped_thresholds(rq4_run, variant):
    """Hàng section "shipped" của run RQ4 (G4: mọi task TB2 có trial S, seed 0) → {"0.1": [h, u], "0.05": [h, u]}."""
    import csv
    with open(pathlib.Path(rq4_run) / "table.csv", encoding="utf-8", newline="") as fh:
        return {str(float(r["alpha"])): [float(r["h"]), float(r["u_h"])] for r in csv.DictReader(fh)
                if r["section"] == "shipped" and r["method"] == variant}


def export(out, train_run, rq4_run, seed=0):
    out, P = pathlib.Path(out), json.loads((pathlib.Path(train_run) / "params.json").read_text(encoding="utf-8"))
    dst = out / "plugins" / "qcd-monitor"
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(REPO / "plugin", dst, ignore=shutil.ignore_patterns("export.py", "__pycache__", "model", "vendor"))
    (dst / "vendor" / "qcd").mkdir(parents=True)
    for n in VENDOR:
        shutil.copy(REPO / "qcd" / n, dst / "vendor" / "qcd" / n)
    (dst / "model").mkdir()
    b = pathlib.Path(P["outputs"]) / f"m1_s{seed}.bin"
    shutil.copy(b, dst / "model" / "m1.bin")
    if hashlib.sha256((dst / "model" / "m1.bin").read_bytes()).hexdigest() != P["outputs_sha256"][b.name]:
        raise SystemExit("sha256 của m1.bin khác params.json của run train")
    cfg = P["selected"]
    meta = {"variant": P["variant"], "seed": seed, "sha256": P["outputs_sha256"][b.name], "logit_pi": P["logit_pi"], "delta": cfg["delta"],
            "c": cfg["c"], "thresholds": shipped_thresholds(rq4_run, P["variant"]), "train_run": str(train_run), "rq4_run": str(rq4_run)}
    if set(meta["thresholds"]) != {"0.1", "0.05"}:
        raise SystemExit("run RQ4 thiếu ngưỡng đóng gói cho variant này")
    (dst / "model" / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    shutil.copy(REPO / "plugin" / "README.md", out / "README.md")  # trang đầu của repo trên GitHub
    (out / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (out / ".claude-plugin" / "marketplace.json").write_text(json.dumps(
        {"name": "qcd-monitor", "owner": {"name": "duypv"},
         "plugins": [{"name": "qcd-monitor", "source": "./plugins/qcd-monitor", "description": "Giám sát online run của coding agent"}]},
        indent=2), encoding="utf-8")
    return dst


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--train", required=True)
    ap.add_argument("--rq4", required=True)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    print(export(a.out, a.train, a.rq4, a.seed))
