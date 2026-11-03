# Báo cáo — bộ giám sát hai tầng M1 → DeepSeek có hiệu chỉnh conformal (#34)

- **Ngày:** 2026-11-03.
- **Trạng thái:** user duyệt 2026-11-03 (#36).
- **Căn cứ:**
  - quyết định #34 (user giao toàn quyền đổi hướng, câu hỏi, mục tiêu);
  - plan `plans/2026-11-03-llm-cascade.md`.
  - Thiết kế đánh giá ở §4 của plan được commit lúc 00:04:37 ngày 2026-11-03 (commit `3830700`). Lúc đó lượt chấm toàn bộ vừa bắt đầu (00:04:07), và chưa có kết quả nào của lượt này. Lượt chấm xong lúc 00:50, run đánh giá đầu chạy lúc 00:51.
  - Hai sửa có ghi ngày, đều làm trước khi chạy đánh giá: §4 (p hai phía) và §5 bước 3 (quy tắc step bị từ chối).
- **Tính chất:**
  - Chốt trước khi có kết quả chấm toàn bộ: họ kiểm định chính (α = 0,1; 5 so sánh; Holm) và γ\* = 0,5.
  - Chỉ mô tả: α = 0,05, các γ khác, kết quả theo scaffold, độ trễ, hồ sơ điểm LLM, ngưỡng.
  - Hậu nghiệm, chỉ mô tả, không đổi metric hay họ kiểm định:
    - bảng ngưỡng ở §2.6, thêm sau run đầu;
    - các phân tích ở §2.8, thêm sau hai lượt review độc lập.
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
| Thời gian một lời gọi | trung vị 0,793 s; p90 1,166 s. Đo quanh cả hàm gọi, gồm cả thời gian chờ thử lại khi gặp 429 |
| Cắt trường dài | task 4.000 ký tự; thought 600; action 800; observation 1.500. Giữ 2/3 đầu và 1/3 cuối |

### 1.2 Run

| Bước | Run | Kiểm |
|---|---|---|
| Pilot, chọn γ\* | `results/cascade-gamma/20261103-000441_seed0` | commit `3830700`, `code_dirty: false`. γ\* = 0,5: cổng mở ở 24,0% step của 60 run S pilot (trần 25%) |
| Đánh giá (chính) | `results/cascade-eval/20261103-013308_seed0` | commit `7f8e54d`, `code_dirty: false`. Selfcheck: phát hiện và PFA theo task của M1, B0, M1k khớp bảng P4 (12 khóa, sai lệch ≤ 1e−9) |
| Đánh giá (run thứ hai) | `results/cascade-eval/20261103-010859_seed0` | commit `5dcb08f`. 1.471 hàng trùng hoàn toàn với run chính. Run chính thêm M1k, các đối chứng và các section ở §2.8 |
| Đánh giá (run đầu) | `results/cascade-eval/20261103-005244_seed0` | commit `c8f7694`. 1.371 hàng trùng hoàn toàn. Run thứ hai thêm hàng `threshold` |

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

### 2.8 Phân tích thêm sau review độc lập (hậu nghiệm, chỉ mô tả)

Phần này lấy từ run chính `20261103-013308` và được thêm sau khi hai reviewer context sạch nêu các câu hỏi bên dưới. Không phần nào được kiểm định.

**(a) Đối chứng cổng và M1k.** Các detector so sánh:
- Grand: cổng ngẫu nhiên, mở mỗi step với xác suất 0,24, bằng tỷ lệ mở của pilot ở γ\*. Tất định theo (seed, run, step).
- Gper4: cổng mở ở mỗi step thứ 4.
- C0,5L2: cổng M1 kết hợp L2, lấy min của điểm hai step mở liên tiếp.
- C2: γ = 2, xem (d).
- M1k: biến thể 8 của P4, tức M1 thêm chỉ số bước k, không dùng LLM.

| Detector | Phát hiện α = 0,1 | PFA task α = 0,1 | Phát hiện α = 0,05 | PFA task α = 0,05 | Lời gọi/run S (α = 0,1) | Lời gọi/run F⁺ (α = 0,1) |
|---|---|---|---|---|---|---|
| M1 | 0,276 [0,238; 0,312] | 0,072 | 0,191 [0,158; 0,225] | 0,035 | 0 | 0 |
| M1k | 0,329 [0,293; 0,366] | 0,070 | 0,220 [0,188; 0,253] | 0,027 | 0 | 0 |
| L | 0,327 [0,295; 0,360] | 0,095 | 0,140 [0,124; 0,156] | 0,037 | 29,4 | 42,0 |
| Grand | 0,337 [0,306; 0,367] | 0,094 | 0,194 [0,172; 0,217] | 0,039 | 7,0 | 9,8 |
| Gper4 | 0,344 [0,309; 0,378] | 0,090 | 0,181 [0,159; 0,204] | 0,038 | 7,0 | 9,9 |
| C2 | 0,354 [0,320; 0,388] | 0,084 | 0,208 [0,182; 0,236] | 0,038 | 5,2 | 14,7 |
| C0,5 | 0,370 [0,335; 0,403] | 0,096 | 0,212 [0,187; 0,236] | 0,038 | 7,7 | 18,6 |
| L2 | 0,375 [0,337; 0,411] | 0,095 | 0,207 [0,181; 0,233] | 0,039 | 29,4 | 40,5 |
| C0,5L2 | 0,376 [0,340; 0,412] | 0,100 | 0,243 [0,215; 0,271] | 0,039 | 7,7 | 17,9 |

Phát hiện theo scaffold ở α = 0,1:

| Scaffold | L | Grand | C0,5 | M1k |
|---|---|---|---|---|
| OpenHands | 0,408 | 0,411 | 0,508 | 0,412 |
| SWE-agent | 0,120 | 0,173 | 0,227 | 0,200 |
| Terminus2 | 0,251 | 0,267 | 0,255 | 0,238 |
| mini-SWE-agent | 0,312 | 0,321 | 0,320 | 0,321 |

**(b) Phát hiện ở PFA khớp (oracle, P4-D19).**
- Cách đặt ngưỡng: ngưỡng nhỏ nhất trên run S của chính fold test sao cho PFA theo task ≤ β, đặt riêng cho từng scaffold, seed và outer.
- Đây không phải detector triển khai được. Bảng này chỉ để so khi mọi detector có cùng mức báo động giả.
- Không có CI, vì ngưỡng phải đặt lại ở mỗi lần rút.

| Detector | β = 0,1: phát hiện / PFA | β = 0,05: phát hiện / PFA |
|---|---|---|
| M1 | 0,323 / 0,075 | 0,212 / 0,029 |
| M1k | 0,381 / 0,074 | 0,255 / 0,028 |
| B0 | 0,275 / 0,082 | 0,202 / 0,038 |
| L | 0,397 / 0,084 | 0,220 / 0,036 |
| L2 | 0,430 / 0,084 | 0,306 / 0,036 |
| Grand | 0,406 / 0,086 | 0,262 / 0,037 |
| C0,5 | 0,412 / 0,080 | 0,300 / 0,034 |
| C0,5L2 | 0,403 / 0,079 | 0,309 / 0,034 |

**(c) Tỷ lệ run S có max s_k chạm 100.** Lấy thống kê của split mà run là test, trung bình 5 seed:

| Detector | Tỷ lệ |
|---|---|
| L | 0,120 |
| C0,5 | 0,083 |
| Gper4 | 0,074 |
| Grand | 0,070 |
| L2 | 0,067 |
| C0,5L2 | 0,051 |
| C8 | 0,042 |

Số ô có ngưỡng ở 100 (α = 0,1 / 0,05):
- Grand: 53 / 73.
- Gper4: 58 / 74.
- C0,5L2: 39 / 49.

**(d) Quy tắc γ\* áp lại theo split.**
- Cách làm: với mỗi split k, áp quy tắc của plan §4 (γ nhỏ nhất có cổng mở ở ≤ 25% step, gộp step) cho run S thuộc 3 fold không phải test hay hiệu chỉnh của k. W của mỗi run lấy từ split mà run đó là test. Pilot không được dùng.
- Kết quả: cả 5 split cho γ = 2, với tỷ lệ mở 0,210–0,234. Không split nào cho 0,5.
- C2 đạt 0,354 ở α = 0,1 và 0,208 ở α = 0,05 (bảng (a)).
- Chú thích phương pháp: plan §4 ghi "trung bình qua outer, seed", còn `pick_gamma` gộp step. Trên pilot, cách gộp step cho 0,240 và cách lấy trung bình cho 0,225. Cả hai cách đều cho γ\* = 0,5.

**(e) Mô hình chi phí so với số đo**, cho L chấm mọi step:
- Mô hình `calls_tokens`: hit 1.062,6 triệu, miss 26,5 triệu token, 7,21 USD.
- API báo: hit 1.055,0 triệu, miss 37,6 triệu token, 8,86 USD.
- Vậy mô hình **thấp hơn** chi phí đo khoảng 19%. Nó không phải cận trên như plan §4 ghi.

**(f) Tỷ lệ step của run F⁺ nằm sau một báo động đúng.**
- Định nghĩa: (T − a)/T khi a ≥ τ, bằng 0 khi không phát hiện; lấy trung bình trên mọi run F⁺. Tham chiếu: nếu báo động ngay tại τ thì tỷ lệ này là 0,559.

| Detector | α = 0,1 | α = 0,05 |
|---|---|---|
| M1 | 0,104 | 0,069 |
| M1k | 0,115 | 0,070 |
| L | 0,103 | 0,045 |
| L2 | 0,113 | 0,062 |
| C0,5 | 0,122 | 0,068 |
| C0,5L2 | 0,123 | 0,078 |
| Grand | 0,107 | 0,061 |

## 3. Cách đọc

Phần này chỉ trình bày số và suy luận. Kết luận thắng–thua thuộc về người viết (CLAUDE.md §4). Mọi câu về cơ chế đều là giả thuyết.

**RQ1 — LLM chấm mọi step (L) dưới cùng thủ tục hiệu chỉnh.**
- **α = 0,1:** L phát hiện 0,327, M1 phát hiện 0,276. Δ = 0,052 [0,013; 0,092], p Holm = 0,013 (họ chính).
- **α = 0,05:** L phát hiện 0,140, thấp hơn M1 (0,191). Δ = −0,051 [−0,082; −0,021], p Holm = 0,0047. Đây là họ mô tả.
- Chiều chênh lệch giữa L và M1 đảo ngược giữa hai mức α. Vì vậy câu "LLM phát hiện nhiều hơn M1" chỉ đúng ở α = 0,1.
- **So với M1k** (rẻ, không dùng LLM): L ngang M1k ở α = 0,1 (0,327 so với 0,329), và thấp hơn ở α = 0,05 (0,140 so với 0,220). Chưa kiểm định.
- **Giả thuyết về cơ chế: trần thang điểm.**
  - 12,0% run S chạm điểm 100. Tỷ lệ này lớn hơn cả hai mức α.
  - Do đó ngưỡng của L nằm ở 100 trong 84/100 ô ở α = 0,1, và 85/100 ô ở α = 0,05 (15 ô còn lại là +∞).
  - Khi h = 100, run nào chạm 100 sẽ báo động hay không là do U quyết định, tức như tung đồng xu.
  - Phù hợp với giả thuyết: dưới ngưỡng oracle (§2.8 b), khoảng cách giữa L và M1 ở β = 0,05 thu hẹp lại (0,220 so với 0,212).
  - Giả thuyết chưa được tách khỏi một giải thích khác: mô hình đơn giản là không xếp được các run S có lỗi tạm thời xuống dưới run F⁺. Thí nghiệm điểm liên tục (plan `plans/2026-11-03-llm-continuous-score.md`) nhằm tách hai giải thích này.

**RQ2 — bộ hai tầng C0,5.**
- **α = 0,1:**
  - C0,5 phát hiện 0,370.
  - So với M1: Δ = 0,094 [0,055; 0,133], p Holm = 5·10⁻⁵.
  - So với L: Δ = 0,042 [0,023; 0,062], p Holm = 2,7·10⁻⁴.
- **α = 0,05** (mô tả):
  - C0,5 − M1 = 0,021 [−0,013; 0,053]; CI chứa 0.
  - C0,5 − L = 0,072 [0,057; 0,087].
  - So với M1k (chưa kiểm định): C0,5 cao hơn ở α = 0,1 (0,370 so với 0,329) và thấp hơn ở α = 0,05 (0,212 so với 0,220).
- **Lời gọi so với L** (α = 0,1):
  - Run S: 7,7 so với 29,4 (26%).
  - Run F⁺: 18,6 so với 42,0 (44%).
  - Chi phí mỗi run S theo mô hình chi phí: 53% của L. Mô hình thấp hơn chi phí đo khoảng 19% (§2.8 e), nên tỷ lệ này là ước lượng.
- **Phần đóng góp của cổng M1 so với lấy mẫu step bất kỳ** (§2.8 a, chưa kiểm định):
  - Với cùng ngân sách lời gọi (khoảng 7 lời gọi mỗi run S), cổng ngẫu nhiên đạt 0,337 (α = 0,1) và 0,194 (α = 0,05). Cổng M1 đạt 0,370 và 0,212.
  - Ở α = 0,05, phần lớn khoảng cách từ L (0,140) lên C0,5 (0,212) đã có ở cổng ngẫu nhiên.
  - Ở α = 0,1, phần cổng M1 hơn cổng ngẫu nhiên tập trung ở OpenHands (0,508 so với 0,411). Ở Terminus2 và mini-SWE-agent, cổng ngẫu nhiên ngang hoặc cao hơn.
  - Dưới ngưỡng oracle, cổng ngẫu nhiên và C0,5 gần nhau ở β = 0,1 (0,406 so với 0,412).
- **Giả thuyết:** phần lớn tác dụng của cổng ở α nhỏ đến từ việc bỏ bớt step (ít đỉnh điểm đơn lẻ trên run S lọt qua cổng hơn: 0,070–0,083 so với 0,120), và cổng M1 thêm một phần nhỏ nhờ chọn step.
- **L2 và C0,5L2:**
  - L2 không cần cổng mà đạt 0,375 / 0,207.
  - C0,5L2 (hậu nghiệm) đạt 0,376 / 0,243, với 7,7 lời gọi mỗi run S. Ở α = 0,05 đây là ước lượng điểm cao nhất trong các detector đã chạy.
  - Vì C0,5L2 được chọn sau khi thấy số, con số này cần một lượt xác nhận độc lập.
- **Báo sớm:** C0,5 0,083; L 0,071; M1 0,066 (α = 0,1). Phần tăng phát hiện đi kèm phần tăng báo sớm nhỏ hơn.

**PFA (cả ba RQ).**
- **Gộp:** PFA theo task của mọi detector ở mọi α đều ≤ α theo ước lượng điểm. PFA theo run của C0,5 ở α = 0,1 là 0,1005 [0,082; 0,120].
- **Theo scaffold, α = 0,1:** 6/20 ô của 5 detector chính có ước lượng điểm > α:
  - C0,5: OpenHands 0,112 [0,085; 0,141] và mini-SWE-agent 0,102 [0,069; 0,138];
  - L: mini-SWE-agent 0,120 [0,084; 0,158];
  - L2: Terminus2 0,108 [0,068; 0,153] và mini-SWE-agent 0,108 [0,072; 0,147];
  - B0: Terminus2 0,118 [0,070; 0,169].
- **Theo scaffold, α = 0,05:** 2/20 ô: M1 Terminus2 0,056 [0,024; 0,093] và B0 mini-SWE-agent 0,067 [0,038; 0,098].
- Không ô nào có cận dưới CI > α.
- **PFA thực đạt khác nhau giữa các detector:** ở α = 0,1, M1 là 0,072 còn L, L2, C0,5 là 0,095–0,096. Một phần chênh lệch phát hiện có thể đến từ việc M1 dùng ít ngân sách báo động giả hơn. Bảng oracle (§2.8 b) so các detector ở cùng mức PFA.

**RQ3 — mức cổng, độ trễ, scaffold.**
- **Mức cổng** (α = 0,1), khi γ tăng từ 0,5 lên 8:
  - lời gọi mỗi run S giảm từ 7,7 xuống 1,7;
  - phát hiện giảm từ 0,370 xuống 0,334;
  - PFA theo task giảm từ 0,096 xuống 0,059.
- **Quy tắc γ\* áp lại theo split** cho γ = 2 ở cả 5 split (§2.8 d). Như vậy γ\* = 0,5 phụ thuộc vào mẫu pilot. Với γ = 2, phát hiện là 0,354 và 0,208.
- **Độ trễ** (α = 0,1):
  - Tỷ lệ run F⁺ được phát hiện trong 3 step sau τ: C0,5 0,085; L 0,080; M1k 0,028; M1 0,014; B0 0,017.
  - Tỷ lệ step của run F⁺ nằm sau một báo động đúng: C0,5 0,122, so với M1 0,104 và tham chiếu báo động ngay tại τ là 0,559.
- **Theo scaffold, α = 0,1:**
  - Ước lượng điểm của C0,5 cao hơn M1 ở cả 4 scaffold, mức chênh từ 0,039 (Terminus2) đến 0,174 (OpenHands).
  - L2 cao hơn C0,5 ở Terminus2 (0,302 so với 0,255) và mini-SWE-agent (0,331 so với 0,320).
  - SWE-agent chỉ có 15 run F⁺, nên số theo scaffold này rất nhiễu.
- **Theo scaffold, α = 0,05:** C0,5 thấp hơn M1 ở Terminus2 (0,100 so với 0,165) và mini-SWE-agent (0,124 so với 0,131).
- Không có kiểm định theo scaffold.

## 4. Hệ quả cho bản thảo

**Kết quả xác nhận** (họ chính, α = 0,1): cả 5 so sánh có p Holm ≤ 0,013.

**Kết quả không ủng hộ hoặc làm yếu thông điệp "LLM + cổng":**
- Ở α = 0,05, L thấp hơn M1, và C0,5 − M1 không có ý nghĩa.
- M1k, không dùng LLM, ngang L ở α = 0,1 và cao hơn C0,5 ở α = 0,05.
- Cổng ngẫu nhiên với cùng ngân sách lời gọi đạt phần lớn mức tăng so với L.
- γ\* phụ thuộc pilot.

Bản thảo phải nêu đủ các điểm trên, ngay trong tóm tắt và phần mở đầu.

**Định vị hợp lý nhất theo số hiện có** (gợi ý cho người viết, không phải kết luận): đây là một nghiên cứu thực nghiệm về LLM monitor dưới hiệu chỉnh có đảm bảo. Phát hiện chính:
1. Ở α = 0,1, LLM thêm tín hiệu so với M1.
2. Thang điểm nguyên bão hòa tương tác với ngưỡng conformal ở α nhỏ.
3. Bỏ bớt step (cổng bất kỳ, hoặc yêu cầu hai step liên tiếp) giảm số lời gọi khoảng 4 lần mà không giảm phát hiện.

**Thí nghiệm nên làm tiếp** (cần user nạp thêm tiền DeepSeek):
- điểm liên tục từ logprobs (plan đã viết);
- một LLM thứ hai;
- kiểm độ lặp lại của điểm;
- một lượt xác nhận cho C0,5L2.

Không có công trình khảo sát nào (`lit-scan.md`) đặt LLM monitor cho coding agent dưới đảm bảo false alarm với mẫu hữu hạn. Kết luận này dựa trên lượt khảo sát của Claude và cần user tra lại.

## 5. Giới hạn

1. **Fold test không còn "chưa nhìn".**
   - M1 và B0 đã được đánh giá trên các fold này ở P4. Ý tưởng hai tầng hình thành sau khi đã biết điểm yếu của M1 trên chính dữ liệu này (#34).
   - Pilot 120 run nằm trong tập đánh giá, và phát hiện trong mẫu của pilot đã được xem trước khi áp quy tắc γ\*. Pilot gồm cả 15 run F⁺ của SWE-agent.
2. **γ\* và điều kiện của Mệnh đề 1.**
   - Mệnh đề 1 cần γ cố định, độc lập với run hiệu chỉnh và run test. γ\* được chọn trên 60 run S của pilot, mà mỗi run này là run hiệu chỉnh hoặc run test ở một split nào đó.
   - Quy tắc áp lại theo split, không dùng các run này, cho γ = 2 (§2.8 d). C2 có đảm bảo sạch hơn, và kết quả của nó được báo cáo cạnh C0,5.
3. **Một LLM, một prompt, temperature 0, chấm một lần.**
   - Chưa đo độ lặp lại của điểm. C_γ được đánh giá bằng phát lại từ một lượt chấm, và chỉ chính xác nếu API trả cùng điểm cho cùng prefix.
   - Chưa thử mô hình hay prompt khác. 5 seed của bảng không phải seed lấy mẫu của LLM.
   - Tên phiên bản "DeepSeek-V4.1-Flash" lấy theo tài liệu của DeepSeek, chưa xác minh lại. Mô hình sau API có thể đổi theo thời gian.
4. **Nhiễm dữ liệu.** Không loại trừ được khả năng trajectory, bài gốc CodeTraceBench hoặc patch gốc của SWE-bench nằm trong dữ liệu huấn luyện của mô hình. Có 394 run do backbone cùng nhà cung cấp tạo ra, và chưa phân tích riêng nhóm này.
5. **Nhãn τ:** do người gán. κ = 0,73 là của nhãn bước gây lỗi, không phải của τ, và chưa xác minh lại.
6. **Chi phí:**
   - Chi phí mỗi run, cho cả L và C_γ, tính theo mô hình `calls_tokens`. Mô hình này thấp hơn hóa đơn khoảng 19% (§2.8 e). Tổng 8,86 USD thì dùng số hit/miss thật.
   - Bảng giá lấy ngày 2026-11-02.
   - 413 step mang điểm cũ (thiếu hoặc bị từ chối) vẫn được tính là lời gọi với 0 token prompt. Điều này làm miss âm ở chính step đó; ảnh hưởng không đáng kể.
7. **Mức phát hiện tuyệt đối còn thấp.** Ở α = 0,1, C0,5 bỏ sót 0,548 và báo sớm 0,083 số run F⁺. Ở α = 0,05 các tỷ lệ này là 0,754 và 0,035.
8. **Khi h = 100, báo động là ngẫu nhiên hóa** (theo U). Một monitor triển khai theo cách này sẽ bỏ qua một phần ngẫu nhiên các phán đoán "100%".
9. **SWE-agent:** chỉ có 15 run F⁺, và 15/25 cặp (seed, outer) có h = +∞ ở α = 0,05.
10. **Baseline và đối chứng:**
    - Họ kiểm định chỉ so với B0, baseline mạnh nhất của P4. B1–B4 đều thấp hơn B0 (P4; ở α = 0,1, cao nhất trong số đó là B4: 0,237).
    - M1k, các cổng đối chứng và C0,5L2 chỉ là mô tả.
    - Chưa có LLM monitor của công trình khác chạy trên cùng dữ liệu.
11. **Phạm vi dữ liệu:**
    - Chỉ một dataset.
    - 539 run F⁰ (lỗi nhưng không có τ) không được chấm, nên không biết tỷ lệ báo động trên nhóm này.
12. **Độ nhạy theo run bị từ chối (§2.7)** chỉ bỏ 3/1.012 run F⁺, nên gần như không thể cho thấy khác biệt. Ngoài ra, một run F⁺ của Terminus2 bị từ chối ở step 19 (τ = 24), nên về cấu trúc không thể được phát hiện.
13. **Hậu nghiệm:** §2.6 và §2.8 thêm sau khi thấy số. Mọi câu về cơ chế là giả thuyết.

## 6. Review 3 vòng (CLAUDE.md §6) và review độc lập

**Vòng 1 — đúng/sai, có bằng chứng.**
1. **Số liệu:**
   - Bảng §2.1–2.5 được đối chiếu từng ô bằng script với `tables.md`. Không có ô lệch; bảng kiểm định khác thứ tự α giữa hai file và đã đối chiếu từng cặp.
   - Các số khác được dò trong `table.csv` của run chính. 8,86 USD tính từ `scores.jsonl` và trùng hàng `usd_meas_offpeak` của section `cost_check`.
   - Đã sửa hai chỗ:
     - "khớp tới 3 chữ số" ở §2.7 thành "lệch tối đa 0,0005";
     - Terminus2: 0,039, không phải 0,040.
2. **Trích dẫn:** chỉ có CodeTraceBench (κ ghi "chưa xác minh") và `lit-scan.md` (cần user tra).
3. **Logic:**
   - p = 1·10⁻⁵ là sàn của kiểm định hoán vị.
   - Câu "mô hình chi phí là cận trên" bị sai theo §2.8 e, đã sửa ở §5.
4. **Nguồn số:** tất cả chạy thật, không có số minh họa.

**Vòng 2 — thẩm định thiết kế.**
1. **Có cách đơn giản hơn không?** Có: L2, cổng ngẫu nhiên và M1k (không dùng LLM). Cả ba đã được đưa vào §2.8 và §3 để không quy toàn bộ mức tăng cho cổng M1.
2. **Thay đổi sau khi thấy số:** không đổi metric hay họ kiểm định. Các hàng mới đều là mô tả. Run chính trùng 100% với các run trước ở mọi hàng cũ.
3. **Leakage:** prompt của step k chỉ chứa prefix 1..k (reviewer đã kiểm `prompts`). Phần pilot và γ\* đã đưa vào §5.1–5.2.
4. **Nhất quán với `decisions.md`:** #34, #35; #17 (PFA điểm > α ở từng ô).

**Vòng 3 — phản biện.** Ba câu hỏi khó nhất và câu trả lời hiện có:
1. "Cổng M1 có cần không, hay lấy mẫu step bất kỳ cũng được?" Trả lời bằng §2.8 a: phần lớn tác dụng ở α nhỏ có được với cổng ngẫu nhiên, và cổng M1 thêm ít, chủ yếu ở OpenHands. Chưa kiểm định.
2. "Một bộ dò rẻ tốt hơn (M1k) có làm LLM thừa không?" Ở α = 0,05, M1k cao hơn C0,5 về ước lượng điểm. Ở α = 0,1, C0,5 cao hơn. Dưới ngưỡng oracle, C0,5 cao hơn M1k ở cả hai mức (0,412 so với 0,381; 0,300 so với 0,255). Chưa kiểm định.
3. "Trần điểm có thật là nguyên nhân không?" Đây vẫn là giả thuyết. Thí nghiệm điểm liên tục được đề xuất để kiểm.

**Review độc lập** (2 subagent context sạch, 2026-11-03):
- Reviewer 1 (báo cáo) kiểm khoảng 40 số, tất cả khớp.
- Các điểm đã sửa: danh sách PFA > α đủ ô; câu cơ chế chuyển thành giả thuyết; chi phí L cũng là mô phỏng và thấp hơn hóa đơn; PFA thực đạt khác nhau; M1k; phụ thuộc vào α; thời điểm chốt plan; pilot nằm trong tập đánh giá; độ nhạy yếu; các giới hạn còn thiếu.
- Reviewer 2 (bản thảo) nêu thêm: chưa có đối chứng cổng, và γ\* không độc lập với dữ liệu. Cả hai đã được trả lời bằng phân tích mô tả ở §2.8.

**Còn mở, cần user:**
- nạp thêm tiền nếu muốn chạy thí nghiệm điểm liên tục, LLM thứ hai và kiểm độ lặp lại;
- tra citation;
- chọn tạp chí.
