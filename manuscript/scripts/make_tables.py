"""Sinh bảng của bản thảo từ table.csv của run (design arXiv v1 §5.2; plan chương 06, C4).

Chạy từ gốc repo:
  python -I -X utf8 manuscript/scripts/make_tables.py
Ghi vào manuscript/tables/: bang-du-lieu.md (số run và task theo phạm vi × quần thể, section metric của E1; plan chương 06);
Bảng 1–8 của báo cáo P4 đổi sang kiểu Việt và danh sách mục 7 của báo cáo P4 (plan chương 07);
bảng phụ lục pl-*.md (plan phụ lục).
"""
import contextlib
import glob
import importlib.util
import io
import json
import pathlib
import re
import sys

import pandas as pd

E1 = "results/p4-eval/20261022-201757_seed0/table.csv"
OUT = pathlib.Path("manuscript/tables")
POPS = (("pfa_run", "S"), ("detect", "F⁺"), ("f0_alarm", "F⁰"))  # metric có mẫu số là đúng quần thể đó
SCOPES = (("OpenHands", "OpenHands"), ("SWE-agent", "SWE-agent"), ("Terminus2", "Terminus2"),
          ("mini-SWE-agent", "mini-SWE-agent"), ("all", "Gộp"), ("SWE", "SWE"), ("TB", "TB"), ("verified", "`verified`"))


def vi_int(x):
    return f"{int(x):,}".replace(",", ".")


def data_table(csv):
    """Ô = "run (task)"; số đếm phải như nhau ở mọi phương pháp và mức α của cùng (metric, phạm vi)."""
    t = pd.read_csv(csv, low_memory=False)
    m = t[t.section == "metric"]
    rows = ["| Phạm vi | " + " | ".join(p for _, p in POPS) + " |", "|---" * (len(POPS) + 1) + "|"]
    for scope, name in SCOPES:
        cells = []
        for metric, _ in POPS:
            c = m[(m.metric == metric) & (m.scope == scope)][["n_runs", "n_tasks"]].drop_duplicates()
            if len(c) != 1:
                raise ValueError(f"{metric}/{scope}: {len(c)} bộ số đếm khác nhau")
            cells.append(f"{vi_int(c.n_runs.iloc[0])} ({vi_int(c.n_tasks.iloc[0])})")
        rows.append(f"| {name} | " + " | ".join(cells) + " |")
    return "\n".join(rows) + "\n"


E1_DIR = "results/p4-eval/20261022-201757_seed0"
E2_DIR = "results/p4-latency/20261022-202514_seed0"
RENDER = "docs/2026-10-22-p4-design/scripts/render_report.py"
EXTRAS = "docs/2026-10-22-p4-results/scripts/report_extras.py"
P4_TABLES = "docs/2026-10-22-p4-results/bang-chinh.md"
FILES = {1: "bang-rq2", 2: "bang-kiem-dinh", 3: "bang-rq2-scaffold", 4: "bang-rq1", 5: "bang-rq3", 6: "bang-pfa-khop-nhau",
         7: "bang-dinh-vi", 8: "bang-do-tre"}
VI = {"pfa_run": "PFA theo run", "pfa_task": "PFA theo trọng số task", "pfa_s0": "PFA trên S0", "detect": "phát hiện",
      "premature": "báo sớm", "missed": "bỏ lỡ", "edd_median": "trung vị độ trễ", "edd_mean": "trung bình độ trễ",
      "loc_in_G": "τ̂ ∈ G", "loc_within_0": "|τ̂ − τ| = 0", "loc_within_1": "|τ̂ − τ| ≤ 1", "loc_within_3": "|τ̂ − τ| ≤ 3",
      **{f"detect_within_{d}": f"phát hiện-trong-{d}" for d in (0, 1, 3, 5, 10)},
      **{f"{p}_p{q}": f"{w} p{q}" for p, w in (("total", "tổng"), ("feature", "feature"), ("score", "chấm điểm")) for q in (50, 95, 99)},
      "all": "gộp"}
DEC = re.compile(r"(?<![\w.])-?\d+\.\d+(?![\w.])")


