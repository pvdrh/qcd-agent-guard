# arXiv v1 — Plan phụ lục

- **Ngày lập:** 2026-10-24. **Trạng thái:** ĐÃ DUYỆT 2026-10-24, phương án (a) cho P1 và P2 (user: "duyệt theo đề xuất nhé").
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 15. **Outline:** `manuscript/outline.md`, mục "Phụ lục" (duyệt 2026-10-23).
- **Tệp sẽ tạo:**
  - `manuscript/vi/phu-luc.md`;
  - trong `manuscript/tables/`: 15 bảng `pl-*.md` (danh sách ở §4, bước C4).
- **Tệp sẽ sửa:**
  - `manuscript/scripts/make_tables.py`, `manuscript/scripts/check_numbers.py` (một dòng: thêm nguồn), `tests/test_manuscript.py`;
  - glossary, `claims.md`, `citations.md`, `review-log.md`.
- **Chương trước:** Task 14, gồm chương 10, tóm tắt 00 và khai báo 11 (commit `cd8226a`). User đã đọc lại và duyệt ở checkpoint sau C7, nên lượt C3 này không cần nhận xét thêm.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:** phụ lục chứa đủ mọi nội dung mà thân bài đã hứa đặt ở phụ lục, và mọi bảng đã đăng ký mà thân bài không chứa (outline, mục "Phụ lục").

**Các chỗ thân bài đã hứa** (grep "phụ lục" trong `manuscript/vi/`), kèm mục phụ lục sẽ đáp ứng:

| Chỗ hứa | Nội dung | Mục phụ lục | Nguồn |
|---|---|---|---|
| 05:23 | Định nghĩa đủ 49 feature | A.2, Bảng A2 | Thiết kế P2 §2.3; `qcd/features.py` |
| 05:41 | Mã ruff ít báo sai trên đoạn code, chọn bằng probe không dùng nhãn | A.3 | Thiết kế P2 §2.4; `qcd/textops.py` (`FRAGMENT_UNSAFE`) |
| 05:49 | Quy tắc tách step theo scaffold | A.1, Bảng A1 | Data card P1 §3 |
| 05:119, 06:67 | Không gian tham số; tiền xử lý của M2 | B.2, Bảng A3 | Phần B, phụ lục |
| 06:35 | Định nghĩa đủ các baseline | B.1 | Thiết kế P2 §4; #14, #15 |
| 06:95 | n khả thi của RQ3 cách (b) | C, Bảng A7 | E1 section `rq3_n`; amendment 2 E6.4 |
| 06:105 | F1 theo README, kèm hai trần | C, Bảng A6 | E1 section `f1`; amendment 2 E3.5 |
| 06:111; 07:39 | Metric không xác định; Clopper–Pearson theo seed; đọc PFA theo ô | C, Bảng A4, A5 | Amendment 2 E1, E8; E1 section `cp`, `pfa_expected` |
| 06:113; 08:5; 01:77 | Mười phân tích độ nhạy và kết quả | E, Bảng A13–A19 | Phần B §8; amendment 2 E5; E1 |
| 06:177 | Phiên bản thư viện, môi trường của B3, danh sách run kèm commit | F, Bảng A20 | `params.json` của E1 và của 11 run nguồn |
| 07:34 | RQ2 theo scaffold (BC3) | D, Bảng A8 | `bang-rq2-scaffold.md` (đã sinh ở Task 8) |
| 07:75 | Định vị (BC7) | D, Bảng A12 | `bang-dinh-vi.md` (đã sinh ở Task 8) |
| 07:103 | Danh sách ô thuận chiều đầy đủ | D | `bang-thuan-chieu.md` (đã sinh ở Task 8) |

Dòng 06:170 nói về phụ lục của báo cáo P4, không phải lời hứa của bài.

**Cấu trúc `phu-luc.md`:**

- **A. Dữ liệu và feature:**
  - A.1: quy tắc tách step (Bảng A1, viết tay);
  - A.2: 49 feature, chia bốn nhóm như thiết kế P2 (Bảng A2, viết tay);
  - A.3: probe ruff và 8 mã bị loại khỏi đoạn code.
