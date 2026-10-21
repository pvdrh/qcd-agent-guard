# Validate B4 (FSM cycle-rate) trên nebius/SWE-agent-trajectories

Ngày chạy: 2026-10-21. Thuộc Task 9 của `plans/2026-10-21-p2-implementation.md` (A14, `design.md` §4.4).

## 1. Mục đích và giới hạn

- B4 là baseline **cài lại**, vì bài gốc không công bố code (Cho et al., arXiv 2608.23670; xem `docs/2026-10-21-p2-design/research-notes.md` §2). Theo CLAUDE.md §3, baseline cài lại phải được đối chiếu với kết quả đã công bố.
- Bài gốc thiếu 3 thứ để cài lại đúng: bảng ánh xạ 175 lệnh vào 7 nhóm, công thức cycle rate, và seed của mẫu 2.000 trace.
  - Vì vậy validate này **không có tiêu chí đạt/không đạt** (`design.md` §4.4).
  - Mức tương đồng không phải bằng chứng cài đúng; mức lệch cũng không chứng minh cài sai.
- Mọi số "bài gốc" dưới đây là **theo Cho et al.** (Table 40, 41, 25), chép từ `research-notes.md` §2. Citation này user cần tự tra trước khi đưa vào bản nộp (CLAUDE.md §1).

## 2. Dữ liệu và thủ tục

- **Dữ liệu:** `nebius/SWE-agent-trajectories`, revision `68195a1450865274106246d0d0296a1d6807b88e`, 12 shard parquet, tổng 80.036 dòng.
  - 80.036 khớp con số "80,036 available" của bài gốc.
  - sha256 của 12 shard ghi trong `params.json` và trùng sha256 LFS do Hugging Face công bố.
  - Dữ liệu đặt ở `D:\paper_ai_data\nebius-swe-agent\68195a1\`, không commit.
- **Chuỗi ký hiệu:**
  - Mỗi tin nhắn `ai` là một step.
  - Action là khối ``` cuối cùng của tin nhắn, giống ThoughtActionParser của SWE-agent.
  - Action được đưa qua adapter SWE-agent của P1 (`qcd.adapters.sweagent`), rồi tới `b4_symbol`.
  - Kiểm trên 300 dòng của shard 3: mọi tin nhắn `ai` đều có khối lệnh. Phân bố ký hiệu: edit 2.725, navigate 2.230, search 1.526, execute 1.415, submit 174.
- **Nhãn:** thất bại ⇔ `target = False`. Tỷ lệ thất bại của 5 mẫu là 0,8145–0,841; bài gốc là 84,3%.
- **Mẫu:**
  - Mỗi seed 0–4: `random.Random(seed).sample` 2.000 dòng trên toàn bộ 80.036 dòng.
  - 1.600 dòng đầu là train, 400 dòng sau là test.
  - w = ⌈0,1 × độ dài trung bình của trace train⌉ = 3 ở cả 5 seed. Trung vị số step mỗi run là 17.
- **Báo động:** run được tính là báo động nếu có step k ≥ w vượt ngưỡng (bất đẳng thức chặt).
  - V1: chỉ cycle rate, cycle_k = 1 − u_k/k.
  - V2: monitor `b4_stats` với θ = 0,778 và u_min ∈ {2..6}.
- **Run:** `results/p2-fsm-validation/20261021-141514_seed0/`, code `f6b57bf` (sau code review của Task 12), `code_dirty = false`.
  - Run trước `20261021-105133_seed0` (code `c890d4d`) cho cùng kết luận. Bộ trích thao tác sửa file đổi ở code review, nên ký hiệu `edit` đổi ở một số step. Mức chênh trong từng ô (seed, split, biến thể) tối đa là 0,05 điểm % precision và 0,31 điểm % recall.

## 3. Kết quả

Các bảng báo trung bình ± độ lệch chuẩn qua 5 seed. ΔP và ΔR tính bằng điểm %, theo công thức (của mình − bài gốc). `flag_all` là báo động mọi run; theo bài gốc, F1 của nó là 0,914 ở tỷ lệ thất bại 84,3%.

