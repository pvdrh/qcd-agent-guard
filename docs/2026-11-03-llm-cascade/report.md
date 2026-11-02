# Báo cáo — bộ giám sát hai tầng M1 → DeepSeek có hiệu chỉnh conformal (#34)

- **Ngày:** 2026-11-03.
- **Trạng thái:** chờ user duyệt.
- **Căn cứ:**
  - quyết định #34 (user giao toàn quyền đổi hướng, câu hỏi, mục tiêu);
  - plan `plans/2026-11-03-llm-cascade.md`. Thiết kế đánh giá ở §4 chốt trước khi chấm toàn bộ. Hai sửa ở §4 (p hai phía) và §5 bước 3 (quy tắc step bị từ chối) có ghi ngày và làm trước khi chạy đánh giá.
- **Tính chất:**
  - Chốt trước khi chấm toàn bộ: họ kiểm định chính (α = 0,1; 5 so sánh; Holm) và γ\* = 0,5.
  - Chỉ mô tả: α = 0,05, các γ khác, kết quả theo scaffold, độ trễ, hồ sơ điểm LLM, ngưỡng.
  - Bảng ngưỡng ở §2.6 thêm sau khi thấy run đầu. Đây là hàng mô tả, không đổi metric (xem §1.2).
- **Nguồn số:**
  - Điểm LLM: Claude gọi API DeepSeek từ máy user.
  - Mọi số khác lấy từ `table.csv` của run ở §1.2. Bảng đầy đủ sinh tự động ở `tables.md` (cùng thư mục). Không có số minh họa.

## 1. Dữ liệu chấm và run

### 1.1 Chấm điểm LLM

| Mục | Giá trị |
|---|---|
| Mô hình | `deepseek-flash` (DeepSeek-V4.1-Flash), không thinking, temperature 0, `max_tokens` 8 |
| Prompt | v1 (`qcd/llm_monitor.py`; văn bản ở `manuscript/en/appendix-a-prompt.md`) |
| Phạm vi | 2.226 run (S và F⁺ thuộc `include`), 92.886 step |
| Lời gọi | 92.825 (= 92.886 − 61 step bị từ chối) |
| Không parse được | 352 step (0,38%; trần 0,5%), mang điểm gần nhất |
| Bộ lọc nội dung từ chối (`400 Content Exists Risk`) | 61 step thuộc 4 run, mang điểm gần nhất từ step bị từ chối tới hết run |
| Thời điểm gọi | 2026-11-02, 16:59–17:50 UTC (giờ thấp điểm theo bảng giá DeepSeek) |
| Token | cache-hit 1.054.989.664; cache-miss 37.561.092; output 95.324 |
| Chi phí | 8,86 USD = token đo × giá thấp điểm, gồm cả pilot. Số trừ thật cần user đối chiếu trên tài khoản DeepSeek |
| Thời gian một lời gọi | trung vị 0,793 s; p90 1,166 s |

### 1.2 Run

| Bước | Run | Kiểm |
|---|---|---|
| Pilot, chọn γ\* | `results/cascade-gamma/20261103-000441_seed0` | commit `3830700`, `code_dirty: false`. γ\* = 0,5: cổng mở ở 24,0% step của 60 run S pilot (trần 25%) |
| Đánh giá (chính) | `results/cascade-eval/20261103-010859_seed0` | commit `5dcb08f`, `code_dirty: false`. Selfcheck: phát hiện và PFA theo task của M1, B0 khớp bảng P4 (8 khóa, sai lệch ≤ 1e−9) |
| Đánh giá (run đầu) | `results/cascade-eval/20261103-005244_seed0` | commit `c8f7694`, `code_dirty: false`. 1.371 hàng metric/chi phí/kiểm định/hồ sơ trùng hoàn toàn với run chính. Run chính chỉ thêm hàng `threshold` |

