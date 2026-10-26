"""Script kiểm số liệu và khóa trích dẫn của bản thảo (design arXiv v1 §5.2, §6; plan arxiv-v1 Task 1)."""
import importlib.util
import pathlib

import pandas as pd
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_numbers", ROOT / "manuscript" / "scripts" / "check_numbers.py")
cn = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cn)


def _src(tmp_path):
    (tmp_path / "t.csv").write_text("section,ref,alpha,mean,lo,hi,p_holm,n_runs\n"
                                    "test,A4,0.05,0.0331,0.0121,0.0544,0.011283,\n"
                                    "test,B0,0.05,0.0412,0.0213,0.0611,0.000102,\n"
                                    "metric,,0.1,-0.0123,-0.0301,0.0049,,2765\n", encoding="utf-8")
    (tmp_path / "note.md").write_text("Theo tác giả: bắt 42,3% thất bại; 21,88 ms; 49 feature.\n", encoding="utf-8")
    (tmp_path / "params.json").write_text('{"reps": 10000, "note": "CPU 3,5%", "sha": "05b8d175975465be"}', encoding="utf-8")
    return cn.sources([tmp_path / "note.md"], [tmp_path / "t.csv"], [tmp_path / "params.json"])


def _check(tmp_path, text, name="ch.md", allow=None, pinned=None):
    (tmp_path / name).write_text(text, encoding="utf-8")
    return cn.check([tmp_path / name], *_src(tmp_path), allow or {}, pinned or {})


def test_numbers_from_sources_pass_in_vietnamese_format(tmp_path):
    probs, _ = _check(tmp_path, "Có 2.765 run, 10.000 lần rút; Δ = 0,033 [0,012; 0,054]; Δ = −0,012 [−0,030; 0,005];\n"
                                "p Holm = 0,01128; độ trễ 21,88 ms; CPU 3,5%; theo tác giả 42,3%.\n")
    assert probs == []


def test_planted_wrong_number_is_reported_with_its_line(tmp_path):
    probs, _ = _check(tmp_path, "Dòng một.\nCó 2.766 run.\n")
    assert len(probs) == 1 and "ch.md:2" in probs[0] and "2.766" in probs[0]


def test_value_with_ci_must_match_one_source_row(tmp_path):
    probs, _ = _check(tmp_path, "PFA 0,033 [0,012; 0,055]. Δ = 0,012 [−0,030; 0,005].\n")
    assert len(probs) == 2 and all("CI" in p for p in probs)


def test_weakly_checked_numbers_are_listed_for_manual_check(tmp_path):
    """Nguồn chứa gần như mọi tỷ lệ 0,000–1,000 và mọi số nguyên < 1.000: chỉ liệt kê, không tính là đã kiểm."""
    probs, weak = _check(tmp_path, "Tỷ lệ 0,033; 21,88 ms; 49 feature; 2.765 run; p = 0,01128; Δ = 0,033 [0,012; 0,054].\n")
    assert probs == [] and [w.split(": ")[-1] for w in weak] == ["0,033", "21,88", "49"]


def test_english_decimal_point_is_reported_once(tmp_path):
    probs, _ = _check(tmp_path, "α = 0.05 và tỷ lệ 0.033; δ = 1.5.\n")
    assert len(probs) == 3 and all("kiểu Anh" in p for p in probs)


def test_references_code_citations_dates_versions_and_small_integers_are_skipped(tmp_path):
    text = ("RQ1 ở mục 4.2, Bảng 12, Hình 10, §5.2, #21, 3 seed, ngày 2026-10-22, `results/p4-eval/20261022-201757_seed0`,\n"
            "[@page1954, tr. 100], arXiv 2608.27808v2, ruff 0.15.12, máy i5-8300H, P4-D10, E9.1, α = 0,05, β = 0,1, α ∈ {0,05; 0,1}.\n"
            "```\nx = 12345\n```\n<!-- ghi chú 777 -->\n")
    assert _check(tmp_path, text) == ([], [])


def test_allowlist_needs_the_exact_number(tmp_path):
    probs, _ = _check(tmp_path, "Năm 2026, có 4.900 feature.\n", allow={"2026": "năm"})
    assert len(probs) == 1 and "4.900" in probs[0]


