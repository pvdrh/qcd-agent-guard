# Spike P5 — kết quả

Ngày: 2026-10-26. Trạng thái: NHÁP: phần bench xong; phần phiên Claude Code chờ user (Task 2, bước 5–7).

Số đo spike chỉ dùng cho quyết định kiến trúc, không trích vào bài (CLAUDE.md §4).

## Bench độ trễ (Task 2, bước 3–4)

Máy: i5-8300H, Windows 10, Python 3.10.0, ruff 0.15.12. Lệnh:

```
python -I -X utf8 docs/2026-10-26-p5-design/spike/bench.py data/processed/codetracebench-aa213b8/p3/final-20261022-001051/m1_outer0_seed0.json C:/Users/duydz/AppData/Local/Temp/qcd-bench
```

Dạng bash dùng Git Bash (`C:/Program Files/Git/bin/bash.exe`), vì `bash` trên PATH của Python là WSL `bash.exe` (lỗi `execvpe(/bin/bash)`). Thời gian chạy bench khoảng 321 s.

```
json.load model: 48.6 ms
form | kind | model | p50 ms | p95 ms
exec | edit | json | 236.1 | 252.9
exec | edit | marshal | 299.8 | 321.4
exec | edit | compact | 197.9 | 204.9
exec | shell | json | 196.3 | 213.1
exec | shell | marshal | 259.1 | 269.8
exec | shell | compact | 158.4 | 167.3
exec | view | json | 195.5 | 209.2
exec | view | marshal | 258.3 | 282.9
exec | view | compact | 157.2 | 163.1
bash | edit | json | 287.9 | 310.0
bash | edit | marshal | 348.3 | 362.7
bash | edit | compact | 248.4 | 265.5
bash | shell | json | 245.6 | 264.4
bash | shell | marshal | 311.3 | 335.1
bash | shell | compact | 209.2 | 224.5
bash | view | json | 245.9 | 253.4
bash | view | marshal | 310.3 | 331.4
bash | view | compact | 207.0 | 227.9
```

Ghi chú: các dòng `marshal` là marshal của dict JSON thô (không phải định dạng sẽ phát hành); `compact` là định dạng của design §4.4 (tuple gọn theo cây, nạp bằng marshal, tính bằng `margin_c`). Lần chạy lại này mất khoảng 443 s; CPU không bận (khoảng 3% trước khi chạy).

Số thực tế (không phải kết luận), cho §4.7:
- Điểm 2 (exec so với shell), p95 exec / bash (ms), định dạng compact: edit 204.9 / 265.5, shell 167.3 / 224.5, view 163.1 / 227.9. p50 exec thấp hơn bash ở cả 9 cặp.
- Điểm 4 (định dạng model), p95 dạng exec (ms) json / marshal-dict / compact: edit 252.9 / 321.4 / 204.9; shell 213.1 / 269.8 / 167.3; view 209.2 / 282.9 / 163.1. `compact` thấp nhất ở mọi loại step; `marshal` của dict thô chậm hơn `json`.
- Điểm dừng 1 (p95 dạng exec, định dạng phát hành): edit 204.9 ms (> 200), shell 167.3, view 163.1; quyết định thuộc controller.

Các điểm 1, 3, 5, 6, 7 của §4.7 chưa có kết luận (cần phiên Claude Code của user).

## Phương án tối ưu (user chọn 2026-10-26: giữ đồng bộ, giữ 49 feature)

Lệnh: như trên, thêm đối số `new` ở cuối (chỉ đo các dòng này). `exec-S` = `python -I -S` (bỏ import site). `compact1` = model compact cộng bước `prelint` (gộp lint của các chuỗi mà `textops.lint_counts` sẽ chạy vào một tiến trình ruff duy nhất, rồi vá `textops.ruff_findings` đọc từ cache). Dòng `compact` đo lại cùng phiên để so sánh. Thời gian chạy khoảng 200 s.

```
json.load model: 49.9 ms
parity f1 == f2: True (49 feature)
form | kind | model | p50 ms | p95 ms
exec | edit | compact | 196.1 | 219.2
exec | edit | compact1 | 191.9 | 199.5
exec | shell | compact | 162.8 | 170.2
exec | shell | compact1 | 162.1 | 189.0
exec | view | compact | 154.8 | 166.1
exec | view | compact1 | 154.3 | 162.2
exec-S | edit | compact | 180.9 | 195.6
exec-S | edit | compact1 | 175.3 | 191.0
exec-S | shell | compact | 146.8 | 151.3
exec-S | shell | compact1 | 142.7 | 158.6
exec-S | view | compact | 139.5 | 146.5
exec-S | view | compact1 | 138.6 | 142.2
```

Kiểm tra tính đúng (không tính giờ): bước edit của bench, 49 feature tính bằng `ruff_findings` gốc và bằng `prelint` có trùng nhau: `f1 == f2` là True.
