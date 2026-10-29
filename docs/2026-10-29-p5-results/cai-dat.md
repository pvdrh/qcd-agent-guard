# Cài plugin qua marketplace private và thử 3 chế độ (P5, Task 14 Step 3)

- **Ngày:** 2026-10-29, 17:20–17:25 (giờ máy).
- **Căn cứ:**
  - plan `plans/2026-10-26-p5-plugin-rq4.md`, Task 14 Step 3;
  - design `docs/2026-10-26-p5-design/design.md`, B9 và DoD 9.
- **Người chạy:** Claude, theo yêu cầu của user ("làm bước 3 đi"). Plan ghi bước này do user làm. Khác biệt về cách làm ghi ở mục 1.
- **Máy:**

  | Thành phần | Giá trị |
  |---|---|
  | Hệ điều hành | Windows 10 Home 10.0.19045 |
  | Claude Code | 2.1.283 |
  | Python | 3.10.0 |
  | ruff | 0.15.12 |

- **Bản plugin:**
  - repo private `pvdrh/qcd-monitor-plugin`, commit `ca27ddf`;
  - plugin `qcd-monitor` 0.1.0, model M1-6, sha256 `acae504962b4…`;
  - h = 15.664 ở α = 0,1.

## 1. Cách làm

Lệnh slash trong giao diện tương tác được thay bằng lệnh CLI tương ứng của Claude Code. Phiên tương tác được thay bằng phiên `claude -p`, ghi luồng sự kiện bằng `--output-format stream-json --verbose --include-hook-events`.

1. `claude plugin marketplace add pvdrh/qcd-monitor-plugin`. Claude Code tự clone qua SSH (`git@github.com:pvdrh/qcd-monitor-plugin.git`), validate xong báo `Successfully added marketplace: qcd-monitor`. Không cần `gh auth setup-git` (U13).
2. `claude plugin install qcd-monitor@qcd-monitor --scope local --config mode=observe --config alpha=0.1`, chạy trong `D:\qcd-try`.
   - **Kết quả:**
     - `D:\qcd-try\.claude\settings.local.json` có `enabledPlugins` chứa `qcd-monitor@qcd-monitor`;
     - tùy chọn được lưu ở `pluginConfigs` của `~/.claude/settings.json`. Theo help của CLI, `--config` lưu tùy chọn theo cùng đường với `/plugin configure`.
   - **Vì sao dùng scope `local` thay cho `user` như README:** để strict không chạy ở phiên Claude Code đang điều khiển phép thử (thư mục `E:\paper_ai`).
3. **Đổi chế độ:** chạy lại lệnh ở bước 2 với `--config mode=warn`, rồi `--config mode=strict`. Mỗi lần đổi, kiểm trường `mode` trong `pluginConfigs`.
4. **Mỗi chế độ:**
   - một phiên mới, chạy bằng `QCD_TEST_FORCE_ALARM=1 claude -p "tạo file hello.py in ra hello rồi chạy nó"`, cho phép trước `Write` và `python hello.py`;
   - sau đó `/qcd-status` ở chính phiên đó, bằng `--resume <session_id>`.

   Ở warn, `/qcd-status` không chạy.
5. **Thử xong:** đặt lại `mode=observe`. Plugin vẫn được bật ở scope `local` của `D:\qcd-try`. Không gỡ plugin, vì `uninstall` xóa thư mục data (README).

## 2. Kết quả