def _load(path):
    spec = importlib.util.spec_from_file_location(pathlib.Path(path).stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def vi_text(s):
    """Ngoài đoạn code: số thập phân kiểu Anh → kiểu Việt (dấu phẩy, dấu trừ "−", không có −0); số nguyên ≥ 1.000 thêm dấu chấm hàng nghìn."""
    def dec(m):
        x = m.group()
        i, f = x.lstrip("-").split(".")
        return ("−" if x.startswith("-") and float(x) else "") + vi_int(i) + "," + f
    parts = s.split("`")
    for k in range(0, len(parts), 2):
        parts[k] = re.sub(r"(?<![\w.,])\d{4,}(?![\w.,])", lambda m: vi_int(m.group()), DEC.sub(dec, parts[k]))
    return "`".join(parts)


def _labels(md):
    """Tên cột (dòng ngay trên dòng ---), tên họ kiểm định, phạm vi `all`, B1′."""
    lines = md.split("\n")
    for i in range(len(lines) - 1):
        if lines[i + 1].startswith("|---"):
            lines[i] = re.sub(r"[A-Za-z_][\w']*", lambda m: VI.get(m.group(), m.group()).replace("|", "\\|"), lines[i])
    md = re.sub(r"RQ(\d) alpha=", r"RQ\1, α = ", "\n".join(lines))
    return md.replace("| all |", "| gộp |").replace("B1'", "B1′")


def p4_sections(md):
    """Markdown của render_report → {số bảng: các bảng con}; tiêu đề "## Bảng N — X" thành "### X"."""
    out = {}
    for sec in md.split("\n## ")[1:]:
        title, body = sec.split("\n", 1)
        out.setdefault(int(re.match(r"Bảng (\d+)", title).group(1)), []).append(f"### {title.split(' — ', 1)[1]}\n{body}")
    return {n: "\n".join(parts) for n, parts in out.items()}


def numbers(md, vi):
    """Danh sách số (float) trong các dòng bảng, theo thứ tự; vi: số viết kiểu Việt."""
    rows = "\n".join(l for l in md.split("\n") if l.startswith("|"))
    toks = re.findall(r"[−-]?\d[\d.,]*", rows)
    if vi:
        toks = [t.replace(".", "").replace(",", ".").replace("−", "-") for t in toks]
    return [float(t.rstrip(".,")) for t in toks]


def paper_tables(ev, lat):
    """Bảng 1–8 của báo cáo P4 (render_report.main_tables, chọn hàng đã duyệt ở #20), đổi sang kiểu Việt; trả {số bảng: Markdown}."""
    md = _load(RENDER).main_tables(pd.read_csv(pathlib.Path(ev) / "table.csv"), ev, lat)
    return {n: vi_text(_labels(body)) + "\n" for n, body in p4_sections(md).items()}


def favourable_list(ev):
    """Mục 7 của báo cáo P4, sinh bằng chính các hàm của report_extras.py; mã metric và phạm vi đổi sang tiếng Việt."""
    rx, t = _load(EXTRAS), pd.read_csv(pathlib.Path(ev) / "table.csv", low_memory=False)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rx.favourable(t, "metric", rx.OTHERS, ["all"], rx.HIGH + rx.LOW, "Phạm vi gộp")
        rx.favourable(t, "metric", rx.OTHERS, rx.AGENTS, ["detect", "pfa_task"], "Theo scaffold")
        rx.favourable(t, "metric", rx.VARIANTS, ["all", "G3"], ["detect", "pfa_task"], "RQ1")
        rx.favourable(t, "oracle", rx.OTHERS, ["all", *rx.AGENTS], ["detect"], "PFA khớp nhau")
        rx.paired(t)
    out = re.sub(r", ([\w-]+), ([A-Za-z_0-9]+): ", lambda m: f", {VI.get(m.group(1), m.group(1))}, {VI.get(m.group(2), m.group(2))}: ",
                 buf.getvalue())
    return out.replace(", all, ", ", gộp, ").replace("B1'", "B1′").lstrip("\n")


CHECK = "manuscript/scripts/check_numbers.py"
P4_APPX = "docs/2026-10-22-p4-results/phu-luc.md"
RQ2 = ("M1", "M2", "B0", "B1", "B1'", "B2", "B3", "B4")
SENS = ("M1", "M2", "B0", "B1", "B2", "B3", "B4")  # amendment 2 E5.1
AGENTS = ("OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent")
ALPHAS = (0.1, 0.05)


def one(t, **kw):
    """Hàng duy nhất của t khớp mọi bộ lọc (giá trị None: ô trống); None nếu không có hàng nào; lỗi nếu có hơn 1 hàng."""
    m = t
    for k, v in kw.items():
        m = m[m[k].isna()] if v is None else m[m[k] == v]
    if len(m) > 1:
        raise ValueError(f"{kw}: {len(m)} hàng")
    return None if m.empty else m.iloc[0].to_dict()


def grid(t, title, rows, cols, head="Phương pháp"):
    """### title + bảng rộng; rows, cols: [(nhãn, bộ lọc)]; ô = fmt (mean ± sd [lo; hi]) của hàng duy nhất khớp cả hai bộ lọc."""
    R = _load(RENDER)
    return f"### {title}\n\n" + R.table([head, *(c for c, _ in cols)],
                                        [[r, *(R.fmt(one(t, **rf, **cf)) for _, cf in cols)] for r, rf in rows])


def by_method(methods, **kw):
    """Hàng: phương pháp × α, α = 0,1 trước."""
    return [(f"{m}, α = {a}", dict(method=m, alpha=a, **kw)) for a in ALPHAS for m in methods]


def by_metric(labels):
    """Cột: {metric: nhãn}."""
    return [(lab, dict(metric=m)) for m, lab in labels.items()]


def rq3_n(t):
    g = t[t.section == "rq3_n"]
    ns = lambda s, k: "; ".join(str(int(v)) for v in g[(g.scope == s) & (g.metric == k)]["mean"])
    return "### n khả thi của RQ3 cách (b)\n\n" + _load(RENDER).table(
        ["Scaffold đích", "n dùng", "n bỏ", "Số task tối thiểu qua 5 fold"],
        [[s, ns(s, "used"), ns(s, "skipped"), int(g[g.scope == s].n_tasks.iloc[0])] for s in AGENTS])


def appendix_tables(ev):
    """Bảng phụ lục sinh từ các section APPENDIX của E1 (plan phụ lục, C4) → {tên tệp: Markdown kiểu Việt}."""
    t = pd.read_csv(pathlib.Path(ev) / "table.csv", low_memory=False)
    q = one(t, section="sens5b", method="M1", scope="all", alpha=0.1, metric="detect_T_low")
    q1, q2, gop = int(q["q1"]), int(q["q2"]), dict(scope="all")
    vi_scope = lambda s: "gộp" if s == "all" else s
    tabs = {
        "pl-cp": [grid(t, f"CI Clopper–Pearson của PFA theo run, từng seed, α = {a}",
                       [(f"{s}: {m}", dict(scope=s, method=m)) for s in AGENTS for m in RQ2],
                       [(f"seed {i}", dict(section="cp", alpha=a, seed=i)) for i in range(5)], "Scaffold: phương pháp") for a in ALPHAS],
        "pl-pfa-ky-vong": [grid(t, "Kỳ vọng tham chiếu e của PFA theo trọng số task", [(s, dict(scope=s)) for s in AGENTS],
                                [(f"α = {a}", dict(section="pfa_expected", alpha=a)) for a in ALPHAS], "Scaffold"),
                           grid(t, "Các ô có PFA điểm lớn hơn α, cận dưới CI không lớn hơn α",
                                [(f"{m}, {s}, α = {a}", dict(method=m, scope=s, alpha=a)) for a in ALPHAS for s in AGENTS for m in SENS
                                 if (r := one(t, section="metric", metric="pfa_task", method=m, scope=s, alpha=a))["mean"] > a >= r["lo"]],
                                [("PFA theo trọng số task", dict(section="metric", metric="pfa_task"))], "Phương pháp, scaffold, α")],
        "pl-f1": [grid(t, "F1 theo README trên tập con `verified`", by_method(("M1", "M2", "B2", "B3"), section="f1"), by_metric({"f1": "F1"})),
                  grid(t, "Hai trần của F1", [("trần đăng ký", dict(metric="ceiling_nonempty")), ("trần chặt", dict(metric="ceiling_single_step"))],
                       [("giá trị", dict(section="f1", method=None))], "Trần")],
        "pl-rq3-n": [rq3_n(t)],
        "pl-phat-hien-trong-d": [grid(t, "Phát hiện-trong-d, phạm vi gộp", by_method(RQ2, section="metric", **gop),
                                      by_metric({f"detect_within_{d}": f"d = {d}" for d in (0, 1, 3, 5, 10)}))],
        "pl-bao-dong-khac": [grid(t, "Báo động ở step cuối, số step còn lại, báo động trên F⁰ và PFA trên S0, phạm vi gộp",
                                  by_method(RQ2, section="metric", **gop),
                                  by_metric({"last_step": "a = T", "remain_median": "T − a, trung vị", "f0_alarm": "báo động trên F⁰",
                                             "pfa_s0": "PFA trên S0"}))],
        "pl-edd-cap": [grid(t, "Trung vị hiệu độ trễ ghép cặp, M1 so với từng baseline",
                            [(f"{vi_scope(s)}: {b}", dict(scope=s, ref=b)) for s in ("all", *AGENTS) for b in ("B0", "B1", "B2", "B3", "B4")],
                            [(f"α = {a}", dict(section="edd_paired", alpha=a)) for a in ALPHAS], "Phạm vi: baseline")],
        "pl-do-nhay-1-2": [grid(t, f"Độ nhạy {k}, phạm vi gộp", by_method(SENS, section=f"sens{k}", **gop),
                                by_metric({"pfa_run": "PFA theo run", "pfa_task": "PFA theo trọng số task", "detect": "phát hiện"}))
                           for k in (1, 2)],
        "pl-do-nhay-3": [grid(t, "Độ nhạy 3: tập con `verified`, phần SWE và phần TB", by_method(RQ2, section="metric"),
                              [(f"{lab}: {ml}", dict(scope=s, metric=m)) for s, lab in (("verified", "`verified`"), ("SWE", "SWE"), ("TB", "TB"))
                               for m, ml in (("pfa_task", "PFA theo trọng số task"), ("detect", "phát hiện"))])],
        "pl-do-nhay-5": [grid(t, "Độ nhạy 5: phát hiện theo độ dài run, phạm vi gộp", by_method(SENS, **gop),
                              [("5a: B0 không thể báo động", dict(section="sens5a", metric="detect_b0_silent")),
                               (f"5b: T ≤ {q1}", dict(section="sens5b", metric="detect_T_low")),
                               (f"5b: {q1} < T ≤ {q2}", dict(section="sens5b", metric="detect_T_mid")),
                               (f"5b: T > {q2}", dict(section="sens5b", metric="detect_T_high"))])],
        "pl-do-nhay-6": [grid(t, "Độ nhạy 6: độ tương phản quanh τ", [(m, dict(method=m)) for m in ("M1", "M2")],
                              [(vi_scope(s), dict(section="sens6", scope=s)) for s in ("all", *AGENTS)])],
        "pl-do-nhay-7": [grid(t, "Độ nhạy 7: phần TB ghép được với Failure as a Process, τ′ = t_err, phạm vi gộp",
                              by_method(SENS, section="faap", **gop),
                              by_metric({"detect_terr": "phát hiện", "premature_terr": "báo sớm", "edd_terr_median": "trung vị độ trễ",
                                         "before_tcommit": "báo trước t_commit", "lead_median": "trung vị thời gian báo trước",
                                         "detect_terr_f0": "phát hiện trên F⁰"}))],
        "pl-do-nhay-9-vi-tri": [grid(t, f"Độ nhạy 9: phân bố a/T trên run {p} có báo động, phạm vi gộp",
                                     by_method(SENS, section="position", **gop),
                                     by_metric({f"{k}_bin{i}": f"({(i - 1) / 10:g}; {i / 10:g}]" for i in range(1, 11)}))
                                for k, p in (("S", "S"), ("F+", "F⁺"))],
        "pl-do-nhay-9-tau": [grid(t, "Độ nhạy 9: nhóm τ = 1 và nhóm τ > 1, phạm vi gộp", by_method(SENS, section="position", **gop),
                                  by_metric({f"{m}_{g}": f"{lab}, τ {c}" for m, lab in (("detect", "phát hiện"), ("premature", "báo sớm"),
                                                                                         ("edd_median", "trung vị độ trễ"))
                                             for g, c in (("tau1", "= 1"), ("tau_gt1", "> 1"))})),
                             grid(t, "Độ nhạy 9: báo sớm của M1 và A3, phạm vi gộp", by_method(("M1", "A3"), section="metric", **gop),
                                  by_metric({"premature": "báo sớm", "detect": "phát hiện"}))],
    }
    src = f"Nguồn: `{ev}/table.csv`.\n\n"
    return {k: vi_text(re.sub(r"(### [^\n]*\n\n)", lambda m: m.group(1) + src, "\n".join(v))).replace("B1'", "B1′") for k, v in tabs.items()}


def env_table(ev, run_globs):
    """Môi trường của E1 (env.txt, cộng versions_extra của params.json) và các run nguồn của check_numbers (code_dirty: false), kèm commit."""
    R, d = _load(RENDER), pathlib.Path(ev)
    env = [l.split("=", 1) if "=" in l else ["máy", l] for l in (d / "env.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    env += json.load(open(d / "params.json", encoding="utf-8"))["versions_extra"].items()
    runs = {r.replace("\\", "/").rstrip("/"): json.load(open(pathlib.Path(r) / "params.json", encoding="utf-8"))
            for g in run_globs for r in sorted(glob.glob(g))}
    return (f"### Môi trường của E1\n\nNguồn: `{ev}/env.txt`, `{ev}/params.json`.\n\n"
            + R.table(["Mục", "Giá trị"], [[k, f"`{v}`"] for k, v in env])
            + "\n### Các run nguồn của số liệu (`code_dirty: false`)\n\n"
            + R.table(["Run", "Commit code"], [[f"`{r}`", f"`{q['code_commit'][:7]}`"] for r, q in runs.items() if q.get("code_dirty") is False]))


TUNES = ("results/p3-tune/20261021-223406_seed0", "results/p3-tune/20261022-000540_seed0", "results/p4-ablate-tune/20261022-134500_seed0",
         "results/p4-amend3-tune/20261026-113502_seed0")  # T1 của amendment 3: M1-out


def config_table(tune_dirs):
    """Cấu hình được chọn ở mỗi outer fold, theo `selected` và `configs` trong params.json của các run tune (P3; ablation của P4)."""
    R, sel, cfg, org = _load(RENDER), {}, {}, {}
    for d in tune_dirs:
        p = json.load(open(pathlib.Path(d) / "params.json", encoding="utf-8"))
        for m, s in p["selected"].items():
            sel[m], org[m], cfg[m] = s, d, p["configs"] if isinstance(p["configs"], list) else p["configs"][m]  # ablation: một danh sách chung
    v = lambda x: "∞" if x == float("inf") else str(x)
    pick = lambda m, o: cfg[m][sel[m][str(o)]]
    rows5 = lambda ms, f: [[f"{m}, outer {o}", *f(pick(m, o))] for m in ms for o in range(5)]
    gbdt = ("num_leaves", "learning_rate", "n_estimators", "min_child_samples", "feature_fraction", "bagging_fraction", "lambda_l2")
    head = "Phương pháp, outer fold"
    parts = [
        ("các biến thể dùng LightGBM", [head, "c", "δ", *(f"`{k}`" for k in gbdt)],
         rows5(("M1", "A1", "A2", "A3", "A1e", "A1t", "M1k", "M1out"), lambda c: [v(c["c"]), v(c["delta"]), *(v(c[k]) for k in gbdt)])),
        ("M2", [head, "C", "δ", "c"], rows5(("M2",), lambda c: [v(c["C"]), v(c["delta"]), v(c["c"])])),
        ("B2", [head, "p1", "Ước lượng"], rows5(("B2",), lambda c: ["MLE" if c["rule"] == "mle" else f"{v(c['rule'])} × p0",
                                                                     "gộp" if c["scope"] == "pooled" else "theo scaffold"])),
        ("B3", [head, "Kênh", "K", "reservoir", "leak", "spectral radius", "`cusum_k`"],
         rows5(("B3",), lambda c: ["+".join(c["channels"]), *(v(c[k]) for k in ("K", "reservoir_size", "leak_rate", "spectral_radius", "cusum_k"))])),
        ("u_min của B4 theo scaffold", [head, *AGENTS], [[f"B4, outer {o}", *(v(cfg["B4"][sel["B4"][str(o)][s]]["u_min"]) for s in AGENTS)]
                                                         for o in range(5)]),
    ]
    src = lambda rows: "Nguồn: " + ", ".join(f"`{d}/params.json`" for d in tune_dirs if d in {org[r[0].split(",")[0]] for r in rows}) + ".\n\n"
    return vi_text("\n".join(f"### Cấu hình đã chọn: {title}\n\n{src(rows)}" + R.table(h, rows) for title, h, rows in parts)).replace("M1out", "M1-out")


AM3_DIR = "results/p4-amend3-eval/20261026-113849_seed0"  # run E3 của amendment 3 (plan 2026-10-26-amendment-3, Task 7)
X_METHODS = ("M1", "M2", "B0", "B1", "B2", "B3", "B4", "M1out")
X_TIERS = (("low", "tầng thấp"), ("mid", "tầng giữa"), ("high", "tầng cao"))


def amend3_tables(ev):
    """Bảng của amendment 3 (X1–X5) từ table.csv của run E3 → {tên tệp: Markdown kiểu Việt}; M1out ghi là M1-out."""
    t = pd.read_csv(pathlib.Path(ev) / "table.csv", low_memory=False)
    gop, x2s = dict(scope="all"), (("all", "gộp"), ("OpenHands", "OpenHands"), ("Terminus2", "Terminus2"), ("mini-SWE-agent", "mini-SWE-agent"))
    vi_scope = lambda s: "gộp" if s == "all" else s
    sgn = lambda x: str(x).replace("-", "−")  # vi_text chỉ đổi dấu trừ của số thập phân
    auc = {"auc_within": "A_trong", "auc_cross": "A_ngoài", "auc_pooled": "A_gộp", "w_within": "w", "auc_short": "A_ngắn"}
    h3 = {"sens6": "độ nhạy 6", "h_true": "H_thật", "h_fake": "H_giả", "d": "D", "s_fake": "τ giả trên S"}
    x4m = {"detect": "phát hiện", "premature": "báo sớm", "detect_within_3": "phát hiện-trong-3", "edd_median": "trung vị độ trễ"}
    x5m = {"pfa_task": "PFA theo trọng số task", "detect": "phát hiện", "premature": "báo sớm", "missed": "bỏ lỡ", "edd_median": "trung vị độ trễ",
           "f0_alarm": "báo động trên F⁰"}
    tabs = {
        "pl-x1": [grid(t, "X1: báo động theo tầng độ dài, phạm vi gộp", by_method(X_METHODS, section="x1", **gop),
                       [(f"{tl}: {ml}", dict(metric=f"{mm}_T_{tk}")) for tk, tl in X_TIERS
                        for mm, ml in (("pfa_run", "PFA trên S"), ("f_alarm", "báo động trên F⁺"), ("delta", "Δ"))]),
                  grid(t, "X1: trung vị T theo quần thể và tầng, phạm vi gộp", [(tl, dict(tier=tk)) for tk, tl in X_TIERS],
                       [(lab, dict(section="x1", method=None, metric="median_T", pop=p, **gop)) for p, lab in (("S", "S"), ("F+", "F⁺"), ("F0", "F⁰"))],
                       "Tầng"),
                  grid(t, "X1: Δ_tầng theo scaffold", [(f"{s}: {m}, α = {a}", dict(scope=s, method=m, alpha=a)) for s in AGENTS for a in ALPHAS for m in X_METHODS],
                       [(f"Δ {tl}", dict(section="x1", metric=f"delta_T_{tk}")) for tk, tl in X_TIERS], "Scaffold: phương pháp, α")],
        "pl-x2": [grid(t, "X2: AUROC trong nhóm (scaffold, task), phạm vi gộp", [(m, dict(method=m)) for m in X_METHODS],
                       [(lab, dict(section="x2", metric=k, alpha=None, **gop)) for k, lab in auc.items()]),
                  grid(t, "X2: AUROC theo scaffold", [(f"{lab}: {m}", dict(scope=s, method=m)) for s, lab in x2s[1:] for m in X_METHODS],
                       [(lab, dict(section="x2", metric=k, alpha=None)) for k, lab in auc.items()], "Scaffold: phương pháp")],
        "pl-x3": [grid(t, "X3: đối chứng cho độ nhạy 6", [(f"{vi_scope(s)}: {m}", dict(scope=s, method=m)) for s in ("all", *AGENTS) for m in ("M1", "M2", "M1out")],
                       [(lab, dict(section="x3", metric=k, alpha=None)) for k, lab in h3.items()], "Phạm vi: phương pháp"),
                  *(grid(t, f"X3: trung bình ℓ theo k − τ, phạm vi gộp ({sgn(lo)} đến {sgn(hi)})", [(m, dict(method=m)) for m in ("M1", "M2", "M1out")],
                         [(sgn(f"{j:+d}" if j else "0"), dict(section="x3", metric=f"prof_{j}", alpha=None, **gop)) for j in range(lo, hi + 1)])
                    for lo, hi in ((-15, -6), (-5, 4)))],
        "pl-x4": [grid(t, f"X4: {ml} khi dịch τ đi d step, phạm vi gộp", by_method(X_METHODS, section="x4", **gop),
                       [(f"d = {sgn(d)}", dict(metric=f"{mm}_d{d}")) for d in (-3, -2, -1, 0, 1, 2, 3)]) for mm, ml in x4m.items()]
                 + [grid(t, "X4: hiệu tỷ lệ phát hiện M1 − B0 khi dịch τ, phạm vi gộp", [(f"α = {a}", dict(alpha=a)) for a in ALPHAS],
                         [(f"d = {sgn(d)}", dict(section="x4", method="M1", ref="B0", metric=f"delta_detect_d{d}", **gop)) for d in (-3, -2, -1, 0, 1, 2, 3)], "α")],
        "pl-x5": [grid(t, "X5: M1-out", [(f"{vi_scope(s)}, α = {a}", dict(scope=s, alpha=a)) for a in ALPHAS for s in ("all", *AGENTS)],
                       [(lab, dict(section="x5", method="M1out", metric=k)) for k, lab in x5m.items()], "Phạm vi, α"),
                  grid(t, "X5: báo động trên run thất bại (F⁺ ∪ F⁰), hiệu phát hiện và hiệu độ trễ so với M1-out",
                       [(f"{vi_scope(s)}, α = {a}", dict(scope=s, alpha=a)) for a in ALPHAS for s in ("all", *AGENTS)],
                       [("M1: báo động trên run thất bại", dict(section="x5", method="M1", metric="fail_alarm")),
                        ("M1-out: báo động trên run thất bại", dict(section="x5", method="M1out", metric="fail_alarm")),
                        ("Δ phát hiện M1 − M1-out", dict(section="x5", method="M1", metric="delta_detect", ref="M1out")),
                        ("trung vị hiệu độ trễ M1 − M1-out", dict(section="x5", method="M1", metric="edd_diff_median", ref="M1out"))], "Phạm vi, α")],
        "bang-x": [grid(t, "Bảng 12. Phân tích khám phá X1–X2, phạm vi gộp", [(m, dict(method=m)) for m in X_METHODS],
                        [("X1, α = 0,1: Δ tầng thấp", dict(section="x1", alpha=0.1, metric="delta_T_low", **gop)),
                         ("X1, α = 0,1: Δ tầng giữa", dict(section="x1", alpha=0.1, metric="delta_T_mid", **gop)),
                         ("X2: A_trong", dict(section="x2", alpha=None, metric="auc_within", **gop)),
                         ("X2: A_ngắn", dict(section="x2", alpha=None, metric="auc_short", **gop))])],
    }
    src = f"Nguồn: `{ev}/table.csv`.\n\n"
    return {k: vi_text(re.sub(r"(### [^\n]*\n\n)", lambda m: m.group(1) + src, "\n".join(v))).replace("M1out", "M1-out") for k, v in tabs.items()}


def x_favourable(ev, e1):
    """Ô X mà phương pháp khác có điểm ước lượng (3 chữ số) thuận chiều hơn M1: tiêu chí mục 7.7 mở rộng sang metric X
    (báo cáo amendment 3, mục 8; chọn sau khi thấy E3, chỉ là phần trình bày). X5: M1 lấy từ E1, M1-out từ E3."""
    t, e = (pd.read_csv(pathlib.Path(d) / "table.csv", low_memory=False) for d in (ev, e1))
    v = lambda x, d=3: f"{x:.{d}f}".replace(".", ",").replace("-", "−")
    a_ = lambda a: "0,1" if a == 0.1 else "0,05"
    sgn = lambda d: str(d).replace("-", "−")
    out = [f"Nguồn: `{ev}/table.csv`; M1 ở X5: `{e1}/table.csv`.", ""]

    def line(label, vals, high, d=3):
        m1 = vals.pop("M1")
        hit = [f"{k} {v(x, d)}" for k, x in vals.items() if pd.notna(x) and (round(x, 3) > round(m1, 3) if high else round(x, 3) < round(m1, 3))]
        if hit:
            out.append(f"- {label}: M1 {v(m1, d)}; " + "; ".join(hit))

    row = lambda tab, **kw: one(tab, **kw)["mean"]
    xs = lambda **kw: {("M1-out" if m == "M1out" else m): row(t, method=m, **kw) for m in X_METHODS}
    out.append("X1, phạm vi gộp")
    for mm, high, lab in (("delta", True, "Δ {}"), ("pfa_run", False, "PFA trên S, {}")):
        for a in ALPHAS:
            for tk, tl in X_TIERS:
                line(f"α = {a_(a)}, " + lab.format(tl), xs(section="x1", scope="all", alpha=a, metric=f"{mm}_T_{tk}"), high)
    out += ["", "X2, phạm vi gộp"]
    for k, lab in (("auc_within", "A_trong"), ("auc_cross", "A_ngoài"), ("auc_pooled", "A_gộp"), ("auc_short", "A_ngắn")):
        line(lab, xs(section="x2", scope="all", alpha=None, metric=k), True)
    out += ["", "X4, phạm vi gộp"]
    for a in ALPHAS:
        for mm, high in (("detect", True), ("detect_within_3", True), ("premature", False), ("edd_median", False)):
            for d in range(-3, 4):
                line(f"α = {a_(a)}, {VI[mm]}, d = {sgn(d)}", xs(section="x4", scope="all", alpha=a, metric=f"{mm}_d{d}"), high,
                     1 if mm == "edd_median" else 3)
    out += ["", "X5, M1-out so với M1 (M1 lấy từ E1)"]
    x5 = ("pfa_run", "pfa_task", "pfa_s0", "detect", "premature", "missed", *(f"detect_within_{d}" for d in (0, 1, 3, 5, 10)), "edd_median", "edd_mean")
    for a in ALPHAS:
        for s in ("all", *AGENTS):
            for mm in x5 if s == "all" else ("pfa_task", "detect"):
                line(f"α = {a_(a)}, {VI.get(s, s)}, {VI[mm]}", {"M1": row(e, section="metric", method="M1", scope=s, alpha=a, metric=mm),
                     "M1-out": row(t, section="x5", method="M1out", scope=s, alpha=a, metric=mm)},
                     mm.startswith("detect"), 1 if mm.startswith("edd") else 3)
    out += ["", "X5, EDD ghép cặp M1 − M1-out lớn hơn 0"]
    for a in ALPHAS:
        for s in ("all", *AGENTS):
            r = one(t, section="x5", method="M1", ref="M1out", scope=s, alpha=a, metric="edd_diff_median")
            if r and r["mean"] > 0:
                out.append(f"- α = {a_(a)}, {VI.get(s, s)}: {v(r['mean'])} ± {v(r['sd'])} [{v(r['lo'])}; {v(r['hi'])}]")
    return "\n".join(out) + "\n"


def all_tables():
    return {"bang-du-lieu": data_table(E1), **{FILES[n]: md for n, md in paper_tables(E1_DIR, E2_DIR).items()},
            "bang-thuan-chieu": favourable_list(E1_DIR), **appendix_tables(E1_DIR), **amend3_tables(AM3_DIR),
            "pl-x-thuan-chieu": x_favourable(AM3_DIR, E1_DIR),
            "pl-moi-truong": env_table(E1_DIR, _load(CHECK).RUNS), "pl-cau-hinh": config_table(TUNES)}


def main():
    OUT.mkdir(exist_ok=True)
    for name, md in all_tables().items():
        (OUT / f"{name}.md").write_text(md, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