- **B. Baseline và tune:**
  - B.1: B0, B1/B1′, B2, B3 (kèm câu về kênh content-grounding mà B3 thiếu, như mục 6.3 và 9.2), B4;
  - B.2: không gian tham số (Bảng A3, chép từ Phần B).
- **C. Quy tắc tính metric và đọc PFA:**
  - metric không xác định;
  - CI Clopper–Pearson (Bảng A4);
  - đọc PFA theo ô và kỳ vọng tham chiếu e (Bảng A5);
  - F1 theo README và hai trần (Bảng A6);
  - n khả thi của RQ3 (Bảng A7).
- **D. Bảng bổ sung của RQ2:**
  - BC3 (Bảng A8);
  - phát hiện-trong-d (Bảng A9);
  - a = T, T − a, báo động trên F⁰, PFA trên S0 (Bảng A10);
  - EDD ghép cặp (Bảng A11);
  - định vị BC7 (Bảng A12);
  - danh sách thuận chiều.
- **E. Phân tích độ nhạy 1–10:** mỗi phân tích một đoạn ngắn gồm định nghĩa đăng ký, bảng, và mục bàn trong thân bài (8.2, 8.3).
  - Bảng A13: độ nhạy 1–2.
  - Bảng A14: độ nhạy 3.
  - Độ nhạy 4 đã nằm ở Bảng A10.
  - Bảng A15: độ nhạy 5a, 5b.
  - Bảng A16: độ nhạy 6.
  - Bảng A17: độ nhạy 7.
  - Độ nhạy 8 là M1k, đã có ở Bảng 7 thân bài.
  - Bảng A18, A19: độ nhạy 9.
  - Độ nhạy 10 là B1/B1′ trên OpenHands, đã nằm ở Bảng A8; kèm caveat của Phần B §8.
- **F. Môi trường và các run:** Bảng A20.

Không có diễn giải mới về phương pháp nào "hơn". Phần diễn giải đã có ở chương 07–09 (CLAUDE.md §4).

**Độ dài:**
- Văn xuôi ngoài các dòng bảng: đích 2.000 từ, ngưỡng dừng 2.800 (+40%). Đo bằng `grep -v '^|' manuscript/vi/phu-luc.md | wc -w`.
- Outline đặt 1.500 từ, nhưng outline chưa tính các lời hứa của chương 05–06 ở bảng trên.
- Bảng viết tay A1–A3: mỗi feature và mỗi scaffold một dòng; ước tính khoảng 1.500 từ.
- Thứ tự cắt khi vượt ngưỡng:
  1. B.1 chỉ giữ phần Bảng 3 thân bài chưa có;
  2. mỗi đoạn độ nhạy còn một câu;
  3. bỏ cột "Ghi chú" của Bảng A1.

**Số có claim:** mọi số trong văn xuôi lấy từ hàng E1, ước tính không quá 8 số. Ví dụ: sàn quan sát được của độ nhạy 7; ngưỡng tam phân vị q1, q2 của độ nhạy 5b. Phụ lục không thuộc `STRICT`.

**Trích dẫn:** chỉ dùng khóa đã có: `wang2025openhands`, `page1954`, `dubey2026`, `cho2026`, `nebius2024swetraj`, `clopper1934`, `ruff`, `li2026codetracer`, `zhao2026faap`. `citations.md` thêm "PL" vào cột chương của các khóa này.

**Thuật ngữ mới (thêm vào glossary trước khi viết):**
- observable floor: sàn quan sát được;
- supplementary file: tệp bổ sung, chỉ khi user chọn P1 (b).
Các thuật ngữ còn lại đã có: phân tích độ nhạy, trần F1, kỳ vọng tham chiếu, thời gian báo trước, khóa action, tỷ lệ chu trình.

**Xong khi:**
- chu trình C4–C9 đạt;
- mọi dòng của bảng "Các chỗ thân bài đã hứa" có mục phụ lục tương ứng, kiểm ở review vòng 1;
- test tên feature và mã ruff pass (C5).

## 2. Giả định và ẩn số