| Chế độ | Kỳ vọng (plan Step 3) | Quan sát | Bằng chứng (stream trong mục 4) |
|---|---|---|---|
| observe | Không hiện gì; chỉ ghi log | Cả hai lần `PostToolBatch` có exit 0, stdout rỗng. Log có `alarm: 1`. Agent tạo được `hello.py` nhưng không chạy được: lệnh chạy bị từ chối quyền ở cả PowerShell lẫn Bash (mục 3, ý 4). Agent không bị dừng vì hook | `observe.jsonl` |
| observe, `/qcd-status` | Hiện trạng thái | Hook trả `additionalContext`, agent in nguyên văn: `qcd-monitor status: run 2, 1 step, W = 0.000, h = 15.664 (α = 0.1), báo động: step 1, chế độ observe, model M1-6 acae504962b4`. Không tạo run mới (run vẫn là 2) | `observe-status2.jsonl` |
| warn | Hiện cảnh báo | `PostToolBatch` đầu trả `systemMessage` và `additionalContext`. Claude Code phát sự kiện `informational` mức `notice`: `PostToolBatch says: qcd-monitor: báo động ở step 1 của run (W = 0.19 > h = -1.00, α = 0.1)`. Agent vẫn làm tiếp và nhắc lại cảnh báo trong câu trả lời. Lô thứ hai không cảnh báo lại | `warn.jsonl` |
| strict | Dừng agent | `PostToolBatch` đầu trả `{"continue": false, "stopReason": …}`. Phiên kết thúc với `terminal_reason: "hook_stopped"` sau 1 lô tool: `hello.py` đã được tạo nhưng chưa chạy | `strict.jsonl` |
| strict, `/qcd-status` | Hiện trạng thái | `qcd-monitor status: run 1, 1 step, W = 0.000, h = 15.664 (α = 0.1), báo động: step 1, chế độ strict, model M1-6 acae504962b4` | `strict-status.jsonl` |

**Log của plugin:** 12 dòng, file `log/2026-10-29.jsonl`, nguyên văn các trường chính.

| ts | event | session | run | k | alarm | mode | force_alarm | t_total_ms | error |
|---|---|---|---|---|---|---|---|---|---|
| 17:21:42.150 | UserPromptSubmit | b5073c21 | 1 | 0 | None | observe |  | 663 | — |
| 17:21:50.392 | PostToolBatch | b5073c21 | 1 | 2 | 1 | observe | True | 625 | — |
| 17:21:53.787 | PostToolBatch | b5073c21 | 1 | 3 | 1 | observe | True | 113 | — |
| 17:22:41.211 | UserPromptSubmit | b5073c21 | 2 | 0 | None | observe |  | 128 | — |
| 17:22:43.776 | PostToolBatch | b5073c21 | 2 | 1 | 1 | observe | True | 122 | — |
| 17:23:13.099 | UserPromptSubmit | b5073c21 | 2 | 1 | 1 | observe |  | 155 | — |
| 17:23:52.377 | UserPromptSubmit | 318d9a7f | 1 | 0 | None | warn |  | 112 | — |
| 17:23:57.084 | PostToolBatch | 318d9a7f | 1 | 2 | 1 | warn | True | 150 | — |
| 17:24:03.954 | PostToolBatch | 318d9a7f | 1 | 3 | 1 | warn | True | 107 | — |
| 17:24:32.608 | UserPromptSubmit | 9fb72215 | 1 | 0 | None | strict |  | 112 | — |
| 17:24:38.171 | PostToolBatch | 9fb72215 | 1 | 1 | 1 | strict | True | 150 | — |
| 17:24:59.983 | UserPromptSubmit | 9fb72215 | 1 | 1 | 1 | strict |  | 118 | — |

**Cách đọc bảng log:**
- Không dòng nào có lỗi.
- `t_total_ms` ở đây là số đo của phiên thử có báo động bắt buộc. Số này không dùng cho bài và không thay số độ trễ của RQ4.
- Hai dòng đầu (663 và 625 ms) là lần chạy đầu tiên sau khi cài. `t_import_ms` = 649 và 351 ms, `t_lint_ms` của ruff = 240 ms. Các dòng sau nằm trong khoảng 107–155 ms.

## 3. Ghi chú và lệch so với plan