def test_claim_pins_a_value_to_its_row_and_file(tmp_path):
    _src(tmp_path)
    (tmp_path / "claims.md").write_text("| Tệp | Run | Lọc | Mẫu |\n|---|---|---|---|\n"
                                        "| ch.md | e1 | section=test; ref=A4; alpha=0.05 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |\n"
                                        "| ch.md | e1 | section=metric | {n_runs:i} run |\n", encoding="utf-8")
    pinned, cprobs = cn.render_claims(tmp_path / "claims.md", {"e1": tmp_path / "t.csv"})
    assert cprobs == [] and pinned["ch.md"] == ["Δ = 0,033 [0,012; 0,054], p Holm = 0,01128", "2.765 run"]
    ok, _ = _check(tmp_path, "Với A4, Δ = 0,033 [0,012; 0,054], p Holm = 0,01128 trên 2.765 run.\n", pinned=pinned)
    swapped, _ = _check(tmp_path, "Với A4, Δ = 0,041 [0,021; 0,061], p Holm = 0,00010 trên 2.765 run.\n", pinned=pinned)
    assert ok == [] and len(swapped) == 1 and "claim" in swapped[0]


def test_claim_filter_must_select_exactly_one_row_and_literal_must_be_in_its_source(tmp_path):
    _src(tmp_path)
    (tmp_path / "claims.md").write_text("| Tệp | Run | Lọc | Mẫu |\n|---|---|---|---|\n"
                                        "| ch.md | e1 | section=test | {mean} |\n"
                                        f"| ch.md | {(tmp_path / 'note.md').as_posix()} |  | 42,3% |\n"
                                        f"| ch.md | {(tmp_path / 'note.md').as_posix()} |  | 43,2% |\n", encoding="utf-8")
    pinned, cprobs = cn.render_claims(tmp_path / "claims.md", {"e1": tmp_path / "t.csv"})
    assert len(cprobs) == 2 and "2 hàng" in cprobs[0] and "43,2%" in cprobs[1] and pinned["ch.md"] == ["42,3%"]


def test_headline_files_need_every_checked_number_pinned(tmp_path):
    probs, weak = _check(tmp_path, "Phát hiện 0,033 trên 2.765 run.\n", name="00-tom-tat.md", pinned={"00-tom-tat.md": ["2.765 run"]})
    assert weak == [] and len(probs) == 1 and "0,033" in probs[0] and "claim" in probs[0]


def test_cite_keys_must_be_in_bib_and_citation_table(tmp_path):
    (tmp_path / "refs.bib").write_text("@article{page1954,\n  title={Continuous inspection schemes}}\n@misc{lee2026,\n}\n", encoding="utf-8")
    (tmp_path / "citations.md").write_text("| Khóa | Trạng thái |\n|---|---|\n| `page1954` | user đã tra (2026-10-30) |\n"
                                           "| `lee2026` | chưa xác minh |\n", encoding="utf-8")
    (tmp_path / "ch.md").write_text("Theo [@page1954; @lee2026, tr. 3], và @kim2026 cho rằng; email a@b.com; `@pytest.fixture`.\n",
                                    encoding="utf-8")
    probs, unverified = cn.cite_problems([tmp_path / "ch.md"], tmp_path / "refs.bib", tmp_path / "citations.md")
    assert len(probs) == 2 and all("kim2026" in p for p in probs) and unverified == 1


def test_manuscript_passes_number_and_cite_checks(monkeypatch):
    """AX-2: các chương đã có trong manuscript/vi qua được script kiểm; chưa có chương nào thì bỏ qua."""
    if not list((ROOT / "manuscript" / "vi").glob("*.md")):
        pytest.skip("chưa có chương nào")
    monkeypatch.chdir(ROOT)
    assert cn.main([]) == 0


def _load(*parts):
    """Nạp một script theo đường dẫn khi test cần; script chưa có thì chỉ test đó lỗi."""
    spec = importlib.util.spec_from_file_location(parts[-1].removesuffix(".py"), ROOT.joinpath(*parts))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def mt():
    return _load("manuscript", "scripts", "make_tables.py")


COUNTS = (("pfa_run", 1214, 502), ("detect", 1012, 271), ("f0_alarm", 539, 236))


def _e1(tmp_path, scopes, counts=COUNTS):
    """table.csv tối giản: mỗi (metric, phạm vi) lặp ở 2 phương pháp × 2 mức α với cùng số đếm."""
    rows = [{"section": "metric", "method": me, "alpha": a, "metric": metric, "scope": scope, "n_runs": n, "n_tasks": k}
            for me in ("M1", "B0") for a in (0.05, 0.1) for scope in scopes for metric, n, k in counts]
    p = tmp_path / "e1.csv"
    pd.DataFrame(rows).to_csv(p, index=False)
    return p


