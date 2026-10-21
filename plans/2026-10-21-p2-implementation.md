# P2 — Plan thực thi: feature 3 kênh, lõi detector, baseline, chốt Phần B

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

- **Ngày lập:** 2026-10-21.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-21. Cách thực thi: native (mình làm tuần tự trong phiên), có code review độc lập ở Task 12.
- **Spec:** `docs/2026-10-21-p2-design/design.md` và bản nháp Phần B `docs/2026-10-21-p2-design/preregistration-part-b.md`, user duyệt ngày 2026-10-21 (quyết định #13). Người thực thi đọc cả spec lẫn plan.
- **Plan tổng thể:** `plans/2026-10-20-research-plan-codetracebench.md`, mục P2.

**Goal:** Cài bộ tính feature 49 chiều, lõi detector và 5 baseline (B0–B4) chạy được trên CodeTraceBench, rồi chốt pre-registration Phần B. Không có metric nào tính theo nhãn trước khi chốt.

**Architecture:**
- **Text và feature:**
  - `qcd/textops.py` chứa các hàm thuần trên văn bản: trích thao tác sửa file, regex, ruff.
  - `qcd/features.py` chứa `Tracker` (trạng thái online, tuần tự hóa được) và CLI dựng `features.parquet`.
  - Hai file này chỉ dùng thư viện chuẩn, để plugin dùng chung (pandas chỉ import trong CLI).
- **Detector:** `qcd/detect.py` chứa CUSUM, ngưỡng conformal có phá hòa ngẫu nhiên, báo động và kết cục.
- **Baseline:**
  - `qcd/baselines.py` chứa B0, B1/B1′, B2, B4.
  - B3 (Dubey) chạy code gốc trong venv Python 3.13 riêng, qua `qcd/dubey.py` (bên chính) và `qcd/dubey_runner.py` (chạy trong venv), giao tiếp bằng file JSON.

**Tech Stack:**
- Môi trường chính: Python 3.10.0, pandas 2.3.1, pyarrow 21.0.0, pytest, ruff 0.15.12.
- Venv Dubey: Python 3.13 qua uv 0.9.15, theo `requirements-core.lock.txt` của tác giả.
- `huggingface_hub` để tải nebius.

## Global Constraints

- Mọi lệnh Python đọc dữ liệu chạy dạng `python -I -X utf8 …`. Script CLI tự chèn gốc repo vào `sys.path`, như `qcd/build.py`.
- `qcd/textops.py` và `qcd/features.py`: không import pandas/numpy ở cấp module. Pandas chỉ import trong `main()` của CLI.
- Hàm tính feature chỉ nhận `(task, steps)`. Không đọc `tool`, `turn`, `k` (#12). Không đọc `runs.parquet` ngoài cột `task`.
- **Không tính metric theo nhãn trên CodeTraceBench trước khi commit bản chốt Phần B** (#13). Trước đó không task nào được đọc `pop`, `tau`, `solved`, `incorrect_steps`, trừ cột `include` dùng để chọn quần thể.
- Ruff đúng phiên bản 0.15.12. Lệnh: `ruff check --isolated --no-cache --select E9,F,S --output-format json --stdin-filename x.py -`. Lỗi cú pháp có mã `invalid-syntax`.
- Kết quả ghi vào `results/<thí-nghiệm>/YYYYMMDD-HHMMSS_seed0/` gồm `params.json` (có `code_commit`, `code_dirty`), `table.csv`, `env.txt`. Không sửa tay kết quả.
- Dữ liệu và code ngoài để trên D:
  - `data/raw` → `D:\paper_ai_data`; `data/processed` → `D:\paper_ai_data\processed`;
  - code Dubey ở `D:\paper_ai_data\ext\`, venv ở `D:\paper_ai_data\envs\`.
  - Dữ liệu tải về đặt trong thư mục riêng, đọc bằng `-I`.
- Dubey dùng đúng commit `d756e2d509f7e01967aee43b713112ef29eb89ba`, bật CUSUM, chỉ dùng các kênh không cần log-prob.
- Commit theo conventional commits, mô tả tiếng Việt, kết thúc bằng dòng `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Push chỉ khi user yêu cầu.

## Review Focus

Năm loại đầu vào / tình huống spec không nói rõ nhưng dễ gây lỗi nhất; mỗi dòng đã có test trong task tương ứng:

1. **Observation rất dài** (vài MB, thường gặp ở Terminus2 và log build): regex chỉ chạy trên 10.000 ký tự cuối, thời gian mỗi step phải bị chặn. Test ở Task 1 (`scan_text`) và Task 6 (thời gian).
2. **Step dị dạng:** `args` rỗng hoặc không phải dict (8 step `edit` của SWE-agent có `args` rỗng), `command` rỗng, heredoc không có dòng kết thúc, xuống dòng `\r\n`. Phải không ném lỗi; feature tương ứng = None. Test ở Task 1 và Task 4.
3. **Không có ruff, hoặc ruff treo:** feature lint = None, không crash, không treo quá 10 s. Test ở Task 2.
4. **Run rất ngắn** (1–2 step; StuckDetector không xét khi k < 3) **và run rất dài** (Terminus2 có run hàng trăm step): cửa sổ 20 step và khoảng cách chặn ở 50 phải đúng. Test ở Task 3, 4, 8.
5. **Thống kê rời rạc có giá trị trùng** (độ dài run của B0, điểm của B1) **và tập hiệu chỉnh nhỏ** (SWE-agent 15 task): PFA thực phải gần α nhờ phá hòa ngẫu nhiên; khi n nhỏ thì h = ∞. Test mô phỏng ở Task 7.

---

## 1. Mục tiêu và tiêu chí nghiệm thu (DoD)

| ID | Tiêu chí | Kiểm chứng bằng |
|---|---|---|
| D1 | Mọi test pass, gồm 73 test cũ và các test mới của P2 | `python -m pytest -q tests/`, số test ghi vào báo cáo |
| D2 | Probe ruff xong; danh sách mã an toàn với đoạn code được ghim vào `textops.FRAGMENT_SAFE` kèm tham chiếu run | `results/p2-ruff-fragments/<run>` |
| D3 | `features.parquet` có `traj_id`, `k` và đúng 49 feature cho mọi step của `steps.parquet`. Có bảng tỷ lệ thiếu theo scaffold và thời gian tính mỗi step | `results/p2-features/<run>`; test ở Task 6 |
| D4 | B0, B1, B1′, B2, B3, B4 chạy được trên mẫu run thật mà không đọc nhãn | `tests/test_smoke_real.py` pass |
| D5 | Đã validate FSM trên nebius và có ghi chú mức khớp | `results/p2-fsm-validation/<run>`; ghi chú trong `docs/` |
| D6 | Code review xong; mọi phát hiện đã sửa (theo TDD) hoặc ghi rõ vì sao không sửa | Báo cáo review |
| D7 | Bản chốt Phần B được user duyệt và commit **trước** mọi run có metric theo nhãn | `git log`: commit Phần B đứng trước mọi `results/p3-*` |

**Không thuộc DoD:** chạy inner CV đầy đủ, train M1/M2. Hai việc này làm ngay sau khi commit Phần B, thuộc P3.

## 2. Giả định và ẩn số

| ID | Giả định / ẩn số | Ảnh hưởng nếu sai | Giải quyết ở đâu | Dự phòng |
|---|---|---|---|---|
| U1 | Định dạng của `nebius/SWE-agent-trajectories` (trường chứa action, nhãn `target`) | Task 9 không viết được adapter | Task 9 bước 1: đọc schema của 1 shard trước khi viết code (rẻ) | Không đọc được action → báo user, B4 chỉ có validate cấu trúc |
| U2 | Code Dubey ở `d756e2d` chạy được trên Windows + Python 3.13 | Mất B3 | Task 10 bước 1–2 | Thử HEAD `1b3e07f`; vẫn lỗi → hỏi user |
| U3 | Probe ruff có thể ra danh sách an toàn rất ngắn | Feature lint trên đoạn code gần như luôn = 0 | Task 2; kết quả là số đo, không phải lỗi | Ghi vào Phần B; không chỉnh ngưỡng 0,9 sau khi thấy kết quả |
| U4 | Regex heredoc/shell bỏ sót biến thể ngoài dữ liệu mẫu | Feature artifact thiếu ở mini-SWE-agent và Terminus2 | Test ở Task 1 dùng đoạn lệnh lấy từ dữ liệu thật; bảng tỷ lệ thiếu ở Task 6 (không dùng nhãn) | Bổ sung regex trước khi chốt Phần B; mọi bổ sung không nhìn nhãn |
| U5 | Thời gian tính feature mỗi step vừa ngân sách (còn khoảng 45 ms sau khi khởi động Python + ruff) | Plugin vượt ngân sách | Đo ở Task 6 | Báo user khi chốt Phần B; xử lý ở P5 |
| U6 | uv tải được CPython 3.13.10 (đã thấy trong `uv python list`) | Không dựng được venv Dubey | Task 10 bước 2 | Cài Python 3.13 thủ công |

## 3. Phương án đã cân nhắc

| Vấn đề | Phương án | Chọn | Lý do |
|---|---|---|---|
| Chia file | (a) một `features.py` chứa mọi thứ; (b) `textops.py` (hàm thuần trên văn bản) + `features.py` (`Tracker`, CLI) | (b) | Mỗi file một trách nhiệm, dễ review; vẫn chỉ dùng thư viện chuẩn |
| Gọi Dubey | (a) chạy cả pipeline bằng Python 3.13; (b) gọi subprocess với file JSON | (b) | Môi trường chính giữ nguyên Python 3.10; code ngoài bị cô lập trong venv riêng |
| Smoke test | (a) script riêng; (b) pytest trên mẫu dữ liệu thật, tự skip khi không có dữ liệu | (b) | Chạy cùng bộ test; có assert rằng không đọc cột nhãn |
| Chạy plan | (a) native: mình làm tuần tự trong phiên này; (b) subagent cho từng task | (a), khuyến nghị | Các task phụ thuộc chặt vào giao diện chung. Review độc lập có ở Task 12 |

## 4. Cấu trúc file

| File | Trách nhiệm | Task |
|---|---|---|
| `qcd/textops.py` (mới) | `Op`, `edit_ops`, mẫu lỗi, chữ ký lỗi, trạng thái trừu tượng, khóa action, đường dẫn test, `scan_text`, `tokens`, phân loại lệnh test, đọc dòng tổng kết test, ruff | 1, 2, 5 |
| `qcd/features.py` (mới) | `Tracker`, `run_features`, hằng số tên feature, CLI dựng bảng | 3–6 |
| `qcd/detect.py` (mới) | CUSUM, U phá hòa, rút 1 run mỗi task, ngưỡng conformal, ngưỡng trong mẫu, báo động, kết cục, τ̂, vai trò fold, mục tiêu tune | 7 |
| `qcd/baselines.py` (mới) | B0, B1/B1′, B2, B4 | 8 |
| `qcd/dubey.py`, `qcd/dubey_runner.py` (mới) | Ánh xạ sang định dạng của Dubey; gọi venv; runner chạy trong venv | 10 |
| `docs/2026-10-21-p2-design/scripts/ruff_fragments.py` (mới) | Probe ruff không dùng nhãn | 2 |
| `docs/<ngày chạy>-fsm-validation/` (mới) | Script validate FSM trên nebius và ghi chú kết quả | 9 |
| `tests/test_textops.py`, `test_features.py`, `test_detect.py`, `test_baselines.py`, `test_dubey.py`, `test_smoke_real.py` (mới) | Test | 1–11 |

---

## 5. Các task

Thứ tự phụ thuộc: 1 → 2 → (3, 4, 5) → 6; 7 độc lập; 8 cần 1; 9 cần 8; 10 cần 1; 11 cần 6, 7, 8, 10; 12 cần tất cả; 13 cần 2, 9, 12.

### Task 1: Tiện ích văn bản và trích thao tác sửa file (`qcd/textops.py`)

**Files:** Create `qcd/textops.py`, `tests/test_textops.py`

**Interfaces:**
- Consumes: `qcd.adapters.Step` (các trường `kind`, `command`, `args`, `message`, `obs`, `exit_code`).
- Produces:

```python
Op = namedtuple("Op", "path old new mode")   # mode ∈ {"whole", "fragment", "unknown", "undo", "delete"}
def edit_ops(step) -> list[Op]
def exec_error(text: str) -> bool
def editor_error(text: str) -> bool
def error_signature(text: str) -> str | None   # dòng CUỐI khớp mẫu lỗi; chữ số → "0"; ≤ 200 ký tự
def state_head(step) -> str                    # "shell:python", "edit:a.py", "think:"
def action_key(step) -> str                    # sha1 12 ký tự của kind + lệnh chuẩn hóa + json(args, sort_keys)
def is_test_path(path: str) -> bool
def scan_text(obs: str, prev_obs: str) -> str  # 10.000 ký tự cuối; quy tắc ảnh chụp màn hình
def tokens(text: str) -> set[str]              # định danh ≥ 3 ký tự, chữ thường, trừ STOPWORDS
SCREEN_MARKER = "Current Terminal Screen"
```

- [ ] **Bước 1: Viết test fail** (`S = Step`, viết tắt):

```python
assert edit_ops(S("edit", "x", args={"command": "create", "path": "a.py", "file_text": "x = 1\n"})) == [Op("a.py", None, "x = 1\n", "whole")]
assert edit_ops(S("edit", "create", args={"command": "create", "path": "a.py"})) == [Op("a.py", None, "", "whole")]
assert edit_ops(S("edit", "x", args={"command": "str_replace", "path": "a.py", "old_str": "o", "new_str": "n"})) == [Op("a.py", "o", "n", "fragment")]
assert edit_ops(S("edit", "x", args={"command": "insert", "path": "a.py", "new_str": "n"})) == [Op("a.py", None, "n", "fragment")]
assert edit_ops(S("edit", "edit", args={"command": "edit", "path": "a.py", "start": 3, "end": 4, "new_str": "n"})) == [Op("a.py", None, "n", "fragment")]
assert edit_ops(S("edit", "x", args={"command": "undo_edit", "path": "a.py"})) == [Op("a.py", None, None, "undo")]
assert edit_ops(S("edit", "edit", args={})) == [Op("", None, None, "unknown")]          # 8 step SWE-agent có args rỗng
assert edit_ops(S("shell", "bash", "cat > src/a.py <<'EOF'\nx = 1\nEOF")) == [Op("src/a.py", None, "x = 1", "whole")]
assert edit_ops(S("shell", "bash", "cat <<EOF > a.py\nx = 1\nEOF")) == [Op("a.py", None, "x = 1", "whole")]
assert edit_ops(S("shell", "bash", "cat >> a.py << EOF\ny\nEOF")) == [Op("a.py", None, "y", "fragment")]
assert edit_ops(S("shell", "bash", "tee a.py <<EOF\nz\nEOF")) == [Op("a.py", None, "z", "whole")]
assert edit_ops(S("shell", "keystrokes", "cat > a.py << 'EOF'\nprint(1)\nEOF\n")) == [Op("a.py", None, "print(1)", "whole")]   # keystroke Terminus2
assert edit_ops(S("shell", "bash", "sed -i 's/a/b/' x.py")) == [Op("x.py", None, None, "unknown")]
assert edit_ops(S("shell", "bash", "echo 'v' > a.txt")) == [Op("a.txt", None, None, "unknown")]
assert edit_ops(S("shell", "bash", "python - <<EOF\nopen('a.py','w').write('x')\nEOF")) == [Op("a.py", None, None, "unknown")]
assert edit_ops(S("shell", "bash", "cp a.py b.py")) == [Op("b.py", None, None, "unknown")]
assert edit_ops(S("shell", "bash", "git apply p.diff")) == [Op("", None, None, "unknown")]
assert edit_ops(S("shell", "bash", "rm -f tests/test_x.py")) == [Op("tests/test_x.py", None, None, "delete")]
assert edit_ops(S("shell", "bash", "cat > a.sh <<EOF\nrm -rf x\nEOF")) == [Op("a.sh", None, "rm -rf x", "whole")]   # thân heredoc không bị coi là lệnh
assert edit_ops(S("shell", "bash", "cat > a.py <<EOF\nx = 1")) == [Op("a.py", None, "x = 1", "whole")]              # heredoc thiếu dòng kết thúc
assert edit_ops(S("shell", "bash", "ls -la")) == [] and edit_ops(S("shell", "bash", "")) == []
assert exec_error("Traceback (most recent call last):\n  File \"a.py\"\nValueError: x")
assert exec_error("bash: foo: command not found") and exec_error("ValueError: bad")
assert not exec_error("src/x.py:3:    raise ValueError(msg)") and not exec_error("all good")
assert editor_error("ERROR:\nInvalid `path` parameter") and editor_error("No replacement was performed, old_str `x` did not appear verbatim")
assert not editor_error("The file a.py has been edited.")
assert error_signature("Traceback (most recent call last):\n  File \"a.py\", line 12\nValueError: x=3") == "ValueError: x=0"
assert error_signature("all good") is None
assert state_head(S("shell", "bash", "cd /repo && sudo FOO=1 timeout 10 python -m pytest")) == "shell:python"
assert state_head(S("edit", "x", args={"command": "str_replace", "path": "src/a.py"})) == "edit:a.py"
assert state_head(S("think", "think")) == "think:"
assert action_key(S("shell", "bash", "ls  -la", message="m1")) == action_key(S("shell", "bash", "ls -la", message="m2"))
assert action_key(S("shell", "bash", "ls -la")) != action_key(S("shell", "bash", "ls"))
assert all(map(is_test_path, ["tests/test_a.py", "a_test.py", "src/conftest.py", "testing/x.py"])) and not is_test_path("src/latest.py")
assert scan_text("x" * 1_000_000, "") == "x" * 10_000
prev = f"{SCREEN_MARKER}\nTraceback (most recent call last):\nValueError: old\n$ "
assert scan_text(f"{SCREEN_MARKER}\nTraceback (most recent call last):\nValueError: old\n$ ls\na.py", prev) == "$ ls\na.py"
assert scan_text("plain\r\nValueError: y", "") == "plain\nValueError: y"
assert tokens("cat parse_config.py") == {"parse_config"}      # "cat" là stopword, "py" < 3 ký tự
```

- [ ] **Bước 2: Chạy test, phải fail**
  - Lệnh: `python -m pytest -q tests/test_textops.py`
  - Kỳ vọng: FAIL với `ModuleNotFoundError: No module named 'qcd.textops'`.
- [ ] **Bước 3: Cài đặt tối thiểu cho tới khi test qua.**
  - Regex heredoc lấy từ `HEREDOC_OPEN` của `docs/2026-10-20-p0-probe/scripts/probe.py`.
  - Nhận diện lệnh ghi file theo `bash_edits` và `HIDDEN` của `diag_g3g4.py`, nhưng trả về cả nội dung.
  - STOPWORDS gồm khoảng 150 từ tiếng Anh và shell, ghi thành hằng số.
- [ ] **Bước 4: Chạy lại.** `python -m pytest -q tests/` phải pass hết, cả 73 test cũ.
- [ ] **Bước 5: Thêm test hồi quy trên dữ liệu thật.** Lấy 5 lệnh heredoc thật của mini-SWE-agent/TB và Terminus2 bằng `steps.parquet` (chỉ cột `command`, không đọc nhãn), dán nguyên văn vào test, kiểm `edit_ops` trả đúng path và nội dung.
- [ ] **Bước 6: Commit:** `feat(p2): textops — trích thao tác sửa file, mẫu lỗi, trạng thái trừu tượng (TDD)`

### Task 2: Ruff và probe "an toàn với đoạn code" (`qcd/textops.py`, script probe)

**Files:**
- Modify `qcd/textops.py`, `tests/test_textops.py`.
- Create `docs/2026-10-21-p2-design/scripts/ruff_fragments.py`.

**Interfaces:**
- Consumes: `edit_ops` (Task 1).
- Produces:

```python
RUFF = "ruff"; RUFF_VERSION = "0.15.12"
def ruff_findings(code: str) -> list[tuple[str, int]] | None    # (mã, dòng); None nếu không có ruff, lỗi hoặc quá 10 s
def lint_counts(code: str, fragment: bool) -> tuple[int, int, int] | None   # (cú pháp, F, S); đoạn code: dedent + chỉ mã trong FRAGMENT_SAFE
FRAGMENT_SAFE: frozenset[str]   # ghim sau probe, kèm comment trỏ tới run
```

- [ ] **Bước 1: Viết test fail:**

```python
assert ruff_findings("import os\n") == [("F401", 1)]
assert ruff_findings("x = (\n")[0][0] == "invalid-syntax"
assert subprocess.run([RUFF, "--version"], capture_output=True, text=True).stdout.split()[-1] == RUFF_VERSION
monkeypatch.setattr(textops, "RUFF", "ruff-khong-ton-tai"); assert ruff_findings("x = 1\n") is None
def boom(*a, **k): raise subprocess.TimeoutExpired("ruff", 10)
monkeypatch.setattr(textops.subprocess, "run", boom); assert ruff_findings("x = 1\n") is None   # ruff treo quá 10 s
assert lint_counts("import os\n", fragment=False) == (0, 1, 0)
assert lint_counts("    import os\n", fragment=True)[1] == (1 if "F401" in FRAGMENT_SAFE else 0)   # dedent trước
```

- [ ] **Bước 2:** `python -m pytest -q tests/test_textops.py` phải FAIL ở các test mới.
- [ ] **Bước 3:** Cài `ruff_findings` và `lint_counts`, tạm đặt `FRAGMENT_SAFE = frozenset()`. Chạy lại cho tới khi pass.
- [ ] **Bước 4: Viết và chạy probe** (`design.md` §2.4), không đọc cột nhãn:
  - đọc `steps.parquet` (`traj_id`, `kind`, `command`, `args`) của các run `include`;
  - nội dung `.py` toàn văn lấy bằng `edit_ops`, bỏ trùng theo sha256;
  - độ dài cửa sổ rút từ phân phối số dòng `new_str` của các `str_replace` `.py`;
  - mỗi file tối đa 3 cửa sổ, seed 0;
  - precision_c theo (mã, dòng tuyệt đối);
  - mã an toàn ⇔ precision ≥ 0,9, hoặc có < 10 lỗi trên cửa sổ.
  - Lệnh: `python -I -X utf8 docs/2026-10-21-p2-design/scripts/ruff_fragments.py data/processed/codetracebench-aa213b8`
  - Ghi `results/p2-ruff-fragments/<ts>_seed0/` (`table.csv` theo mã: số lỗi trên cửa sổ, precision, an toàn hay không), kèm `params.json` và `env.txt`.
- [ ] **Bước 5:** Ghim kết quả vào `FRAGMENT_SAFE`, comment trỏ tới run; chạy lại test.
- [ ] **Bước 6: Checkpoint.** Đọc bảng probe (không có nhãn). Ghi số mã an toàn / không an toàn vào báo cáo task. Không chỉnh ngưỡng 0,9.
- [ ] **Bước 7: Commit:** `feat(p2): ruff trên đoạn code — probe không dùng nhãn, ghim FRAGMENT_SAFE`

### Task 3: `Tracker` — kênh process (`qcd/features.py`)

**Files:** Create `qcd/features.py`, `tests/test_features.py`

**Interfaces:**
- Consumes: Task 1.
- Produces:

```python
FEATURES_P = ("p_kind_shell", "p_kind_input", "p_kind_edit", "p_kind_view", "p_kind_python", "p_kind_think",
              "p_kind_finish", "p_kind_rejected", "p_kind_other", "p_err", "p_err_streak", "p_err_rate5",
              "p_rep_cmd20", "p_rep_consec", "p_rep_err20", "p_cycle10", "p_obs_len", "p_cmd_len")
class Tracker:
    def __init__(self, task: str): ...
    def update(self, step) -> dict[str, float | None]: ...
```

- [ ] **Bước 1: Viết test fail** (`seq(...)` = chạy `Tracker` qua chuỗi step, trả danh sách dict; `lp = math.log1p`):

```python
f = seq(S("shell", "bash", "ls", exit_code=2))[0]; assert f["p_kind_shell"] == 1 and f["p_kind_edit"] == 0 and f["p_err"] == 1
assert seq(S("shell", "bash", "x", obs="ValueError: y", exit_code=0))[0]["p_err"] == 0          # có exit code thì dùng exit code
assert seq(S("shell", "bash", "x", obs="Traceback (most recent call last):\nKeyError: 1"))[0]["p_err"] == 1
assert seq(S("shell", "keystrokes", "ls\n", obs=""))[0]["p_err"] is None
assert seq(S("edit", "x", args={"command": "str_replace", "path": "a.py"}, obs="No replacement was performed"))[0]["p_err"] == 1
assert seq(S("rejected", "x"))[0]["p_err"] == 1 and seq(S("think", "think"))[0]["p_err"] is None
errs = [S("shell", "b", str(i), exit_code=c) for i, c in enumerate([1, None, 1, 0, 1, 1])]
assert [r["p_err_streak"] for r in seq(*errs)] == [1, 1, 2, 0, 1, 2]
r = seq(S("shell", "b", "ls"), S("shell", "b", "pwd"), S("shell", "b", "ls"))
assert r[2]["p_rep_cmd20"] == lp(1) and r[2]["p_rep_consec"] == 1 and r[2]["p_cycle10"] == 1 - 2 / 3
far = [S("shell", "b", "ls")] + [S("shell", "b", f"echo {i}") for i in range(21)] + [S("shell", "b", "ls")]
assert seq(*far)[-1]["p_rep_cmd20"] == 0                                                          # ngoài cửa sổ 20 step
e = seq(S("shell", "b", "a", obs="ValueError: x=1", exit_code=1), S("shell", "b", "b", obs="ValueError: x=2", exit_code=1))
assert e[1]["p_rep_err20"] == lp(1)
assert seq(S("shell", "b", "ls"))[0]["p_cycle10"] is None
scr = f"{SCREEN_MARKER}\nTraceback (most recent call last):\nValueError: old\n$ "
t = seq(S("shell", "keystrokes", "a\n", obs=scr), S("shell", "keystrokes", "b\n", obs=scr + "ls\nok"))
assert t[1]["p_err"] == 0                                                                         # lỗi cũ trên màn hình không tính lại
```

- [ ] **Bước 2:** `python -m pytest -q tests/test_features.py` phải FAIL.
- [ ] **Bước 3:** Cài kênh P trong `Tracker`.
  - Trạng thái chỉ gồm deque độ dài ≤ 20 chứa khóa action, chữ ký lỗi, trạng thái trừu tượng, cộng các bộ đếm.
  - Cài đặt tới khi pass.
- [ ] **Bước 4:** `python -m pytest -q tests/` phải pass.
- [ ] **Bước 5: Commit:** `feat(p2): Tracker — kênh process (18 feature)`

### Task 4: `Tracker` — kênh artifact, nhóm sửa file A-edit

**Files:** Modify `qcd/features.py`, `tests/test_features.py`

**Interfaces:**
- Consumes: `edit_ops`, `lint_counts`, `is_test_path` (Task 1–2).
- Produces:

```python
FEATURES_AEDIT = ("a_n_edits", "a_n_py", "a_whole", "a_syn", "a_flake", "a_sec", "a_lint_delta", "a_add_lines",
                  "a_del_lines", "a_reedit20", "a_self_over", "a_revert", "a_test_file", "a_assert_drop",
                  "a_skip_add", "a_test_rm", "a_since_edit", "a_edits_w10", "a_lint_w10")
CONTENT_DERIVED = ("a_whole", "a_syn", "a_flake", "a_sec", "a_lint_delta", "a_add_lines", "a_del_lines",
                   "a_self_over", "a_revert", "a_assert_drop", "a_skip_add", "a_lint_w10")   # 12 feature †
```

- [ ] **Bước 1: Viết test fail.** Để kết quả tất định, monkeypatch hai thứ:
  - `textops.ruff_findings` thành hàm giả, ví dụ: "import" → F401 ở dòng 1; "(" → `invalid-syntax`;
  - `textops.FRAGMENT_SAFE = frozenset({"invalid-syntax", "F401"})`, để test không phụ thuộc kết quả probe.

```python
cr = S("edit", "x", args={"command": "create", "path": "b.py", "file_text": "import os\nx = 1\n"})
f = seq(cr)[0]; assert (f["a_n_edits"], f["a_n_py"], f["a_whole"], f["a_flake"]) == (1, 1, 1, 1)
rp = S("edit", "x", args={"command": "str_replace", "path": "b.py", "old_str": "x = 1", "new_str": "x = (\n"})
g = seq(cr, rp)[1]; assert g["a_whole"] == 0 and g["a_lint_delta"] == 1 and g["a_reedit20"] == lp(1)
assert seq(S("shell", "b", "ls"))[0]["a_whole"] is None and seq(S("shell", "b", "ls"))[0]["a_n_edits"] == 0
add = S("edit", "x", args={"command": "str_replace", "path": "c.py", "old_str": "a", "new_str": "value = compute_total()"})
over = S("edit", "x", args={"command": "str_replace", "path": "c.py", "old_str": "value = compute_total()", "new_str": "v = 0"})
assert seq(add, over)[1]["a_self_over"] == 1 and seq(add)[0]["a_self_over"] == 0
back = S("edit", "x", args={"command": "str_replace", "path": "c.py", "old_str": "v = 0", "new_str": "a"})
assert seq(add, back)[1]["a_revert"] == 1
assert seq(S("edit", "x", args={"command": "undo_edit", "path": "c.py"}))[0]["a_revert"] == 1
t = S("edit", "x", args={"command": "str_replace", "path": "tests/test_c.py",
                         "old_str": "assert a\nassert b", "new_str": "@pytest.mark.skip\nassert a"})
h = seq(t)[0]; assert (h["a_test_file"], h["a_assert_drop"], h["a_skip_add"]) == (1, 1, 1)
assert seq(S("shell", "b", "rm tests/test_c.py"))[0]["a_test_rm"] == 1
r = seq(S("shell", "b", "ls"), cr, *[S("shell", "b", f"e{i}") for i in range(60)])
assert r[0]["a_since_edit"] is None and r[4]["a_since_edit"] == 3 and r[-1]["a_since_edit"] == 50
assert seq(S("edit", "edit", args={}))[0]["a_n_edits"] == 1                                       # args rỗng: không lỗi
```

- [ ] **Bước 2:** Chạy, phải FAIL.
- [ ] **Bước 3:** Cài đặt. Trạng thái của `Tracker` thêm:
  - hash các dòng agent đã thêm, theo path (cho `a_self_over`);
  - hash các old, theo path (cho `a_revert`);
  - số assert và số marker skip của toàn văn gần nhất, theo path;
  - deque chứa các step sửa gần đây.
- [ ] **Bước 4:** `python -m pytest -q tests/` phải pass.
- [ ] **Bước 5: Commit:** `feat(p2): Tracker — kênh artifact nhóm sửa file (19 feature)`

### Task 5: `Tracker` — nhóm test A-test và kênh bám yêu cầu R

**Files:** Modify `qcd/textops.py`, `qcd/features.py`, các file test tương ứng.

**Interfaces:**
- Produces:

```python
def test_kind(command: str) -> str | None             # "framework" | "adhoc" | None (cài gói, chỉ xem, không phải test)
def test_summary(text: str) -> tuple[int, int] | None  # (số passed, số failed + error)
FEATURES_ATEST = ("t_fw", "t_adhoc", "t_fail", "t_npass", "t_nfail", "t_regress", "t_fail_streak", "t_since_pass")
FEATURES_R = ("r_overlap", "r_overlap_msg", "r_cov10", "r_path_task")
```

- [ ] **Bước 1: Viết test fail:**

```python
assert test_kind("cd /r && python -m pytest -q tests/") == "framework" and test_kind("python test_repro.py") == "adhoc"
assert test_kind("pip install pytest") is None and test_kind("ls tests") is None
assert test_summary("===== 2 failed, 3 passed in 0.51s =====") == (3, 2)
assert test_summary("===== 1 warning, 1 error in 0.51s =====") == (0, 1)
assert test_summary("Ran 4 tests in 0.010s\n\nFAILED (failures=1)") == (3, 1) and test_summary("Ran 2 tests in 0.1s\n\nOK") == (2, 0)
assert test_summary("hello") is None
py = lambda obs, code=None: S("shell", "b", "python -m pytest -q", obs=obs, exit_code=code)
r = seq(py("===== 5 passed in 1.2s ====="), S("shell", "b", "ls"), py("===== 1 failed, 4 passed in 1s ====="))
assert (r[0]["t_fw"], r[0]["t_fail"], r[0]["t_npass"]) == (1, 0, lp(5)) and r[1]["t_fail"] is None
assert (r[2]["t_fail"], r[2]["t_regress"], r[2]["t_fail_streak"], r[2]["t_since_pass"]) == (1, 1, 1, 2)
assert seq(py("no summary", code=1))[0]["t_fail"] == 1 and seq(py("no summary"))[0]["t_fail"] is None
tr = Tracker("parse_config handles empty path in config.py")
f = tr.update(S("shell", "b", "cat parse_config.py")); assert f["r_overlap"] == 1.0 and f["r_overlap_msg"] is None
g = tr.update(S("view", "read", args={"path": "src/config.py"})); assert g["r_path_task"] == 1
assert Tracker("x").update(S("view", "read", args={"path": "src/other.py"}))["r_path_task"] == 0
assert Tracker("x").update(S("shell", "b", "ls"))["r_path_task"] is None
```

- [ ] **Bước 2:** Chạy, phải FAIL.
- [ ] **Bước 3:** Cài đặt. `test_kind` theo `test_kind` của `diag_g3g4.py`; `test_summary` mở rộng `SUM_BROAD`, có trích số.
  - "Path mà step chạm tới" (`r_path_task`) = path của các thao tác trong `edit_ops`, cộng `args["path"]`.
  - Lệnh shell không ghi file thì coi là không chạm path (None). Không đoán path từ đối số của `cat` hay `grep`, để tránh thêm heuristic.
  - Chạy tới khi pass.
- [ ] **Bước 4:** `python -m pytest -q tests/` phải pass.
- [ ] **Bước 5: Commit:** `feat(p2): Tracker — nhóm test và kênh bám yêu cầu (12 feature)`

### Task 6: Tuần tự hóa, kiểm tính online, CLI dựng bảng feature

**Files:** Modify `qcd/features.py`, `tests/test_features.py`

**Interfaces:**
- Produces:

```python
FEATURES = FEATURES_P + FEATURES_AEDIT + FEATURES_ATEST + FEATURES_R   # 49 tên
def run_features(task: str, steps: list) -> list[dict]
Tracker.to_dict(self) -> dict; Tracker.from_dict(d: dict) -> Tracker   # JSON
def main(processed_dir: str) -> pathlib.Path   # ghi features.parquet + results/p2-features/<ts>_seed0
```

- [ ] **Bước 1: Viết test fail:**
  - `len(FEATURES) == 49` và không có tên trùng.
  - **Tuần tự hóa:** trên một run tổng hợp 30 step có đủ loại, cắt ở step 15: `Tracker.from_dict(json.loads(json.dumps(t.to_dict())))` chạy tiếp phải cho đúng các dict của lần chạy liền.
  - **Tính online:** trên 20 run thật lấy theo thứ tự `traj_id` (skip nếu không có dữ liệu), `run_features(task, steps[:k])[-1] == run_features(task, steps)[k-1]` với mọi k.
  - **Cấm `tool`/`turn`:** đổi `tool` và `turn` của mọi step, kết quả `run_features` không đổi.
  - **CLI:** chạy `main()` trên một thư mục processed tổng hợp nhỏ (`tmp_path`). `features.parquet` có cột đúng `["traj_id", "k", *FEATURES]`; dòng của mini-SWE-agent có mọi feature trong `CONTENT_DERIVED` = NaN và `a_n_edits` không NaN.
  - **Thời gian:** observation 1 MB không làm thời gian một lần `update` vượt 50 ms (không tính ruff).
- [ ] **Bước 2:** Chạy, phải FAIL.
- [ ] **Bước 3:** Cài `to_dict`/`from_dict`, `run_features`, `main`.
  - `main` đọc `steps.parquet` và `runs.parquet[["traj_id", "agent", "task"]]`.
  - Đo thời gian mỗi step bằng `time.perf_counter`.
  - Ghi `table.csv` (tỷ lệ thiếu và trung bình theo scaffold × feature; thời gian p50/p95/p99), `params.json` (commit code, `code_dirty`, phiên bản ruff, sha256 đầu vào/đầu ra, run probe ruff), `env.txt`.
  - Chạy tới khi pass.
- [ ] **Bước 4: Chạy trên dữ liệu thật:** `python -I -X utf8 qcd/features.py data/processed/codetracebench-aa213b8`
- [ ] **Bước 5: Checkpoint** (không dùng nhãn). Đọc `table.csv` và kiểm:
  - `p_err` thiếu nhiều ở Terminus2 (lệnh không phải lệnh cuối của episode);
  - feature † = NaN ở mini-SWE-agent;
  - không feature nào thiếu 100% ở mọi scaffold.
  - Có bất thường thì sửa code (TDD) rồi chạy lại thành run mới.
- [ ] **Bước 6: Commit:** `feat(p2): features.parquet 49 feature + kiểm tính online, tuần tự hóa`. Commit cả thư mục `results/p2-features/…`.

### Task 7: Lõi detector (`qcd/detect.py`)

**Files:** Create `qcd/detect.py`, `tests/test_detect.py`

**Interfaces:**

```python
def cusum(incs: list[float], delta: float = 0.0) -> list[float]
def tie_u(seed: int, traj_id: str) -> float                     # từ sha256(f"{seed}:{traj_id}"), nằm trong [0, 1)
def one_run_per_task(runs: list[tuple[str, str]], seed: int) -> list[str]   # (traj_id, task_name) → traj_id được chọn
def conformal_threshold(pairs: list[tuple[float, float]], alpha: float) -> tuple[float, float]   # (h, u_h); (inf, 1.0) khi r > n
def insample_threshold(pairs: list[tuple[float, float]], q: float = 0.9) -> tuple[float, float]
def first_alarm(stats: list[float], u: float, thr: tuple[float, float]) -> int | None              # đánh số từ 1
def outcome(alarm: int | None, tau: int) -> str                  # "detected" | "premature" | "missed"
def tau_hat(stats: list[float], alarm: int) -> int
def outer_roles(k: int) -> dict                                  # {"test": k, "cal": (k+1)%5, "train": [3 fold còn lại]}
def tune_objective(runs: list[dict]) -> float   # mỗi dict: stats, u, agent, pop, tau. CHỈ GỌI SAU KHI CHỐT PHẦN B
```

- [ ] **Bước 1: Viết test fail:**

```python
assert cusum([1, -2, 3]) == [1, 0, 3] and cusum([1, -2, 3], 0.5) == [0.5, 0, 2.5]
p = lambda n: [(float(i), 0.5) for i in range(n)]
assert conformal_threshold(p(19), 0.05)[0] == 18.0 and conformal_threshold(p(18), 0.05)[0] == float("inf")
assert conformal_threshold(p(9), 0.1)[0] == 8.0 and conformal_threshold(p(8), 0.1)[0] == float("inf")
assert first_alarm([0, 1, 2, 1], 0.1, (1.5, 0.3)) == 3
assert first_alarm([0, 1, 2], 0.7, (2.0, 0.5)) == 3 and first_alarm([0, 1, 2], 0.2, (2.0, 0.5)) is None   # phá hòa bằng U
assert [outcome(3, 5), outcome(5, 5), outcome(None, 5)] == ["premature", "detected", "missed"]
assert tau_hat([1, 0, 2, 3], 4) == 3 and tau_hat([1, 2, 3], 3) == 1
assert outer_roles(4) == {"test": 4, "cal": 0, "train": [1, 2, 3]}
sel = one_run_per_task([("a1", "A"), ("a2", "A"), ("b1", "B")], 0)
assert len(sel) == 2 and {"b1"} <= set(sel) and sel == one_run_per_task([("a1", "A"), ("a2", "A"), ("b1", "B")], 0)
assert 0 <= tie_u(0, "x") < 1 and tie_u(0, "x") != tie_u(1, "x")
```

  - **Test mô phỏng** (Review Focus 5):
    - 200 lần lặp, seed cố định. Mỗi lần có 50 run hiệu chỉnh và 2.000 run test, max ∈ {0, 1, 2} với xác suất (0,5; 0,3; 0,2).
    - Ngưỡng có phá hòa ở α = 0,1.
    - PFA thực trung bình phải nằm trong [0,08; 0,105].
    - Kiểm thêm phiên bản không phá hòa (so sánh chặt thuần) cho PFA trung bình < 0,05, để chứng minh cơ chế phá hòa thực sự có tác dụng.
- [ ] **Bước 2:** Chạy, phải FAIL.
- [ ] **Bước 3:** Cài đặt tối thiểu. `tune_objective` ghi docstring nêu điều cấm của #13, và không được gọi ở bất kỳ test nào chạy trên dữ liệu thật.
- [ ] **Bước 4:** `python -m pytest -q tests/` phải pass.
- [ ] **Bước 5: Commit:** `feat(p2): lõi detector — CUSUM, ngưỡng conformal có phá hòa, 1 run/task, báo động, τ̂`

### Task 8: Baseline B0, B1/B1′, B2, B4 (`qcd/baselines.py`)

**Files:** Create `qcd/baselines.py`, `tests/test_baselines.py`

**Interfaces:**
- Consumes: `textops.editor_error`, `textops.edit_ops`, giá trị `p_err` lấy từ `Tracker`.
- Produces:

```python
def stat_b0(n_steps: int) -> list[float]
def stuck_stats(steps: list) -> list[float]            # B1: max(r1/4, r2/3, r4/6); 0 khi k < 3
def stuck_asis_alarm(steps: list) -> int | None        # B1′: step đầu tiên có stuck_stats ≥ 1
def b2_fit(err_pre: list[int], err_post: list[int], rule) -> tuple[float, float]   # rule: "mle" hoặc hệ số r; p1 ≤ 0,95
def b2_stats(errs: list[int | None], p0: float, p1: float) -> list[float]
def b4_symbol(step) -> str                             # edit | search | navigate | submit | assistant | execute
def b4_warmup(train_lengths: list[int]) -> int         # ⌈0,1 × trung bình⌉
def b4_stats(symbols: list[str], w: int, u_min: int) -> list[float]
```

- [ ] **Bước 1: Viết test fail:**

```python
assert stat_b0(4) == [1, 2, 3, 4]
ls = [S("shell", "b", "ls", obs=f"out{i}", message=f"m{i}") for i in range(4)]     # output và message khác nhau vẫn tính là giống
assert stuck_stats(ls)[:2] == [0, 0] and stuck_stats(ls)[2] == 0.75 and stuck_stats(ls)[3] == 1.0 and stuck_asis_alarm(ls) == 4
er = [S("edit", "x", args={"command": "str_replace", "path": "a.py", "old_str": "q", "new_str": "w"},
        obs="No replacement was performed") for _ in range(3)]
assert stuck_stats(er)[2] == 1.0 and stuck_asis_alarm(er) == 3
ab = [S("shell", "b", c, obs=o) for c, o in [("a", "x"), ("b", "y")] * 3]
assert stuck_stats(ab)[4] == 5 / 6 and stuck_stats(ab)[5] == 1.0 and stuck_asis_alarm(ab) == 6
assert stuck_stats(ls[:2]) == [0, 0] and stuck_asis_alarm(ls[:2]) is None
assert b2_fit([0] * 9 + [1], [1, 0, 0], "mle") == (0.1, 1 / 3) and b2_fit([0] * 9 + [1], [1], 2) == (0.1, 0.2)
assert b2_fit([0, 1], [1], 4)[1] == 0.95                                     # chặn trên 0,95
s = b2_stats([1, None, 0], 0.1, 0.3); assert s[0] > 0 and s[1] == s[0] and s[2] < s[1]
sym = {"edit": S("edit", "x", args={"command": "create", "path": "a.py"}), "search": S("shell", "b", "grep -rn foo ."),
       "navigate": S("shell", "b", "git diff"), "submit": S("finish", "finish"), "assistant": S("rejected", "x"),
       "execute": S("shell", "b", "python a.py")}
assert all(b4_symbol(st) == k for k, st in sym.items())
assert b4_symbol(S("view", "search_dir", "search_dir foo")) == "search" and b4_symbol(S("shell", "b", "cat > a.py <<EOF\nx\nEOF")) == "edit"
assert b4_warmup([10, 20, 30]) == 2
assert b4_stats(["execute"] * 6, 1, 2)[4] == 0.8                             # L = 5 → 1 − 1/5
```

  - **Kiểm tính tương đương ở ngưỡng 0,778:** trên 500 chuỗi ký hiệu ngẫu nhiên (seed 0), với mọi k ≥ w: `s_k > 0.778` ⇔ `(cycle_k > 0.778 and u_k >= u_min) or L_k >= 5`.
- [ ] **Bước 2:** Chạy, phải FAIL.
- [ ] **Bước 3:** Cài đặt theo `design.md` §4.0–4.4. Chạy tới khi pass.
- [ ] **Bước 4:** `python -m pytest -q tests/` phải pass.
- [ ] **Bước 5: Commit:** `feat(p2): baseline B0 đếm bước, B1/B1′ StuckDetector, B2 CUSUM Bernoulli, B4 FSM cycle-rate`

### Task 9: Validate FSM trên `nebius/SWE-agent-trajectories` (A14)

**Files:**
- Create `docs/<ngày chạy>-fsm-validation/fsm_validate.py`, `docs/<ngày chạy>-fsm-validation/notes.md`.
- Thêm test parser vào `tests/test_baselines.py`.

**Interfaces:** Consumes `b4_symbol`, `b4_warmup`, `b4_stats` (Task 8).

- [ ] **Bước 1: Đọc schema** (U1).
  - Lấy revision hiện tại và danh sách file bằng `HfApi().dataset_info("nebius/SWE-agent-trajectories")`.
  - Tải **1 shard** vào thư mục mới `D:\paper_ai_data\nebius-swe-agent\<sha>\`.
  - Dùng `python -I` + pyarrow để in schema và 1 dòng (cắt ngắn).
  - Ghi nhận: trường chứa action, nhãn `target`, trường model.
- [ ] **Bước 2: Viết test fail cho parser** trên một dòng giả mô phỏng đúng schema vừa đọc.
  - Hàm `nebius_symbols(row) -> list[str]` trả chuỗi ký hiệu.
  - Ví dụ action `find_file x` → "search"; `edit 1:2` → "edit"; `python a.py` → "execute"; `submit` → "submit".
- [ ] **Bước 3:** Cài parser, chạy tới khi pass.
- [ ] **Bước 4: Tải đủ dữ liệu** (khoảng 1,1 GB), ghi sha256 từng file vào `params.json`.
- [ ] **Bước 5: Chạy validate.** Với seed 0–4:
  - rút 2.000 dòng, split 80/20, w = `b4_warmup` trên phần train;
  - (V1) chỉ dùng cycle rate (có warm-up) ở các ngưỡng {0,750; 0,842; 0,885; 0,917; 0,957};
  - (V2) monitor với θ = 0,778 và u_min ∈ {2..6};
  - tính precision/recall/F1 mức run cho lớp thất bại, trên phần test và trên cả 2.000 dòng;
  - ghi vào `results/p2-fsm-validation/<ts>_seed0/`.
- [ ] **Bước 6: Viết ghi chú.**
  - Bảng so với Table 40/41/25 (theo tác giả): độ lệch tính bằng điểm % và độ dao động giữa các seed.
  - **Điều kiện báo user:** recall lệch > 20 điểm % ở cả 4 ngưỡng của Table 41 → dừng, báo user trước khi dùng B4.
- [ ] **Bước 7: Commit:** `feat(p2): validate FSM cycle-rate trên mẫu nebius (A14)`. Commit cả kết quả và ghi chú; không commit dữ liệu nebius.

### Task 10: B3 Dubey — code gốc + adapter

**Files:** Create `qcd/dubey.py`, `qcd/dubey_runner.py`, `tests/test_dubey.py`

**Interfaces:**

```python
DUBEY_COMMIT = "d756e2d509f7e01967aee43b713112ef29eb89ba"
DUBEY_REPO = r"D:\paper_ai_data\ext\agent-trajectory-sentinel"
DUBEY_PY = r"D:\paper_ai_data\envs\dubey-d756e2d\Scripts\python.exe"
def to_dubey_steps(task: str, steps: list, errs: list[int | None]) -> list[dict]
def run_dubey(fit: dict[str, list[dict]], score: dict[str, list[dict]], config: dict, seed: int) -> dict[str, dict]
    # → {traj_id: {"stat": [float, ...], "channels": [[float, ...], ...]}}
# dubey_runner.py (chạy trong venv): python dubey_runner.py <request.json> <response.json>
```

- [ ] **Bước 1: Lấy code** (U2).
  - `git clone https://github.com/sunnydubey1111/agent-trajectory-sentinel D:\paper_ai_data\ext\agent-trajectory-sentinel`, rồi `git -C … checkout d756e2d`.
  - Đọc lại tại commit này các chữ ký sẽ gọi: `episode_from_trace`, `Standardizer`, `ChannelMaxESNMonitor.__init__/fit/start_episode/score_step`, `score_episode_components`.
- [ ] **Bước 2: Dựng venv.**
  - `uv venv --python 3.13 D:\paper_ai_data\envs\dubey-d756e2d`;
  - `uv pip install --python D:\paper_ai_data\envs\dubey-d756e2d\Scripts\python.exe -r D:\paper_ai_data\ext\agent-trajectory-sentinel\requirements-core.lock.txt`.
  - Ghi `pip freeze` vào ghi chú của task.
- [ ] **Bước 3: Viết test fail:**

```python
d = to_dubey_steps("fix bug", [S("shell", "b", "ls -la", message="look", obs="a.py\n" * 50)], [0])[0]
assert d["text"] == "look [shell(ls -la) -> " + ("a.py\n" * 50)[:100] + "]" and d["action"] == "tool_call"
assert d["error"] is False and d["token_logprobs"] == [] and d["logprobs_available"] is False and d["task"] == "fix bug"
assert d["tool_events"][0]["name"] == "shell" and d["output_tokens"] == 3            # "look", "ls", "-la"
assert [x["action"] for x in to_dubey_steps("t", [S("think", "think"), S("rejected", "x"), S("finish", "f")], [None] * 3)] == ["plan", "plan", "synthesis"]
# tích hợp (skip nếu không có DUBEY_PY): fit trên 8 episode tổng hợp 12 step, chấm điểm 2 episode
out = run_dubey(fit_eps, score_eps, {"channels": ["e", "m"], "K": 8, "reservoir_size": 128, "leak_rate": 0.3,
                                     "spectral_radius": 0.9, "cusum_k": 0.5}, seed=0)
assert all(len(o["stat"]) == 12 and all(map(math.isfinite, o["stat"])) and o["stat"][:3] == [0, 0, 0] for o in out.values())
```

- [ ] **Bước 4:** Chạy, phải FAIL. Cài đặt tới khi pass.
  - Runner tự chèn `DUBEY_REPO` vào `sys.path` và gọi API Python của tác giả, không dùng runner có tên dataset gắn cứng.
  - Đường dẫn file tạm nằm trong thư mục tạm riêng.
- [ ] **Bước 5: Điểm dừng.** `d756e2d` không import hoặc không chạy được → thử HEAD `1b3e07f` và ghi rõ; vẫn không được → dừng, hỏi user.
- [ ] **Bước 6: Commit:** `feat(p2): baseline B3 Dubey — adapter + runner trong venv Python 3.13 (code gốc @d756e2d)`

### Task 11: Smoke test trên dữ liệu thật, không đọc nhãn

**Files:** Create `tests/test_smoke_real.py` (skip nếu không có `data/processed/codetracebench-aa213b8`).

- [ ] **Bước 1: Viết test:**
  - Đọc `runs.parquet` với đúng `columns=["traj_id", "agent", "task_name", "include", "task"]`, và assert không cột nào trong {`pop`, `tau`, `solved`, `incorrect_steps`, `step_count`} được nạp.
  - Lấy 6 run `include` mỗi scaffold, theo thứ tự sha256(`traj_id`).
  - Với mỗi run: `run_features`; `stat_b0`; `stuck_stats` và `stuck_asis_alarm`; `b2_stats` với p0 = 0,2, p1 = 0,4 cố định (không ước lượng từ nhãn); `b4_stats` với w lấy từ độ dài mẫu, u_min = 3.
  - B3: fit trên 12 run bất kỳ của mẫu, không xét nhãn; chấm điểm 12 run còn lại. Skip nếu không có venv.
  - Assert:
    - mọi thống kê hữu hạn, độ dài = số step;
    - B0 tăng dần;
    - `conformal_threshold` trên max theo scaffold trả về một cặp;
    - `first_alarm` là None hoặc nằm trong [1, T].
  - Không gọi `outcome`, `tune_objective`.
- [ ] **Bước 2:** `python -m pytest -q tests/test_smoke_real.py` phải pass. Đây là smoke test của code đã có, nên test pass ngay là bình thường.
- [ ] **Bước 3: Commit:** `test(p2): smoke test baseline trên mẫu run thật, không đọc nhãn`

### Task 12: Code review

- [ ] **Bước 1:** Gọi skill `code-review` trên toàn bộ diff từ `26858e9` tới HEAD (code P2 + test).
- [ ] **Bước 2:** Sửa từng phát hiện xác đáng theo TDD: viết test tái hiện, sửa, chạy lại `python -m pytest -q tests/`. Phát hiện chạm tới định nghĩa feature hay baseline: ghi vào mục "Thay đổi so với bản nháp" của Phần B.
- [ ] **Bước 3:** Nếu sửa code ảnh hưởng tới bảng feature, chạy lại Task 6 bước 4 thành run mới.
- [ ] **Bước 4: Commit:** `fix(p2): sửa theo code review`

### Task 13: Chốt pre-registration Phần B

- [ ] **Bước 1: Cập nhật `preregistration-part-b.md`:**
  - **Thay đổi so với bản nháp:**
    - chữ ký lỗi lấy dòng cuối;
    - lỗi cú pháp của ruff là `invalid-syntax`;
    - `FRAGMENT_SAFE` + run probe;
    - kết quả validate FSM + run;
    - commit chứa regex chính xác;
    - các sửa đổi từ code review.
  - Đổi trạng thái thành "ĐÃ CHỐT", ghi commit code được ghim.
- [ ] **Bước 2: Review 3 vòng** (CLAUDE.md §6) trên bản chốt. Sau đó hỏi user duyệt (AskUserQuestion).
- [ ] **Bước 3: Commit:** `docs(prereg): chốt pre-registration Phần B (trước mọi metric theo nhãn)`. Ghi số commit vào quyết định #13 (dòng hệ quả) và plan tổng thể.
- [ ] **Bước 4: Kiểm D7:** `git log --oneline` cho thấy commit Phần B; `ls results/` chưa có run `p3-*` nào.

---

## 6. Chi phí ước lượng và điểm dừng

**CPU** (ước lượng thô):

| Việc | Ước lượng |
|---|---|
| Probe ruff | khoảng 10 phút |
| Dựng bảng feature (Task 6 bước 4) | khoảng 10 phút |
| Validate FSM | tải 1,1 GB, chạy vài phút |
| Venv Dubey | vài phút |
| Smoke test | < 5 phút |

Inner CV của Dubey (khoảng 1,5 giờ) thuộc P3, chạy sau khi chốt Phần B.

**Công sức user:** duyệt plan này; được báo khi chạm điểm dừng; duyệt bản chốt Phần B.

**Điểm dừng:**
- Task 9: recall lệch > 20 điểm % ở cả 4 ngưỡng của Table 41 → báo user trước khi dùng B4.
- Task 10: Dubey không chạy được ở cả hai commit → hỏi user.
- Task 6: thời gian tính feature p95 vượt khoảng 45 ms (phần ngân sách còn lại, không tính ruff) → không dừng P2, nhưng báo user khi chốt Phần B.
- Bất kỳ lúc nào cần nhìn nhãn để quyết định một chi tiết cài đặt → dừng, hỏi user (#13).

## 7. Pre-mortem

**Nguyên nhân có khả năng cao nhất khiến P2 thất bại: heuristic trích tín hiệu sai một cách âm thầm trên dữ liệu thật.** Đó là heredoc, dòng tổng kết test và mẫu lỗi. Feature khi đó thành rác, dẫn tới RQ1 yếu hoặc sai mà không ai thấy. Plan phòng ở 3 chỗ:
- Test ở Task 1 có cả đoạn lệnh thật lấy nguyên văn từ dữ liệu.
- Bảng tỷ lệ thiếu theo scaffold ở Task 6 được đọc trước khi chốt, và không dùng nhãn.
- Code review độc lập ở Task 12.

**Nguyên nhân thứ hai: môi trường Dubey hỏng trên Windows.** Đã có điểm dừng ở Task 10, và đặt Task 10 sớm hơn Task 11–13.

**Nguyên nhân thứ ba: nhãn lọt vào quyết định trước khi chốt.** Ví dụ chỉnh regex sau khi thấy run F⁺ bị bỏ sót. Plan phòng bằng:
- quy tắc ở Global Constraints;
- smoke test assert rằng không cột nhãn nào được nạp;
- `tune_objective` không được gọi trên dữ liệu thật trước Task 13.

## 8. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Kết quả | Bằng chứng / xử lý |
|---|---|---|
| Đường dẫn, phiên bản | Đạt | Ruff 0.15.12, uv 0.9.15, CPython 3.13.10 có trong `uv python list`, LightGBM 4.6.0 (kiểm bằng lệnh ngày 2026-10-21). Mã `invalid-syntax` của ruff kiểm bằng lệnh thật. Commit Dubey `d756e2d`, HEAD `1b3e07f` (`research-notes.md` §1). |
| Số liệu | Đạt | 49 feature = 18 + 19 + 8 + 4. 12 feature † liệt kê đủ. 8 step `edit` có `args` rỗng của SWE-agent lấy từ `results/p2-design-stats/20261021-094740_seed0`. |
| Logic test | **Đã sửa 2 chỗ** | (1) Ví dụ conformal: n = 19, α = 0,05 → r = ⌈20 × 0,95⌉ = 19 → h = giá trị lớn nhất (18,0 với dãy 0..18). (2) `stuck_stats(ab)[4]` với chuỗi xen kẽ dài 5 cho r4 = 5 → 5/6. |
| Số đo hay minh họa | Đạt | Không có số minh họa. Chi phí ghi là ước lượng thô. |

### Vòng 2 — Thẩm định thiết kế

- **Đủ 6 phần §5:** có §1 (DoD), §2 (ẩn số), §3 (phương án), §5 (các task có checkpoint), §6 (chi phí, điểm dừng), §7 (pre-mortem).
- **DoD đo được:** D1–D7 đều chỉ tới lệnh, file hoặc thứ tự trong `git log`.
- **Ẩn số còn lọt xuống bước thực thi:** U1 (schema nebius) và U2 (venv Dubey) được giải quyết ở bước đầu của task tương ứng, trước khi viết code phụ thuộc. Không ẩn số nào ảnh hưởng tới thiết kế đã duyệt.
- **Rò nhãn:** Task 2, 6, 9, 11 không đọc nhãn của CodeTraceBench; nhãn của Task 9 là của nebius, dataset ngoài. `tune_objective` có trong code nhưng chưa chạy trên dữ liệu thật.
- **Nhất quán với quyết định:** #12 (cấm `tool`/`turn`, có test ở Task 6); #13 (thứ tự chốt Phần B; B0; 1 run mỗi task; feature †).

### Vòng 3 — Phản biện

1. **"Smoke test chạy trên run thật có làm lộ nhãn không?"** Không: test chỉ nạp cột không phải nhãn và assert điều đó. Thống kê sinh ra không được so với τ hay quần thể.
2. **"Chỉnh regex sau khi xem bảng tỷ lệ thiếu ở Task 6 có phải bậc tự do của người làm không?"** Bảng không có nhãn, nên việc chỉnh không dựa trên kết quả. Mọi chỉnh sửa đều ghi vào "Thay đổi so với bản nháp" của Phần B, trước khi chốt.
3. **Giả định chưa kiểm:**
   - Chữ ký hàm của Dubey ở `d756e2d` giống HEAD → kiểm ở Task 10 bước 1.
   - Nebius có trường action dạng văn bản → kiểm ở Task 9 bước 1.
4. **Mâu thuẫn với tài liệu khác:**
   - Plan tổng thể (P2) ghi "Skill: `superpowers:test-driven-development`" và `code-review`; plan này có cả hai.
   - Chữ ký lỗi trong `design.md` đã sửa thành "dòng cuối" trước khi viết plan.
5. **Chỗ nghe xuôi nhưng chưa có bằng chứng:** "thời gian tính feature dưới 1 ms mỗi step" là ước lượng; con số thật đo ở Task 6.
