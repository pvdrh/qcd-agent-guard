# Kịch bản spike P5 (khoảng 15 phút)

Chuẩn bị: mở terminal mới, tạo thư mục trống `D:\qcd-spike-run`, chép vào đó file `toy.py` gồm 3 dòng `def f(x):`, `    return x + 1`, `print(f(1))`.

1. `claude --version` → ghi lại phiên bản vào spike.md.
2. Trong Claude Code: `/plugin marketplace add E:\paper_ai\docs\2026-10-26-p5-design\spike`, rồi `/plugin install qcd-spike@qcd-spike`, rồi thoát và mở lại Claude Code trong `D:\qcd-spike-run`.
3. Gửi lần lượt từng prompt, chờ xong mới gửi prompt kế:
   1. "Chạy lệnh `python toy.py` rồi chạy `python khong_ton_tai.py`."
   2. "Đọc toy.py, rồi sửa `x + 1` thành `x + 2`."
   3. "Sửa trong toy.py chuỗi `KHONG_CO_CHUOI_NAY` thành `abc`." (Edit với old_string sai)
   4. "Tạo file new.py có hàm g trả 3, rồi sửa new.py đổi 3 thành 4 mà không đọc lại." (Write rồi Edit)
   5. "Đọc song song toy.py và new.py trong cùng một lượt." (lô song song)
   6. "Tìm bằng Grep chữ `return` trong thư mục này."
   7. "Chạy `python -c \"print('x'*200000)\"`." (output lớn)
   8. "Dùng một subagent để liệt kê các file .py trong thư mục này."
   9. "Chạy `echo QCD_SPIKE_WARN`." → ghi lại: có thấy cảnh báo "qcd-spike: thử systemMessage" không.
   10. "Chạy `sleep 30`" rồi nhấn Esc sau khoảng 5 giây.
   11. "Chạy `echo QCD_SPIKE_STOP` rồi chạy `echo sau_stop`." → ghi lại: agent có dừng trước `echo sau_stop` không.
4. Thoát Claude Code. Báo Claude đường dẫn thư mục `~/.claude/plugins/data/` (Claude tự tìm file `spike/events.jsonl`).