def test_data_table_writes_runs_and_tasks_per_scope_in_vietnamese_format(tmp_path, mt):
    out = mt.data_table(_e1(tmp_path, [s for s, _ in mt.SCOPES]))
    assert "| Gộp | 1.214 (502) | 1.012 (271) | 539 (236) |" in out
    assert len(out.splitlines()) == 2 + len(mt.SCOPES)


def test_data_table_rejects_counts_that_differ_between_methods(tmp_path, mt):
    p = _e1(tmp_path, [s for s, _ in mt.SCOPES])
    t = pd.read_csv(p)
    t.loc[0, "n_runs"] = 1213
    t.to_csv(p, index=False)
    with pytest.raises(ValueError, match="pfa_run"):
        mt.data_table(p)


def test_committed_data_table_matches_e1(monkeypatch, mt):
    """Bảng trong manuscript/tables/ phải trùng bảng sinh lại từ table.csv của E1 (plan tổng §5.2)."""
    monkeypatch.chdir(ROOT)
    assert (ROOT / "manuscript" / "tables" / "bang-du-lieu.md").read_text(encoding="utf-8") == mt.data_table(mt.E1)


@pytest.fixture
def da():
    return _load("docs", "2026-10-23-arxiv-ch06", "scripts", "describe_arxiv.py")


def test_describe_counts_tau_violations_on_every_row_and_lengths_only_on_kept_runs(da):
    """#22: τ > step_count đếm trên mọi dòng manifest; độ dài run chỉ tính trên run được giữ."""
    runs = pd.DataFrame({"agent": ["A", "A", "A", "B", "B", "B"],
                         "pop": ["S", "F+", "F+", "S", "F0", "S"],
                         "tau": pd.array([None, 3, 41, None, None, None], dtype="Int64"),
                         "step_count": [10, 8, 40, 6, 5, 7],
                         "n_steps": pd.array([10, 8, 40, 6, 5, 7], dtype="Int64"),
                         "include": [True, True, False, True, True, False]})
    v = {(r["section"], r["scope"], r["metric"]): r["value"] for r in da.describe(runs)}
    assert v[("tau_check", "manifest", "tau_gt_step_count")] == 1
    assert v[("length", "all", "F+_median")] == 8 and v[("length", "all", "F+_n")] == 1
    assert v[("length", "all", "S_median")] == 8 and v[("length", "all", "S_q90")] == 9.6
    assert v[("length", "B", "S_n")] == 1


@pytest.fixture
def mf():
    return _load("manuscript", "scripts", "make_figures.py")


def test_vi_text_converts_decimals_minus_and_thousands_outside_code(mt):
    s = "| B1' | 0.089 ± 0.004 [-0.003; 0.108] | -0.000 | 119225 | `results/p4-eval/20261022-201757_seed0` |"
    assert mt.vi_text(s) == "| B1' | 0,089 ± 0,004 [−0,003; 0,108] | 0,000 | 119.225 | `results/p4-eval/20261022-201757_seed0` |"


def test_paper_tables_are_the_eight_p4_tables_with_the_same_numbers(monkeypatch, mt):
    """Bảng 1–8 của báo cáo P4, chỉ đổi định dạng: mọi số của bảng mới trùng số của bảng cùng số trong bang-chinh.md."""
    monkeypatch.chdir(ROOT)
    ours = mt.paper_tables(mt.E1_DIR, mt.E2_DIR)
    assert sorted(ours) == list(range(1, 9))
    p4 = mt.p4_sections(open(mt.P4_TABLES, encoding="utf-8").read())
    for n, md in ours.items():
        assert mt.numbers(md, vi=True) == mt.numbers(p4[n], vi=False), n


def test_favourable_list_values_are_those_of_the_p4_report(monkeypatch, mt):
    """Phần giá trị của mỗi dòng (sau dấu hai chấm cuối) có nguyên văn trong báo cáo P4 §7."""
    monkeypatch.chdir(ROOT)
    report = open("docs/2026-10-22-p4-results/report.md", encoding="utf-8").read()
    lines = [l for l in mt.favourable_list(mt.E1_DIR).splitlines() if l.startswith("- ")]
    assert len(lines) > 20 and all(l.rsplit(": ", 1)[1] in report for l in lines)