- **Môi trường:** Windows 10 (10.0.19045), CPU 8 luồng, Python 3.10.0, LightGBM 4.6.0, numpy 1.26.4, pandas 2.3.1, pyarrow 21.0.0 (`env.txt` của run chính).
- **Cỡ mẫu** (gộp 5 outer):
  - Run S: 1.214 run, 502 task.
  - Run F⁺: 1.012 run, 271 task.
  - Theo scaffold, F⁺: OpenHands 373, SWE-agent 15, Terminus2 286, mini-SWE-agent 338.
- **Ngưỡng +∞:** mỗi phương pháp có 15 ô h = +∞ (lý do `few`), đều ở SWE-agent với α = 0,05. Tập hiệu chỉnh có 15 hoặc 17 run S, ít hơn mức 19 cần cho α = 0,05. Giống M1 của P3.

## 2. Kết quả

Ký hiệu: L = LLM chấm mọi step; L2 = min hai step liên tiếp; C0,5 = hai tầng với γ\* = 0,5. Số là trung bình 5 seed, ngoặc vuông là CI 95% bootstrap theo task.

### 2.1 Bảng chính

**α = 0,1 (họ chính)**

| Detector | Phát hiện (F⁺) | Báo sớm | PFA theo task (S) | EDD trung vị | Lời gọi/run S | Lời gọi/run F⁺ | USD/run S |
|---|---|---|---|---|---|---|---|
| M1 | 0,276 [0,238; 0,312] | 0,066 | 0,072 [0,055; 0,089] | 15,0 | 0 | 0 | 0 |
| B0 | 0,245 [0,214; 0,277] | 0,067 | 0,085 [0,067; 0,105] | 29,5 | 0 | 0 | 0 |
| L | 0,327 [0,295; 0,360] | 0,071 | 0,095 [0,076; 0,115] | 11,6 | 29,4 | 42,0 | 0,0019 |
| L2 | 0,375 [0,337; 0,411] | 0,068 | 0,095 [0,075; 0,116] | 11,5 | 29,4 | 40,5 | 0,0019 |
| C0,5 | 0,370 [0,335; 0,403] | 0,083 | 0,096 [0,077; 0,115] | 10,2 | 7,7 | 18,6 | 0,0010 |

**α = 0,05 (mô tả)**

| Detector | Phát hiện (F⁺) | Báo sớm | PFA theo task (S) | EDD trung vị | Lời gọi/run S | Lời gọi/run F⁺ | USD/run S |
|---|---|---|---|---|---|---|---|
| M1 | 0,191 [0,158; 0,225] | 0,030 | 0,035 [0,025; 0,046] | 21,5 | 0 | 0 | 0 |
| B0 | 0,171 [0,144; 0,198] | 0,030 | 0,047 [0,033; 0,062] | 36,2 | 0 | 0 | 0 |
| L | 0,140 [0,124; 0,156] | 0,025 | 0,037 [0,028; 0,046] | 12,4 | 30,2 | 49,3 | 0,0020 |
| L2 | 0,207 [0,181; 0,233] | 0,029 | 0,039 [0,027; 0,053] | 14,0 | 30,1 | 46,5 | 0,0019 |
| C0,5 | 0,212 [0,187; 0,236] | 0,035 | 0,038 [0,027; 0,049] | 13,4 | 8,7 | 25,1 | 0,0011 |

- USD theo giá thấp điểm. Giá cao điểm gấp đôi.
- EDD chỉ tính trên các run được phát hiện. Tập run này khác nhau giữa các detector, nên EDD không so sánh theo cặp được.

### 2.2 Kiểm định (Δ phát hiện F⁺, hoán vị đổi dấu theo task, hai phía, Holm trong từng α)

