"""Sinh bảng của bản thảo từ table.csv của run (design arXiv v1 §5.2; plan chương 06, C4).

Chạy từ gốc repo:
  python -I -X utf8 manuscript/scripts/make_tables.py
Ghi vào manuscript/tables/: bang-du-lieu.md (số run và task theo phạm vi × quần thể, section metric của E1; plan chương 06);
Bảng 1–8 của báo cáo P4 đổi sang kiểu Việt và danh sách mục 7 của báo cáo P4 (plan chương 07).
"""
import contextlib
import importlib.util
import io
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


def all_tables():
    return {"bang-du-lieu": data_table(E1), **{FILES[n]: md for n, md in paper_tables(E1_DIR, E2_DIR).items()},
            "bang-thuan-chieu": favourable_list(E1_DIR)}


def main():
    OUT.mkdir(exist_ok=True)
    for name, md in all_tables().items():
        (OUT / f"{name}.md").write_text(md, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
