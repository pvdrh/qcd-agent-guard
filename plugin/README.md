# qcd-monitor

Plugin Claude Code giám sát online run của coding agent bằng CUSUM trên 49 feature (mô hình gọn M1). Không gọi LLM, không gửi dữ liệu ra khỏi máy.

## Yêu cầu

- Python >= 3.10 trên PATH, là bản thật, không phải lệnh giả của Microsoft Store.
- ruff 0.15.12. Không có ruff thì 5 feature lint để trống và không có đảm bảo PFA.
- Claude Code >= 2.1.283 (bản đã kiểm ở spike.md; `options` của userConfig cần >= 2.1.271).
- Hook chạy `python -I -S`: chỉ dùng thư viện chuẩn và gói `qcd` đi kèm, không cần site-packages.

## Cài

```
/plugin marketplace add <repo>
/plugin install qcd-monitor@qcd-monitor
```

Khi cài, chọn `mode` và `alpha`.

## Chế độ

- `observe` (mặc định): chỉ ghi log, không in gì.
- `warn`: khi báo động, hiện cảnh báo (`systemMessage`) và thêm vào ngữ cảnh; chỉ báo một lần mỗi run.
- `strict`: khi báo động, dừng agent (`continue: false`); chỉ báo một lần mỗi run.

`UserPromptSubmit` mở run mới. Gõ `/qcd-status` để xem số step, W so với ngưỡng h và trạng thái báo động của run hiện tại (lệnh này không mở run mới).

## Dữ liệu cục bộ

State và log nằm ở `${CLAUDE_PLUGIN_DATA}`:

- `state/<hash của session_id>.json`: trạng thái của tracker và CUSUM (số liệu thống kê, không phải văn bản).
- `log/<ngày>.jsonl`: mỗi lô tool một dòng gồm thời điểm, sự kiện, session_id, run, số step, dãy W, trạng thái báo động, chế độ, alpha, sha model, thời gian từng phần và lỗi (nếu có).

Log không ghi nội dung code, lệnh hay prompt.

## Giới hạn

Ngưỡng hiệu chỉnh trên "Claude Code + GLM-4.7 + task TB2", nên không có đảm bảo PFA cho phiên thật. Báo động không có nghĩa là phát hiện lỗi. Số liệu ở báo cáo P5.

## Nguồn dữ liệu train và điều khoản

Sẽ được hoàn thành sau khi kiểm tra điều khoản (Task 15).