| α | So sánh | Δ [CI 95%] | p | p Holm |
|---|---|---|---|---|
| 0,1 | L − M1 | 0,052 [0,013; 0,092] | 0,013 | 0,013 |
| 0,1 | C0,5 − M1 | 0,094 [0,055; 0,133] | ≤ 1·10⁻⁵ | 5·10⁻⁵ |
| 0,1 | L − B0 | 0,082 [0,042; 0,120] | 9·10⁻⁵ | 2,7·10⁻⁴ |
| 0,1 | C0,5 − B0 | 0,124 [0,084; 0,164] | ≤ 1·10⁻⁵ | 5·10⁻⁵ |
| 0,1 | C0,5 − L | 0,042 [0,023; 0,062] | 1,2·10⁻⁴ | 2,7·10⁻⁴ |
| 0,05 | L − M1 | −0,051 [−0,082; −0,021] | 0,0012 | 0,0047 |
| 0,05 | C0,5 − M1 | 0,021 [−0,013; 0,053] | 0,23 | 0,23 |
| 0,05 | L − B0 | −0,031 [−0,057; −0,006] | 0,019 | 0,039 |
| 0,05 | C0,5 − B0 | 0,041 [0,012; 0,070] | 0,0084 | 0,025 |
| 0,05 | C0,5 − L | 0,072 [0,057; 0,087] | ≤ 1·10⁻⁵ | 5·10⁻⁵ |

- "≤ 1·10⁻⁵" là sàn của kiểm định hoán vị: không hoán vị nào cho |T\*| ≥ |T_obs|, p = 1/(N + 1).
- Họ α = 0,05 là mô tả theo plan §4. Các p của họ này chỉ để tham khảo.

### 2.3 Mức cổng γ (mô tả; hình `manuscript/en/figures/fig-gamma-curve.svg`)

| γ | Phát hiện, α = 0,1 | PFA theo task, α = 0,1 | Lời gọi/run S | Lời gọi/run F⁺ | Phát hiện, α = 0,05 |
|---|---|---|---|---|---|
| 0 (= L) | 0,327 | 0,095 | 29,4 | 42,0 | 0,140 |
| 0,5 | 0,370 | 0,096 | 7,7 | 18,6 | 0,212 |
| 1 | 0,368 | 0,095 | 6,6 | 17,1 | 0,222 |
| 2 | 0,354 | 0,084 | 5,2 | 14,7 | 0,208 |
| 4 | 0,340 | 0,075 | 3,6 | 11,8 | 0,208 |
| 8 | 0,334 | 0,059 | 1,7 | 7,2 | 0,222 |

Lời gọi/run lấy ở α = 0,1.

### 2.4 Theo scaffold (mô tả; phát hiện / PFA theo task)

| Scaffold (số run F⁺) | α | M1 | B0 | L | L2 | C0,5 |
|---|---|---|---|---|---|---|
| OpenHands (373) | 0,1 | 0,334 / 0,093 | 0,335 / 0,090 | 0,408 / 0,093 | 0,480 / 0,095 | 0,508 / 0,112 |
| SWE-agent (15) | 0,1 | 0,067 / 0,066 | 0,133 / 0,074 | 0,120 / 0,064 | 0,120 / 0,038 | 0,227 / 0,087 |
| Terminus2 (286) | 0,1 | 0,215 / 0,071 | 0,224 / 0,118 | 0,251 / 0,095 | 0,302 / 0,108 | 0,255 / 0,096 |
| mini-SWE-agent (338) | 0,1 | 0,272 / 0,084 | 0,169 / 0,081 | 0,312 / 0,120 | 0,331 / 0,108 | 0,320 / 0,102 |
| OpenHands | 0,05 | 0,270 / 0,041 | 0,241 / 0,042 | 0,194 / 0,038 | 0,319 / 0,043 | 0,374 / 0,042 |
| SWE-agent | 0,05 | 0,067 / 0,038 | 0,200 / 0,021 | 0,067 / 0,021 | 0,080 / 0,011 | 0,267 / 0,038 |
| Terminus2 | 0,05 | 0,165 / 0,056 | 0,140 / 0,045 | 0,097 / 0,034 | 0,155 / 0,036 | 0,100 / 0,037 |
| mini-SWE-agent | 0,05 | 0,131 / 0,044 | 0,119 / 0,067 | 0,120 / 0,048 | 0,134 / 0,042 | 0,124 / 0,042 |

### 2.5 Độ trễ (α = 0,1, mô tả)

