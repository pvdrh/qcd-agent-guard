"""Số liệu của data-card-tb2.md (phần cấu trúc, đợt 1), tính lại từ run tải.

  python -I -X utf8 docs/2026-10-26-p5-design/data-card-tb2-stats.py results/p5-download/20261027-102718_seed0/table.csv [config.json của job]
"""
import json, sys, collections, pandas as pd
d = pd.read_csv(sys.argv[1])
def agg(col):
    c = collections.Counter()
    for s in d[col].fillna("{}"):
        c.update(json.loads(s))
    return dict(sorted(c.items(), key=lambda kv: -kv[1]))
ok = d[d.has_session & d.parse_error.isna()]
print("trials", len(d), "has_session", int(d.has_session.sum()), "ok_replay", len(ok))
print("parse_error", d.parse_error.value_counts().to_dict(), "sub_parse_error", d.sub_parse_error.value_counts().to_dict())
for c in "n_calls n_rejected n_validation n_permission n_interrupted n_no_result n_sub_calls n_sub_files n_main_files n_runs n_batches n_sub_batches n_dup_tool_use n_shell_err_noexit n_compact".split():
    print(c, int(d[c].sum()))
print("n_runs>1", int((d.n_runs > 1).sum()), "n_main_files>1", int((d.n_main_files > 1).sum()), "n_compact>0", int((d.n_compact > 0).sum()))
print("validation_tools", agg("validation_tools"))
print("errors_kept", agg("errors_kept"))
print("shell_noexit_heads", agg("shell_noexit_heads"))
print("tools", agg("tools"))
print("versions", d.versions.fillna("").value_counts().to_dict())
N = int((ok.n_runs + ok.n_batches + ok.n_sub_batches).sum())
print("N", N, "E_s", N * 0.191 * 3, "E_h", N * 0.191 * 3 / 3600)
if len(sys.argv) > 2:  # M8: mọi khóa có "version" hoặc "harbor" trong config.json của job (đọc bằng json, dữ liệu không đáng tin)
    def walk(o, pre=""):
        if isinstance(o, dict):
            for k, v in o.items(): walk(v, f"{pre}.{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, f"{pre}[{i}]")
        elif "version" in pre.lower() or "harbor" in pre.lower():
            print("config", pre, "=", repr(o))
    walk(json.load(open(sys.argv[2], encoding="utf-8")))
