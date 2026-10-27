# Review độc lập trang báo cáo dữ liệu (2026-10-27)

- **Phạm vi:** toàn trang `bao-cao-du-lieu.html`, mục 0–5, gồm 15 khung "Đọc bảng" và "Tóm tắt bằng lời" (`scripts/doc-bang.md`), bản ở commit `71b417b`.
- **Cách làm:** theo CLAUDE.md §6. Bốn subagent context sạch, chỉ đọc, mỗi agent một vòng:
  - vòng 1a: kiểm số mục 0–3;
  - vòng 1b: kiểm số mục 4–5;
  - vòng 2: thẩm định thiết kế;
  - vòng 3: phản biện.

  Bốn agent chạy song song, không gộp. Phiên chính đối chiếu lại từng phát hiện với nguồn trước khi sửa. Sau khi sửa, một agent thứ năm soát riêng phần đã sửa.
- **Kiểm máy:**
  - `make_report.py` kiểm rằng mọi số thập phân trong `doc-bang.md` có mặt trong nguồn đã duyệt;
  - kiểm không còn placeholder;
  - kiểm cú pháp JS bằng `node --check`;
  - chụp màn hình bằng Chrome headless ở 1280 px và 485 px; không có cuộn ngang.

## Vòng 1: đúng/sai

- **Mục 0–3:** số viết tay khớp nguồn. Đã đối chiếu:
  - bảng lọc, bảng backbone, KPI;
  - quy tắc fold;
  - lưới chia fold, so với `qcd/detect.py` và `qcd/p4.py`;
  - inner CV, RQ3, X5, E2.
- **Sai đã sửa:**
  - Câu "mỗi feature chỉ nhìn tối đa 20 step" trái chương 05 dòng 33–38: khoảng cách chặn ở 50 và có cờ tính từ đầu run. Đã viết lại theo chương 05, thêm câu về thông tin thời gian (mục 9.2).
  - Năm fold không bằng nhau.
  - Dòng "Tất cả" là số task khác nhau khi đếm task.
  - Định nghĩa tập test bỏ sót E10 (ngưỡng oracle trên chính fold test).
  - "25 mô hình" sửa thành 25 lần fit.
  - Định nghĩa seed.
  - X1–X4 tính bằng model của E1 ở run E3.
  - Một số câu chữ nhỏ.
- **Mục 4–5:** mọi số thập phân khớp đúng hàng, cột, α và tập con. Lỗi nằm ở cách đọc, đã sửa:
  - đọc PFA gộp như đã đối chiếu với α;
  - "nên đặt cạnh nhau được";
  - so trung vị độ trễ trên hai tập run khác nhau; đã chỉ sang EDD ghép cặp;
  - phạm vi của danh sách "thuận chiều";
  - thiếu α ở tóm tắt;
  - điều kiện "hai trong năm outer fold" của A4;
  - p50 và p95 của độ trễ tính toán;
  - lời dè dặt của X2 và M1-out;
  - seed 0 dùng ngưỡng theo lượt;
  - invocation gồm `UserPromptSubmit`;
  - 45 task; 6 trial không có transcript; quy tắc 89 tên task.

## Vòng 2: thiết kế

