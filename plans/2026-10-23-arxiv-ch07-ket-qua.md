# arXiv v1 — Plan chương 07: Kết quả

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User trả lời "duyeejt" ở lượt trình C3 của Task 8; hiểu là "duyệt" gõ Telex chưa chuyển dấu: duyệt plan này, gồm ba điểm đã nêu khi trình (dùng lại script P4, Hình 3 dạng dot plot, phụ lục nhận BC3, BC7 và danh sách 7.7).
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 8. **Outline:** `manuscript/outline.md`, mục 07 (duyệt 2026-10-23).
- **Tệp sẽ tạo:**
  - `manuscript/vi/07-ket-qua.md`;
  - `manuscript/scripts/make_figures.py` và `manuscript/figures/hinh-phat-hien-pfa.svg` (Hình 3);
  - trong `manuscript/tables/`: 8 bảng (`bang-rq2.md`, `bang-kiem-dinh.md`, `bang-rq2-scaffold.md`, `bang-rq1.md`, `bang-rq3.md`, `bang-pfa-khop-nhau.md`, `bang-dinh-vi.md`, `bang-do-tre.md`) và danh sách của mục 7.7 (`bang-thuan-chieu.md`).
- **Tệp sẽ sửa:** `manuscript/scripts/make_tables.py`, `tests/test_manuscript.py`, glossary, `claims.md`, `citations.md`, `refs.bib`, `review-log.md`.
- **Chương trước:** 06 — Thiết kế thực nghiệm (commit `3e91b91`). Tóm tắt trình cùng plan này.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Trình bày số liệu theo thứ tự của brief: RQ2, RQ1 (cả A4), RQ3, PFA khớp nhau, định vị, độ trễ; rồi các ô mà phương pháp khác có số thuận chiều hơn M1.
- Chỉ mô tả số. Không kết luận phương pháp nào thắng (CLAUDE.md §4); cụm "khác biệt có ý nghĩa" chỉ dùng theo quy tắc ở mục 6.7.
- Mọi số lấy từ E1, E2 qua bảng sinh bằng script, hoặc qua claim ghim vào đúng hàng.

**Ý chính theo mục** (mỗi ý kèm nguồn):

*Mở chương (2 câu).* Mọi số là trung bình 5 seed, kèm CI 95% bootstrap theo cụm task (mục 6.6), trừ khi ghi khác. Số trong ngoặc vuông là CI.

*7.1 RQ2 — M1 so với baseline*
- **Tự kiểm của E1, nêu trước khi đọc số:** 0 run lỗi ở mọi phương pháp và quần thể; mỗi phương pháp có 15/200 ô h = +∞, đều ở SWE-agent, α = 0,05, outer 0–2; không ô nào có h = 0. Nguồn: báo cáo P4 §1.4; `params.json` của E1 (`failed_runs`, `h_inf`, `h_zero`).
- **Bảng 5** (BC1, phạm vi gộp, hai mức α): PFA theo run, PFA theo trọng số task, phát hiện, báo sớm, bỏ lỡ, trung vị độ trễ.
  - Phạm vi gộp có 1.214 run S (502 task) và 1.012 run F⁺ (271 task).
  - M2 và B1′ chỉ mô tả. B1′ không có ngưỡng, nên số ở hai mức α như nhau.
  - Số của M1 nêu trong câu: PFA theo trọng số task và tỷ lệ phát hiện ở hai mức α.
- **Bảng 6** (BC2, kiểm định, họ RQ2): Δ dương ở mọi so sánh.
  - α = 0,1 (họ chính): khác biệt có ý nghĩa với B1, B2, B3; B0 và B4 có p Holm = 0,08998.
  - α = 0,05: khác biệt có ý nghĩa với B1, B2, B3, B4; B0 có p Holm = 0,18996.
  - CI của Δ và p Holm là hai thủ tục khác nhau; ví dụ B4 ở α = 0,1 có CI không chứa 0 nhưng p Holm = 0,08998.
