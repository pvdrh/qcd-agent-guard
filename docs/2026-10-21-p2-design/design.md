# Thiết kế P2 — bộ tính feature 3 kênh, lõi detector và các baseline

- **Ngày:** 2026-10-21.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-21 (quyết định #13). Bước tiếp theo là plan thực thi P2, cũng cần user duyệt trước khi code.
- **Plan:** `plans/2026-10-20-research-plan-codetracebench.md`, mục P2.
- **Đi kèm:**
  - bản nháp pre-registration Phần B: `preregistration-part-b.md`;
  - ghi chú khảo cứu, gồm nguồn và mức xác minh của mọi thông tin về baseline: `research-notes.md`.
- **Căn cứ:**
  - Phần A + amendment 1;
  - quyết định #3, #8, #11, #12;
  - 4 lựa chọn của user ngày 2026-10-21 (mục 1);
  - review 3 vòng, trong đó vòng 3 do một sub agent độc lập làm (mục 9).
- **Số liệu mô tả:** `results/p2-design-stats/20261021-094740_seed0` (code `e972340`, script `scripts/design_stats.py`).
  - Run `20261021-091656_seed0` là bản chạy đầu, chưa có mục 4–6; các mục 1–3 cho cùng số.

## 1. Điều đã chốt và điều chờ chọn

**User chọn ngày 2026-10-21** (đều là phương án khuyến nghị):

1. **Phát hiện theo nghĩa chặt.** Trên run F⁺, *phát hiện* = báo động đầu tiên ở bước ≥ τ. Báo động đầu tiên trước τ là **báo sớm**, báo cáo riêng. Mục tiêu tune của mọi phương pháp dùng định nghĩa này.
2. **Ngưỡng conformal đặt theo từng scaffold.** Điều kiện để ngưỡng hữu hạn ở α = 0,05 là n ≥ 19.
   - SWE-agent có 22/17/17/15/23 run S ở fold 0–4, nên chỉ đặt được ngưỡng khi fold hiệu chỉnh là fold 0 hoặc fold 4. 3/5 lượt test của SWE-agent có ngưỡng = ∞.
   - Hiệu chỉnh gộp mọi scaffold dùng làm phân tích độ nhạy.
3. **Baseline luật cố định = StuckDetector của OpenHands**, báo cáo 2 chế độ: nguyên bản và hiệu chỉnh conformal.
4. **Định vị:** metric QCD làm chính; F1 theo công thức README của CodeTraceBench đặt ở phụ lục.

**User chọn thêm ngày 2026-10-21, sau review vòng 3** (đều là phương án khuyến nghị; lý do ở mục 5 và 9):

5. **Thêm baseline B0 "đếm bước"** vào họ kiểm định chính, làm đối chứng cho độ dài run.
   - Run F⁺ dài hơn run S: trung vị 34 so với 25 step, phân vị 90 là 114 so với 52.
   - Một detector báo động khi run quá dài cũng sẽ "phát hiện" được một phần F⁺, dù không nhận ra thay đổi nào.
6. **Hiệu chỉnh trên một run S cho mỗi task** (rút ngẫu nhiên, seed ghi trước), thay vì dùng mọi run S.
   - Run cùng task gom cụm: ở Terminus2, mỗi fold có 44–80 run S nhưng chỉ từ 21–32 task. Khi đó các run S không exchangeable với một run của task mới, nên đảm bảo PFA chỉ còn là danh nghĩa.
   - Hiệu chỉnh trên mọi run S chuyển thành phân tích độ nhạy.
7. **Cách hiểu #11 cho mini-SWE-agent:** chỉ để trống các feature A-edit **suy ra từ nội dung sửa**; giữ feature dựa trên việc có sửa file và giữ kênh test.

**Ràng buộc kế thừa:**
- Feature của step k chỉ dùng step 1..k (Phần A §8).
- Hàm tính feature chỉ nhận `task` và chuỗi step, không nhận bảng `runs` (data card §7).
- Không dùng `tool`, `k`, `turn` trực tiếp làm feature (#12).
- Không gọi LLM (#0).
- Suy luận trong plugin chạy bằng Python thuần (#8).
- Ngân sách p95 ≤ 200 ms mỗi tool call. Riêng khởi động Python + ruff đã tốn khoảng 155 ms ở p95 (báo cáo P0 §6).

## 2. Bộ tính feature — `qcd/features.py`

### 2.1 Giao diện và định nghĩa chung

```python
t = Tracker(task)            # trạng thái online của một run
f = t.update(step)           # dict tên feature → float | None, cho step vừa xong
d = t.to_dict(); t2 = Tracker.from_dict(d)   # lưu/khôi phục giữa các lần gọi hook (plugin)
rows = run_features(task, steps)             # offline = lặp update
```

- **Chỉ dùng thư viện chuẩn:** `re`, `json`, `math`, `hashlib`, `subprocess`, `textwrap`.
  - Import nhẹ, hợp với hook.
  - Offline và plugin dùng **cùng một đường code**, nên không cần test parity giữa hai bản.
- **Trạng thái tuần tự hóa được** (JSON) và kích thước bị chặn: lưu hash 12 ký tự thay vì văn bản, cùng các bộ đếm theo cửa sổ.
- **Giới hạn để chặn độ trễ:**
  - regex chạy trên 10.000 ký tự cuối của `obs`;
  - token cho kênh bám yêu cầu lấy từ tối đa 5.000 ký tự của action.
  - Hai giới hạn này áp dụng giống nhau offline và online.
- **Ruff 0.15.12:**
  - Lệnh: `ruff check --isolated --no-cache --select E9,F,S --output-format json --stdin-filename x.py -`.
    - `--isolated`: bỏ qua file cấu hình trong repo của user.
    - Timeout 10 s.
  - Không có ruff hoặc ruff lỗi → các feature lint = None.
  - Danh sách mã "an toàn với đoạn code" (§2.4) gắn với phiên bản ruff này.
- **Khóa action:** `kind` + lệnh đã chuẩn hóa khoảng trắng + JSON của `args` (sắp key). Không gồm `message`.
  - Ngoại lệ: với `think`, khóa gồm cả `message`, vì nội dung think nằm ở đó. Nếu không, mọi step think có chung một khóa. (Sửa sau code review, quyết định #14.)
- **Mẫu lỗi:**
  - **Lỗi thực thi:** traceback, `XxxError:`/`XxxException:` đầu dòng, `command not found`, `No such file or directory`, `Permission denied`, `fatal:`/`error:` đầu dòng, `Segmentation fault`.
  - **Lỗi editor:** `ERROR:` đầu observation, "No replacement was performed", "did not appear verbatim", "does not exist", "Your proposed edit has introduced new syntax error".
    - Trước khi tìm, bỏ các dòng nội dung file có đánh số (`cat -n` của OpenHands, `open` của SWE-agent), vì file được xem có thể chứa chính các chuỗi này. Trên dữ liệu thật có 72 step như vậy. (Sửa sau code review.)
  - Sau `^` dùng `[ \t]*` thay cho `\s*`. Với `\s*`, regex thành bậc hai trên chuỗi dòng trống. (Sửa sau code review.)
  - Regex chính xác nằm trong code, ghim ở commit Phần B.
- **Chữ ký lỗi:** dòng **cuối cùng** khớp mẫu lỗi (với traceback là dòng exception), thay chữ số bằng `0`, cắt còn 200 ký tự.
  - Sửa ngày 2026-10-21 khi viết plan thực thi, trước khi chốt Phần B. Bản trước ghi "dòng đầu tiên", khiến mọi traceback có chung chữ ký "Traceback (most recent call last):".
  - "Dòng exception" là dòng không thụt lề đầu tiên sau tiêu đề traceback cuối. Định nghĩa này bao cả exception không khớp `XxxError:`, như `KeyboardInterrupt`, `AssertionError` không có thông báo, `struct.error: …`. (Sửa sau code review.)
- **Trạng thái trừu tượng:** `kind` + đầu lệnh.
  - Shell/python/input: chương trình chạy đầu tiên, sau khi bỏ `cd … &&`, `sudo`, `timeout N` và phần gán biến môi trường.
  - Edit/view: basename của path, tách theo POSIX để kết quả không phụ thuộc hệ điều hành. (Sửa sau code review.)
- **Đường dẫn test:** `test_*.py`, `*_test.py`, `conftest.py`, hoặc nằm dưới thư mục `test/`, `tests/`, `testing/`.
- **Ảnh chụp toàn màn hình:**
  - Ở Terminus2, 4.910/27.912 observation không rỗng chứa "Current Terminal Screen", tức là cả màn hình. Phần còn lại chứa "New Terminal Output", tức chỉ phần output mới.
  - Lỗi cũ vẫn còn trên màn hình nên sẽ khớp mẫu lỗi lặp lại.
  - **Quy tắc:** observation chứa chuỗi đánh dấu ảnh chụp toàn màn hình thì mọi regex chỉ chạy trên phần output mới, xác định theo hai bước (quyết định #15).
    - **Neo theo echo lệnh:** nếu màn hình còn echo lệnh của step thì chỉ giữ các dòng sau echo cuối. Echo là dòng prompt shell dạng `user@host:path# ` hoặc `user@host:path$ `, có thể có tiền tố `(venv)`, mà phần lệnh bắt đầu bằng dòng lệnh đầu tiên của step, cắt 25 ký tự. Các dòng sau echo là output của chính lệnh đó, kể cả khi trùng từng ký tự với output cũ.
    - **Trừ phần đã thấy:** không thấy echo thì giữ các dòng không có trong **phần đem trừ**. Đó là các step chờ (phím rỗng), phím đặc biệt, lệnh gõ vào chương trình tương tác, hoặc output dài đẩy echo khỏi màn hình. Phần đem trừ là màn hình đầy đủ gần nhất cộng mọi output mới từ sau nó, giữ tối đa 20.000 ký tự cuối.
    - Phép trừ tính theo **số lần xuất hiện**: một dòng xuất hiện nhiều lần hơn so với phần đem trừ vẫn là dòng mới. (Sửa sau code review; bản trước bỏ mọi dòng đã có, nên 11 lỗi lặp thật có `p_err` = 0.)
    - Lịch sử sửa: bản duyệt chỉ trừ observation ngay trước, nên lỗi cũ còn hiện trên màn hình bị đếm lại khi observation đó chỉ là output mới. Review cuối mở rộng phần đem trừ như trên. Đo trên bảng feature dựng lại cho thấy phép trừ rộng hơn lại coi lỗi mới là dòng cũ khi agent chạy lại cùng lệnh hỏng và ra cùng dòng lỗi, nên bước neo được thêm. Số đo ở Phần B, mục "Thay đổi so với bản nháp", điểm 19.
    - Giới hạn còn lại: khi không thấy echo, lỗi mới trùng từng ký tự với một dòng trong phần đem trừ vẫn bị bỏ sót.
  - Quy tắc dựa trên nội dung observation, không dựa trên tên scaffold. Plugin Claude Code không gặp chuỗi này.

### 2.2 Trích thao tác sửa file

Mỗi thao tác gồm (path, old, new, toàn văn hay đoạn). Phần nào không biết thì để None.

| Nguồn | Nhận diện | old | new | Loại |
|---|---|---|---|---|
| `kind = edit`, `command = create` | args | — | `file_text` (rỗng nếu không có) | toàn văn |
| `command = str_replace` | args | `old_str` | `new_str` | đoạn |
| `command = insert`, `edit` (SWE-agent `a:b`) | args | — | `new_str` | đoạn |
| `command = undo_edit` | args | — | — | hoàn tác |
| Shell: heredoc `cat`/`tee` ghi đè (`>`) | thân heredoc | — | thân heredoc | toàn văn |
| Shell: heredoc ghi nối (`>>`) | thân heredoc | — | thân heredoc | đoạn |
| Shell: `echo`/`printf >`, `sed -i`, `perl -i`, script Python mở file để ghi, `cp`/`mv` tới file, `patch`/`git apply` | regex | — | — (không biết nội dung) | không rõ |
| Shell: `rm` | regex | — | — | xóa |

- Phân loại `command` lấy từ dữ liệu thật (mục `edit_args` của run số liệu mô tả). Ví dụ OpenHands/TB có 3.790 `str_replace`, 1.901 `create`, 55 `insert` và 1 `undo_edit`.
- mini-SWE-agent và Terminus2 không có step `edit`; mọi thao tác sửa đi qua shell.
- **Cách tách lệnh shell** (chi tiết cài đặt, viết lại sau code review):
  - Tách token theo quy tắc nháy POSIX (`shlex`). Dòng logic dài hơn 20.000 ký tự tách theo khoảng trắng, vì `shlex` chạy bậc hai theo độ dài token: 1 MB mất 22–28 s. Dòng logic thật dài nhất là 12.472 ký tự, nên dữ liệu thật không đổi. (Sửa sau review cuối.)
  - Các dòng được ghép thành một dòng logic khi nháy chưa đóng hoặc dòng kết thúc bằng gạch chéo ngược. Nhờ vậy `python -c "…"`, script `sed` và `echo` nhiều dòng được giữ nguyên.
  - Lệnh con được tách ở `&&`, `||`, `;`, `|`, `&`, không tách bên trong nháy. Script của `bash/sh -c '…'` được phân tích đệ quy; mini-SWE-agent với GPT-5 thường bọc cả lệnh trong `bash -lc '…'`.
  - Bỏ tiền tố `sudo`, `timeout N`, `VAR=…`.
  - Chuyển hướng: bỏ chuyển hướng của fd khác 1 (`2>…`, `2>&1`) và đích `/dev/null`.
  - `sed`/`perl -i`: đích là các file đứng sau script, không phải từ cuối cùng.
  - **Heredoc:**
    - Nhận bằng token `<<` ngoài nháy, nên here-string `<<<` và phép dịch bit (`1 << 3`) không bị nhầm.
    - Thân heredoc được dùng khi lệnh nhận nó là `cat`/`tee` ghi file (kể cả `cat <<EOF | tee f`) hoặc `python`.
    - Với `patch`/`git apply`, path lấy từ các dòng `+++` của thân heredoc.
  - Script Python mở file để ghi qua path là biến → một thao tác "không rõ" có path rỗng.
  - Ô IPython (`kind = python`) được đọc như code Python; chỉ dòng `!lệnh` là shell.
  - Giá trị `args` không phải chuỗi → None.
  - So với bộ tách cũ, 2.311/143.013 step đổi thao tác trên dữ liệu thật. Mẫu ngẫu nhiên đều là sửa đúng: đích `sed -i` đúng file, không còn path `2>/dev/null`, nhận ra ghi file bên trong `bash -lc`. Còn 91 path đáng ngờ, đến từ lệnh shell sai cú pháp.

### 2.3 Danh sách feature

- Feature thiếu (None) vào GBDT dưới dạng NaN. Ký hiệu lp(x) = log(1 + x).
- **Không có bộ đếm cộng dồn từ đầu run.** Đếm lặp chỉ tính trong cửa sổ ≤ 20 step; khoảng cách bị chặn ở 50. Feature "từ đầu run" chỉ là cờ 0/1.
- **Lý do:** bộ đếm cộng dồn tăng theo k, tức đóng vai trò đồng hồ, và #8 cấm dùng chỉ số bước tuyệt đối. Run F⁺ dài hơn run S (mục 1), nên một đồng hồ cũng tách được hai nhóm mà không cần nhận ra thay đổi nào.

**Kênh process (P)** — 18 feature

| Feature | Định nghĩa | None khi |
|---|---|---|
| `p_kind_*` (9) | one-hot của `kind` | không bao giờ |
| `p_err` | **shell/python/input:** exit code ≠ 0 nếu có exit code; nếu không thì dùng mẫu lỗi thực thi. **edit/view:** mẫu lỗi editor. **rejected:** 1 | think/finish/other; hoặc không có exit code và `obs` rỗng |
| `p_err_streak` | số step liên tiếp có `p_err` = 1 tính tới k; bỏ qua step có `p_err` None | — |
| `p_err_rate5` | trung bình `p_err` trên các step biết `p_err` trong 5 step cuối | không step nào biết `p_err` |
| `p_rep_cmd20` | lp(số step trong 20 step trước có cùng khóa action) | — |
| `p_rep_consec` | độ dài chuỗi khóa action giống nhau liên tiếp kết thúc ở k | — |
| `p_rep_err20` | lp(số step lỗi trong 20 step trước có cùng chữ ký lỗi); 0 nếu `p_err` = 0 | `p_err` None |
| `p_cycle10` | 1 − (số trạng thái trừu tượng phân biệt trong min(10, k) step cuối) / min(10, k) | k < 2 |
| `p_obs_len`, `p_cmd_len` | lp(số ký tự của `obs`), lp(số ký tự của action) | — |

**Kênh artifact — nhóm sửa file (A-edit)** — 19 feature

Ký hiệu † đánh dấu feature suy ra từ nội dung sửa. Các feature này để trống ở mini-SWE-agent (#11, theo cách hiểu ở mục 1, điểm 7).

| Feature | Định nghĩa | None khi |
|---|---|---|
| `a_n_edits`, `a_n_py` | số thao tác sửa ở step k (mọi file; riêng `.py`) | — |
| `a_whole` † | 1 nếu có thao tác `.py` toàn văn; 0 nếu chỉ có đoạn | không có thao tác `.py` có nội dung |
| `a_syn`, `a_flake`, `a_sec` † | số lỗi ruff nhóm cú pháp / F / S trên nội dung mới của các thao tác `.py`. Lỗi cú pháp: ruff 0.15.12 dùng mã `invalid-syntax`, không dùng `E999`; đếm cả mã E9xx. Với đoạn code: dedent trước rồi chỉ đếm mã an toàn với đoạn (§2.4) | không có nội dung `.py` |
| `a_lint_delta` † | Σ trên các thao tác `str_replace` `.py` của số lỗi(new) − số lỗi(old) | không có `str_replace` `.py` |
| `a_add_lines`, `a_del_lines` † | lp(số dòng của new), lp(số dòng của old) | không có nội dung tương ứng |
| `a_reedit20` | lp(max qua các thao tác của số lần đã sửa cùng path trong 20 step trước) | không có thao tác |
| `a_self_over` † | 1 nếu old chứa ≥ 1 dòng (≥ 8 ký tự sau strip) mà chính agent đã thêm vào cùng path trước đó | không có old |
| `a_revert` † | 1 nếu là `undo_edit`, hoặc new trùng với một old trước đó trên cùng path | không có thao tác |
| `a_test_file` | 1 nếu sửa file test | không có thao tác |
| `a_assert_drop` † | file test: max(0, số assert(old) − số assert(new)); lần ghi toàn văn so với toàn văn trước đó nếu đã thấy | không so được |
| `a_skip_add` † | file test: max(0, số marker skip/xfail(new) − số marker trước đó) | không so được |
| `a_test_rm` | 1 nếu lệnh xóa file test | — |
| `a_since_edit` | min(k − step sửa gần nhất, 50) | chưa có thao tác sửa |
| `a_edits_w10` | số thao tác sửa trong 10 step cuối | — |
| `a_lint_w10` † | tổng số lỗi ruff trong 10 step cuối | không có nội dung `.py` trong cửa sổ |

**Kênh artifact — nhóm test (A-test)** — 8 feature. Dùng cho mọi scaffold; có dòng tổng kết hay exit code thì dùng, không có thì để trống (#11).

| Feature | Định nghĩa | None khi |
|---|---|---|
| `t_fw`, `t_adhoc` | step chạy framework test / chạy script test tự viết (phân loại như chẩn đoán P0 §4.1) | — |
| `t_fail` | Có dòng tổng kết: 1 nếu số failed + error > 0; 0 nếu passed > 0 và không có lỗi; 0 passed và 0 failed (vd. "no tests ran", mọi test bị skip) → không biết. Không có dòng tổng kết: 1 nếu exit code ≠ 0 | không phải step test; hoặc không biết kết quả |
| `t_npass`, `t_nfail` | lp(số test passed), lp(số test failed + error), lấy từ dòng tổng kết cuối; riêng cargo in một dòng `test result:` cho mỗi binary nên cộng mọi dòng đó (sửa sau review cuối). Dạng tổng kết: pytest, unittest, Jest, cargo, Maven, go test, mocha. Với unittest: passed = Ran − failures − errors − skipped − expected failures. Với go test: số test `--- PASS/FAIL`, không có thì số package `ok`/`FAIL` | không có dòng tổng kết |
| `t_regress` | 1 nếu `t_fail` = 1 và một lần chạy trước của cùng khóa action đã pass | không phải step test có kết quả |
| `t_fail_streak` | số lần chạy test liên tiếp gần nhất bị fail | — |
| `t_since_pass` | min(k − lần test pass gần nhất, 50) | chưa có lần pass nào |

**Kênh bám yêu cầu (R)** — 4 feature

- Token = định danh ≥ 3 ký tự, viết thường, bỏ khoảng 150 stopword tiếng Anh và shell (danh sách cố định trong code).
- T = tập token của mô tả task. Action = lệnh hoặc args (path, old/new/file_text); không gồm `message`.

| Feature | Định nghĩa | None khi |
|---|---|---|
| `r_overlap` | \|token(action_k) ∩ T\| / \|token(action_k)\| | action không có token |
| `r_overlap_msg` | như trên, tính với `message` | `message` không có token |
| `r_cov10` | \|(∪ token của 10 action cuối) ∩ T\| / \|T\| | T rỗng |
| `r_path_task` | 1 nếu basename của một path mà step chạm tới **trùng một token** của mô tả task. Token = chuỗi chữ, số, `_`, `.`, `-` liên tiếp, bỏ `.` và `-` ở hai đầu. "Path mà step chạm tới" = path của các thao tác sửa (§2.2) cộng `args["path"]`; không đoán path từ đối số của `cat`/`grep` (làm rõ khi viết plan thực thi). Bản trước so chuỗi con, nên `a.py` khớp trong `data.py`, còn `.` khớp mọi câu (sửa sau code review). Basename cũng bỏ `.` và `-` ở hai đầu, nên `.gitignore` khớp (sửa sau review cuối) | step không có path nào |

- **Tổng cộng 49 feature.**
- **Không có feature nào chỉ phụ thuộc mô tả task**, ví dụ độ dài task (A20).

### 2.4 Ruff trên đoạn code: probe không dùng nhãn

Báo cáo P0 §10 để ngỏ câu hỏi "ruff trên đoạn code có báo sai luật F không". Probe dưới đây trả lời câu hỏi đó **trước khi chốt Phần B**, chỉ dùng nội dung step và không dùng nhãn.

1. Lấy các nội dung `.py` toàn văn trong các run được giữ (create, heredoc ghi đè), bỏ trùng theo hash. Chạy ruff trên cả file để có tập lỗi (mã, dòng).
2. Với mỗi file, lấy tối đa 3 cửa sổ dòng liên tiếp.
   - Độ dài cửa sổ rút từ phân phối thực của số dòng `new_str` trong các `str_replace` `.py`.
   - Dedent cửa sổ rồi chạy ruff.
3. Với mỗi mã lỗi c, tính precision_c = (số lỗi c trên cửa sổ trùng với một lỗi c cùng dòng trên file đầy đủ) / (số lỗi c trên cửa sổ).
   - Mã c được coi là an toàn với đoạn ⇔ precision_c ≥ 0,9, hoặc có < 10 lỗi c trên cửa sổ (mã hiếm, ít ảnh hưởng).
4. Kết quả ghi vào `results/p2-ruff-fragments/…`. Danh sách mã an toàn thành hằng số trong `features.py`, kèm tham chiếu tới run.

### 2.5 Bảng feature offline

- Lệnh: `python -I -X utf8 qcd/features.py data/processed/codetracebench-aa213b8`. Lệnh ghi:
  - `features.parquet`: `traj_id`, `k` và 49 feature;
  - `results/p2-features/…`:
    - `table.csv`: tỷ lệ thiếu theo scaffold, thống kê tóm tắt, thời gian tính mỗi step;
    - `params.json`: commit code, phiên bản ruff, sha256 đầu vào/đầu ra, run probe ruff;
    - `env.txt`.
- **Để trống feature † của mini-SWE-agent:** làm ở bước dựng bảng, theo cột `agent`. `Tracker` không biết scaffold.
  - Feature dựa trên việc có sửa file (`a_n_edits`, `a_since_edit`, …) vẫn được giữ.
  - Như vậy giá trị thiếu không tự đánh dấu scaffold: ở scaffold khác, các feature † cũng thiếu với thao tác shell không rõ nội dung (`sed -i`, …).

### 2.6 Test (TDD, `tests/test_features.py`)

- **Đơn vị, trên step tổng hợp:**
  - trích thao tác sửa (từng dòng của bảng §2.2);
  - mẫu lỗi, chữ ký lỗi, trạng thái trừu tượng;
  - quy tắc ảnh chụp toàn màn hình;
  - từng nhóm feature, kể cả các trường hợp None;
  - cửa sổ 20 step: một lệnh lặp lại sau hơn 20 step không còn được đếm.
- **Tính online:** trên mẫu run thật, feature của k step đầu tính từ tiền tố phải bằng đúng feature tính từ cả run.
- **Tuần tự hóa:** dừng giữa run, `to_dict` rồi `from_dict`, chạy tiếp phải cho kết quả giống hệt chạy liền.
- **Chống rò:** `features.parquet` chỉ có `traj_id`, `k` và tên feature đã khai báo; `run_features` chỉ nhận (task, steps).
- **mini-SWE-agent:** mọi feature † là None; các feature khác có giá trị.

## 3. Lõi detector — `qcd/detect.py`

Mọi detector (đề xuất và baseline) quy về một **thống kê theo step** s_1, s_2, … tính online.

- **CUSUM:** W_0 = 0; W_k = max(0, W_{k−1} + ℓ_k − δ).
- **Phá thế hòa ngẫu nhiên:**
  - Mỗi run nhận một số U ~ Uniform(0, 1) từ seed đã ghi.
  - So sánh dùng cặp (s, U) theo thứ tự từ điển.
  - Báo động tại a = min{k : (s_k, U) > (h, u_h)}.
  - Không phá hòa thì thống kê rời rạc (StuckDetector, B0) sẽ dùng ít hơn α, trong khi thống kê gần liên tục dùng trọn α. So sánh khi đó không cùng mức.
- **Hiệu chỉnh conformal**, theo scaffold:
  - Tập hiệu chỉnh: run S của scaffold đó trong fold hiệu chỉnh, **mỗi task rút 1 run** (đề xuất 6, chờ user).
  - Gọi (M_i, U_i), i = 1..n, với M_i = max_k s_k và n = số task.
  - r = ⌈(n+1)(1−α)⌉. (h, u_h) là cặp nhỏ thứ r nếu r ≤ n; ngược lại h = +∞.
  - **Đảm bảo:**
    - Fold được chia bằng hash của tên task, nên các task phân vào fold hiệu chỉnh và fold test như một phép chia ngẫu nhiên.
    - Gọi "run ngẫu nhiên của task mới" là: lấy ngẫu nhiên một task của fold test, rồi lấy ngẫu nhiên một run S của task đó. Run này exchangeable với tập hiệu chỉnh, nên P(báo động) ≤ 1 − r/(n+1) ≤ α.
    - Đại lượng được đảm bảo là **PFA theo trọng số task** (Phần B §5).
  - **Biến thể độ nhạy:** dùng mọi run S. Biến thể này có n lớn hơn nhưng đảm bảo chỉ là danh nghĩa.
- **Kết cục trên run F⁺:**
  - báo sớm: a < τ;
  - phát hiện: a ≥ τ, độ trễ d = a − τ;
  - bỏ lỡ: không có báo động.
- **Ước lượng điểm thay đổi τ̂:** chỉ cho detector dạng CUSUM (M1, M2, B2, B3).
  - τ̂ = 1 + max{j < a : s_j = 0}, với s_0 = 0.
  - Riêng B3: dùng CUSUM của kênh đạt max tại bước a.
  - Detector khác không có τ̂, nên không báo cáo định vị cho chúng. Với các detector đó, |τ̂ − τ| sẽ chỉ là độ trễ.
- **Vai trò fold** (Phần A §6):
  - Với fold test k: fold hiệu chỉnh là (k+1) mod 5, chỉ dùng run S; train trên 3 fold còn lại.
  - **Inner CV:** lần lượt để riêng từng fold train làm validation.
  - RQ3 có vai trò fold riêng (Phần B §7).
- **Mục tiêu tune**, dùng chung cho mọi phương pháp:
  - Trên fold validation, mỗi scaffold có ngưỡng là cặp nhỏ thứ ⌈0,9·n⌉ trong các cặp (M_i, U_i) của mọi run S của fold đó. Đây là ngưỡng trong mẫu, không cần đảm bảo.
  - Mục tiêu = tỷ lệ phát hiện trên F⁺ của fold đó, lấy trung bình qua 3 inner fold.
- **Metric:** Phần B §5.

## 4. Baseline

### 4.0 B0 — đếm bước

- **Thống kê:** s_k = k. Ngưỡng conformal đặt trên độ dài run S, nên B0 báo động khi run vượt h step. Không có tham số.
- **Vai trò:** đối chứng cho độ dài run. Phương pháp nào không hơn B0 thì tỷ lệ phát hiện của nó có thể chỉ phản ánh việc run F⁺ dài hơn.

### 4.1 B1 — StuckDetector của OpenHands (`qcd/baselines.py`)

- **Nguồn:** port từ `openhands/controller/stuck.py` @ `18365e0` (MIT), bản V0, ngưỡng 4/3/6. Lịch sử xét là toàn bộ run, như chế độ headless.
- **Luật port được:**
  - (1) 4 action cuối giống nhau **và** 4 observation cuối giống nhau.
  - (2) 3 action cuối giống nhau **và** 3 observation cuối đều là lỗi.
  - (4) Mẫu xen kẽ trên 6 step.
  - Luật 3 (độc thoại) và luật 5 (condensation) không áp dụng được: chuỗi step không có message action hay condensation.
  - Run có < 3 step: không xét.
- **"Giống nhau":**
  - Action so bằng khóa action (§2.1): `kind`, `command`, `args`, **không** so `message`. Bản gốc có so `thought`. Ở đây bỏ, vì vị trí của `message` là quy ước của adapter: Terminus2 chỉ gắn vào lệnh đầu của episode, còn GPT-5 trên OpenHands/SWE gần như không có.
    - Riêng `think`: so cả `message`, vì đó là nội dung thought (quyết định #14).
  - Observation của shell/input **có exit code** so (`command`, `exit_code`), bỏ qua output, như `_eq_no_pid`. Loại step khác so nguyên văn `obs`.
  - Shell/input **không có exit code** so (`command`, `obs`). Trường hợp này gồm 100% step shell của SWE-agent và Terminus2. (Quyết định #14.)
    - Nếu không so output, luật 1 thành "4 lệnh giống nhau". Trên Terminus2 khi đó B1′ báo động ở 158/917 run, 140 trong đó là 4 lần chờ (phím rỗng) liên tiếp trong khi màn hình vẫn đổi. Bản gốc không báo trường hợp này vì còn so `thought`.
- **"Observation lỗi"** (luật 2): như `ErrorObservation` của bản gốc, tức lỗi do tool hoặc runtime, **không** phải exit code ≠ 0. Gồm:
  - `kind = rejected`;
  - python có output kết thúc bằng 1 trong 3 thông báo SyntaxError mà OpenHands liệt kê; 3 output phải cùng một thông báo.
  - **Không** gồm lỗi editor (quyết định #14). Ở OpenHands @18365e0, lỗi editor được trả về trong `FileEditObservation`/`FileReadObservation` (`f'ERROR:\n{result.error}'`), không phải `ErrorObservation`, nên luật 2 gốc không kích hoạt vì chúng. Bản nháp viết "gần với `ErrorObservation`" và tính cả lỗi editor; như vậy là sai so với bản gốc.
- **Hai chế độ:**
  - **Nguyên bản (B1′):** báo động khi một luật kích hoạt. Không có α; PFA chỉ đo được.
  - **Hiệu chỉnh (B1):** s_k = max(r1_k/4, r2_k/3, r4_k/6).
    - r1, r2: độ dài lớn nhất của phần đuôi chuỗi thỏa luật 1, luật 2.
    - r4: độ dài phần đuôi xen kẽ, bằng 0 nếu < 3.
    - s_k = 0 khi k < 3.
    - Khi đó s_k ≥ 1 ⇔ có luật kích hoạt.
    - Không có tham số để tune.

### 4.2 B2 — CUSUM cổ điển (Bernoulli, Page 1954)

- **Đầu vào:** x_k = `p_err`. Step có `p_err` None cho gia số 0.
- **Gia số:** ℓ_k = x log(p1/p0) + (1−x) log((1−p1)/(1−p0)). δ = 0.
- **Ước lượng tham số:**
  - p0 = tỷ lệ lỗi trên các step trước thay đổi của tập train.
  - p1 chọn trong {MLE trên các step sau thay đổi} ∪ {r·p0 : r ∈ 1,25; 1,5; 2; 3; 4}, chặn trên 0,95.
  - p0 và p1 ước lượng **gộp** hoặc **theo scaffold**. Lý do có lựa chọn theo scaffold: `p_err` dựa trên exit code ở OpenHands và mini-SWE-agent, nhưng dựa trên regex ở SWE-agent và Terminus2.
  - Tổng 12 cấu hình, chọn bằng inner CV.

### 4.3 B3 — Dubey: code gốc + adapter (`qcd/dubey.py` + `qcd/dubey_runner.py`)

- **Code:** clone `agent-trajectory-sentinel` @ `d756e2d` (commit cuối trước bản arXiv) vào `D:\paper_ai_data\ext\`.
- **Môi trường:** venv Python 3.13 riêng, cài bằng uv theo `requirements-core.lock.txt` của tác giả.
  - `dubey_runner.py` chạy trong venv đó, chỉ dùng thư viện chuẩn và package của tác giả, giao tiếp với pipeline chính qua file JSONL.
  - Chạy code ngoài là việc plan đã duyệt (P2). Các phần chính đã được đọc trước.
- **Ánh xạ step → dict của tác giả:**
  - `text` = `message` + `[kind(args hoặc command) -> obs[:100]]`, đúng định dạng harness của tác giả. Nếu theo định dạng của importer AFTraj, lệnh và observation sẽ không tới được kênh e.
  - `action`: think, rejected → "plan"; finish → "synthesis"; các kind khác → "tool_call".
  - `error` = `p_err`; None → False.
  - `tool_events` = [{name = kind, args, result = obs, is_error}].
  - `output_tokens` = số từ của `message` + action. Đây là proxy: trace ngoài không có dữ liệu này.
  - `token_logprobs` = [], `logprobs_available` = False; `latency_s` bỏ trống (mặc định 1,0); `task` = mô tả task.
- **Fit:** `Standardizer` + `ChannelMaxESNMonitor(cusum=True)` trên các run **S** của tập train (one-class, đúng thiết kế gốc). Split nội bộ 85/15 của tác giả giữ nguyên.
- **Thống kê và định vị:**
  - Thống kê là `score_step` từng bước, lấy max qua các kênh.
  - τ̂ lấy từ kênh đạt max tại a (dùng `score_episode_components`).
  - Ngưỡng 95% của tác giả được thay bằng ngưỡng conformal chung. Ngưỡng gốc cũng là quantile của điểm max mỗi episode, chỉ khác là không có hiệu chỉnh (n+1).
- **Tune** (phụ lục Phần B):
  - kênh ∈ {e+m (quy tắc của tác giả khi không có log-prob), e+m+x (cấu hình của họ trên benchmark ngoài)};
  - K, kích thước reservoir, leak, spectral radius, cusum_k;
  - cấu hình mặc định của tác giả luôn nằm trong ngân sách.

### 4.4 B4 — FSM cycle-rate, cài lại (`qcd/baselines.py`)

- **Ký hiệu activity:** 6 nhóm, theo 7 nhóm SWE-agent của bài gốc nhưng bỏ "user", vì user không sinh step.
  - **edit:** `kind = edit`, và lệnh shell có ghi file (§2.2).
  - **search:** `search_*`, `find_file`, và `grep`/`rg`/`find`/`ag`/`ack`.
  - **navigate:** các view còn lại; `cat`/`head`/`tail`/`less`/`nl`/`ls`/`tree`/`pwd`; `git diff|status|log|show`.
  - **submit:** finish, `submit`, và lệnh submit của mini-SWE-agent (`echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`; sửa sau code review).
  - **assistant:** think/rejected/other.
  - **execute:** mọi lệnh còn lại.
  - Bỏ hậu tố loại message của bài gốc (`:text`/`:tool_call`), vì hậu tố chỉ phản ánh định dạng của scaffold.
- **Trạng thái:** theo Định lý 3 của bài gốc, trạng thái sau step k chính là activity của step k. Monitor vì vậy tính trực tiếp từ chuỗi ký hiệu, không cần dựng automaton.
- **Monitor:**
  - cycle_k = 1 − u_k/k, với u_k = số ký hiệu phân biệt trong step 1..k. Công thức này do mình đặt; bài gốc không cho công thức.
  - L_k = độ dài chuỗi cùng ký hiệu liên tiếp kết thúc ở k.
  - s_k = 1[k ≥ w] · max(cycle_k · 1[u_k ≥ u_min], 1 − 1/L_k), trong đó:
    - w = ⌈0,1 × độ dài trung bình của các trace train⌉;
    - u_min ∈ {2, …, 6}, chọn bằng inner CV **riêng cho từng scaffold** (quyết định #14).
      - Số ký hiệu phân biệt mỗi run khác nhau theo scaffold: Terminus2 tối đa 4, mini-SWE-agent tối đa 5.
      - Vì vậy một u_min chung ≥ 5 sẽ tắt thành phần cycle trên mọi run Terminus2.
  - **Quan hệ với monitor gốc:**
    - Ở ngưỡng 0,778, s_k > 0,778 ⇔ (cycle > 0,778 và đủ u_min) hoặc L_k ≥ 5, vì 1 − 1/5 = 0,8 còn 1 − 1/4 = 0,75.
    - Đó là logic OR của monitor gốc **theo cách hiểu của mình**; công thức cycle rate vẫn là của mình.
    - Nếu dùng cờ "stuck" 0/1 thay cho 1 − 1/L_k, phần lớn run S sẽ có max = 1, vì 5 step `execute` liên tiếp là chuyện thường. Ngưỡng conformal khi đó bằng 1 và baseline không bao giờ báo động.
  - B4 rất gần một bộ đếm bước: u_k ≤ 6 nên cycle_k → 1 khi k tăng. B0 là đối chứng trực tiếp cho tính chất này.
- **Validate trên `nebius/SWE-agent-trajectories`** (A14; dữ liệu tải về D:):
  - 5 mẫu × 2.000 trajectory (seed 0–4), split 80/20, nhãn = `target`, cùng bảng ký hiệu.
  - Tính precision / recall / F1 mức run (lớp thất bại; báo động ở bất kỳ step nào sau warm-up):
    - (V1) chỉ cycle rate, ở các ngưỡng của Table 41 và Table 25;
    - (V2) monitor với θ = 0,778 và u_min ∈ {2..6}, so với Table 40.
  - Báo cáo độ lệch (điểm %) và độ dao động giữa các seed trong `results/p2-fsm-validation/…`.
  - **Không có tiêu chí đạt/không đạt**, vì bài gốc thiếu bảng ánh xạ lệnh, thiếu công thức và seed. Mức tương đồng không phải bằng chứng cài đúng.
  - **Ngưỡng báo user:** nếu recall lệch > 20 điểm % ở cả 4 ngưỡng của Table 41, mình báo user trước khi dùng B4.
  - AUROC 0,799 thuộc pipeline GBT offline, không phải baseline này, nên không đối chiếu.

### 4.5 Tóm tắt baseline

| Baseline | Dữ liệu train | Dùng nhãn | Tham số tune | Thống kê theo step |
|---|---|---|---|---|
| B0 đếm bước | — | — | — | k |
| B1′ StuckDetector nguyên bản | — | — | — | luật, ngưỡng có sẵn |
| B1 StuckDetector hiệu chỉnh | — | — | — | max(r1/4, r2/3, r4/6) |
| B2 CUSUM cổ điển | step S + F⁺ | τ (để ước p0, p1) | p1 × gộp/theo scaffold (12 cấu hình) | CUSUM Bernoulli trên `p_err` |
| B3 Dubey | chỉ run S | — | kênh, ESN, cusum_k (ngân sách chung) | max qua kênh của CUSUM ESN |
| B4 FSM cycle-rate | độ dài trace train (cho w) | — | u_min theo scaffold (5 giá trị × 4 scaffold) | max(cycle rate có cổng, 1 − 1/L) |

Mọi baseline, trừ B1′, dùng cùng thủ tục hiệu chỉnh, trên cùng tập hiệu chỉnh và với cùng metric (Phần B).

## 5. Phương án đã cân nhắc

| Vấn đề | Phương án | Chọn | Lý do |
|---|---|---|---|
| Cách cài bộ tính feature | (a) vector hóa bằng pandas cho offline, bản riêng cho plugin; (b) một bản tuần tự, thư viện chuẩn | (b) | Một đường code nên offline và plugin không lệch nhau. Chi phí offline khoảng 10 phút. |
| Luật ruff trên đoạn code | (a) giữ mọi luật; (b) tự chọn danh sách luật "không phụ thuộc ngữ cảnh"; (c) probe không dùng nhãn | (c) | Có số đo thay vì đoán, không dùng nhãn, và trả lời câu hỏi P0 còn để ngỏ. |
| Bộ đếm lặp | (a) cộng dồn từ đầu run; (b) trong cửa sổ 20 step | (b) | Cộng dồn đóng vai trò đồng hồ (#8). |
| Đối chứng độ dài run | (a) không có; (b) chỉ phân tích độ nhạy theo độ dài; (c) B0 trong họ kiểm định chính, kèm phân tích độ nhạy | (c), user chọn | Run F⁺ dài hơn run S. Không có B0 thì không tách được "phát hiện thay đổi" khỏi "run dài". |
| Tập hiệu chỉnh khi run gom cụm theo task | (a) mọi run S: n lớn, đảm bảo chỉ danh nghĩa; (b) 1 run mỗi task: đảm bảo hợp lệ ở mức task, n nhỏ hơn; (c) max theo task: đảm bảo cho cả task, bảo thủ hơn | (b), user chọn | (b) cho đúng điều mà paper muốn phát biểu. Số task mỗi fold vẫn đủ cho α = 0,05, trừ SWE-agent (đã như vậy từ trước). (a) dùng làm phân tích độ nhạy. |
| Giá trị trùng của thống kê | (a) chỉ dùng bất đẳng thức chặt; (b) phá thế hòa ngẫu nhiên | (b) | Với (a), thống kê rời rạc dùng ít hơn α, nên so sánh không cùng mức. |
| Feature artifact của mini-SWE-agent | (a) để trống cả kênh; (b) để trống nhóm A-edit; (c) chỉ để trống feature † | (c), user chọn | G3 (căn cứ của #11) chỉ đo khả năng tái dựng nội dung. (a) và (b) khiến giá trị thiếu tự đánh dấu scaffold, trái tinh thần Phần A §8. |
| Biến thể FSM | (a) monitor luật cycle-rate (monitor online của bài gốc, #8); (b) thêm GBT trên feature FSM, áp lên tiền tố | (a) | Đúng "FSM cycle-rate" của #8. Pipeline GBT là offline và thiếu nhiều công thức. Ablation A4 của RQ1 đã đại diện cho dạng "bộ phân loại tiền tố + ngưỡng". |
| So `message` trong StuckDetector | (a) như bản gốc; (b) chỉ so ở OpenHands; (c) không so ở mọi scaffold | (c) | Vị trí `message` là quy ước của adapter. (b) làm baseline phụ thuộc tên scaffold. |
| Commit của Dubey | `d756e2d` (khớp bản arXiv) hoặc HEAD | `d756e2d` | Theo sub agent, `esn.py` không đổi logic giữa hai commit. `d756e2d` không chạy được thì dùng HEAD và ghi rõ. |
| Bản StuckDetector | V0 (`stuck.py`, ngưỡng 4/3/6, xét cả lịch sử) hoặc V1 SDK (cửa sổ 20 event, nhắc agent ở lần lặp thứ 3) | V0 | Nhiều khả năng V0 là bản đang chạy khi sinh dữ liệu benchmark: CodeTracer đăng 2026-04, V0 bị xóa 2026-04-24 (**chưa kiểm**). V1 có cơ chế nhắc agent, không có tương đương khi chạy offline. |
| CUSUM cổ điển | Bernoulli trên `p_err`, hoặc Gauss trên một feature liên tục | Bernoulli | Tín hiệu lỗi là thống kê cổ điển, dễ diễn giải nhất. |
| Ngân sách tune | (a) cùng số cấu hình; (b) cùng thời gian CPU | (a), 30 cấu hình | Dễ kiểm và tái lập. Phương pháp có ít hơn 30 cấu hình thì chạy hết lưới. |

## 6. Thay đổi plan đề xuất (áp dụng sau khi duyệt)

1. **RQ2, dòng CodeTracer** (user chọn 2026-10-21).
   - Trích số "theo tác giả", kèm cột thiết lập và lý do không so trực tiếp:
     - khác bài toán;
     - split không rõ;
     - công thức README chỉ đạt tối đa 40,50 trên `verified`;
     - chế độ batch dựng cây từ nhãn.
   - Định vị đo bằng τ̂ (Phần B §5); F1 theo README đặt ở phụ lục.
2. **A14:** mục tiêu validate FSM đổi sang các điểm vận hành của monitor (Table 40, 41, 25). AUROC 0,799 không còn là mục tiêu.
3. **Baseline B0** (nếu user chọn) thêm vào RQ2 và vào điểm dừng (ii) của P3: M1 phải hơn cả B0 và B1.
4. **Thứ tự trong P2.**
   - Phần B được commit **trước khi** chạy bất kỳ detector nào có tính metric theo nhãn trên CodeTraceBench, kể cả inner CV.
   - Trước đó chỉ chạy smoke test trên mẫu nhỏ, không tính metric.
   - Plan cũ ghi "baseline chạy được trên dữ liệu validation (inner CV)". Nay chạy inner CV đầy đủ ngay sau khi commit Phần B.
   - Lý do: fold xoay vòng, nên dữ liệu inner CV cũng là tập test của các outer fold khác.
5. **P3, điểm dừng (i):** kiểm PFA trên một nửa (chia theo task) của run S trong fold hiệu chỉnh, không kiểm trên tập test.
6. **RQ3:** vai trò fold riêng (Phần B §7), để tập hiệu chỉnh ở scaffold đích không chứa task mà mô hình nguồn đã thấy.
7. **Seed:** mọi phương pháp chạy 5 seed. Seed điều khiển cả việc rút 1 run mỗi task khi hiệu chỉnh, nên khớp với "5 seed" của plan.
8. **Đầu ra P2:** thêm probe ruff (§2.4), validate FSM (§4.4) và `results/p2-design-stats`.
9. **Quyết định #13:** ghi các lựa chọn ở mục 1 và kết quả duyệt thiết kế này.

## 7. Giả định và ẩn số còn lại

| Ẩn số | Ảnh hưởng | Giải quyết |
|---|---|---|
| Định dạng `nebius/SWE-agent-trajectories` (trường action, nhãn) | Validate FSM | Đọc khi tải (rẻ), trước khi viết adapter |
| Code Dubey có chạy trên Windows + Python 3.13 không (lock ghi Windows 11, Python 3.14) | Baseline B3 | Là bước đầu của phần Dubey. Không chạy → thử HEAD; vẫn không được → hỏi user |
| Các run OpenHands trong CodeTraceBench có bật StuckDetector không (nếu có, run kích hoạt luật sẽ dừng đúng tại đó) | Diễn giải B1/B1′ trên OpenHands | Không kiểm được từ trajectory → nêu limitation |
| Thời gian tính feature mỗi step | Ngân sách độ trễ | Đo trong `results/p2-features` |
| Đảm bảo theo task giả định task được chia vào fold như ngẫu nhiên (hash của tên task) | Đảm bảo PFA | Nêu rõ trong bài |

## 8. Chi phí ước lượng (thô)

- **P2:**
  - Tính feature: khoảng 120 nghìn step × < 1 ms, cộng khoảng 10 nghìn lần gọi ruff × 30 ms → khoảng 10 phút.
  - Probe ruff: khoảng 10 phút.
  - Dubey: tune 30 cấu hình × 3 inner fold × 5 outer fold; mỗi lần fit + chấm điểm khoảng 10 s → khoảng 1,5 giờ.
    - **Ước lượng này quá thấp** (đo lại ở code review). Một lần gọi trên mẫu 100 run thật mất khoảng 16 s, trong đó khoảng 60% là dựng lại feature của tác giả. Ngoại suy tuyến tính lên một fold thật (khoảng 55 nghìn step) là 3–4 phút mỗi lần gọi. 450 lần gọi sẽ mất khoảng 25–46 giờ.
    - Plan P3 phải gom nhiều cấu hình vào một lần gọi runner, hoặc giữ lại Episode đã dựng giữa các lần gọi. Thủ tục tune không đổi.
  - B0, B1, B2, B4: vài phút.
  - Validate FSM: tải 1,1 GB, chạy vài phút.
- **P4:** tune lại ablation A1–A3 (Phần B §4): thêm khoảng 7,5 giờ CPU.
- **Điểm dừng sớm:**
  - Dubey không chạy được ở cả hai commit → dừng phần Dubey, hỏi user.
  - Validate FSM chạm ngưỡng báo user ở §4.4 → báo trước khi dùng B4.

## 9. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Kết quả | Bằng chứng / xử lý |
|---|---|---|
| Số liệu | **Đã sửa 4 chỗ** | Đối chiếu với `results/p2-design-stats/20261021-094740_seed0`: run S và task theo fold, độ dài S/F⁺, gom cụm F⁺, observation Terminus2, trần F1 của CodeTracer, lệnh edit. **Đã sửa:** (1) số feature: 50, rồi 49 sau khi bỏ `r_new_terms`; (2) "886 run FaaP" là số trước amendment 1, Phần B ghi rõ; (3) số ảnh chụp màn hình Terminus2 lấy theo run (4.910), không theo số đếm tay của sub agent (4.684); (4) câu "V0 là bản dùng khi sinh dữ liệu" đổi thành "nhiều khả năng, chưa kiểm". |
| Citation | Một phần | Mọi thông tin baseline ở `research-notes.md` có commit SHA hoặc số mục. Mình đã tự kiểm các dòng then chốt của Dubey và công thức README của CodeTraceBench. Các nguồn sub agent nêu thêm (conformal phân cấp của Dunn–Wasserman–Ramdas; McNemar theo cụm của Durkalski 2003) **chưa xác minh**, và thiết kế không phụ thuộc vào chúng. |
| Logic / công thức | Đạt | Đã kiểm: ngưỡng conformal với bất đẳng thức chặt và phá hòa ngẫu nhiên; s_k ≥ 1 ⇔ luật StuckDetector kích hoạt; ánh xạ ngưỡng 0,778 ↔ L ≥ 5; vai trò fold của RQ3 không để task trùng giữa train, hiệu chỉnh và test. |
| Số đo hay minh họa | Đạt | Không có số minh họa. Chi phí ghi là ước lượng thô. |

### Vòng 2 — Thẩm định thiết kế

| Mục kiểm | Phát hiện | Xử lý |
|---|---|---|
| Phương án đơn giản hơn | B0 là detector đơn giản nhất có thể, nhưng chưa có trong danh sách | Thêm B0 (chờ user) |
| Rò dữ liệu, bậc tự do của người làm | Inner CV xoay vòng nên cũng là dữ liệu test của outer fold khác | Chốt Phần B trước mọi metric theo nhãn; bổ sung trước khi chốt phải không nhìn nhãn; luôn báo cáo M1 bản chốt bên cạnh bản sửa (Phần B §10) |
| Baseline được tune thỏa đáng | Chưa đủ: B2 gộp p0/p1 qua các scaffold, dù `p_err` mang nghĩa khác nhau giữa scaffold | Thêm lựa chọn theo scaffold (12 cấu hình) |
| So sánh cùng điều kiện | Thống kê rời rạc dùng ít hơn α; EDD và định vị tính trên các tập run khác nhau | Phá hòa ngẫu nhiên; EDD ghép cặp; phát hiện-trong-d trên mọi F⁺; định vị chỉ cho detector dạng CUSUM |
| Nhất quán với quyết định | #3, #8, #12 khớp. B0 là phần bổ sung vào danh sách baseline của #8. Cách hiểu #11 cho mini-SWE-agent cần user xác nhận. | Hỏi user (mục 1, điểm 5–7) |

### Vòng 3 — Phản biện (sub agent độc lập, context sạch)

| # | Phát hiện | Mức | Xử lý |
|---|---|---|---|
| 1 | Endpoint chính không tách được phát hiện thay đổi khỏi độ dài run. Run F⁺ dài hơn; bộ đếm cộng dồn đóng vai trò đồng hồ; B4 gần là đồng hồ | Chặn | Thêm B0. Đếm theo cửa sổ 20 step; bỏ `r_new_terms`. Thêm phát hiện-trong-d, tỷ lệ phát hiện ở bước cuối, phân tích theo độ dài và độ tương phản của ℓ_k quanh τ (Phần B §5, §8). |
| 2 | McNemar coi run độc lập, trong khi 1.012 run F⁺ chỉ đến từ 271 task; đa số qua seed; họ kiểm định lẫn hai mức α | Lớn | Kết cục mỗi run = tỷ lệ seed phát hiện; kiểm định hoán vị đổi dấu ở mức task; mỗi mức α một họ Holm; M2 chỉ mô tả |
| 3 | Đảm bảo conformal phát biểu dưới giả định bị phá do gom cụm; CI Clopper–Pearson coi run độc lập | Lớn | 1 run mỗi task (chờ user); PFA theo trọng số task với CI bootstrap theo cụm; điểm dừng (i) theo từng scaffold |
| 4 | Giá trị trùng khiến "cùng α" không cùng mức giữa các phương pháp | Lớn | Phá hòa ngẫu nhiên; luôn báo PFA thực bên cạnh tỷ lệ phát hiện |
| 5 | A4 có thể suy biến khi ℓ bị chặn ở c | Lớn | A4 dùng ℓ không chặn |
| 6 | Dữ liệu test có thể lái pipeline (điểm dừng (i) nhìn PFA test; inner CV xoay vòng) | Lớn | Như dòng "Rò dữ liệu" ở vòng 2; điểm dừng (i) dùng nửa fold hiệu chỉnh |
| 7 | Tập hiệu chỉnh của RQ3(b) chứa task mà mô hình nguồn đã train | Lớn | Vai trò fold riêng cho RQ3 |
| 8 | EDD và định vị tính trên tập run khác nhau giữa các phương pháp | Lớn | EDD ghép cặp, phát hiện-trong-d, định vị chỉ cho detector dạng CUSUM, τ̂ của B3 theo kênh |
| 9 | Rơi mất "sàn quan sát được" t_surface − t_err và lead time đã có trong plan | Lớn | Thêm vào Phần B §8 |
| 10 | Để trống feature theo `agent` làm lộ scaffold | Nhỏ | Chỉ để trống feature † (chờ user). `p_kind` vẫn phản ánh scaffold một phần → limitation |
| 11 | Ảnh chụp màn hình Terminus2 làm lỗi cũ bị đếm lại | Nhỏ | Quy tắc ảnh chụp (§2.1) |
| 12 | B2 tune chưa đủ | Nhỏ | Thêm lựa chọn theo scaffold |
| 13 | B1 so `message` | Nhỏ | Không so ở mọi scaffold. Sub agent đề xuất chỉ so ở OpenHands; mình không chọn để baseline không phụ thuộc tên scaffold |
| 14 | Ablation dùng lại cấu hình của M1 nên phóng đại đóng góp của kênh | Nhỏ | Tune lại A1–A3 |
| 15 | So M1 với B3 lẫn hai yếu tố: giám sát bằng τ và feature | Nhỏ | Ghi cách diễn giải ở Phần B §7 |
| 16 | Lỗi khi chạy được tính là "không báo động" nên làm PFA thấp đi | Nhỏ | Trên S tính là báo động; trên F⁺ tính là bỏ lỡ |
| 17 | Còn lựa chọn chưa chốt có thể chỉnh sau khi thấy kết quả | Nhỏ | Đã chốt: cách lấy quantile, cách gộp ở điểm dừng (ii), loại CI bootstrap, tập run cho A1, phiên bản ruff, ngưỡng báo user của B4 |
| 18 | Seed không nhất quán với plan | Nhỏ | Mọi phương pháp 5 seed |
| 19 | Câu "cho đúng monitor gốc" là overclaim | Nhỏ | Đã sửa câu chữ (§4.4) |

### Giới hạn còn lại sau review

- Đảm bảo PFA là đảm bảo theo trọng số task và dựa trên việc chia task vào fold như ngẫu nhiên. PFA theo từng benchmark trong cùng một scaffold không được đảm bảo.
- Scaffold vẫn đoán được một phần từ feature (`p_kind`, mẫu giá trị thiếu). Hiệu chỉnh theo scaffold và RQ3 giảm ảnh hưởng nhưng không loại bỏ.
- B1 và B4 là bản port / cài lại, có các điểm lệch đã ghi rõ.
- Các phương pháp khác nhau về mức giám sát: M1, M2, B2 dùng τ; B3 chỉ dùng run S.
- Nhãn τ có nhiễu: κ = 0,73 theo tác giả CodeTracer; 13/33 nhóm trajectory trùng có nhãn bất đồng (#12).

## 10. Sửa đổi sau khi duyệt (code review P2, 2026-10-21, trước khi chốt Phần B)

- **Bối cảnh:**
  - Code review (Task 12 của plan thực thi) kiểm 50 ứng viên lỗi; 4 bị bác.
  - Mọi sửa đổi làm **không nhìn nhãn**: chỉ đọc nội dung step, cột `include` và dữ liệu tổng hợp.
  - Các sửa đổi đã ghi vào mục "Thay đổi so với bản nháp" của Phần B. Code ở commit `f6b57bf`.
- **Quyết định của user** (AskUserQuestion, ghi ở quyết định #14):
  - B1 luật 2 theo bản gốc, tức không tính lỗi editor (§4.1);
  - B1 so output khi thiếu exit code (§4.1);
  - khóa action của `think` gồm `message` (§2.1);
  - B4 tune u_min theo từng scaffold (§4.4).
- **Sửa cài đặt cho đúng ý định của thiết kế:**
  - Trích thao tác shell (§2.2).
  - Lỗi editor và regex tuyến tính (§2.1).
  - Dòng exception của traceback (§2.1).
  - Màn hình Terminus2 trừ theo số lần xuất hiện (§2.1).
  - Basename theo POSIX (§2.1).
  - `r_path_task` theo token (§2.3).
  - Dòng tổng kết test: tổng kết 0/0 là "không biết"; unittest bỏ skipped và expected failures; thêm go test (§2.3).
  - Lệnh submit của mini-SWE-agent (§4.4).
- **Ước lượng chi phí Dubey** ở §8 được sửa lại.
- **Review cuối toàn nhánh** (Task 13, sau commit `f6b57bf`): một subagent context sạch xem cả nhánh `cbd67e9..cc8a7b1`.
  - Kết quả: 0 lỗi Critical, 3 Important, 6 Minor. Các lỗi được sửa đều đã được tái hiện độc lập trước khi sửa.
  - Sửa ở commit `ff46496`, mỗi sửa có test tái hiện lỗi:
    - tách shell: dòng logic quá dài không qua `shlex` (§2.2);
    - cargo: cộng mọi dòng `test result:` (§2.3);
    - `r_path_task`: basename bỏ `.` và `-` ở hai đầu (§2.3);
    - lõi detector báo lỗi với NaN sinh từ inf − inf và NaN trong thống kê (§3). Phần B điểm 14 đã khẳng định điều này, nhưng lần sửa trước chưa đủ.
  - **Quyết định của user** (#15):
    - ảnh chụp màn hình Terminus2 (§2.1): phần đem trừ = màn hình gần nhất + output mới từ sau nó (`ff46496`); sau khi đo trên bảng feature dựng lại, thêm bước neo theo echo lệnh của step (`a18de8c`);
    - B4 giữ trong họ kiểm định chính.
  - **Lỗi Minor không sửa**, ghi thành giới hạn:
    - lệnh dị dạng mà bash không chạy được vẫn có thể sinh thao tác sửa với path giả (khoảng 139 path theo đếm khi review, chủ yếu `sed`);
    - vài mẫu lệnh hiếm không được nhận, mỗi mẫu ≤ 14 step thật;
    - hai regex chạy bậc hai trên đầu vào đối kháng (rất nhiều `open(` hoặc `mvn` trên một dòng).

## 11. Review 3 vòng của bản chốt Phần B (CLAUDE.md §6, 2026-10-21)

Phạm vi: mục "Thay đổi so với bản nháp" của Phần B, §10 ở trên và quyết định #14, #15, trước khi trình user duyệt bản chốt. Lượt đầu làm sau code review; lượt này làm lại sau review cuối toàn nhánh và quyết định #15. Các mục giữ nguyên từ lượt đầu không chép lại.

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Kết quả | Bằng chứng / xử lý |
|---|---|---|
| Số liệu khớp run | Đạt | Probe ruff: `20261021-103733_seed0` và `20261021-142032_seed0` có cùng 8 mã `safe = False`; code `791bcb9`, `f6b57bf`, `code_dirty = false`. Bảng feature `20261021-155710_seed0`: 143.013 dòng, 49 feature, code `a407d5b` (`qcd/` trùng `a18de8c`, kiểm bằng `git diff`), `code_dirty = false`; `time_ms` p50/p95/p99 = 0,251/20,885/40,825; p95 của SWE-agent 39,851; tập feature thiếu 100% trùng run `142721`. Phần B điểm 19 khớp từng số với `table.csv` của `20261021-155804_seed0`. `table.csv` của FSM `20261021-155849_seed0` trùng từng byte với `20261021-141514_seed0`. |
| Số từ so hai bảng feature | Đạt | Điểm 9, 10 và 20 so `features.parquet` của run `142721` (sha256 `3a70fb10…`), `152825` (`848aba31…`) và `155710` (`0bb92e6c…`). Các sha256 này khớp `outputs_sha256` của từng run. Script `scripts/diff_features.py` assert không có cột nhãn. |
| Số không có run | **Đã ghi rõ** | 2.311, 72, 11, khoảng 139, ≤ 14, 12.472, 2.283 và thời gian chạy `shlex` là số đếm khi review, không có run trong `results/`. Phần B nói rõ điều này. Cỡ mẫu kiểm bằng mắt của bộ tách shell không được ghi lại. |
| Trích dẫn | Đạt | Cho et al. được đánh dấu chưa xác minh (CLAUDE.md §1). |
| Logic | Đạt; **sửa 1 khẳng định** | Mô tả bước neo ở §2.1 và Phần B điểm 19 khớp `scan_text` (`textops.py`): dòng khớp `PROMPT`, phần lệnh bắt đầu bằng dòng lệnh đầu cắt 25 ký tự, lấy các dòng sau echo cuối. Lần hỏi đầu của #15 ghi "144 step `p_err` = 1 sai" và giới hạn "như hiện nay"; đo lại thì 36/143 step là lỗi mới bị trừ nhầm. Khẳng định đã sửa ở #15 và Phần B điểm 19. |
| Tham chiếu chéo | **Đã sửa** | Nhóm D đổi số (bảng feature 19 → 20, FSM 20 → 21). Đầu Phần B trỏ "nhóm C, điểm 19" và "nhóm D, điểm 21". Vòng 3 bên dưới trỏ điểm 20. |

### Vòng 2 — Thẩm định thiết kế

- **Thứ tự so với nhãn (#13):**
  - Code review, review cuối, probe ruff, bảng feature và phân tích quy tắc màn hình chỉ đọc nội dung step và cột `include`. Phân tích màn hình chỉ đọc `traj_id`, `k`, `command`, `obs`; danh sách cột ghi trong `params.json` của run.
  - Validate FSM dùng nhãn của nebius, là dataset ngoài.
  - `tune_objective` chưa chạy trên dữ liệu thật. Smoke test assert không nạp cột nhãn.
- **Phân loại thay đổi:**
  - Nhóm A nằm trong phạm vi §10 của Phần B.
  - Nhóm B sửa cài đặt cho đúng ý định của bản nháp.
  - Nhóm C vượt phạm vi §10, nên do user quyết (#14, #15).
  - Không thay đổi nào đổi metric, endpoint, kiểm định hay ngân sách tune. Riêng phụ lục B4 thành 5 giá trị × 4 scaffold: 20 lần đánh giá, vẫn trong ngân sách 30.
- **Quy tắc màn hình có phương án đơn giản hơn không:**
  - Giữ phép trừ của lần hỏi đầu không cần thêm code, nhưng bỏ sót 36 lỗi mới. Các lỗi này tập trung ở lệnh hỏng chạy lặp, đúng hành vi detector cần bắt.
  - Bước neo thêm vài dòng code và lùi về phép trừ khi không thấy echo. User chọn sau khi thấy số đo (#15).
- **Cùng điều kiện giữa các phương pháp:**
  - Quy tắc màn hình chỉ đổi `p_err` và các feature suy ra từ nó trên Terminus2. Mô hình đề xuất, B2 và B3 dùng chung `p_err`; B0, B1 và B4 không dùng.
  - Quy tắc dựa trên nội dung observation, không dựa trên tên scaffold.
- **Bậc tự do của người làm:** khi sửa, người làm đã thấy thống kê mô tả của feature (tỷ lệ thiếu, trung bình, số step đổi giá trị), nhưng không thấy nhãn. Vì vậy không thể chọn sửa theo kết quả phát hiện.
- **B4:** validate không có tiêu chí đạt/không đạt. Mức lệch được trình user, và user giữ B4 trong họ chính (#15) trước khi B4 chạy trên CodeTraceBench.
- **Nhất quán với quyết định:**
  - #12 (cấm cột `tool`/`turn`): bước neo dùng `command`, là nội dung step.
  - #13 (thứ tự chốt); #14 (4 điểm user chọn); #15 (quy tắc màn hình, giữ B4).

### Vòng 3 — Phản biện

1. **"Định nghĩa feature đổi sau khi duyệt thiết kế; có phải đã chỉnh để có lợi?"**
   - Mọi thay đổi có trước metric theo nhãn, có commit và thời điểm; thứ tự kiểm được bằng `git log` (DoD-1).
   - Nguồn của các thay đổi là code review và review cuối trên nội dung step.
   - Quy tắc màn hình Terminus2 đổi hai lần sau review cuối. Cả hai lần dựa trên đo vị trí dòng lỗi trên nội dung màn hình, có run (`p2-screen-rule`) và do user quyết. Không lần nào dựa trên kết quả phát hiện.
   - **Giới hạn còn lại:** không chứng minh được bằng máy rằng người làm chưa từng nhìn nhãn ngoài quy trình. Bằng chứng chỉ là quy trình, thứ tự commit và test không nạp cột nhãn.
2. **"B4 không tái lập được số công bố; có phải baseline yếu cố ý (strawman)?"**
   - Bài gốc thiếu công thức cycle rate, bảng ánh xạ lệnh và seed.
   - Validate không có tiêu chí đạt đặt trước; mức lệch được báo đầy đủ.
   - Ngưỡng conformal đặt lại thang của thống kê, nên bù được một phần chênh lệch về thang.
   - User giữ B4 (#15) trước khi thấy kết quả trên CodeTraceBench. Bài phải ghi điểm này vào phần hạn chế.
3. **Giả định chưa kiểm:**
   - Giả thuyết "công thức cycle rate của bài gốc cho giá trị cao hơn" chỉ dựa trên 2 cặp điểm.
   - Cỡ mẫu kiểm bằng mắt của bộ tách shell không được ghi lại.
   - Phân tích vị trí của quy tắc màn hình là heuristic. Bằng chứng độc lập chỉ là 14 màn hình kiểm tay: 8 trong 143 step đổi, 6 trong 82 step đổi thêm. 76/82 step đổi thêm chưa ai xem.
   - Review cuối đã dẫn tới sửa `qcd/`. Commit ghim (`a18de8c`), bảng feature và validate FSM đã cập nhật theo code này trước khi commit bản chốt.
4. **Mâu thuẫn với tài liệu khác:** không thấy mâu thuẫn giữa Phần B, §2.1, §10, #14, #15 và `notes.md` của FSM. `notes.md` vẫn trỏ run `141514`; bảng của run này trùng run `155849`, và Phần B điểm 21 nói rõ điều đó.
5. **Nghe xuôi nhưng chưa có bằng chứng:**
   - Câu "không sửa nào đổi danh sách feature, thống kê hay thủ tục" đúng với danh sách 49 feature và công thức ở §3.
   - Nhưng **giá trị** feature có đổi. Phần B điểm 20 ghi số step đổi theo từng feature, so giữa hai bảng feature.
   - Lần hỏi đầu của #15 đã đưa user một khẳng định chưa đo ("như hiện nay"). Khẳng định đó suy từ lúc review, chưa đo; đo trên bảng feature dựng lại thì nó sai. Từ đó, mọi số về quy tắc màn hình trong Phần B đều lấy từ run.
