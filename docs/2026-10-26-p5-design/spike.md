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
json.load model: 48.2 ms
form | kind | model | p50 ms | p95 ms
exec | edit | json | 234.5 | 307.4
exec | edit | marshal | 296.2 | 325.2
exec | shell | json | 191.3 | 210.1
exec | shell | marshal | 254.8 | 276.8
exec | view | json | 190.7 | 196.4
exec | view | marshal | 253.6 | 276.1
bash | edit | json | 282.2 | 295.8
bash | edit | marshal | 343.7 | 371.4
bash | shell | json | 243.0 | 252.2
bash | shell | marshal | 305.3 | 326.6
bash | view | json | 244.1 | 280.6
bash | view | marshal | 306.2 | 328.4
```

Số thực tế (không phải kết luận), cho §4.7:
- Điểm 2 (exec so với shell), p95 exec / bash (ms): edit json 307.4 / 295.8, edit marshal 325.2 / 371.4, shell json 210.1 / 252.2, shell marshal 276.8 / 326.6, view json 196.4 / 280.6, view marshal 276.1 / 328.4. p50 exec thấp hơn bash ở cả 6 cặp (chênh khoảng 48–62 ms).
- Điểm 4 (json so với marshal): trong bench này `marshal` chậm hơn `json` khoảng 60 ms ở p50 ở mọi ô, ngược chiều giả định của design.
- Điểm dừng 1 (p95 dạng exec, marshal, > 200 ms): các số trên đều > 200 ms; quyết định thuộc controller.

Các điểm 1, 3, 5, 6, 7 của §4.7 chưa có kết luận (cần phiên Claude Code của user).