**Phần test (400 run mỗi seed)**

| Biến thể | Ngưỡng / u_min | Precision | Recall | F1 | P bài gốc | R bài gốc | ΔP | ΔR |
|---|---|---|---|---|---|---|---|---|
| V1 | > 0,750 | 0,911 ± 0,023 | 0,624 ± 0,021 | 0,741 ± 0,019 | 0,864 | 0,852 | +4,7 | −22,8 |
| V1 | > 0,842 | 0,950 ± 0,019 | 0,442 ± 0,025 | 0,603 ± 0,026 | 0,905 | 0,653 | +4,5 | −21,1 |
| V1 | > 0,885 | 0,959 ± 0,020 | 0,316 ± 0,030 | 0,474 ± 0,035 | 0,956 | 0,451 | +0,3 | −13,5 |
| V1 | > 0,917 | 0,971 ± 0,017 | 0,174 ± 0,033 | 0,294 ± 0,049 | 0,956 | 0,389 | +1,5 | −21,5 |
| V1 | > 0,957 | 0,991 ± 0,019 | 0,054 ± 0,014 | 0,102 ± 0,025 | 1,000 | 0,113 | −0,9 | −5,9 |
| V2 | 2 | 0,911 ± 0,024 | 0,615 ± 0,026 | 0,734 ± 0,024 | 0,859 | 0,955 | +5,2 | −34,0 |
| V2 | 3 | 0,911 ± 0,023 | 0,593 ± 0,026 | 0,718 ± 0,025 | 0,859 | 0,955 | +5,2 | −36,2 |
| V2 | 4 | 0,910 ± 0,029 | 0,556 ± 0,033 | 0,690 ± 0,033 | 0,859 | 0,955 | +5,1 | −39,9 |
| V2 | 5 | 0,909 ± 0,033 | 0,413 ± 0,026 | 0,567 ± 0,030 | 0,859 | 0,955 | +5,0 | −54,2 |
| V2 | 6 | 0,926 ± 0,024 | 0,372 ± 0,019 | 0,530 ± 0,023 | 0,859 | 0,955 | +6,7 | −58,3 |
| flag_all | — | 0,820 ± 0,022 | 1,000 ± 0,000 | 0,901 ± 0,013 | — | — | — | — |

**Cả 2.000 dòng** (độ dao động giữa các seed nhỏ hơn phần test, vì cỡ mẫu lớn hơn 5 lần)

| Biến thể | Ngưỡng / u_min | Precision | Recall | F1 | P bài gốc | R bài gốc | ΔP | ΔR |
|---|---|---|---|---|---|---|---|---|
| V1 | > 0,750 | 0,915 ± 0,010 | 0,622 ± 0,006 | 0,740 ± 0,007 | 0,864 | 0,852 | +5,1 | −23,0 |
| V1 | > 0,842 | 0,951 ± 0,010 | 0,443 ± 0,009 | 0,605 ± 0,009 | 0,905 | 0,653 | +4,6 | −21,0 |
| V1 | > 0,885 | 0,963 ± 0,007 | 0,314 ± 0,016 | 0,473 ± 0,019 | 0,956 | 0,451 | +0,7 | −13,7 |
| V1 | > 0,917 | 0,970 ± 0,004 | 0,169 ± 0,005 | 0,288 ± 0,007 | 0,956 | 0,389 | +1,4 | −22,0 |
| V1 | > 0,957 | 0,986 ± 0,009 | 0,058 ± 0,006 | 0,110 ± 0,010 | 1,000 | 0,113 | −1,4 | −5,5 |
| V2 | 2 | 0,917 ± 0,010 | 0,623 ± 0,011 | 0,742 ± 0,010 | 0,859 | 0,955 | +5,8 | −33,2 |
| V2 | 3 | 0,917 ± 0,009 | 0,596 ± 0,010 | 0,723 ± 0,010 | 0,859 | 0,955 | +5,8 | −35,9 |
| V2 | 4 | 0,916 ± 0,010 | 0,559 ± 0,011 | 0,694 ± 0,011 | 0,859 | 0,955 | +5,7 | −39,6 |
| V2 | 5 | 0,918 ± 0,013 | 0,430 ± 0,007 | 0,586 ± 0,008 | 0,859 | 0,955 | +5,9 | −52,5 |
| V2 | 6 | 0,933 ± 0,010 | 0,389 ± 0,011 | 0,549 ± 0,012 | 0,859 | 0,955 | +7,4 | −56,6 |
| flag_all | — | 0,829 ± 0,011 | 1,000 ± 0,000 | 0,906 ± 0,006 | — | — | — | — |