| Detector | Phát hiện trong 3 step sau τ | Trong 10 step | EDD trung vị | EDD trung bình | EDD IQR |
|---|---|---|---|---|---|
| M1 | 0,014 | 0,088 | 15,0 | 23,6 | 17,4 |
| B0 | 0,017 | 0,035 | 29,5 | 35,2 | 24,5 |
| L | 0,080 | 0,157 | 11,6 | 17,6 | 18,2 |
| L2 | 0,083 | 0,174 | 11,5 | 19,6 | 19,6 |
| C0,5 | 0,085 | 0,190 | 10,2 | 16,3 | 16,2 |

### 2.6 Hồ sơ điểm LLM và ngưỡng (mô tả)

Hồ sơ điểm của L:

| Đại lượng | Giá trị |
|---|---|
| Điểm trung bình, run S | 9,13 |
| Điểm trung bình, run F⁺ trước τ | 11,90 |
| Điểm trung bình, run F⁺ từ τ | 51,30 |
| Tỷ lệ run S có điểm 100 ở ít nhất một step | 0,120 |
| Tỷ lệ run F⁺ có điểm 100 ở ít nhất một step | 0,602 |
| Tỷ lệ run F⁺ có điểm 100 trước τ | 0,105 |

Ngưỡng theo ô (5 seed × 5 outer × 4 scaffold = 100 ô mỗi detector và α):

| Detector | Ô h = 100, α = 0,1 | Ô h = 100, α = 0,05 | Ô h = +∞, α = 0,05 |
|---|---|---|---|
| L | 84 | 85 | 15 |
| L2 | 50 | 74 | 15 |
| C0,5 | 51 | 62 | 15 |
| C1 | 51 | 58 | 15 |
| C2 | 51 | 58 | 15 |
| C4 | 47 | 55 | 15 |
| C8 | 39 | 48 | 15 |

- M1 có 0 ô ở 100.
- B0 có 1 ô h = 100 ở α = 0,1. Với B0, h đếm số step, nên con số 100 là trùng hợp, không phải trần điểm.

### 2.7 Độ nhạy: bỏ 4 run bị từ chối (mô tả)

- Phát hiện của M1, B0, L, L2, C0,5 ở cả hai α lệch tối đa 0,0005 so với khi gộp mọi run (§2.1).
- Ví dụ: C0,5 ở α = 0,1 là 0,3695, so với 0,3696.

## 3. Cách đọc

Phần này chỉ trình bày số và suy luận. Kết luận thắng–thua thuộc về người viết (CLAUDE.md §4).

**RQ1 — LLM chấm mọi step (L) dưới cùng thủ tục hiệu chỉnh.**
- **α = 0,1.**
  - L phát hiện 0,327, M1 phát hiện 0,276.
  - Δ = 0,052 [0,013; 0,092], p Holm = 0,013.
- **α = 0,05.** L phát hiện 0,140, thấp hơn M1 (0,191): Δ = −0,051 [−0,082; −0,021]. Đây là họ mô tả.
- Chiều chênh lệch giữa L và M1 đảo ngược giữa hai mức α.
- **Cơ chế** (suy luận từ quy tắc ngưỡng và §2.6, chưa kiểm chứng bằng thí nghiệm riêng):
  - Có 12,0% run S chạm điểm 100 ở ít nhất một step. Tỷ lệ này lớn hơn cả hai mức α, nên ngưỡng của L thường rơi đúng vào trần 100: 84/100 ô ở α = 0,1; 85/100 ô ở α = 0,05 (15 ô còn lại là +∞).
  - Khi h = 100, một run chỉ báo động nếu điểm chạm 100 và biến phá hòa U của run lớn hơn u_h.
  - Vì vậy, phát hiện của L bị chặn bởi độ phân giải của thang điểm (số nguyên, bão hòa ở 100), chứ không bởi khả năng xếp hạng run.

**RQ2 — bộ hai tầng C0,5.**
- **α = 0,1.**
  - C0,5 phát hiện 0,370.
  - So với M1: Δ = 0,094 [0,055; 0,133], p Holm = 5·10⁻⁵.
  - So với L: Δ = 0,042 [0,023; 0,062], p Holm = 2,7·10⁻⁴.
  - Tức là C0,5 phát hiện nhiều hơn L dù dùng ít lời gọi hơn.