| # | Giả định hoặc ẩn số | Cách giải quyết | Trạng thái |
|---|---|---|---|
| G1 | Định nghĩa feature và baseline trong thiết kế P2 khớp code của E1 (commit `640e55b`) | `git log a18de8c..640e55b -- qcd/features.py qcd/textops.py qcd/adapters.py qcd/baselines.py` rỗng. Thiết kế P2 §2.3 đã ghi các sửa sau code review ngay trong bảng. Ở C5, mỗi định nghĩa có ghi "sửa sau review" được đối chiếu với code | Đã kiểm phần git; phần đối chiếu làm ở C5 |
| G2 | E1 có đủ hàng cho mọi bảng dự kiến | Liệt kê metric của từng section khi lập plan. Ví dụ: `position` có 28 metric (gồm `S_bin1–10`, `F+_bin1–10`, nhóm τ = 1); `faap` có 14 metric; ngưỡng tam phân vị q1 = 24, q2 = 49 | Đã kiểm |
| G3 | #11: section `faap` chỉ có số tổng hợp | Hàng của `faap` chia theo phạm vi (gộp, OpenHands, Terminus2, mini-SWE-agent), không có hàng theo run. `params.json` chỉ ghi số đếm của phép ghép | Đã kiểm; vòng 1 kiểm lại trên bảng đã sinh |
| G4 | 11 run nguồn của `check_numbers.py` đều có `code_dirty: false` | Đọc `params.json` của 11 run: đều `False`; commit từ `85500da` tới `a448a55` | Đã kiểm |
| G5 | Số của định nghĩa feature và baseline (20, 50, 150, 0,95, 0,778, …) có trong nguồn của `check_numbers.py` | Thiết kế P2 chưa nằm trong `TEXT`. C4 thêm `docs/2026-10-21-p2-design/design.md` vào `TEXT`, vì A và B rút gọn từ tài liệu này | Làm ở C4 |
| G6 | Số bảng thân bài (Bảng 1–12) đặt theo thứ tự viết, nên Bảng 11 (chương 03) đứng trước Bảng 1 (chương 05) khi đọc | Phụ lục dùng dãy riêng "Bảng A1…". Đánh số lại thân bài và thay "bảng ở phụ lục" bằng số Bảng A cụ thể ở 07:34, 07:75: để Task 16 | Ghi vào "Việc cho chương khác" |
| U1 | Repo có công khai không (chờ GVHD, Task 18) | Ảnh hưởng chỗ phụ lục trỏ tới phụ lục đầy đủ của P4 (P1 ở §3) | User chọn P1 |

## 3. Phương án trình bày đã cân nhắc

**P1 — Bảng đầy đủ (mọi hàng, giá trị từng seed) để ở đâu.** Phụ lục của P4 dài 10.284 dòng (1,2 MB).
- **(a) Đề xuất.**
  - Phụ lục chỉ chứa bảng gọn: trung bình ± độ lệch chuẩn [CI].
  - Chỉ CP và EDD ghép cặp có giá trị theo scaffold hoặc theo seed.
  - Một câu trỏ tới `docs/2026-10-22-p4-results/phu-luc.md` cho mọi hàng còn lại.
  - Đóng gói cho arXiv (tệp ancillary, số kiểu Anh) quyết ở Task 19, cùng quyết định công khai code của Task 18.
  - Lý do chọn: không nhân đôi 1,2 MB; thân bài hiện cũng đang trỏ tới Phần B và các amendment theo cách này.
- **(b)**
  - Sinh thêm `manuscript/tables/bo-sung-e1.md`: toàn bộ phụ lục P4 đổi sang kiểu số Việt, khoảng 10.000 dòng.
  - Tốn một hàm, một test so dãy số với phụ lục P4, và `check_numbers.py` quét thêm tệp này.
  - Phụ lục tự đủ trong `manuscript/`, nhưng nhân đôi dữ liệu đã có.

**P2 — Các lời hứa của chương 05–06 mà outline chưa liệt kê.** Gồm feature, quy tắc tách step, mã ruff, baseline, môi trường.
- **(a) Đề xuất.**
  - Đáp ứng đủ trong phụ lục (mục A, B, F).
  - Văn xuôi tăng từ 1.500 lên khoảng 2.000 từ, cộng khoảng 1.500 từ trong Bảng A1–A3.
- **(b)**
  - Sửa 05:23, 05:41, 05:49, 06:35, 06:177 để trỏ tới thiết kế P2 và data card.
  - Phụ lục ngắn hơn, nhưng phải mở lại hai chương đã duyệt (chạy lại C6–C8).
  - Người đọc chỉ xem được các trỏ này nếu repo công khai.