## 4. Nhận xét (mô tả, không kết luận cài đúng hay sai)

- **V1:** ở cùng một ngưỡng, recall của mình thấp hơn bài gốc ở cả 5 ngưỡng (−5,9 đến −22,8 điểm %). Precision cao hơn ở 4 ngưỡng (+0,3 đến +4,7 điểm %) và thấp hơn 0,9 điểm % ở > 0,957.
- **V1, so ở cùng mức recall:** precision của hai bên gần nhau, nhưng điểm của mình nằm ở ngưỡng thấp hơn bài gốc một nấc. Ví dụ:
  - mình ở > 0,750 có (P, R) = (0,911; 0,624), bài gốc ở > 0,842 có (0,905; 0,653);
  - mình ở > 0,842 có (0,950; 0,442), bài gốc ở > 0,885 có (0,956; 0,451).

  Điều này phù hợp với giả thuyết công thức cycle rate của bài gốc cho giá trị cao hơn công thức 1 − u_k/k của mình. Đây chỉ là giả thuyết, dựa trên 2 cặp điểm, và chưa kiểm chứng được vì bài gốc không cho công thức.
- **V2:**
  - Monitor của bài gốc gần với báo động mọi run: precision 0,859 chỉ cao hơn tỷ lệ thất bại 0,843 khoảng 1,6 điểm %, recall 0,955.
  - Monitor của mình thận trọng hơn nhiều: recall cao nhất 0,615 (u_min = 2), precision khoảng 0,91.
  - Trong 300 dòng đã kiểm (shard 3) không có ký hiệu `assistant`, nên u_k ≤ 5 ở mọi step. Hệ quả:
    - với u_min = 6, cổng cycle không bao giờ mở và V2 chỉ còn luật L_k ≥ 5 (recall 0,372). Trên 300 dòng này, V2 với u_min = 6 trùng hoàn toàn với luật L_k ≥ 5;
    - với u_min = 5, cổng chỉ mở từ step `submit` đầu tiên. Trong 300 dòng, `submit` nằm ở step cuối ở mọi run trừ 1.
- **Dữ liệu khớp bài gốc ở 2 điểm kiểm được:** tổng số dòng (80.036) và tỷ lệ thất bại (trung bình 0,829 trên 2.000 dòng, so với 0,843).

## 5. Điều kiện báo user

- **Điều kiện đã đặt** (`design.md` §4.4, Task 9 bước 6): recall lệch > 20 điểm % ở **cả 4** ngưỡng của Table 41.
- **Kết quả (phần test):** −22,8 / −21,1 / −21,5 / −5,9 điểm %. Ba trên bốn ngưỡng vượt 20 điểm %, nên điều kiện không thỏa **theo đúng chữ**.
- **Khiếm khuyết của điều kiện:**
  - Ở ngưỡng > 0,957, recall của bài gốc chỉ là 0,113, nên recall không thể lệch **xuống** quá 11,3 điểm %.
  - Vậy điều kiện chỉ có thể kích hoạt khi recall lệch lên. Nó không bắt được trường hợp lệch xuống như ở đây.
  - Tính theo tỷ lệ, recall của mình bằng 45–73% recall của bài gốc ở cả 4 ngưỡng.
- **Cách xử lý:**
  - Không coi đây là "validate đạt".
  - Kết quả được đưa vào danh sách thay đổi của Phần B (Task 13). User quyết có dùng B4 như đã thiết kế hay không ở bước duyệt Phần B, trước khi B4 được chạy trên CodeTraceBench.
  - Giữa hai bước này B4 không được dùng ở đâu.