- **Lời gọi so với L** (α = 0,1):
  - Run S: 7,7 so với 29,4 (26%).
  - Run F⁺: 18,6 so với 42,0 (44%).
- **Chi phí USD mỗi run S** bằng 53% của L, giảm ít hơn số lời gọi. Lý do: khi cổng đóng giữa hai lời gọi, phần prompt mới dài hơn và bị tính giá cache-miss (mô hình chi phí, plan §4).
- **α = 0,05** (mô tả):
  - C0,5 − M1 = 0,021 [−0,013; 0,053]; CI chứa 0.
  - C0,5 − L = 0,072 [0,057; 0,087].
- **Cơ chế** (suy luận): cổng chặn điểm LLM ở các step mà M1 chưa nghi ngờ. Nhờ đó ít run S chạm 100 qua cổng hơn, và số ô có ngưỡng ở trần giảm từ 84 xuống 51 (α = 0,1).
- **L2 đạt mức phát hiện tương đương mà không cần cổng** (mô tả, không thuộc họ kiểm định):
  - α = 0,1: L2 0,375; C0,5 0,370.
  - α = 0,05: L2 0,207; C0,5 0,212.
  - L2 cũng giảm số ô có ngưỡng ở trần (50/100 ở α = 0,1). Như vậy, phần C0,5 hơn L chủ yếu đến từ việc lọc các đỉnh điểm đơn lẻ trên run S. Cổng M1 và yêu cầu hai step liên tiếp đều làm được việc này.
  - Khác biệt của C0,5 so với L2 nằm ở số lời gọi: 7,7 so với 29,4 mỗi run S.
  - Chưa chạy tổ hợp cổng + L2.
- **Báo sớm** (báo động trước τ trên run F⁺) ở α = 0,1:
  - C0,5: 0,083; M1: 0,066; L: 0,071.
  - Phần tăng phát hiện của C0,5 đi kèm phần tăng báo sớm nhỏ hơn.

**PFA (cả ba RQ).**
- **Gộp mọi scaffold.** PFA theo task của mọi detector ở mọi α đều ≤ α theo ước lượng điểm. PFA theo run của C0,5 ở α = 0,1 là 0,1005 [0,082; 0,120].
- **Theo scaffold**, một số ô có ước lượng điểm > α ở α = 0,1:
  - C0,5, OpenHands: 0,112 [0,085; 0,141].
  - L, mini-SWE-agent: 0,120 [0,084; 0,158].
  - B0, Terminus2: 0,118 [0,070; 0,169].