**Mặc định (không hỏi):**
- Đánh số phụ lục "Bảng A1…A20".
- Bảng gọn có hàng là phương pháp × α (α = 0,1 trước) và cột là metric. Phạm vi gộp, trừ khi cách đọc cần theo scaffold:
  - CP (Bảng A4) và e (Bảng A5): theo scaffold, vì PFA chỉ đối chiếu với α theo ô (amendment 2 E8);
  - EDD ghép cặp: gộp và 4 scaffold, vì bảng nhỏ;
  - độ nhạy 6: 5 phạm vi.
- Tập phương pháp:
  - các bảng RQ2: M1, M2, B0, B1, B1′, B2, B3, B4;
  - các bảng độ nhạy: M1, M2, B0–B4, theo amendment 2 E5.1.
- Bảng sinh bằng hàm chung `grid` trong `make_tables.py`. Mỗi ô là `fmt` của `render_report.py` trên đúng một hàng E1. Không có bộ lọc nào chọn được hơn một hàng (hàm `one` báo lỗi nếu có).

## 4. Các bước

**C4 — Code (TDD).**

- [ ] **Bước 1: viết test fail.** Thêm vào `tests/test_manuscript.py`:

```python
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


def test_appendix_cells_hold_only_numbers_of_the_p4_appendix(monkeypatch, mt):
    """Ô dữ liệu (bỏ cột nhãn, bỏ dòng tiêu đề) chỉ chứa số có trong phụ lục P4, vì cùng sinh từ hàng E1 bằng cùng hàm fmt."""
    monkeypatch.chdir(ROOT)
    p4 = set(mt.numbers(open(mt.P4_APPX, encoding="utf-8").read(), vi=False))
    for name, md in mt.appendix_tables(mt.E1_DIR).items():
        lines = md.splitlines()
        rows = [l for i, l in enumerate(lines) if l.startswith("| ") and not (i + 1 < len(lines) and lines[i + 1].startswith("|---"))]
        cells = "\n".join("| " + " | ".join(r.strip("|").split("|")[1:]) + " |" for r in rows)
        assert set(mt.numbers(cells, vi=True)) <= p4, name
```

- [ ] **Bước 2: chạy** `python -m pytest -q tests/test_manuscript.py`.
  - Kỳ vọng: 4 test mới lỗi vì thiếu `one`, `grid`, `appendix_tables`, `P4_APPX`; các test cũ pass.

- [ ] **Bước 3: thêm vào `make_tables.py`.**
  - Thêm `import glob` và `import json`.
  - Thêm tệp vào `all_tables()`.
  - Docstring đầu tệp thêm một dòng: "bảng phụ lục `pl-*.md` (plan phụ lục)".

```python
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
                                         "detect_terr_f0": "báo động trên F⁰"}))],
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
```

Bảng môi trường lấy `env.txt` của E1 vì `params.json` không ghi phiên bản Python. Các dòng `env.txt` không có dấu "=" (tên hệ điều hành, CPU) ghi với mục "máy".

`all_tables()` thêm `**appendix_tables(E1_DIR)` và `"pl-moi-truong": env_table(E1_DIR, _load(CHECK).RUNS)`.

- [ ] **Bước 4: chạy lại** `python -m pytest -q tests/test_manuscript.py`.
  - Kỳ vọng: 4 test mới pass.
  - `test_committed_tables_match_regenerated` fail vì chưa có tệp `pl-*.md`.
- [ ] **Bước 5: sinh bảng.**
  - Chạy `python -I -X utf8 manuscript/scripts/make_tables.py`, rồi chạy lại pytest. Kỳ vọng: pass hết.
  - `git diff --stat manuscript/tables/` chỉ có 15 tệp `pl-*.md` mới; các bảng cũ không đổi.
- [ ] **Bước 6: thêm nguồn cho `check_numbers.py`.**
  - Thêm `"docs/2026-10-21-p2-design/design.md",` vào `TEXT`, ngay sau dòng của data card. Lý do: G5.
  - Chạy `python -I -X utf8 manuscript/scripts/check_numbers.py`. Kỳ vọng: "lỗi: 0" trên 37 tệp (22 cũ và 15 bảng mới).
