# Phụ lục

Phụ lục gồm bảy mục: dữ liệu và feature (A), baseline và tune (B), quy tắc tính metric (C), bảng bổ sung của RQ2 (D), mười phân tích độ nhạy (E), môi trường và các run (F), phân tích khám phá của amendment 3 (G).
Bảng A1–A3 viết tay; các bảng khác sinh bằng `make_tables.py`, từ run E1 trừ Bảng A21 (từ các run tune) và Bảng A22–A26 (từ run E3), và ô của bảng sinh từ E1 ghi trung bình ± độ lệch chuẩn qua 5 seed và CI 95% (mục 6.6), α = 0,1 trước α = 0,05.
Bảng giữ phạm vi gộp, trừ khi cách đọc cần từng scaffold; các hàng khác, gồm giá trị từng seed, nằm ở phụ lục của báo cáo P4 (`docs/2026-10-22-p4-results/phu-luc.md`).
Phụ lục không thêm diễn giải; phần đọc kết quả nằm ở chương 07 và 08.

## A. Dữ liệu và feature

### A.1 Quy tắc tách step

Bộ đọc đưa trajectory của mọi scaffold về một chuỗi step chung (Phần A §2; amendment 1 của Phần A).
Mỗi step có loại `kind`, action, observation, lời giải thích `message`, và exit code nếu scaffold ghi.

Bảng A1. Quy tắc tách step theo scaffold (data card P1 §3).

| Scaffold | Một step là | Observation | `message` | Exit code |
|---|---|---|---|---|
| mini-SWE-agent | Một message assistant có khối lệnh bash; lệnh tách bằng `action_regex` của scaffold, lượt có số action khác 1 thành `rejected` | Message kế tiếp | Phần chữ ngoài khối lệnh | `<returncode>` |
| SWE-agent | Một phần tử của `trajectory`; lệnh ACI phân loại như dưới bảng | `observation` | `thought` | Không có |
| Terminus2 | Một phần tử `commands` của `episode-N/response.txt`; response không phải JSON có `commands` thì không có step | `episode-(N+1)/prompt.txt`, chỉ gắn vào lệnh cuối của episode | `analysis` và `plan`, chỉ gắn vào lệnh đầu | Không có |
| OpenHands (TB) | Một action của agent trong `events/N.json`, hoặc `agent-logs/<id>.json` khi không có `events/`, trừ `system` và `message`; `is_input` thành `input`; lệnh bị runtime từ chối thành `rejected` | Observation có `cause` trỏ tới action | `args.thought` của action | `extras.metadata.exit_code`; −1 coi là không có |
| OpenHands (SWE) | Một tool call, trừ `finish`, trong lịch sử `messages` của log gọi LLM có nhiều tool call nhất; nhiều log dài bằng nhau mà khác nội dung thì run bị đánh dấu `parse_error` | Message `tool` có cùng `tool_call_id` | Nội dung message assistant, gắn vào tool call đầu | Dòng `[The command completed with exit code N.]` |

Ở SWE-agent, lệnh xem và tìm kiếm thành `view`, lệnh tạo và sửa file thành `edit`, `submit` và `exit_*` thành `finish`, action rỗng thành `other`, còn lại là `shell`.
Response Terminus2 không phải JSON có `commands` không sinh step, khớp cách đếm của nhãn; 269/30.811 episode (0,87%) của các run được giữ thuộc trường hợp này, trong đó 91 episode vẫn chạy kèm cảnh báo, với 104 lệnh (0,21% số step Terminus2) không có trong chuỗi step.
Mô tả task là phần nằm trong mẫu khớp đầu tiên của 5 mẫu cố định, như `<pr_description>` hay `<issue_description>`; không khớp mẫu nào thì lấy nguyên văn.

### A.2 Định nghĩa 49 feature

Bảng A2 định nghĩa 49 feature theo thiết kế P2 §2.3, gồm các sửa sau code review (mục 6.9, sai lệch 2).
Ký hiệu lp(x) = log(1 + x); cột "Thiếu khi" là điều kiện feature để trống (NaN), "—" nghĩa là luôn có giá trị, và dấu † đánh dấu 12 feature suy ra từ nội dung sửa, luôn để trống ở mini-SWE-agent (mục 5.2).
Các định nghĩa chung theo thiết kế P2 §2.1, §2.2:

- **Thao tác sửa:** lấy từ tool sửa file (`create` ghi toàn văn; `str_replace`, `insert`, `edit a:b` sửa đoạn; `undo_edit` hoàn tác) và từ shell (heredoc ghi đè là toàn văn, ghi nối là đoạn; `sed -i`, `cp`, `patch` và các lệnh ghi khác là không rõ nội dung; `rm` là xóa); phần cũ là đoạn bị thay, phần mới là nội dung được ghi.
- **Khóa action:** `kind`, lệnh đã chuẩn hóa khoảng trắng và JSON của tham số; không gồm `message`, trừ step think (#14).
- **Mẫu lỗi:** lỗi thực thi gồm traceback, dòng mở đầu bằng `XxxError:`, `XxxException:`, `fatal:` hay `error:`, `command not found`, `No such file or directory`, `Permission denied` và `Segmentation fault`; lỗi editor gồm `ERROR:` ở đầu observation và các thông báo sửa thất bại của tool.
- **Chữ ký lỗi:** dòng cuối khớp mẫu lỗi (với traceback là dòng exception), mỗi dãy chữ số thay bằng 0, cắt còn 200 ký tự.
- **Trạng thái trừu tượng:** `kind` cộng chương trình chạy đầu tiên (shell, python, input) hoặc basename của path (edit, view).
- **File test:** `test_*.py`, `*_test.py`, `conftest.py`, hoặc file dưới thư mục `test/`, `tests/`, `testing/`.
- **Màn hình Terminus2** (#15): với ảnh chụp toàn màn hình, mẫu lỗi chỉ chạy trên các dòng sau echo cuối của lệnh, hoặc, khi không thấy echo, trên các dòng xuất hiện nhiều lần hơn so với màn hình đầy đủ gần nhất cộng output mới từ sau nó.

Bảng A2. 49 feature theo kênh (thiết kế P2 §2.3).

| Kênh | Feature | Định nghĩa | Thiếu khi |
|---|---|---|---|
| P | `p_kind_*` (9 feature) | One-hot của `kind` | — |
| P | `p_err` | Shell, python, input: exit code khác 0 nếu có exit code, nếu không thì theo mẫu lỗi thực thi; edit, view: theo mẫu lỗi editor; rejected: 1 | Step think, finish, other; hoặc không có exit code và observation rỗng |
| P | `p_err_streak` | Số step liên tiếp có `p_err` = 1 tính tới k, bỏ qua step có `p_err` trống | — |
| P | `p_err_rate5` | Trung bình `p_err` trên các step biết `p_err` trong 5 step cuối | Không step nào trong 5 step cuối biết `p_err` |
| P | `p_rep_cmd20` | lp(số step trong 20 step trước có cùng khóa action) | — |
| P | `p_rep_consec` | Độ dài chuỗi step liên tiếp có cùng khóa action, kết thúc ở k | — |
| P | `p_rep_err20` | lp(số step lỗi trong 20 step trước có cùng chữ ký lỗi); 0 nếu `p_err` = 0 | `p_err` trống |
| P | `p_cycle10` | 1 − (số trạng thái trừu tượng phân biệt trong min(10, k) step cuối) / min(10, k) | k < 2 |
| P | `p_obs_len` | lp(số ký tự của observation) | — |
| P | `p_cmd_len` | lp(số ký tự của action) | — |
| A-edit | `a_n_edits` | Số thao tác sửa ở step k, mọi file | — |
| A-edit | `a_n_py` | Số thao tác sửa file `.py` ở step k | — |
| A-edit | `a_whole` † | 1 nếu có thao tác ghi toàn văn file `.py`; 0 nếu chỉ có thao tác sửa đoạn | Không có thao tác `.py` có nội dung |
| A-edit | `a_syn` † | Số lỗi cú pháp của ruff (mã `invalid-syntax` và các mã E9) trên phần mới của các thao tác `.py`; với đoạn code, xem mục A.3 | Không có nội dung `.py` |
| A-edit | `a_flake` † | Như `a_syn`, với các mã nhóm F | Không có nội dung `.py` |
| A-edit | `a_sec` † | Như `a_syn`, với các mã nhóm S | Không có nội dung `.py` |
| A-edit | `a_lint_delta` † | Tổng qua các thao tác `str_replace` trên file `.py` của số lỗi ruff ở phần mới trừ số lỗi ở phần cũ | Không có `str_replace` trên file `.py` |
| A-edit | `a_add_lines` † | lp(số dòng của phần mới) | Không có phần mới |
| A-edit | `a_del_lines` † | lp(số dòng của phần cũ) | Không có phần cũ |
| A-edit | `a_reedit20` | lp(giá trị lớn nhất, qua các thao tác của step, của số lần đã sửa cùng path trong 20 step trước) | Không có thao tác sửa |
| A-edit | `a_self_over` † | 1 nếu phần cũ chứa ít nhất một dòng dài từ 8 ký tự (sau khi bỏ khoảng trắng hai đầu) mà chính agent đã thêm vào cùng path trước đó | Không có phần cũ |
| A-edit | `a_revert` † | 1 nếu là `undo_edit`, hoặc phần mới trùng phần cũ của một thao tác trước trên cùng path | Không có thao tác sửa |
| A-edit | `a_test_file` | 1 nếu sửa file test | Không có thao tác sửa |
| A-edit | `a_assert_drop` † | Với file test: max(0, số assert của phần cũ − số assert của phần mới); lần ghi toàn văn so với lần ghi toàn văn trước đó nếu có | Không so được |
| A-edit | `a_skip_add` † | Với file test: max(0, số marker skip hoặc xfail của phần mới − số marker trước đó) | Không so được |
| A-edit | `a_test_rm` | 1 nếu lệnh xóa file test | — |
| A-edit | `a_since_edit` | min(k − step sửa gần nhất, 50) | Chưa có thao tác sửa |
| A-edit | `a_edits_w10` | Số thao tác sửa trong 10 step cuối | — |
| A-edit | `a_lint_w10` † | Tổng số lỗi ruff trong 10 step cuối | Không có nội dung `.py` trong 10 step cuối |
| A-test | `t_fw` | 1 nếu step chạy framework test | — |
| A-test | `t_adhoc` | 1 nếu step chạy script test do agent tự viết | — |
| A-test | `t_fail` | Có dòng tổng kết: 1 nếu số failed cộng error lớn hơn 0; 0 nếu có test passed và không có lỗi; 0 passed và 0 failed là không biết. Không có dòng tổng kết: 1 nếu exit code khác 0 | Không phải step test, hoặc không biết kết quả |
| A-test | `t_npass` | lp(số test passed) theo dòng tổng kết cuối | Không có dòng tổng kết |
| A-test | `t_nfail` | lp(số test failed cộng error) theo dòng tổng kết cuối | Không có dòng tổng kết |
| A-test | `t_regress` | 1 nếu `t_fail` = 1 và một lần chạy trước có cùng khóa action đã pass | Không phải step test có kết quả |
| A-test | `t_fail_streak` | Số lần chạy test liên tiếp gần nhất bị fail | — |
| A-test | `t_since_pass` | min(k − lần test pass gần nhất, 50) | Chưa có lần pass nào |
| R | `r_overlap` | \|token(action_k) ∩ T\| / \|token(action_k)\| | Action không có token |
| R | `r_overlap_msg` | Như `r_overlap`, tính trên `message` | `message` không có token |
| R | `r_cov10` | \|(hợp token của 10 action cuối) ∩ T\| / \|T\| | T rỗng |
| R | `r_path_task` | 1 nếu basename của một path mà step chạm tới (path của các thao tác sửa và tham số `path`) trùng một chuỗi chữ, số, `_`, `.`, `-` liên tiếp của mô tả task; cả hai bỏ `.` và `-` ở hai đầu | Step không có path nào |

Dòng tổng kết được nhận ở 7 framework: pytest, unittest, Jest, cargo, Maven, go test và mocha.
Ở kênh bám yêu cầu, token là định danh dài từ 3 ký tự, viết thường, sau khi bỏ khoảng 150 stopword; T là tập token của mô tả task, và action không gồm `message`.

### A.3 Phép thử ruff trên đoạn code

Ruff 0.15.12 [@ruff] chạy với `--isolated --select E9,F,S` và timeout 10 giây; ruff lỗi thì các feature lint để trống.
Trên đoạn code, một số mã có thể báo sai, ví dụ với tên định nghĩa ở phần file không thấy, nên trước khi chốt Phần B, một phép thử không dùng nhãn đã chọn ra các mã này (thiết kế P2 §2.4).
Phép thử cắt tối đa 3 cửa sổ dòng liên tiếp từ mỗi file `.py` ghi toàn văn, với độ dài theo phân phối của các thao tác `str_replace`, rồi so lỗi của ruff trên cửa sổ đã dedent với lỗi trên file đầy đủ.
Mã c tin được khi ít nhất 0,9 số lỗi c trên cửa sổ trùng một lỗi c cùng dòng trên file đầy đủ, hoặc khi có dưới 10 lỗi c trên các cửa sổ.
Kết quả ở `results/p2-ruff-fragments/20261021-103733_seed0` cho 8 mã không tin được: `F401`, `F701`, `F702`, `F704`, `F706`, `F821`, `F841` và `invalid-syntax`; với đoạn code, lỗi thuộc 8 mã này không được đếm.

## B. Baseline và tune

### B.1 Baseline

Mục này bổ sung phần định nghĩa mà Bảng 4 (mục 6.3) chưa có (thiết kế P2 §4; #14, #15).

**B1 và B1′** port từ `openhands/controller/stuck.py` ở commit `18365e0` [@wang2025openhands], bản V0, xét toàn bộ lịch sử run, gồm ba luật:

- luật 1: 4 action cuối giống nhau và 4 observation cuối giống nhau;
- luật 2: 3 action cuối giống nhau và 3 observation cuối đều là lỗi;
- luật 4: mẫu xen kẽ trên 6 step.

Luật 3 và luật 5 cần message action hay sự kiện condensation, mà chuỗi step không có.
Hai action giống nhau khi có cùng khóa action, còn bản gốc so thêm `thought`; observation shell so theo (lệnh, exit code), hoặc theo (lệnh, observation) khi không có exit code (#14).
Observation lỗi của luật 2 theo `ErrorObservation` của bản gốc: step rejected, hoặc output python kết thúc bằng cùng một trong 3 thông báo SyntaxError; lỗi editor không tính (#14).
B1 dùng s_k = max(r1_k/4, r2_k/3, r4_k/6), với r1, r2, r4 là độ dài phần đuôi thỏa luật tương ứng, nên s_k ≥ 1 khi và chỉ khi có luật kích hoạt.

**B2** là CUSUM [@page1954] trên dãy Bernoulli x_k = `p_err`, với ℓ_k = x_k log(p1/p0) + (1 − x_k) log((1 − p1)/(1 − p0)) và δ = 0; step có `p_err` trống cho gia số 0.
p0 là tỷ lệ lỗi trước thay đổi trên tập train; p1 là ước lượng hợp lý cực đại (MLE) trên các step sau thay đổi, hoặc r·p0 với r ∈ {1,25; 1,5; 2; 3; 4}, chặn trên ở 0,95.
Hai tham số được ước lượng gộp hoặc theo scaffold, vì `p_err` dựa trên exit code ở OpenHands và mini-SWE-agent nhưng dựa trên mẫu lỗi ở SWE-agent và Terminus2.

**B3** chạy code `agent-trajectory-sentinel` ở commit `d756e2d` [@dubey2026] trong một môi trường Python riêng (Bảng A20).
Adapter đổi mỗi step thành bản ghi theo định dạng harness của tác giả: văn bản gồm `message`, action và 100 ký tự đầu của observation; loại hành động; cờ lỗi lấy từ `p_err`; số token ước bằng số từ.
Theo tác giả, kênh e là embedding hash 32 chiều của văn bản; kênh m gồm one-hot hành động, log latency, độ dài output và cờ lỗi; kênh x thêm 8 chiều hành vi dẫn xuất [@dubey2026, tr. 4].
Monitor được fit one-class trên run S của tập train, giữ split nội bộ 85/15 của tác giả, và thống kê là max qua các kênh của điểm CUSUM từng step.
B3 thiếu token-surprisal, log latency và kênh content-grounding g của telemetry đầy đủ [@dubey2026, tr. 4]; mục 9.2 bàn hệ quả.

**B4** là heuristic tỷ lệ chu trình, cài lại theo mô tả monitor FSM cycle-rate của Cho et al. [@cho2026], với 6 ký hiệu activity do bài này đặt: edit (step edit, lệnh shell ghi file), search (`search_*`, `find_file`, `grep`, `rg`, `find`, `ag`, `ack`), navigate (các step view còn lại, `cat`, `head`, `tail`, `less`, `nl`, `ls`, `tree`, `pwd`, `git` với `diff`, `status`, `log`, `show`), submit (finish, `submit` và lệnh submit của mini-SWE-agent), assistant (think, rejected, other), execute (lệnh còn lại).
Gọi u_k là số ký hiệu phân biệt trong step 1, …, k, và L_k là độ dài chuỗi cùng ký hiệu liên tiếp kết thúc ở k; thống kê là s_k = 1[k ≥ w] · max(cycle_k · 1[u_k ≥ u_min], 1 − 1/L_k), với cycle_k = 1 − u_k/k là công thức do bài này đặt, vì bài gốc không cho công thức.
w = ⌈0,1 × độ dài trung bình của trace train⌉, theo giai đoạn khởi động của bài gốc [@cho2026, tr. 36]; u_min ∈ {2, …, 6} được chọn riêng cho từng scaffold (#14).
Ở ngưỡng 0,778 của bài gốc [@cho2026, tr. 8] và với k ≥ w, s_k > 0,778 khi và chỉ khi cycle_k > 0,778 với u_k ≥ u_min, hoặc L_k ≥ 5.
Vì u_k ≤ 6, cycle_k tiến tới 1 khi k tăng, nên theo công thức, B4 gần với một bộ đếm step; B0 là đối chứng cho tính chất này.

### B.2 Không gian tham số

Bảng A3 chép phụ lục của Phần B; cấu hình đã chọn ở từng outer fold nằm ở Bảng A21 (mục F).
M2 thay giá trị thiếu bằng trung vị kèm cờ thiếu, rồi chuẩn hóa feature; mọi bước này fit trên tập train.

Bảng A3. Không gian tham số của từng phương pháp (Phần B, phụ lục).

| Phương pháp | Không gian | Cách chọn |
|---|---|---|
| M1 (LightGBM, objective binary) | `num_leaves` {7, 15, 31, 63}; `learning_rate` {0,03; 0,1}; `n_estimators` {100, 300, 600}; `min_child_samples` {20, 50, 100}; `feature_fraction` {0,7; 1,0}; `bagging_fraction` {0,7; 1,0}, với `bagging_freq` = 1 khi nhỏ hơn 1; `lambda_l2` {0; 1; 10}; CUSUM: δ {0; 0,5; 1}, c {3; ∞} | Random search 30 cấu hình; cấu hình đầu là mặc định của LightGBM với δ = 0, c = ∞ |
| M2 (logistic regression, phạt L2) | C {0,01; 0,1; 1; 10} × δ {0; 0,5; 1} × c {3; ∞} | Chạy hết 24 cấu hình |
| B2 | p1 ∈ {MLE} ∪ {1,25; 1,5; 2; 3; 4} × p0; p0 và p1 ước lượng gộp hoặc theo scaffold | Chạy hết 12 cấu hình |
| B3 | Kênh {e+m, e+m+x}; K {4, 8}; reservoir {64, 128, 256}; leak {0,1; 0,3; 0,5}; spectral radius {0,8; 0,9; 0,99}; `cusum_k` {0,25; 0,5; 1,0} | Random search 30 cấu hình; cấu hình đầu là mặc định của tác giả (e+m; 8; 128; 0,3; 0,9; 0,5) |
| B4 | u_min {2, 3, 4, 5, 6}, riêng cho từng scaffold | Chạy hết 5 giá trị cho mỗi scaffold (20 lần đánh giá) |
| B0, B1, B1′ | Không có tham số | — |

Với B3, kênh e+m là quy tắc của tác giả khi không có log-prob, còn e+m+x là cấu hình tác giả dùng trên benchmark ngoài (thiết kế P2 §4.3).

## C. Quy tắc tính metric và đọc PFA

Các quy tắc sau theo amendment 2 E1, E3, E6 và E8.

**Bootstrap** rút lại các task có ít nhất một run thuộc quần thể ở mẫu số của metric, bất kể phương pháp và seed.

**Metric không xác định.** Metric tính trên run phát hiện không xác định ở seed không có run phát hiện nào; EDD ghép cặp không xác định khi hai phương pháp không có run phát hiện chung.
Khi đó ô ghi "không xác định" kèm giá trị từng seed; lần rút bootstrap có seed không xác định bị bỏ, và bỏ hơn 5% số lần rút thì ô không có CI.

**CI Clopper–Pearson** [@clopper1934] của PFA theo run được tính cho từng seed và chỉ có ý nghĩa danh nghĩa (Phần B §5).

Bảng A4. PFA theo run kèm CI Clopper–Pearson, theo scaffold, phương pháp và seed ([pl-cp.md](../tables/pl-cp.md)).

**Đọc PFA theo ô.** Đảm bảo của ngưỡng conformal là đảm bảo biên theo scaffold, nên PFA chỉ được đối chiếu với α ở ô (phương pháp, scaffold, α) của Bảng A8.
Mỗi ô kèm kỳ vọng tham chiếu e, là trung bình qua 5 outer fold của 1 − r/(n+1), bằng 0 khi h = +∞, với trọng số là số task test có run S; e chỉ phụ thuộc scaffold và α.
Ô bị gắn cờ "vượt α ngoài nhiễu lấy mẫu test" khi cận dưới CI của PFA theo trọng số task lớn hơn α; CI này có điều kiện theo 5 tập hiệu chỉnh cố định, nên cờ không kiểm định đảm bảo biên.

Bảng A5. Kỳ vọng tham chiếu e theo scaffold, và chín ô có PFA điểm lớn hơn α nhưng cận dưới CI không lớn hơn α ([pl-pfa-ky-vong.md](../tables/pl-pfa-ky-vong.md)).

**F1 theo README** tính trên 913 run của tập con `verified`, theo code trong README của CodeTraceBench, với P = {τ̂} khi có báo động, kể cả báo sớm, và P = ∅ khi không có báo động hoặc run lỗi.
Vì vậy F1 của một run bằng 2/(|G| + 1) khi τ̂ ∈ G và bằng 0 khi ngược lại; giá trị báo là trung bình qua các run.
Hai trần mô tả là tỷ lệ run có G khác rỗng (trần đăng ký), và trung bình của 2/(|G| + 1) với G rỗng tính là 0 (trần chặt; amendment 2 E3.5).

Bảng A6. F1 theo README của M1, M2, B2, B3, và hai trần ([pl-f1.md](../tables/pl-f1.md)).

**n khả thi của RQ3**: cách (b) chỉ dùng n không vượt số task đích có run S trong hai fold hiệu chỉnh, ở cả 5 fold test (amendment 2 E6.4).

Bảng A7. n khả thi của RQ3 cách (b) ([pl-rq3-n.md](../tables/pl-rq3-n.md)).

## D. Bảng bổ sung của RQ2

Bảng A8. RQ2 theo scaffold; M2 và B1′ chỉ mô tả ([bang-rq2-scaffold.md](../tables/bang-rq2-scaffold.md)).

Bảng A9. Phát hiện-trong-d, tức tỷ lệ run F⁺ có τ ≤ a ≤ τ + d trên mọi run F⁺ ([pl-phat-hien-trong-d.md](../tables/pl-phat-hien-trong-d.md)).

Bảng A10. Báo động ở step cuối (a = T) và số step còn lại (T − a), tính trên run phát hiện; báo động trên F⁰; PFA trên S0 ([pl-bao-dong-khac.md](../tables/pl-bao-dong-khac.md)).

Bảng A11. Trung vị hiệu độ trễ ghép cặp, M1 so với từng baseline ([pl-edd-cap.md](../tables/pl-edd-cap.md)).

Ở mỗi seed, hiệu là độ trễ của M1 trừ độ trễ của baseline, lấy trung vị trên các run cả hai cùng phát hiện (amendment 2 E3.3); giá trị âm nghĩa là M1 báo động sớm hơn.
SWE-agent chỉ có 15 run F⁺ (mục 7.1), và 8 ô của scaffold này không xác định vì có seed mà M1 và baseline không có run phát hiện chung.

Bảng A12. Định vị trên run phát hiện ([bang-dinh-vi.md](../tables/bang-dinh-vi.md)).

Danh sách đầy đủ các ô mà phương pháp khác có số thuận chiều hơn M1 nằm ở [bang-thuan-chieu.md](../tables/bang-thuan-chieu.md), tiêu chí ở mục 7.7.

## E. Phân tích độ nhạy

Phần B §8 đăng ký trước mười phân tích, và amendment 2 E5 cố định tập phương pháp (M1, M2, B0–B4) và phạm vi; mọi số chỉ để mô tả.

**Độ nhạy 1 và 2** hiệu chỉnh trên mọi run S, nên đảm bảo chỉ còn danh nghĩa (1), và hiệu chỉnh gộp mọi scaffold (2).

Bảng A13. Độ nhạy 1 và 2 ([pl-do-nhay-1-2.md](../tables/pl-do-nhay-1-2.md)).

**Độ nhạy 3** báo tập con `verified`, phần SWE và phần TB ở Bảng A14, và từng scaffold ở Bảng A8.

Bảng A14. Độ nhạy 3 ([pl-do-nhay-3.md](../tables/pl-do-nhay-3.md)).

**Độ nhạy 4**, PFA trên S0, là cột cuối của Bảng A10.

**Độ nhạy 5** tính tỷ lệ phát hiện trên các run F⁺ mà B0 không báo động ở cùng seed, α, outer fold và scaffold (5a), và theo ba nhóm độ dài với tam phân vị q1 = 24, q2 = 49 của mọi run F⁺ được giữ (5b).

Bảng A15. Độ nhạy 5 ([pl-do-nhay-5.md](../tables/pl-do-nhay-5.md)).

**Độ nhạy 6** chỉ cho M1 và M2: trên các run F⁺ có τ ≥ 6 và T ≥ τ + 4, trung bình ℓ_k trên [τ, τ + 4] trừ trung bình trên [τ − 5, τ − 1].

Bảng A16. Độ nhạy 6 ([pl-do-nhay-6.md](../tables/pl-do-nhay-6.md)).

**Độ nhạy 7** thay τ bằng τ′ = t_err trên 632 run thất bại (F⁺ và F⁰; 84 task) của phần TB ghép được với Failure as a Process [@zhao2026faap], và chỉ báo số tổng hợp (#11).
Theo README của repo tác giả ở commit `ea0a3af`, trường `t_commit` ứng với t_lock và `t_surface` ứng với t_obs; sàn quan sát được t_surface − t_err có trung vị 5 step, trung bình 10,719 và IQR 10,250 trên 488 run có cả hai trường.
Phần ghép gồm 226 run thất bại ở OpenHands, 208 ở Terminus2 và 198 ở mini-SWE-agent; báo trước t_commit là tỷ lệ run có a < t_commit trên cả 632 run, và thời gian báo trước là t_commit − a trên các run đó.

Bảng A17. Độ nhạy 7; cột cuối là tỷ lệ phát hiện theo τ′ trên riêng run F⁰ ([pl-do-nhay-7.md](../tables/pl-do-nhay-7.md)).

**Độ nhạy 8**, biến thể M1k, nằm ở Bảng 8 (mục 7.2).

**Độ nhạy 9** báo phân bố a/T theo 10 khoảng đều (Bảng A18), và metric của F⁺ ở nhóm τ = 1 và τ > 1 cùng tỷ lệ báo sớm của M1 và A3 (Bảng A19); tỷ lệ báo sớm / (báo sớm + phát hiện) của M1 ở α = 0,1 là 0,193, dưới ngưỡng 0,5 mà amendment 2 E5.8 đặt để gắn cờ (báo cáo P4 §1.4).

Bảng A18. Độ nhạy 9: phân bố a/T trên run S và run F⁺ có báo động ([pl-do-nhay-9-vi-tri.md](../tables/pl-do-nhay-9-vi-tri.md)).

Bảng A19. Độ nhạy 9: nhóm τ = 1 và nhóm τ > 1; báo sớm của M1 và A3 ([pl-do-nhay-9-tau.md](../tables/pl-do-nhay-9-tau.md)).

**Độ nhạy 10**, B1 và B1′ trên OpenHands, nằm ở Bảng A8, kèm caveat đã đăng ký: các run OpenHands có thể đã bị chính StuckDetector của harness dừng (Phần B §8).

## F. Môi trường và các run

Bảng A20 liệt kê môi trường của run E1 theo `env.txt` và `params.json`, trong đó các mục `dubey_*` là môi trường riêng của B3, và 14 run nguồn của số liệu trong bài, đều có `code_dirty: false`, kèm commit code.

Bảng A20. Môi trường của E1 và các run nguồn ([pl-moi-truong.md](../tables/pl-moi-truong.md)).

Hai run `p3-b3-timing` trong Bảng A20 đo thời gian và bộ nhớ khi chạy B3 ở P3, để lập kế hoạch tính toán; thân bài không dẫn số nào từ hai run này.

Bảng A21 cho cấu hình được chọn ở từng outer fold, theo `selected` và `configs` trong `params.json` của hai run tune của P3, run tune ablation của P4 và run tune của M1-out (amendment 3).

Bảng A21. Cấu hình đã chọn ở từng outer fold ([pl-cau-hinh.md](../tables/pl-cau-hinh.md)).

## G. Phân tích khám phá của amendment 3

Các bảng của mục này là khám phá, đăng ký sau khi mở fold test (mục 6.6, mục 7.8): không có kiểm định, CI chỉ để mô tả.
Bảng sinh từ run E3, `results/p4-amend3-eval/20261026-113849_seed0`; M1-out có mã `M1out` trong `table.csv`.

Bảng A22. X1: báo động theo tầng độ dài ở phạm vi gộp, trung vị T theo quần thể và tầng, và Δ_tầng theo scaffold ([pl-x1.md](../tables/pl-x1.md)).

Ba tầng dùng q1 = 24 và q2 = 49 của độ nhạy 5b; vế S của Δ_tầng (cột "PFA trên S") là PFA theo run, không theo trọng số task.

Bảng A23. X2: AUROC trong nhóm (scaffold, task), gộp và theo scaffold ([pl-x2.md](../tables/pl-x2.md)).

Bảng A24. X3: đối chứng cho độ nhạy 6, và trung bình ℓ theo k − τ ([pl-x3.md](../tables/pl-x3.md)).

Bảng A25. X4: metric khi dịch τ đi d step, và hiệu tỷ lệ phát hiện M1 − B0 ([pl-x4.md](../tables/pl-x4.md)).

Bảng A26. X5: metric của M1-out; báo động trên run thất bại, hiệu tỷ lệ phát hiện và hiệu độ trễ so với M1 ([pl-x5.md](../tables/pl-x5.md)).

Danh sách đầy đủ các ô X mà phương pháp khác có số thuận chiều hơn M1 nằm ở [pl-x-thuan-chieu.md](../tables/pl-x-thuan-chieu.md); với X5, số của M1 lấy từ E1.
Danh sách dùng tiêu chí của mục 7.7, mở rộng sang metric X sau khi đã thấy E3 (Bảng 5, dòng 14):

- cao hơn là thuận chiều với Δ_tầng (X1); A_trong, A_ngoài, A_gộp, A_ngắn (X2); tỷ lệ phát hiện và phát hiện-trong-d (X4, X5);
- thấp hơn là thuận chiều với PFA theo run trên S của từng tầng (X1); báo sớm và trung vị độ trễ (X4); PFA theo run, PFA theo trọng số task, PFA trên S0, báo sớm, bỏ lỡ, trung vị và trung bình độ trễ (X5);
- EDD ghép cặp M1 − M1-out lớn hơn 0 là bất lợi cho M1.

Phạm vi theo mục 7.7: mọi metric trên ở phạm vi gộp; tỷ lệ phát hiện và PFA theo trọng số task theo scaffold (chỉ X5 có cả hai); EDD ghép cặp ở mọi phạm vi.
Danh sách không xét X3, vì đây là phép chẩn đoán không có chiều thuận; tỷ lệ phát hiện theo tầng của X1, vì đây là độ nhạy 5b; báo động trên F⁺ theo tầng, vì gồm cả báo sớm lẫn phát hiện; w, trung vị T, báo động trên F⁰ và trên run thất bại, IQR của độ trễ, T − a và a = T, vì không có chiều thuận rõ ràng; và X1, X2 theo scaffold.