def test_committed_tables_match_regenerated(monkeypatch, mt):
    monkeypatch.chdir(ROOT)
    for name, md in mt.all_tables().items():
        assert (ROOT / "manuscript" / "tables" / f"{name}.md").read_text(encoding="utf-8") == md, name


def test_one_returns_the_single_matching_row_and_rejects_duplicates(mt):
    t = pd.DataFrame({"section": ["a", "a", "b"], "alpha": [0.1, 0.05, None], "mean": [1.0, 2.0, 3.0]})
    assert mt.one(t, section="a", alpha=0.1)["mean"] == 1.0
    assert mt.one(t, section="b", alpha=None)["mean"] == 3.0
    assert mt.one(t, section="c") is None
    with pytest.raises(ValueError, match="2 hàng"):
        mt.one(t, section="a")


def test_grid_puts_each_row_value_under_its_column(mt):
    t = pd.DataFrame({"method": ["M1", "M1", "B0"], "metric": ["x", "y", "x"], "mean": [0.1, 0.2, 0.3],
                      "sd": [0.01, 0.02, 0.03], "lo": [0.0] * 3, "hi": [0.5] * 3})
    md = mt.grid(t, "T", [("M1", dict(method="M1")), ("B0", dict(method="B0"))], [("x", dict(metric="x")), ("y", dict(metric="y"))])
    assert md.startswith("### T\n")
    assert "| M1 | 0.100 ± 0.010 [0.000; 0.500] | 0.200 ± 0.020 [0.000; 0.500] |" in md
    assert "| B0 | 0.300 ± 0.030 [0.000; 0.500] | — |" in md


def _cell(md, row, col):
    """Ô (hàng, cột) ở bảng con đầu tiên có cả hàng và cột đó."""
    for block in md.split("### ")[1:]:
        lines = [l for l in block.splitlines() if l.startswith("|")]
        head = [c.strip() for c in lines[0].strip("|").split("|")]
        for l in lines[2:]:
            cells = [c.strip() for c in l.strip("|").split("|")]
            if cells[0] == row and col in head:
                return cells[head.index(col)]
    raise KeyError((row, col))


def test_appendix_tables_put_values_checked_in_chapters_07_08_under_their_labels(monkeypatch, mt):
    """Số đã đối chiếu ở chương 07, 08 phải nằm đúng hàng, đúng cột: bắt lỗi nhãn lệch bộ lọc."""
    monkeypatch.chdir(ROOT)
    tabs = mt.appendix_tables(mt.E1_DIR)
    assert _cell(tabs["pl-do-nhay-5"], "M1, α = 0,1", "5a: B0 không thể báo động").endswith("[0,146; 0,215]")
    assert _cell(tabs["pl-do-nhay-5"], "M1, α = 0,1", "5b: T > 49").endswith("[0,361; 0,485]")
    assert _cell(tabs["pl-do-nhay-7"], "M1, α = 0,1", "phát hiện").endswith("[0,232; 0,341]")
    assert _cell(tabs["pl-do-nhay-7"], "B0, α = 0,1", "phát hiện").endswith("[0,187; 0,281]")
    assert _cell(tabs["pl-do-nhay-9-vi-tri"], "M1, α = 0,1", "(0; 0,1]").startswith("0,000")
    for m in ("M1", "M2", "B0", "B1", "B2", "B3", "B4"):  # mục 8.1: phát hiện-trong-3 là 0,014–0,020 ở α = 0,1
        assert 0.014 <= float(_cell(tabs["pl-phat-hien-trong-d"], f"{m}, α = 0,1", "d = 3").split()[0].replace(",", ".")) <= 0.020, m