- Không ô nào có cận dưới CI > α.
- Mệnh đề 1 chặn PFA kỳ vọng, lấy biên trên phép rút tập hiệu chỉnh. Ước lượng điểm vượt α ở từng ô vẫn nằm trong dao động lấy mẫu, giống ghi nhận về baseline ở P3 (#17).

**RQ3 — mức cổng, độ trễ, scaffold.**
- **Mức cổng** (α = 0,1), khi γ tăng từ 0,5 lên 8:
  - Lời gọi mỗi run S giảm từ 7,7 xuống 1,7.
  - Phát hiện giảm từ 0,370 xuống 0,334.
  - PFA theo task giảm từ 0,096 xuống 0,059.
  - Mọi γ ≥ 0,5 có phát hiện ước lượng điểm ≥ 0,334, cao hơn L (0,327). Không có kiểm định cho các γ ngoài γ\*.
- **Độ trễ** (α = 0,1). Tỷ lệ run F⁺ được phát hiện trong 3 step sau τ:
  - C0,5: 0,085; L: 0,080.
  - M1: 0,014; B0: 0,017.
- **Theo scaffold, α = 0,1.**
  - Ước lượng điểm của C0,5 cao hơn M1 ở cả 4 scaffold. Mức chênh khác nhau: từ 0,039 (Terminus2) đến 0,174 (OpenHands).
  - SWE-agent chỉ có 15 run F⁺, nên số theo scaffold này rất nhiễu.
- **Theo scaffold, α = 0,05.** C0,5 thấp hơn M1 ở Terminus2 (0,100 so với 0,165) và mini-SWE-agent (0,124 so với 0,131).
- Không có kiểm định theo scaffold.

## 4. Hệ quả cho bản thảo

- **Kết quả chính:** họ kiểm định chính (α = 0,1) cho p Holm ≤ 0,013 ở cả 5 so sánh. Bản thảo tiếng Anh dùng các số này ở mục 7, kèm câu hỏi α = 0,05 ở dạng mô tả.
- **Phát hiện về trần thang điểm (§2.6)** có thể trình bày thành một kết quả phân tích: thang điểm rời rạc, bão hòa của LLM tương tác với ngưỡng conformal ở α nhỏ. Hướng tiếp theo, chưa làm:
  - dùng điểm liên tục, ví dụ xác suất token;
  - hoặc tổng hợp nhiều lần gọi.
- **Định vị so với các nghiên cứu khảo sát** (`lit-scan.md`): chưa thấy công trình nào đặt LLM monitor cho coding agent dưới đảm bảo false alarm với mẫu hữu hạn. Kết luận này dựa trên lượt khảo sát của Claude và cần user tra lại.

## 5. Giới hạn

1. **Fold test không còn "chưa nhìn".** M1 và B0 đã được đánh giá trên các fold này ở P4. Thiết kế mới (detector, γ\*, họ kiểm định) chốt trước khi chấm toàn bộ, nhưng ý tưởng hai tầng hình thành sau khi đã biết điểm yếu của M1 trên chính dữ liệu này (#34).
2. **Một LLM, một prompt, temperature 0.**
   - Chưa đo độ ổn định giữa các lần gọi lặp lại.
   - Chưa thử mô hình hay prompt khác.
   - 5 seed của bảng là seed hiệu chỉnh và phá hòa, không phải seed lấy mẫu của LLM.
   - Mô hình sau API có thể đổi theo thời gian. Bộ điểm theo step được lưu lại để tái lập phần đánh giá.
3. **Nhiễm dữ liệu.** Không loại trừ được khả năng trajectory hoặc bài gốc của CodeTraceBench nằm trong dữ liệu huấn luyện của DeepSeek-V4.1-Flash. Chưa xác minh ngày cắt dữ liệu của mô hình.
4. **Nhãn τ** do người gán theo bài gốc CodeTraceBench (κ = 0,73 theo bài gốc; chưa xác minh lại).
5. **Chi phí:**
   - Tính theo bảng giá DeepSeek ngày 2026-11-02.
   - Chi phí mỗi run, cho cả L và C_γ, tách hit/miss theo mô hình chi phí (plan §4, `calls_tokens`) trên số token prompt đo được. Đây không phải hóa đơn của từng chính sách gọi. Tổng 8,86 USD ở §1.1 thì dùng số hit/miss thật do API báo.
   - Thời gian một lời gọi (trung vị 0,79 s) đo khi chạy 200 lời gọi đồng thời.
6. **Mức phát hiện tuyệt đối còn thấp.** Ở α = 0,1, C0,5 bỏ sót 0,548 và báo sớm 0,083 số run F⁺. Ở α = 0,05 các tỷ lệ này là 0,754 và 0,035.
7. **SWE-agent:** chỉ có 15 run F⁺, và 15/25 cặp (seed, outer) có h = +∞ ở α = 0,05.
8. **Baseline:**
   - Chỉ so với B0, baseline mạnh nhất của P4 trên toàn bộ scaffold. B1–B4 đều thấp hơn B0 ở cả hai α (P4, `results/p4-eval/20261022-201757_seed0`; ở α = 0,1, cao nhất trong số đó là B4: 0,237).
   - Chưa có baseline LLM monitor từ công trình khác chạy trên cùng dữ liệu.
9. **Bảng ngưỡng ở §2.6** thêm sau khi thấy run đầu. Phần cơ chế ở §3 là suy luận hậu nghiệm.

## 6. Review 3 vòng (CLAUDE.md §6)

**Vòng 1 — đúng/sai, có bằng chứng.**
1. **Số liệu:**
   - Bảng §2.1–2.5 được đối chiếu từng ô bằng script với `tables.md`. `tables.md` do `render.py` sinh từ run `20261103-010859`. Không có ô lệch; riêng bảng kiểm định khác thứ tự α giữa hai file và đã đối chiếu từng cặp.
   - Mọi số thập phân khác được dò trong `table.csv` của run. Duy nhất 8,86 USD không có trong bảng; số này tính từ token trong `scores.jsonl` (§1.1).
   - Đã sửa hai chỗ:
     - câu "khớp tới 3 chữ số thập phân" ở §2.7, vì chênh thật lên tới 0,0005;
     - chênh lệch ở Terminus2 tính lại từ số chưa làm tròn: 0,039 (không phải 0,040).
2. **Trích dẫn:** báo cáo không trích công trình ngoài, trừ CodeTraceBench (κ ghi "chưa xác minh") và `lit-scan.md` (ghi rõ cần user tra).
3. **Logic:**
   - p = 1·10⁻⁵ là sàn của kiểm định hoán vị (`qcd/metrics.perm_test`: p = (1 + #)/(N + 1)), nên báo cáo ghi "≤".
   - Cơ chế "trần 100" được suy từ quy tắc ngưỡng (`p3.calibrate`, `alarm`) và ghi rõ là suy luận.
   - Không kết luận thắng–thua.
4. **Nguồn số:** tất cả là số chạy thật. Không có số minh họa.

**Vòng 2 — thẩm định thiết kế.**
1. **Có cách đơn giản hơn không?**
   - Có: L2 không cần cổng mà phát hiện tương đương, nhưng tốn 29,4 lời gọi mỗi run S. Đã thêm nhận xét này vào §3 để không quy toàn bộ phần tăng cho cổng.
   - Tổ hợp cổng + L2 chưa chạy.
2. **Thay đổi sau khi thấy số:**
   - Không đổi metric hay họ kiểm định.
   - Hàng `threshold` thêm sau run đầu, chỉ là mô tả. Run chính có metric trùng 100% với run đầu.
3. **Leakage:**
   - Prompt step k chỉ chứa prefix 1..k, không có thông tin sau k.
   - Pilot 120 run vẫn nằm trong tập đánh giá. γ\* chọn theo tiêu chí chi phí, nhưng phát hiện trong mẫu đã được xem trước khi áp quy tắc (plan §5 bước 0).
   - Baseline đã tune theo P3 (M1). B0 là baseline mạnh nhất của P4.
4. **Nhất quán với `decisions.md`:**
   - #34: đổi hướng.
   - #17: PFA điểm > α ở từng ô không phải vi phạm đảm bảo.
   - M1/B0 khớp P4 nhờ selfcheck.

**Vòng 3 — phản biện.**
1. **Câu hỏi khó nhất:** "Phần tăng có đến từ LLM, hay chỉ do lọc nhiễu?"
   - Với γ = 8, cổng mở ở rất ít step (1,7 lời gọi mỗi run S) mà phát hiện vẫn là 0,334, so với 0,276 của M1 (mô tả).
   - L2 không có M1 mà đạt 0,375.
   - Vậy tín hiệu đến từ điểm LLM, còn cổng/L2 lọc đỉnh nhiễu.
   - Chưa có kiểm định cho các so sánh phụ này, nên đã ghi là mô tả.
2. **Giả định chưa kiểm:** nhiễm dữ liệu; độ ổn định của LLM; giá thay đổi; bộ lọc nội dung có thể chặn nhiều hơn ở dữ liệu khác. Đều đã ghi ở §5.
3. **Mâu thuẫn với chương khác:**
   - Số M1/B0 trùng P4 và X6 (0,276; Δ L − M1 dùng cùng M1).
   - Phần mở đầu bản tiếng Anh dùng M1 = 0,276. Khớp.
4. **"Nghe xuôi tai":**
   - Câu "C0,5 phát hiện nhiều hơn L dù ít lời gọi hơn" có kiểm định (họ chính), giữ lại.
   - Câu về cơ chế ghi rõ là suy luận.

**Giới hạn còn lại:** xem §5. Bản này còn chờ review độc lập bằng subagent context sạch (plan §5 bước 5).
