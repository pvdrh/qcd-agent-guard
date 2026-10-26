"""Kiểm số liệu và khóa trích dẫn của bản thảo (design arXiv v1 §5.2, §6; plan arxiv-v1 Task 1).

Chạy từ gốc repo:
  python -I -X utf8 manuscript/scripts/check_numbers.py [tệp.md ...]
Mặc định kiểm manuscript/vi/*.md và manuscript/tables/*.md. Thoát mã 1 nếu có:
  - số không có trong nguồn; giá trị kèm CI không khớp hàng nào của nguồn; dấu chấm thập phân kiểu Anh;
  - claim (manuscript/claims.md) không lọc ra đúng 1 hàng, hoặc chuỗi kỳ vọng không có trong tệp;
  - ở tóm tắt, mở đầu, kết luận: số chưa được ghim bằng claim;
  - khóa trích dẫn thiếu trong refs.bib hoặc citations.md.
Nguồn chứa gần như mọi tỷ lệ 0,000–1,000 và mọi số nguyên dưới 1.000 (đo khi lập plan), nên kiểm "có trong nguồn" không
đủ cho các số này: số không kèm CI, không có claim thuộc hai loại đó được in ra để kiểm tay ở review vòng 1.
"""
import glob
import json
import pathlib
import re
import sys

import numpy as np
import pandas as pd

TEXT = [  # design §5.2; các tài liệu pre-registration thêm khi lập plan, cho số của thủ tục
    "docs/2026-10-22-p4-results/report.md",
    "docs/2026-10-22-p4-results/bang-chinh.md",
    "docs/2026-10-22-p4-results/phu-luc.md",
    "docs/2026-10-22-p4-results/llm-reference.md",
    "docs/2026-10-20-p1-data-pipeline/data-card.md",
    "docs/2026-10-21-p2-design/design.md",
    "docs/2026-10-20-p0-probe/preregistration-part-a.md",
    "docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md",
    "docs/2026-10-21-p2-design/preregistration-part-b.md",
    "docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md",
    "docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md",
]
NOTES = "docs/*-related-work-v2/*.md"  # ghi chú đọc full text: số "theo tác giả"
RUNS = ("results/p[34]-*/*/", "results/p1-describe-arxiv/*/")  # chỉ lấy run có code_dirty: false (CLAUDE.md §12); p1-describe-arxiv: run mô tả của #22
TABLES = {"e1": "results/p4-eval/20261022-201757_seed0/table.csv",
          "e2": "results/p4-latency/20261022-202514_seed0/table.csv",
          "p3": "results/p3-final/20261022-003359_seed0/table.csv",
          "d6": "results/p1-describe-arxiv/20261023-134848_seed0/table.csv",
          "am3": "results/p4-amend3-eval/20261026-113849_seed0/table.csv"}
STRICT = {"00-tom-tat.md", "01-mo-dau.md", "10-ket-luan.md"}  # mọi số phải có claim
ALLOW = {}  # số không có trong nguồn → lý do; thêm khi viết chương

CODE = re.compile(r"```.*?```|`[^`]*`|<!--.*?-->", re.S)
CITE = re.compile(r"\[[^\]]*@[^\]]*\]|\]\([^)]*\)")  # trích dẫn pandoc, đích của link
SKIP = re.compile(r"(?:§|#)\s?\d+(?:\.\d+)*|(?:[Bb]ảng|[Hh]ình|[Mm]ục|[Cc]hương|[Pp]hụ lục|[Pp]hần) \d+(?:\.\d+)*[a-z]?"
                  r"|\d{4}-\d{2}-\d{2}|\d+(?:\.\d+){2,}|\b\d{4}\.\d{4,5}(?:v\d+)?\b"  # tham chiếu, ngày, phiên bản, mã arXiv
                  r"|[αβ] ?(?:=|∈) ?\{?0,\d+(?:; ?0,\d+)*\}?")  # mức α, β đã đăng ký trước
NUM = re.compile(r"(?<![\w.,])(?:[1-9]\d{0,2}(?:\.\d{3})+|\d+)(?:,\d+)?(?![\w.,]*\d|\w)")
ENG = re.compile(r"(?<![\w.,])\d+\.\d+(?![\w.,]*\d|\w)")
TRI = re.compile(r"(?<![\w.,])([−-]?\d[\d.,]*?)(?: ± [\d.,]+)? \[([−-]?\d[\d.,]*?); ([−-]?\d[\d.,]*?)\]")
ANY = re.compile(r"(?<![\w.,])\d+(?:[.,]\d+)*(?!\w)")
KEY = re.compile(r"(?<![\w.])@([A-Za-z0-9_][\w:.\-/]*[A-Za-z0-9_])")
FIELD = re.compile(r"\{(\w+)(?::(\w+))?\}")
VALUE_COLS = ("mean", "pfa")


