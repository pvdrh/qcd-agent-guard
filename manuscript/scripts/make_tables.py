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
            lines[i] = re.sub(r"[A-Za-z_][\w']*", lambda m: VI.get(m.group(), m.group()), lines[i])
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
                                [(f"α = {a}", dict(section="pfa_expected", alpha=a)) for a in ALPHAS], "Scaffold")],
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


def all_tables():
    return {"bang-du-lieu": data_table(E1), **{FILES[n]: md for n, md in paper_tables(E1_DIR, E2_DIR).items()},
            "bang-thuan-chieu": favourable_list(E1_DIR), **appendix_tables(E1_DIR),
            "pl-moi-truong": env_table(E1_DIR, _load(CHECK).RUNS)}


def main():
    OUT.mkdir(exist_ok=True)
    for name, md in all_tables().items():
        (OUT / f"{name}.md").write_text(md, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