def test_amend3_tables_put_values_under_their_labels(monkeypatch, mt):
    """Ô của bảng X lấy đúng hàng của run E3: bắt lỗi nhãn lệch bộ lọc."""
    monkeypatch.chdir(ROOT)
    tabs = mt.amend3_tables(mt.AM3_DIR)
    t = pd.read_csv(pathlib.Path(mt.AM3_DIR) / "table.csv", low_memory=False)
    fmt = lambda **kw: mt.vi_text(mt._load(mt.RENDER).fmt(mt.one(t, **kw)))
    assert _cell(tabs["pl-x2"], "M1", "A_trong") == fmt(section="x2", method="M1", scope="all", alpha=None, metric="auc_within")
    assert _cell(tabs["pl-x1"], "M1, α = 0,1", "tầng thấp: Δ") == fmt(section="x1", method="M1", scope="all", alpha=0.1, metric="delta_T_low")
    assert _cell(tabs["pl-x1"], "OpenHands: M1, α = 0,1", "Δ tầng thấp") == fmt(section="x1", method="M1", scope="OpenHands", alpha=0.1, metric="delta_T_low")
    assert _cell(tabs["pl-x3"], "gộp: M1-out", "D") == fmt(section="x3", method="M1out", scope="all", alpha=None, metric="d")
    assert _cell(tabs["pl-x4"], "M1, α = 0,1", "d = −3") == fmt(section="x4", method="M1", scope="all", alpha=0.1, metric="detect_d-3")
    assert _cell(tabs["pl-x5"], "gộp, α = 0,1", "báo động trên F⁰") == fmt(section="x5", method="M1out", scope="all", alpha=0.1, metric="f0_alarm")
    assert set(tabs) == {"pl-x1", "pl-x2", "pl-x3", "pl-x4", "pl-x5", "bang-x"}


def test_appendix_cells_hold_only_numbers_of_the_p4_appendix(monkeypatch, mt):
    """Ô dữ liệu (bỏ cột nhãn, bỏ dòng tiêu đề) chỉ chứa số có trong phụ lục P4, vì cùng sinh từ hàng E1 bằng cùng hàm fmt."""
    monkeypatch.chdir(ROOT)
    p4 = set(mt.numbers(open(mt.P4_APPX, encoding="utf-8").read(), vi=False))
    for name, md in mt.appendix_tables(mt.E1_DIR).items():
        lines = md.splitlines()
        rows = [l for i, l in enumerate(lines) if l.startswith("| ") and not (i + 1 < len(lines) and lines[i + 1].startswith("|---"))]
        cells = "\n".join("| " + " | ".join(r.strip("|").split("|")[1:]) + " |" for r in rows)
        assert set(mt.numbers(cells, vi=True)) <= p4, name


def test_generated_tables_keep_one_cell_per_header_column(monkeypatch, mt):
    """Mọi dòng của mỗi bảng sinh có đúng số ô của dòng tiêu đề; dấu | trong nhãn (|τ̂ − τ|) phải được escape."""
    import re
    monkeypatch.chdir(ROOT)
    for name, md in mt.all_tables().items():
        for block in md.split("### "):
            rows = [re.split(r"(?<!\\)\|", l.strip())[1:-1] for l in block.splitlines() if l.startswith("|")]
            assert all(len(r) == len(rows[0]) for r in rows), name


def test_config_table_reads_the_configuration_selected_at_each_outer_fold(monkeypatch, mt):
    """Cấu hình đã chọn lấy từ selected và configs của params.json các run tune (P3, ablation P4)."""
    monkeypatch.chdir(ROOT)
    md = mt.config_table(mt.TUNES)
    assert [_cell(md, f"M1, outer {o}", "c") for o in range(5)] == ["3", "∞", "∞", "3", "∞"]
    assert {_cell(md, f"M1, outer {o}", "δ") for o in range(5)} == {"0"}
    assert _cell(md, "B3, outer 2", "Kênh") == "e+m" and _cell(md, "B3, outer 0", "Kênh") == "e+m+x"
    assert (_cell(md, "B4, outer 0", "Terminus2"), _cell(md, "B4, outer 0", "OpenHands")) == ("2", "4")
    assert _cell(md, "B2, outer 2", "p1") == "MLE" and _cell(md, "B2, outer 0", "Ước lượng") == "theo scaffold"
    assert _cell(md, "A3, outer 1", "c") in ("3", "∞")
    # M1-out (amendment 3, run T1): cấu hình số 12, 4, 3, 8, 5 ở outer 0–4
    assert [_cell(md, f"M1-out, outer {o}", "c") for o in range(5)] == ["∞", "∞", "∞", "3", "∞"]
    assert (_cell(md, "M1-out, outer 1", "δ"), _cell(md, "M1-out, outer 4", "`num_leaves`")) == ("0,5", "63")
    # mỗi bảng con chỉ dẫn các run tune có hàng trong bảng đó
    import re
    src = {b.split("\n", 1)[0]: re.findall(r"`([^`]+)/params\.json`", b) for b in md.split("### ")[1:]}
    assert src["Cấu hình đã chọn: M2"] == [mt.TUNES[1]]
    assert src["Cấu hình đã chọn: các biến thể dùng LightGBM"] == [mt.TUNES[0], mt.TUNES[2], mt.TUNES[3]]


