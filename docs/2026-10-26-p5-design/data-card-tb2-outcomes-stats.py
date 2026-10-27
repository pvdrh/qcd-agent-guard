"""Số liệu của data-card-tb2.md (phần kết cục, đợt 2), tính lại từ run tải. Chỉ đếm nhãn, lý do, task, fold; không tính thống kê M1/B0.

  python -I -X utf8 docs/2026-10-26-p5-design/data-card-tb2-outcomes-stats.py <run đợt 2> <run đợt 1> <thư mục job có các trial>
"""
import json, pathlib, sys, collections, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))  # -I không thêm thư mục nào; thêm gốc repo (đáng tin)
from qcd import tb2, claude_code

out_dir, ses_dir, root = map(pathlib.Path, sys.argv[1:4])
d = pd.read_csv(out_dir / "table.csv", keep_default_na=False, na_values=[""], dtype={"pop": str, "excluded": str, "exception": str})
d["pop"], d["excluded"], d["exception"] = d["pop"].fillna(""), d["excluded"].fillna(""), d["exception"].fillna("")
print("trials", len(d), "stage-1 run:", ses_dir.name)

print("== (a) phân loại kết cục")
print("S", int((d["pop"] == "S").sum()), "F", int((d["pop"] == "F").sum()), "excluded", int((d.excluded != "").sum()))
print("excluded by reason", d[d.excluded != ""].excluded.value_counts().to_dict())
print("exception | pop S", d[d["pop"] == "S"].exception.value_counts().to_dict())
print("exception | pop F", d[d["pop"] == "F"].exception.value_counts().to_dict())
print("exception | excluded", d[d.excluded != ""].exception.value_counts().to_dict())
print("excluded reason x exception", d[d.excluded != ""].groupby(["excluded", "exception"]).size().to_dict())

print("== (b) loại cấu trúc (G1.6/G1.7)")
nosess = ~d.has_session.astype(bool)
perr = d.parse_error.notna() & (d.parse_error.astype(str) != "")
rep = d[~nosess & ~perr]
zero = {t for t in rep.trial if sum(len(s) for _, s in tb2.claude_code.runs_steps(tb2.main_runs(root / t)[0])) == 0}
print("no session", int(nosess.sum()), "| parse_error", int(perr.sum()), "| 0 steps", len(zero), "| replay set", len(rep))
mx = max((p.stat().st_size for t in rep.trial for p in tb2.main_sessions(root / t)), default=0)
print("largest main-session file bytes", mx)
d["struct_excl"] = nosess | perr | d.trial.isin(zero)

print("== (c) chồng lấn và tổng")
oe = d.excluded != ""
print("excluded on both outcome and structure", int((oe & d.struct_excl).sum()), "| outcome only", int((oe & ~d.struct_excl).sum()),
      "| structure only", int((~oe & d.struct_excl).sum()), "| total excluded", int((oe | d.struct_excl).sum()))

print("== (d) quần thể đánh giá")
ev = d[~oe & ~d.struct_excl]
for p in "SF":
    e = ev[ev["pop"] == p]
    print(p, "trials", len(e), "tasks", e.task_name.nunique())
sf = ev[ev["pop"] == "S"].groupby("fold").task_name.nunique()
print("tasks with >=1 S per fold", {int(k): int(v) for k, v in sf.items()}, "total", int(ev[ev["pop"] == "S"].task_name.nunique()))
print("tasks with >=1 F", int(ev[ev["pop"] == "F"].task_name.nunique()))

print("== (e) n hiệu chỉnh theo lượt")
st = ev[ev["pop"] == "S"].drop_duplicates("task_name")
for j in range(5):
    n = int((st.fold != j).sum())
    print(f"j={j} n_j={n} n>=9 (alpha 0.1): {n >= 9} | n>=19 (alpha 0.05): {n >= 19}")

print("== (f) fallback exception.txt")
fb = both = same = 0
for t in d.trial:
    rp, ep = root / t / "result.json", root / t / "exception.txt"
    rt = rp.read_text(encoding="utf-8", errors="replace") if rp.exists() else None
    et = ep.read_text(encoding="utf-8", errors="replace") if ep.exists() else None
    prim = None
    try:
        e = (json.loads(rt) if rt else {}).get("exception_info") or {}
        if isinstance(e.get("exception_type"), str) and e["exception_type"]:
            prim = e["exception_type"].rsplit(".", 1)[-1]
    except (ValueError, AttributeError):
        pass
    m = tb2.EXC_LINE.findall(et) if et and et.strip() else None
    alt = (m[-1].rsplit(".", 1)[-1] if m else "unknown") if m is not None or (et and et.strip()) else None
    if prim is None and alt is not None:
        fb += 1
    if prim is not None and alt is not None:
        both += 1
        same += prim == alt
print("classified via fallback (no result.json type, exception.txt non-empty)", fb)
print("both sources present", both, "| fallback type == result.json type", same)