def blank(rx, text):
    """Xóa phần khớp nhưng giữ số dòng."""
    return rx.sub(lambda m: "\n" * m.group().count("\n") + " ", text)


def norm(tok):
    """Số viết kiểu Việt → chuỗi chuẩn: '2.765' → '2765', '0,033' → '0.033', '−0,012' → '-0.012'."""
    tok = tok.replace("−", "-")
    sign, tok = ("-", tok[1:]) if tok.startswith("-") else ("", tok)
    if "," in tok or re.fullmatch(r"[1-9]\d{0,2}(?:\.\d{3})+", tok):
        tok = tok.replace(".", "").replace(",", ".")
    return ("" if float(tok) == 0 else sign) + tok


def fmt(x, d):
    s = f"{x:.{d}f}"
    return s[1:] if s.startswith("-") and float(s) == 0 else s


def vi(x, spec):
    """Giá trị của claim theo kiểu Việt: {c} 3 chữ số, {c:5} 5 chữ số, {c:i} số nguyên có dấu chấm hàng nghìn."""
    if spec == "i":
        return f"{int(round(x)):,}".replace(",", ".")
    return fmt(x, int(spec or 3)).replace(".", ",").replace("-", "−")


def text_values(text):
    """Mọi số trong văn bản nguồn, đọc theo cả kiểu Việt lẫn kiểu Anh khi hợp lệ."""
    for tok in ANY.findall(text):
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})*,\d+|\d+(?:,\d+)?|\d{1,3}(?:\.\d{3})+", tok):
            yield float(tok.replace(".", "").replace(",", "."))
        if re.fullmatch(r"\d+\.\d+", tok):
            yield float(tok)


def json_values(obj):
    if isinstance(obj, bool):
        return
    if isinstance(obj, (int, float)):
        yield float(obj)
    elif isinstance(obj, str):
        yield from text_values(obj)
    elif isinstance(obj, (dict, list)):
        for v in obj.values() if isinstance(obj, dict) else obj:
            yield from json_values(v)


def sources(text_paths, csv_paths, json_paths):
    """Trả (forms, triples): chuỗi số chấp nhận được (làm tròn 0–5 chữ số) và các bộ (giá trị, lo, hi) đã chuẩn hóa."""
    vals, triples = [], set()
    for p in text_paths:
        text = open(p, encoding="utf-8").read()
        vals += text_values(text)
        triples |= {tuple(norm(x) for x in m) for m in TRI.findall(text)}
    for p in csv_paths:
        t = pd.read_csv(p, low_memory=False)
        num = t.select_dtypes("number").to_numpy(dtype=float).ravel()
        vals += num[np.isfinite(num)].tolist()
        for c in VALUE_COLS:
            if {c, "lo", "hi"} <= set(t.columns):
                rows = t[[c, "lo", "hi"]].apply(pd.to_numeric, errors="coerce").dropna().to_numpy()
                triples |= {tuple(fmt(x, d) for x in row) for row in rows for d in range(1, 6)}
    for p in json_paths:
        vals += json_values(json.load(open(p, encoding="utf-8")))
    u = np.unique(np.abs(np.array(vals, dtype=float)))
    return {fmt(x, d) for x in u[np.isfinite(u)] for d in range(6)}, triples


def render_claims(path, tables):
    """Bảng claim (Tệp | Run | Lọc | Mẫu) → ({tệp: [chuỗi kỳ vọng]}, lỗi).

    Run là khóa của `tables` (lọc đúng 1 hàng rồi điền giá trị vào Mẫu) hoặc đường dẫn một tệp văn bản nguồn (Mẫu phải có nguyên văn trong tệp đó).
    """
    pinned, probs, cache = {}, [], {}
    lines = open(path, encoding="utf-8").read().splitlines() if pathlib.Path(path).exists() else []
    for line in lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) != 4 or cells[0] == "Tệp" or not cells[0].strip("-: "):
            continue
        f, run, flt, tpl = cells
        if run in tables:
            if run not in cache:
                cache[run] = pd.read_csv(tables[run], low_memory=False)
            t = cache[run]
            for k, v in (kv.split("=", 1) for kv in filter(None, (x.strip() for x in flt.split(";")))):
                k, v = k.strip(), v.strip()
                num = pd.to_numeric(pd.Series([v]), errors="coerce")[0]
                t = t[np.isclose(pd.to_numeric(t[k], errors="coerce"), num)] if not np.isnan(num) else t[t[k].astype(str) == v]
            if len(t) != 1:
                probs.append(f"claim {f} | {run} | {flt}: lọc ra {len(t)} hàng")
                continue
            text = FIELD.sub(lambda m: vi(t.iloc[0][m.group(1)], m.group(2)), tpl)
        elif tpl in open(run, encoding="utf-8").read():
            text = tpl
        else:
            probs.append(f"claim {f}: '{tpl}' không có trong {run}")
            continue
        pinned.setdefault(f, []).append(text)
    return pinned, probs