def test_x_favourable_list_is_the_list_of_the_amendment_3_report(monkeypatch, mt):
    """Phụ lục G: danh sách ô X có số thuận chiều hơn M1 sinh lại đúng từng dòng của báo cáo amendment 3, mục 8."""
    monkeypatch.chdir(ROOT)
    report = open("docs/2026-10-26-amendment-3/report.md", encoding="utf-8").read()
    want = [l for l in report.split("**Danh sách.**", 1)[1].split("\n## 9.", 1)[0].splitlines() if l.startswith("- ")]
    got = [l for l in mt.x_favourable(mt.AM3_DIR, mt.E1_DIR).splitlines() if l.startswith("- ")]
    assert "- α = 0,1, Δ tầng thấp: M1 0,062; M2 0,074; B4 0,079" in got
    assert "- A_ngắn: M1 0,330; B1 0,466; B2 0,443; M1-out 0,374" in got
    assert "- α = 0,05, SWE-agent, PFA theo trọng số task: M1 0,038; M1-out 0,000" in got
    assert "- α = 0,1, mini-SWE-agent: 1,400 ± 0,548 [0,100; 2,000]" in got
    assert len(want) == 75 and got == want


def test_cells_with_point_pfa_above_alpha_are_the_nine_of_the_p4_report(monkeypatch, mt):
    """Bảng con "PFA điểm > α" của Bảng A5 gồm đúng 9 ô mà báo cáo P4 liệt kê (M1, M2, B0–B4 × 4 scaffold × 2 mức α)."""
    monkeypatch.chdir(ROOT)
    md = mt.appendix_tables(mt.E1_DIR)["pl-pfa-ky-vong"].split("### ")[2]
    rows = [l for l in md.splitlines() if l.startswith("| ") and "---" not in l][1:]
    assert len(rows) == 9
    assert _cell("### " + md, "M1, Terminus2, α = 0,05", "PFA theo trọng số task").endswith("[0,024; 0,093]")


def test_appendix_lists_every_feature_and_every_fragment_unsafe_ruff_code():
    """Mục A.2 của phụ lục liệt kê đủ 49 feature của code (p_kind_* tính là 9); mục A.3 liệt kê đúng các mã của FRAGMENT_UNSAFE."""
    import re
    from qcd.features import FEATURES, KINDS
    from qcd.textops import FRAGMENT_UNSAFE
    text = (ROOT / "manuscript" / "vi" / "phu-luc.md").read_text(encoding="utf-8")
    a2 = text.split("### A.2", 1)[1].split("\n### ", 1)[0]
    a3 = text.split("### A.3", 1)[1].split("\n## ", 1)[0]
    names = set(re.findall(r"`([prat]_[a-z0-9_]+)`", a2)) | ({f"p_kind_{k}" for k in KINDS} if "`p_kind_*`" in a2 else set())
    assert names == set(FEATURES)
    assert set(re.findall(r"`(F\d{3}|invalid-syntax)`", a3)) == set(FRAGMENT_UNSAFE)


def test_fig3_data_reads_pooled_pfa_and_detection_for_every_method_and_alpha(tmp_path, mf):
    rows = [{"section": "metric", "scope": "all", "method": k, "alpha": a, "metric": met, "mean": 0.1 + i / 100, "lo": 0.05, "hi": 0.2}
            for i, k in enumerate(mf.METHODS) for a in (0.1, 0.05) for met in ("pfa_task", "detect")]
    p = tmp_path / "e1.csv"
    pd.DataFrame(rows).to_csv(p, index=False)
    d = mf.fig3_data(p)
    assert len(d) == 2 * len(mf.METHODS) and d[0]["method"] == "M1" and d[0]["detect_mean"] == 0.1
    pd.DataFrame(rows[1:]).to_csv(p, index=False)
    with pytest.raises(ValueError, match="M1"):
        mf.fig3_data(p)


def test_committed_figure_matches_e1(monkeypatch, mf):
    monkeypatch.chdir(ROOT)
    svg = mf.svg(mf.fig3_data(mf.E1))
    assert svg.count("<circle") == 4 * len(mf.METHODS)
    assert (ROOT / "manuscript" / "figures" / "hinh-phat-hien-pfa.svg").read_text(encoding="utf-8") == svg