1. **Dòng `UserPromptSubmit` của phiên thử không có cờ `force_alarm`.**
   - Hook chỉ gắn cờ này ở `PostToolBatch` (`plugin/scripts/qcd_hook.py`, nhánh `QCD_TEST_FORCE_ALARM`).
   - `qcd/p5.py real` chỉ loại các dòng có `force_alarm`. Vì vậy, nếu log thử còn trong thư mục log, 6 dòng `UserPromptSubmit` ở trên sẽ bị tính vào phiên thật ở Step 4, cùng với các chế độ warn và strict của chúng.
   - **Đã xử lý bằng thủ tục, không sửa code (code đóng băng, #29):** chuyển `log/2026-10-29.jsonl` ra khỏi thư mục log của plugin (mục 4). Thư mục log trống trước Step 4.
2. **Chế độ thử đặt h = −1, không phải h = 0.**
   - Design §4.4 (dòng "Chế độ thử") ghi h = 0. Plan (code của Task hook) và hook dùng `h = [-1.0, 0.0]`, nên báo động xảy ra cả khi W = 0 ở step 1.
   - Câu cảnh báo ở chế độ thử vì thế in `h = -1.00`. `/qcd-status` in h thật (15.664).
3. **Run 2 của phiên observe sinh ra do lỗi của phép thử, không phải của plugin.**
   - Lần gửi `/qcd-status` đầu tiên chạy từ Git Bash. Git Bash đổi `/qcd-status` thành `C:/Program Files/Git/qcd-status`, nên hook coi đó là prompt mới (run 2). Agent gọi tool `Skill`, tính là 1 step.
   - Lần gửi lại từ PowerShell cho kết quả đúng (bảng mục 2).
4. **Từ chối quyền trong phiên `-p`.**
   - Phiên `-p` chỉ cho phép trước `Write` và đúng lệnh `python hello.py`.
   - Ở observe và warn, agent gọi `Write` cùng `PowerShell` (`python D:\qcd-try\hello.py`) trong một lô. `PowerShell` bị từ chối, nên lô đầu có k = 2: hook tính cả call bị từ chối là một step.
   - Ở observe, lô sau gọi Bash `python D:/qcd-try/hello.py` cũng bị từ chối. Ở warn, lô sau gọi Bash `python hello.py`, khớp quyền, nên chạy được và in `hello`.
   - Việc từ chối không ảnh hưởng phép thử: hook chạy ở mọi lô.

## 4. Chưa kiểm ở bước này

- **Giao diện tương tác chưa được thử:**
  - lệnh slash `/plugin marketplace add`, `/plugin install`, `/plugin configure`, `/reload-plugins`;
  - cách giao diện hiển thị `systemMessage` của warn và `stopReason` của strict.

  Phiên `-p` cho thấy Claude Code nhận và xử lý đúng hai output này: có sự kiện `informational` và `terminal_reason: "hook_stopped"`. DoD 9 ghi lệnh slash; bước này dùng lệnh CLI tương ứng.
- **Cài ở scope `user`:** làm sau phép thử, cùng ngày, để bắt đầu Step 4.
  - Lệnh: `claude plugin install qcd-monitor@qcd-monitor --scope user --config mode=observe --config alpha=0.1`.
  - `claude plugin list` báo plugin bật ở cả scope `user` lẫn `local`.
  - `QCD_TEST_FORCE_ALARM` không được đặt ở biến môi trường User lẫn Machine.
  - Chưa chạy phiên kiểm nào ở scope `user`, để không thêm phiên giả vào log của Step 4. Phiên dùng thật đầu tiên sẽ tạo file log đầu tiên.

## 5. Lưu trữ

Không commit các file sau. Chúng nằm ở `D:\paper_ai_data\processed\p5-install-test\20261029\`, kèm `SHA256SUMS`.

- `plugin-log/2026-10-29.jsonl`: log của plugin, đã chuyển khỏi `~/.claude/plugins/data/qcd-monitor-qcd-monitor/log/`. sha256 `a6715d0601affc535986107545e2fdca704bd5e74c9d2bc4570e43fbb9a86d7b`.
- `stream/*.jsonl`: luồng sự kiện của 6 phiên `-p`.
  - `observe.jsonl`, `observe-status.jsonl` (lần chạy hỏng ở mục 3, ý 3), `observe-status2.jsonl`;
  - `warn.jsonl`, `strict.jsonl`, `strict-status.jsonl`;
  - `observe.err` rỗng.