- [ ] **Bước 7: chạy** `python -m pytest -q tests/`. Kỳ vọng: pass.
- [ ] **Bước 8: commit** `feat(manuscript): bảng phụ lục sinh từ E1`.

**Nếu user chọn P1 (b):**
- Thêm `"bo-sung-e1": vi_text(_load(RENDER).appendix(pd.read_csv(f"{E1_DIR}/table.csv", low_memory=False), E1_DIR)).replace("B1'", "B1′")` vào `all_tables()`.
- Thêm test: `mt.numbers(bo_sung, vi=True) == mt.numbers(phu_luc_p4, vi=False)`. Hai dãy phải bằng nhau theo thứ tự, như `test_paper_tables_are_the_eight_p4_tables_with_the_same_numbers`.

**C5 — Viết `manuscript/vi/phu-luc.md`.** Thứ tự viết:
1. Glossary.
2. `citations.md`.
3. Mục A: Bảng A1 rút từ data card §3; Bảng A2 rút từ thiết kế P2 §2.3; mỗi feature một dòng, gồm cột "Thiếu khi"; A.3 từ thiết kế P2 §2.4 và `FRAGMENT_UNSAFE`.
4. Mục B: từ thiết kế P2 §4, #14, #15 và phụ lục Phần B.
5. Mục C: từ amendment 2 E1, E3.5, E6.4, E8.
6. Mục D, E, F: chú thích bảng dạng "Bảng A9. … ([pl-phat-hien-trong-d.md](../tables/pl-phat-hien-trong-d.md))". Mỗi mục độ nhạy gồm định nghĩa theo Phần B §8 và amendment 2 E5, và chỗ thân bài bàn mục đó. Không thêm diễn giải mới.
7. Thêm vào `tests/test_manuscript.py` test sau, và chạy ở C8:

```python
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
```