- **Hình 3:** PFA theo trọng số task và tỷ lệ phát hiện của 8 phương pháp, có CI, ở hai mức α (mục "Bảng, hình").
- **PFA theo scaffold** (BC3, phụ lục; một đoạn):
  - không ô nào bị gắn cờ (cận dưới CI > α); 9/56 ô có PFA điểm > α nhưng cận dưới CI ≤ α;
  - kỳ vọng tham chiếu 1 − r/(n+1) nằm trong 0,069–0,093 ở α = 0,1 và 0,017–0,044 ở α = 0,05; SWE-agent thấp nhất ở cả hai mức, vì hai lý do khác nhau;
  - SWE-agent chỉ có 15 run F⁺, nên mỗi run ứng với 0,067 tỷ lệ phát hiện.
  - CI Clopper–Pearson của PFA theo run, chỉ danh nghĩa, nằm ở phụ lục [@clopper1934].
  - Nguồn: báo cáo P4 §1.4, §2; E1 section `metric`, `pfa_expected`, `cp`.

*7.2 RQ1 — ablation*
- **Bảng 7** (BC4): 8 biến thể × {phát hiện, PFA theo trọng số task} × {gộp, G3}, hai mức α.
- A1 kiểm định trên G3 (674 run F⁺, 231 task); A2, A3, A4 trên mọi run F⁺.
- α = 0,1: không so sánh nào có p Holm < 0,05 (A1–A4: 1,00000; 1,00000; 1,00000; 0,35700).
- α = 0,05: khác biệt có ý nghĩa với A4 (Δ = 0,033 [0,012; 0,054], p Holm = 0,01128); A1, A2, A3 có CI không chứa 0 nhưng p Holm ≥ 0,05 (0,05684; 0,05049; 0,05684).
- Biến thể mô tả A1e, A1t, M1k: số ở Bảng 7; các ô thuận chiều hơn M1 ở mục 7.7.
- Nguồn: báo cáo P4 §3; E1 section `test`, `metric`.

*7.3 RQ3 — chuyển scaffold*
- **Bảng 8** (BC5): cách (a) và cách (b).
- (a) không có đảm bảo PFA trên scaffold đích: Terminus2 0,319 [0,254; 0,387] ở α = 0,1 và 0,218 [0,161; 0,278] ở α = 0,05; mini-SWE-agent 0,146 [0,106; 0,188] ở α = 0,1; OpenHands PFA 0,012 và 0,000, phát hiện 0,088 và 0,058.
- (b) báo trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút): PFA 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05.
- Phép so sạch là giữa (a) và (b) trên cùng scaffold đích; model RQ3 train trên ít dữ liệu hơn M1 chính (trỏ 9.3).
- Nguồn: báo cáo P4 §4; E1 section `rq3a`, `rq3b`.

*7.4 Phát hiện ở PFA khớp nhau*
- **Bảng 9** (BC6), chỉ mô tả, không CI, không kiểm định; ngưỡng oracle không triển khai được (mục 6.6).
- PFA đạt được vẫn khác nhau, vì ngưỡng là ngưỡng nhỏ nhất có PFA ≤ β mà PFA rời rạc: ở β = 0,1, gộp, nằm trong 0,074–0,088. Ở SWE-agent PFA đi theo bậc khoảng 0,05.
- Nguồn: báo cáo P4 §5; E1 section `oracle`.

*7.5 Định vị*
- BC7 ở phụ lục. Thân bài: định vị chỉ tính trên run mà phương pháp đó phát hiện, nên mẫu số khác nhau giữa các phương pháp.
- F1 theo README trên 913 run `verified` (545 task): 0,001–0,004 ở cả 4 phương pháp và hai mức α; hai trần không phụ thuộc phương pháp: 0,406 và 0,229. Không đặt cạnh số đã công bố (mục 8.4).
- Nguồn: báo cáo P4 §6; E1 section `f1`, `metric`.

*7.6 Độ trễ*
- **Bảng 10** (BC8): p50, p95, p99 mỗi step, gộp và theo scaffold; tách phần feature và phần chấm điểm.
- Phát lại 2.765 run (119.225 step). Tổng ba thao tác, gộp: p50 1,06 ms, p95 21,88 ms, p99 40,95 ms. Phần feature có p95 20,90 ms và p99 39,85 ms; phần chấm điểm có p99 2,48 ms.
- Tải CPU 23,6% lúc bắt đầu và 5,4% lúc kết thúc (`psutil`, toàn hệ thống); máy và điều kiện chạy ở mục 6.10.
- Nguồn: báo cáo P4 §8; E2 `table.csv`, `params.json`.