- **Đã sửa:**
  - Tóm tắt mục 4 thiếu X3/X5. Đã thêm theo 00-tom-tat dòng 13 và chương 09.
  - Mục 5 thiếu Bảng 5, 6, 7 và 14, trong khi amendment 5 G5.7 yêu cầu đọc kèm (b), (c). Đã nhúng cả bốn bảng, kèm khung đọc.
  - Thiếu lý do đóng gói (#0, report mục 6.3).
  - Thiếu điều kiện của B3, B4.
  - Phát biểu đảm bảo PFA thiếu "biên, theo scaffold, exchangeable".
  - Thiếu endpoint chính.
  - Thiếu các định nghĩa: a = T tính là phát hiện; F⁰ bị loại; 35% run S có step `incorrect`.
  - Thuật ngữ: "kênh"/"nhóm", "báo nhầm" → "báo động giả", "lần xoay" → "outer fold", "độ trễ tính toán", "adapter".
  - Kết quả điểm dừng (i).
  - Đường dẫn báo cáo P4; footer có thêm nguồn của mục 5.
- **Không sửa, để người viết quyết:**
  - thu gọn mục 3 (đưa 3.3, 3.5 vào phần thu gọn);
  - thêm hình dòng thời gian của một run;
  - sinh các bảng viết tay từ data card;
  - mở rộng phép kiểm của `make_report.py` sang số nguyên và số trong template. Hiện chỉ ghi rõ phạm vi kiểm ở đầu `doc-bang.md`.
- **Đối chiếu quyết định:** không câu nào trái #0–#30.

## Vòng 3: phản biện

- **Đã sửa:**
  - "Plugin chạy được trên phiên Claude Code" → "khi phát lại transcript", vì phiên thật chưa có.
  - Đổi PFA theo trọng số task thành "x trên 100 run" là đọc sai; đã bỏ.
  - Thiếu vế "và với B0" ở câu về mini-SWE-agent.
  - "6 trong 16 ô" ghi nhầm cho α = 0,1; số đúng là 3 trong 8 (chương 08).
  - Câu "40% run F⁺": reviewer cho rằng câu so sai mẫu số. Trang giữ câu giới hạn đã duyệt (design §9, report mục 6.1) và đặt thêm số train của mỗi model ở mục 4 (579–636 run F⁺) bên cạnh để so.
  - Thêm 44 trial F hết giờ.
  - Thêm giới hạn RQ3(a) cho phiên thật.
  - Định nghĩa hai loại PFA ở mục 0; công thức W bằng lời.
- **Câu hỏi khó nhất reviewer nêu:**
  1. M1 phát hiện thay đổi tại τ, hay chỉ học độ dài hoặc kết cục run?
  2. Người dùng plugin chịu PFA bao nhiêu?
  3. Vì sao đóng gói M1 khi RQ4 không phân biệt được với B0?

  Trang nay nêu đúng câu trả lời của bản thảo và báo cáo P5: X3/X5 chưa tách được; PFA của ngưỡng đóng gói không ước lượng được; lý do đóng gói là #0.
- **Không đưa lên trang** (không có trong nguồn đã duyệt):
  - Giả thuyết "ưu thế ở mini-SWE-agent là hiện vật của bộ lọc 197 run". Chưa xác minh; người viết cân nhắc đưa vào bản thảo mục 9.3.
  - Con số "mất 44% run F⁺ của task TB" do reviewer tự suy.
- **Giới hạn còn lại cho người mới:**
  - "hiệu chỉnh" mang ba nghĩa;
  - tên dễ lẫn: SWE/SWE-agent, TB/TB2/Terminus2;
  - mã nội bộ (E1, D13, G1.x) và các ký hiệu u_h, h chưa giải nghĩa.
## Soát lại phần sửa

Agent thứ năm soát mọi câu mới thêm hoặc mới sửa. Kết quả: 3 lỗi vừa và 6 lỗi nhẹ, đã sửa hết.
- **Số 35% của P0:** đo sau bộ lọc Phần A, trước amendment 1. Câu trên trang từng ghi "trước bộ lọc".
- **Câu "9/56 ô":** dễ bị đọc là các ô của M1 ở α = 0,1. Đã ghi rõ là mọi phương pháp ở hai mức α, trong đó có một ô của M1.
- **Câu "40%":** khi thay câu này, trang đã làm nhẹ một giới hạn đã duyệt. Đã khôi phục câu nguồn.
- **Diễn giải mới về cờ:** câu này không có trong nguồn, đã bỏ.
- **Lỗi nhẹ khác:**
  - vai trò của δ trong W;
  - đơn vị exchangeable là run, không phải task;
  - số task "có thể nhỏ hơn" tổng các nhóm;
  - footer;
  - mô tả phạm vi kiểm ở đầu `doc-bang.md`.

Mọi câu mới còn lại đã được đối chiếu đúng nguồn.

- **Việc liên quan còn treo:** glossary chưa có trial, lô, hook, MDE; mục "độ trễ tính toán" của glossary chưa tính trường hợp đo trọn tiến trình hook.