**C6–C9:** theo chu trình chương.
- C6: lệnh grep chạy trên `manuscript/vi/phu-luc.md`.
- C7: review vòng 1 có thêm hai việc:
  - từng dòng của bảng "Các chỗ thân bài đã hứa" (§1);
  - G3 (#11) kiểm trên `pl-do-nhay-7.md`.
- C9: commit `docs(manuscript): phụ lục`.

## 5. Điểm dừng

- Bước 4 hoặc 5 cho thấy một bảng dự kiến không có hàng nào (ô toàn "—"), hoặc `one` báo lỗi do nhiều hàng: dừng, sửa bộ lọc theo `table.csv`. Nếu bảng đó không thể sinh từ E1, báo user.
- Ở C5, thấy định nghĩa trong thiết kế P2 khác code của `640e55b`:
  - theo code, ghi ruling vào ledger;
  - nếu chỗ khác làm sai một câu của chương 05 hay 06 đã duyệt: dừng, hỏi user.
- Văn xuôi vượt 2.800 từ sau ba bước cắt ở §1: hỏi user.

## 6. Pre-mortem

**Nếu plan thất bại, lý do dễ nhất** là định nghĩa trong phụ lục lệch code. Bảng A2 và mục B.1 rút từ thiết kế P2, viết trước code review P2 và các sửa sau E1, nên một định nghĩa có thể còn bản cũ. Phòng ở ba chỗ:
- G1: không có commit nào sửa feature hay baseline giữa `a18de8c` và `640e55b`;
- test tên feature và mã ruff (C5);
- vòng 1 đối chiếu từng feature có ghi "sửa sau review" với code.

**Lý do thứ hai** là bảng sinh đặt nhãn lệch bộ lọc: số đúng nhưng nằm sai cột. Phòng bằng hai test:
- test số đã kiểm ở chương 07, 08 phải nằm đúng ô;
- hàm `one` báo lỗi khi bộ lọc chọn được nhiều hàng.

**Lý do thứ ba** là phụ lục phình. Phòng bằng ngưỡng dừng và thứ tự cắt ở §1.

## 7. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Bằng chứng | Kết quả |
|---|---|---|
| Section và metric của E1 dùng trong §4 | Script liệt kê `section`, `metric`, `method`, `scope` của 15 section APPENDIX | Đúng |
| Số đã kiểm dùng trong test | Mục 8.1 (0,014–0,020; claim của chương 10); chương 08:30, 32, 49 (5a, 5b, τ′) | Khớp |
| Phụ lục P4: 10.284 dòng, 1.204.375 byte | `wc -l`, `ls -l` | Đúng |
| Số mã của `FRAGMENT_UNSAFE`; số feature của `FEATURES` | `qcd/textops.py:392` có 8 mã; `qcd/features.py:31` có 49 feature | Đúng |
| Khóa trích dẫn | `grep` trong `refs.bib`: 9 khóa đều có | Đúng |
| Lời hứa của thân bài | `grep -n -i "phụ lục" manuscript/vi/*.md`: 18 dòng, đủ trong bảng §1 | Đủ |
| Code C4 chạy được trên E1 | Chạy thử đúng các khối code của plan trong scratchpad (`dryrun_pl.py`, không sửa repo): sinh đủ 15 bảng, không ô "—"; mọi số kiểm mẫu của test nằm đúng ô; ô dữ liệu chỉ chứa số có trong phụ lục P4 | Đạt |

### Vòng 2 — Thẩm định

- **Có cách đơn giản hơn không?**
  - Có: dùng lại `render_report.appendix` trên các hàng đã lọc, ra bảng dài dạng (phương pháp, phạm vi, α, metric) như phụ lục P4. Cách này gần như không cần code.
  - Không chọn, vì bảng dài gấp khoảng 10 lần bảng rộng. Ví dụ: section `metric` ở phạm vi gộp với 8 phương pháp đã có 384 hàng.
  - Hàm `grid` khoảng 10 dòng, dùng chung cho 14 bảng.
- **§5 của CLAUDE.md:** plan có đủ 6 phần. Ẩn số U1 (repo công khai) chuyển thành lựa chọn P1. Tiêu chí xong đo được: test, check_numbers, và bảng lời hứa.
- **Phương pháp luận:**
  - Mọi bảng là phân tích đã đăng ký (Phần B §8, amendment 2) hoặc metric đã đăng ký (Phần B §5).
  - Không metric mới, không tính lại trên fold test; chỉ đọc E1.
  - Quy tắc chọn phạm vi (gộp; theo scaffold khi cách đọc cần) cố định trước khi xem bảng, và không phụ thuộc kết quả.
- **Nhất quán với các quyết định đã chốt:**
  - #11: `faap` chỉ có số tổng hợp;
  - #20: số lấy từ run đã duyệt;
  - #21: phụ lục là bước cuối của bản Việt.

### Vòng 3 — Phản biện

1. **"Bảng phụ lục có chọn lọc sau khi thấy số không?"**
   - Chọn theo quy tắc cố định ở §3: các phân tích đăng ký; phạm vi gộp; theo scaffold khi amendment 2 E8 bắt buộc.
   - Mọi hàng còn lại có trong phụ lục P4 (P1 (a)) hoặc tệp bổ sung (P1 (b)).
   - Danh sách thuận chiều (`bang-thuan-chieu.md`) nằm trong phụ lục, gồm cả các ô bất lợi cho M1.
2. **Giả định chưa kiểm chứng:** định nghĩa trong thiết kế P2 khớp code. Đã kiểm phần git; phần nội dung kiểm ở C5 và vòng 1.
   - Edge case: ô "không xác định". Chạy thử cho thấy 8 ô ở EDD ghép cặp và 2 ô ở nhóm τ = 1 của độ nhạy 9.
   - `fmt` ghi số seed xác định và giá trị từng seed, nên bảng vẫn sinh được. Văn xuôi phải nói vì sao các ô này không xác định (amendment 2 E1.3).
3. **Mâu thuẫn với chương khác:**
   - Chương 07 viết "bảng ở phụ lục", chưa có số Bảng A; để Task 16 thay.
   - B.1 phải giữ câu về kênh content-grounding của B3 như mục 6.3 và 9.2. Không viết lại theo cách khác.
4. **Chỗ "nghe xuôi tai":** câu "B4 rất gần một bộ đếm step" ở thiết kế P2 §4.4 là suy luận từ công thức (u_k ≤ 6 nên cycle_k → 1 khi k tăng). B.1 viết là tính chất của công thức, không viết là kết quả đo.