*7.7 Các ô mà phương pháp khác có số thuận chiều hơn M1*
- Tiêu chí: cao hơn (phát hiện, phát hiện-trong-d, định vị), thấp hơn (các loại PFA, báo sớm, bỏ lỡ, trung vị và trung bình độ trễ), và EDD ghép cặp M1 − baseline > 0.
- Phạm vi xét và không xét, như báo cáo P4 §7.
- Tiêu chí được chọn sau khi thấy E1; user xác nhận đây là phần trình bày, không phải phân tích mới (#19). Ngoài các so sánh ở Bảng 6, các chênh lệch này chưa qua kiểm định.
- Danh sách đầy đủ ở `bang-thuan-chieu.md` (phụ lục). Thân bài nêu đủ mọi nhóm có trong danh sách, không chọn ô.
- Nguồn: báo cáo P4 §7; `docs/2026-10-22-p4-results/scripts/report_extras.py`.

**Ranh giới với chương khác:**
- Diễn giải: chương 08. Bảng số LLM đã công bố: mục 8.4. Giới hạn: chương 09.
- BC3, BC7 và danh sách 7.7: phụ lục (Task 15 ghép vào).

**Độ dài:**
- Đích 2.200 từ (outline), chỉ tính văn bản; các bảng nằm ở tệp riêng.
- Ước lượng bản đầu: 2.300–2.800 từ. Căn cứ: báo cáo P4 §1.4–§8 dài khoảng 2.000 từ văn xuôi; chương 06 dài 1,4 lần đích.
- **Thứ tự cắt:**
  1. chi tiết tải CPU (7.6) sang phụ lục;
  2. số của OpenHands ở RQ3 (a) sang Bảng 8;
  3. câu về bậc PFA ở SWE-agent (7.4) sang 9.4.
- Sau khi cắt mà vẫn hơn 3.080 từ (+40%): báo user trước khi review.

**Bảng, hình:**
- **8 bảng** sinh bằng `make_tables.py`:
  - dùng lại `render_report.main_tables` của P4 (cách chọn hàng đã duyệt ở #20), đổi sang số kiểu Việt và tên cột tiếng Việt;
  - thân bài: BC1, BC2, BC4, BC5, BC6, BC8 (Bảng 5–10, số tạm); phụ lục: BC3, BC7.
- **Danh sách 7.7** sinh bằng chính các hàm `favourable`, `paired` của `report_extras.py` (đã dùng cho báo cáo P4 §7), đổi mã metric sang tên tiếng Việt.
- **Hình 3** (skill `dataviz`; sinh bằng `make_figures.py` thành SVG):
  - dạng "emphasis" của skill: M1 màu nhấn `#b2182b`, các phương pháp khác xám `#555555`, B1′ chấm rỗng;
  - lưới 2 × 2: hàng là α = 0,1 và α = 0,05; cột là PFA theo trọng số task (trục 0–0,14, đường nét đứt ở x = α) và tỷ lệ phát hiện (trục 0–0,35);
  - mỗi phương pháp một dòng: chấm là trung bình 5 seed, vạch ngang là CI 95%; tên phương pháp ghi ở đầu dòng nên màu không phải cách nhận diện duy nhất;
  - hình in nên không có lớp hover; Bảng 5 đóng vai bảng số liệu của hình;
  - bảng màu kiểm bằng `validate_palette.js` của skill.
  - Lý do chọn dạng này thay cho scatter PFA–phát hiện: M1 (0,072; 0,276) và M2 (0,074; 0,272) gần trùng nhau, nên scatter với 8 điểm và CI hai chiều sẽ chồng nhãn.
- Số thứ tự bảng, hình là tạm thời; chốt ở Task 16.

**Claim** (`claims.md`, theo hàng):
- Mọi Δ và p Holm nêu trong văn bản: E1 section `test` (lọc `ref`, `alpha`).
- PFA theo trọng số task và tỷ lệ phát hiện của M1: E1 section `metric` (`method=M1; scope=all`).
- Số RQ3 trong văn bản: `rq3a` (lọc `scope`, `alpha`, `metric`); hai đầu của khoảng ở (b) ghim vào đúng hàng `rq3b`.
- Hai đầu của khoảng PFA ở mục 7.4 và của F1 ở 7.5, hai trần của F1: hàng tương ứng của `oracle`, `f1`.
- Độ trễ: E2 section `time_ms`.
- Số tự kiểm (0 run lỗi, 15/200, 9/56): ghim nguyên văn vào báo cáo P4.

**Trích dẫn mới:** `clopper1934` (Crossref, đã tra ở Task 7: Biometrika 26(4), tr. 404–413, DOI 10.1093/biomet/26.4.404), trạng thái "chưa xác minh".

**Glossary** (sửa ở C5): PFA khớp nhau; kỳ vọng tham chiếu; quy tắc "khác biệt có ý nghĩa"; trần F1.

**Xong khi** chu trình C4–C9 đạt:
- các test mới đã thấy fail rồi pass;
- 8 bảng, danh sách 7.7 và Hình 3 khớp tệp sinh lại từ E1, E2;
- `check_numbers.py` báo lỗi: 0; mọi Δ và p Holm trong văn bản có claim;
- `python -m pytest -q tests/` pass, test tích hợp có chạy;
- đã commit.

## 2. Giả định và ẩn số

1. **Dùng lại `render_report.main_tables`.** Hàm này là cách chọn hàng đã sinh `bang-chinh.md` mà user duyệt (#20). `make_tables.py` chỉ đổi định dạng: số thập phân, dấu trừ, dấu chấm hàng nghìn, tên cột, tên họ kiểm định, "B1′". Test kiểm mọi số của bảng mới trùng mọi số của bảng tương ứng trong `bang-chinh.md` sau khi chuẩn hóa, nên phép đổi định dạng không làm rơi hay đổi số nào.
2. **Phép đổi định dạng không chạm vào đoạn code** (đường dẫn run trong dòng "Nguồn"), để ngày trong tên thư mục không bị thêm dấu chấm hàng nghìn.
3. **Ô "không xác định"** giữ cách ghi của `render_report` (số seed xác định và giá trị từng seed).
4. **Trung vị độ trễ giữ 3 chữ số thập phân** như `render_report`, để test so số khớp tuyệt đối.
5. **p ở mức sàn:** p = 0,00001 là 1/100.001 (mục 6.7); chương ghi đúng giá trị như bảng, không viết "p < ...".
6. **Hình 3 không theo đủ bước 5 của skill (lớp hover):** hình in tĩnh. Bảng 5 là bảng số liệu của hình.
7. **Bảng màu của Hình 3** chỉ có hai màu (nhấn và xám). Nếu `validate_palette.js` báo FAIL thì đổi bước màu xám theo gợi ý của validator; tên phương pháp vẫn ghi trên từng dòng.
8. **Số tự kiểm** (0 run lỗi, 15/200 ô, 9/56 ô) lấy từ báo cáo P4 §1.4 và `params.json` của E1, đều thuộc nguồn được phép.

## 3. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Dùng lại `render_report.main_tables`, đổi định dạng | Cách chọn hàng trùng bảng đã duyệt; ít code | Phụ thuộc một script ở `docs/` | **Chọn** |
| B. Viết lại cách chọn hàng trong `make_tables.py` | Độc lập | Nhiều code hơn; có thể lệch bảng đã duyệt | Không |
| C. Chép bảng từ `bang-chinh.md` | Nhanh | Trái plan tổng ("không chép tay") | Không |

- **Hình 3:** chọn dot plot 2 × 2 thay cho scatter (mục 1, "Bảng, hình"). Bỏ hình thì Bảng 5 vẫn đủ số, nhưng người đọc khó thấy các CI chồng nhau và vị trí so với α.
- **Danh sách 7.7:** dùng lại `report_extras.py` thay cho viết lại; test kiểm phần giá trị của từng dòng có nguyên văn trong báo cáo P4 §7.

## 4. Các bước

**C4 — Code (TDD).**

- [ ] **Bước 1: viết test fail** — thêm vào `tests/test_manuscript.py`:

```python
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
```

- [ ] **Bước 2: chạy** `python -m pytest -q tests/test_manuscript.py`. Kỳ vọng: 6 test mới lỗi hoặc fail (thiếu hàm, thiếu tệp), 16 test cũ pass.
- [ ] **Bước 3: thêm vào `make_tables.py`:**

```python
import contextlib
import importlib.util
import io
import re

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
    """Bảng 1–8 của báo cáo P4 (render_report.main_tables), đổi sang kiểu Việt; trả {số bảng: Markdown}."""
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
    out = re.sub(r", ([\w-]+), ([a-z_0-9]+): ", lambda m: f", {VI.get(m.group(1), m.group(1))}, {VI.get(m.group(2), m.group(2))}: ", buf.getvalue())
    return out.replace(", all, ", ", gộp, ").replace("B1'", "B1′").lstrip("\n")


def all_tables():
    return {"bang-du-lieu": data_table(E1), **{FILES[n]: md for n, md in paper_tables(E1_DIR, E2_DIR).items()},
            "bang-thuan-chieu": favourable_list(E1_DIR)}
```

  - Sửa `main()` để ghi mọi tệp của `all_tables()`.
  - `vi_int` dùng `int(x)`, nên nhận được cả chuỗi số nguyên; không cần sửa.
- [ ] **Bước 4: viết** `manuscript/scripts/make_figures.py`:

```python
"""Hình của bản thảo, sinh từ table.csv của run (plan chương 07, C4; skill dataviz, dạng emphasis cho hình in).

Chạy từ gốc repo:
  python -I -X utf8 manuscript/scripts/make_figures.py
Ghi manuscript/figures/hinh-phat-hien-pfa.svg (Hình 3).
"""
import pathlib
import sys

import pandas as pd

E1 = "results/p4-eval/20261022-201757_seed0/table.csv"
OUT = pathlib.Path("manuscript/figures/hinh-phat-hien-pfa.svg")
METHODS = ("M1", "M2", "B0", "B1", "B2", "B3", "B4", "B1'")
ACCENT, MUTED, RULE = "#b2182b", "#555555", "#bdbdbd"
LEFT, PANEL, GAP, ROW = 70, 240, 40, 20
COLS = (("pfa_task", "PFA theo trọng số task", 0.14, (0, 0.05, 0.1)), ("detect", "Tỷ lệ phát hiện", 0.35, (0, 0.1, 0.2, 0.3)))


def fig3_data(csv):
    """Mỗi (α, phương pháp): PFA theo trọng số task và tỷ lệ phát hiện ở phạm vi gộp, kèm CI (section metric của E1)."""
    t = pd.read_csv(csv, low_memory=False)
    m = t[(t.section == "metric") & (t.scope == "all")]
    rows = []
    for a in (0.1, 0.05):
        for k in METHODS:
            r = {"alpha": a, "method": k}
            for met in ("pfa_task", "detect"):
                x = m[(m.method == k) & (m.alpha == a) & (m.metric == met)]
                if len(x) != 1:
                    raise ValueError(f"{k}/{a}/{met}: {len(x)} hàng")
                r.update({f"{met}_{c}": float(x[c].iloc[0]) for c in ("mean", "lo", "hi")})
            rows.append(r)
    return rows


def _vi(v):
    return f"{v:g}".replace(".", ",")


def svg(rows):
    """Lưới 2 × 2: hàng là α, cột là metric; mỗi phương pháp một dòng, chấm là trung bình, vạch là CI 95%."""
    h = 24 + 2 * 236
    o = [f'<svg viewBox="0 0 640 {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-labelledby="hinh-phat-hien-pfa-title hinh-phat-hien-pfa-desc" font-family="Arial, Helvetica, sans-serif" font-size="11">',
         '<title id="hinh-phat-hien-pfa-title">PFA theo trọng số task và tỷ lệ phát hiện, phạm vi gộp</title>',
         '<desc id="hinh-phat-hien-pfa-desc">Trung bình 5 seed và CI 95% của PFA theo trọng số task và tỷ lệ phát hiện cho 8 phương pháp, '
         'ở α = 0,1 (hàng trên) và α = 0,05 (hàng dưới); đường nét đứt là mức α.</desc>',
         '<rect width="100%" height="100%" fill="#ffffff"/>']
    for i, a in enumerate((0.1, 0.05)):
        top = 24 + i * 236
        rows_a = [r for r in rows if r["alpha"] == a]
        o.append(f'<text x="8" y="{top}" font-weight="700">α = {_vi(a)}</text>')
        for j, (met, label, xmax, ticks) in enumerate(COLS):
            x0, y0, axis = LEFT + j * (PANEL + GAP), top + 12, top + 178
            sx = lambda v: round(x0 + v / xmax * PANEL, 1)
            for tk in ticks:
                o.append(f'<line x1="{sx(tk)}" y1="{y0}" x2="{sx(tk)}" y2="{axis}" stroke="#000000" stroke-opacity="0.08"/>')
                o.append(f'<text x="{sx(tk)}" y="{axis + 13}" fill="{MUTED}" text-anchor="middle">{_vi(tk)}</text>')
            o.append(f'<line x1="{x0}" y1="{axis}" x2="{x0 + PANEL}" y2="{axis}" stroke="{RULE}"/>')
            o.append(f'<text x="{x0 + PANEL / 2}" y="{axis + 28}" fill="{MUTED}" text-anchor="middle">{label}</text>')
            if met == "pfa_task":
                o.append(f'<line x1="{sx(a)}" y1="{y0}" x2="{sx(a)}" y2="{axis}" stroke="#000000" stroke-dasharray="3,3"/>')
            for k, r in enumerate(rows_a):
                y = y0 + 10 + k * ROW
                c = ACCENT if r["method"] == "M1" else MUTED
                if j == 0:
                    o.append(f'<text x="{LEFT - 8}" y="{y + 4}" text-anchor="end">{r["method"].replace(chr(39), "′")}</text>')
                o.append(f'<line x1="{sx(r[met + "_lo"])}" y1="{y}" x2="{sx(r[met + "_hi"])}" y2="{y}" stroke="{c}" stroke-width="1.5"/>')
                fill = "#ffffff" if r["method"] == "B1'" else c
                o.append(f'<circle cx="{sx(r[met + "_mean"])}" cy="{y}" r="4" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main():
    OUT.write_text(svg(fig3_data(E1)), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Bước 5:** chạy `make_tables.py` và `make_figures.py`; chạy `node <skill>/scripts/validate_palette.js "#b2182b,#555555" --mode light`; xem bản render của Hình 3 bằng Chrome headless. Kỳ vọng: validator không có FAIL (nếu có, xem mục 2, điểm 7); không chồng chữ; 22 test của `test_manuscript.py` pass.
- [ ] **Bước 6:** `python -I -X utf8 manuscript/scripts/check_numbers.py` báo lỗi 0; `python -m pytest -q tests/` pass; commit `feat(manuscript): bảng, danh sách và Hình 3 cho chương 07`.

**C5:**
1. Glossary như mục 1.
2. Thêm `clopper1934` vào `refs.bib` và `citations.md`.
3. Thêm claim.
4. Viết `manuscript/vi/07-ket-qua.md`, mỗi câu một dòng; mỗi bảng có dòng chú thích và link tới tệp trong `manuscript/tables/`.

**C6–C9:** theo plan tổng. Vòng 1 đối chiếu từng số trong văn bản với claim hoặc với hàng nguồn; grep C6 phải không còn câu kết luận phương pháp nào thắng.

**Sau C9:**
- chạy task-done cho Task 8;
- sang Task 9, làm C1–C2 cho chương 03;
- dừng ở C3 của chương 03, trình kèm tóm tắt chương 07.

## 5. Điểm dừng

- **Số lệch:** test so số với `bang-chinh.md` hoặc với báo cáo P4 §7 không qua, mà nguyên nhân không nằm ở phép đổi định dạng → dừng, debug bằng `superpowers:systematic-debugging`.
- **Validator FAIL không sửa được bằng hai màu:** dùng thêm hình dạng chấm; ghi Ruling.
- **Quá dài:** sau khi cắt vẫn hơn 3.080 từ → báo user trước khi review.

## 6. Pre-mortem

- **Nguy cơ chính: một số trong văn bản lấy nhầm hàng** (nhầm α, nhầm phương pháp, nhầm phạm vi).
  - Đã phòng: claim theo hàng cho mọi Δ, p Holm và số chính; bảng sinh bằng script; test so số với bảng đã duyệt.
- **Nguy cơ thứ hai: câu diễn giải lọt vào chương kết quả** (ví dụ "M1 tốt hơn B1").
  - Đã phòng: chỉ dùng "khác biệt có ý nghĩa" theo mục 6.7; mục 7.7 nêu đủ mọi nhóm trong danh sách; grep C6.
- **Nguy cơ thứ ba: Hình 3 gây hiểu sai**, ví dụ trục không bắt đầu từ 0 hoặc thiếu CI.
  - Đã phòng: trục bắt đầu từ 0; mỗi chấm có CI; có đường α; cùng thang trục cho hai hàng.

## 7. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Các mục nguồn | Báo cáo P4 §1.4, §2–§8; `bang-chinh.md`; `render_report.py`; `report_extras.py`; E1 section `metric`, `test`, `pfa_expected`, `rq3a`, `rq3b`, `oracle`, `f1`, `cp`, `edd_paired`; E1, E2 `params.json`; E2 `table.csv` | Đều có, đã đọc ở C1 |
| Số kiểm định | E1 section `test`: 18 hàng (RQ2, RQ1 × hai mức α); ví dụ RQ2 α = 0,1 B1 Δ 0,163 [0,131; 0,196], p Holm 0,00005; RQ1 α = 0,05 A4 Δ 0,033 [0,012; 0,054], p Holm 0,01128 | Khớp báo cáo P4 §2–§3 |
| Độ trễ | E2 `table.csv` section `time_ms`, scope `all`: total p50 1,0603; p95 21,881; p99 40,951; feature p95 20,897, p99 39,848; score p99 2,4828 | Khớp báo cáo P4 §8 |
| Kỳ vọng tham chiếu | E1 section `pfa_expected`: 0,069–0,093 (α = 0,1), 0,017–0,044 (α = 0,05) | Khớp báo cáo P4 §1.4 |
| Dữ liệu cho Hình 3 | E1 section `metric`, `scope=all`, `metric` ∈ {`pfa_task`, `detect`}, 8 phương pháp × 2 mức α | Đủ 32 hàng |
| Công cụ của Hình 3 | Skill `dataviz` có sẵn (bản đi kèm); Node v22.14.0 cho `validate_palette.js` | Có |

### Vòng 2 — Thẩm định

- **Đủ bảy mục của outline 07** và đúng thứ tự của brief (RQ2, RQ1, RQ3, PFA khớp nhau, định vị, độ trễ).
- **Đủ yêu cầu của brief:**
  - 8 bảng sinh bằng script;
  - test kiểm số của bảng khớp nguồn và đủ 8 bảng;
  - Hình 3 có test cho dữ liệu đưa vào hình;
  - mọi Δ và p Holm có claim;
  - mục 7.7 đủ nội dung báo cáo P4 §7 và ghi rõ tiêu chí chọn sau E1.
- **Nhận các việc chương 06 chuyển sang:** cách đọc PFA theo từng ô và cờ E8, Clopper–Pearson danh nghĩa, số tự kiểm của E1 (7.1).
- **Nhất quán với các quyết định:** #17 (10 ô của P3 nêu ở 9.4, không ở đây), #19 (mục 7.7), #20 (bảng đã duyệt), #21 (không kết luận phương pháp nào thắng).
- **Phương án đơn giản hơn:** phương án C (chép bảng). Không chọn, lý do ở mục 3.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** Δ dương ở mọi so sánh RQ2 nhưng PFA thực đạt khác nhau giữa các phương pháp; chênh lệch phát hiện có phải do chênh lệch PFA?
   - Mục 7.4 (PFA khớp nhau) trả lời ở dạng mô tả. Hình 3 cho thấy PFA của từng phương pháp cạnh tỷ lệ phát hiện.
   - Chương không kết luận; diễn giải thuộc chương 08.
2. **Vì sao CI của Δ không chứa 0 mà p Holm ≥ 0,05?** Hai thủ tục khác nhau, chương nêu rõ với ví dụ B4.
3. **Chọn ô ở mục 7.7 có thiên lệch không?** Tiêu chí chọn sau E1 (#19) và chương nói rõ điều này. Danh sách đầy đủ sinh bằng script; thân bài nêu mọi nhóm, không chọn ô.
4. **Chỗ nghe xuôi nhưng chưa có bằng chứng:** câu "phần feature chiếm gần hết độ trễ" chỉ viết dưới dạng so số (p95 20,90 so với 21,88 ms), không thêm nhận định.