def check(md_paths, forms, triples, allow, pinned):
    """Trả (lỗi, cần kiểm tay); mỗi dòng dạng '<tệp>:<dòng>: ...'."""
    probs, weak = [], []
    for p in md_paths:
        name, raw = pathlib.Path(p).name, open(p, encoding="utf-8").read()
        prose, strict, mine = "tables" not in pathlib.Path(p).parts, name in STRICT, pinned.get(name, [])
        probs += [f"{p}: claim không có trong tệp: {c}" for c in mine if c not in " ".join(raw.split())]
        pin = re.compile("|".join(map(re.escape, mine))) if mine else None
        for i, line in enumerate(blank(SKIP, blank(CITE, blank(CODE, raw))).splitlines(), 1):
            at = f"{p}:{i}"
            line = blank(pin, line) if pin else line
            for m in TRI.finditer(line):
                if tuple(norm(x) for x in m.groups()) not in triples:
                    probs.append(f"{at}: giá trị kèm CI không khớp hàng nào của nguồn: {m.group()}")
            line = line if strict else blank(TRI, line)
            for m in ENG.finditer(line):
                if not re.fullmatch(r"[1-9]\d{0,2}(?:\.\d{3})+", m.group()):
                    probs.append(f"{at}: dấu chấm thập phân kiểu Anh: {m.group()}")
            for m in NUM.finditer(line):
                tok, n = m.group(), norm(m.group())
                if "." not in n and int(n) < 10 or n in allow:
                    continue
                if n not in forms:
                    probs.append(f"{at}: số không có trong nguồn: {tok}")
                elif strict:
                    probs.append(f"{at}: số ở tóm tắt, mở đầu, kết luận phải có claim: {tok}")
                elif prose and (int(float(n)) < 1000 if "." not in n else len(n.split(".")[1]) <= 4):
                    weak.append(f"{at}: {tok}")
    return probs, weak


def cite_problems(md_paths, bib, cits):
    """Trả (lỗi, số dòng 'chưa xác minh' trong citations.md)."""
    read = lambda p: open(p, encoding="utf-8").read() if pathlib.Path(p).exists() else ""
    bib_keys, cit_text = set(re.findall(r"@\w+\{([^,\s]+),", read(bib))), read(cits)
    cit_keys, probs = set(re.findall(r"`([^`]+)`", cit_text)), []
    for p in md_paths:
        for i, line in enumerate(blank(CODE, read(p)).splitlines(), 1):
            for k in KEY.findall(line):
                probs += [f"{p}:{i}: khóa trích dẫn thiếu trong {n}: @{k}" for n, keys in (("refs.bib", bib_keys), ("citations.md", cit_keys)) if k not in keys]
    return probs, sum("chưa xác minh" in l for l in cit_text.splitlines() if l.startswith("|"))


def main(argv):
    md = argv or sorted(glob.glob("manuscript/vi/*.md") + glob.glob("manuscript/tables/*.md"))
    runs = [r for g in RUNS for r in sorted(glob.glob(g)) if json.load(open(r + "params.json", encoding="utf-8")).get("code_dirty") is False]
    forms, triples = sources(TEXT + sorted(glob.glob(NOTES)), [r + "table.csv" for r in runs], [r + "params.json" for r in runs])
    pinned, probs = render_claims("manuscript/claims.md", TABLES)
    p2, weak = check(md, forms, triples, ALLOW, pinned)
    p3, unverified = cite_problems(md, "manuscript/refs.bib", "manuscript/citations.md")
    probs += p2 + p3
    print("\n".join(probs + [f"cần kiểm tay (không kèm CI, không có claim): {len(weak)}"] + ["  " + w for w in weak]))
    print(f"citation chưa xác minh: {unverified} | tệp: {len(md)} | run nguồn: {len(runs)} | claim: {sum(map(len, pinned.values()))} | lỗi: {len(probs)}")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
