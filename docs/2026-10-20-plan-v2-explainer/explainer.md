# Giải thích plan v2 cho người mới bắt đầu

- **Ngày ghi:** 2026-10-20.
- **Giải thích cho:** `plans/2026-10-20-research-plan-codetracebench.md` (plan v2). Lúc ghi, plan đang ở trạng thái CHỜ DUYỆT.
- **Lưu ý:** đây là bản đơn giản hóa. Chỗ nào khác với plan hoặc với sổ quyết định `docs/2026-10-19-advisor-decisions/decisions.md` thì plan và sổ quyết định là đúng.
- **Nguồn số liệu:** dataset card và paper CodeTracer ("theo card", "theo tác giả"); chi tiết ở plan v2 và `docs/2026-10-20-dataset-survey/survey.md`.

---

**Tóm gọn:** paper này làm một "máy báo khói" cho AI viết code. Máy chạy song song khi agent đang làm việc và báo ngay khi thấy agent bắt đầu đi sai, thay vì đợi đến cuối mới biết.

## 1. Vấn đề

AI coding agent (như Claude Code) làm việc theo từng bước: đọc file, sửa code, chạy test, đọc lỗi, rồi sửa tiếp. Một lần agent làm một task từ đầu đến cuối gọi là một **run** (hay trajectory). Một run gồm nhiều bước nối tiếp nhau.

Đôi khi agent sai ở một bước, chẳng hạn hiểu sai đề hoặc sửa nhầm chỗ, rồi các bước sau sai theo. Thường phải đợi run kết thúc mới biết nó hỏng, lúc đó đã tốn thời gian và tiền.

## 2. Ý tưởng

Đặt một bộ giám sát nhỏ cạnh agent. Sau mỗi bước, nó kiểm tra: "đến giờ đã có dấu hiệu hỏng chưa?"

Cái khó là hai mong muốn kéo ngược nhau:
- **Báo sớm:** hỏng là muốn biết ngay.
- **Ít báo nhầm:** run đang ổn mà cứ báo thì người dùng sẽ tắt bộ giám sát đi.

Có hẳn một lĩnh vực toán dành cho bài toán này, gọi là **QCD** (quickest change detection, phát hiện thay đổi nhanh nhất). Nó vốn được dùng để giám sát dây chuyền sản xuất, mạng máy tính… Paper này áp dụng nó cho agent viết code.

## 3. Bộ giám sát hoạt động thế nào

Sau mỗi bước, bộ giám sát làm 3 việc:

1. **Nhìn 3 nhóm tín hiệu rẻ**, không cần gọi AI nào khác:
   - *Sản phẩm:* code vừa viết có lỗi cú pháp, lỗi lint hay lỗi bảo mật không. Phần này dùng công cụ `ruff` và chỉ áp dụng cho Python.
   - *Quá trình:* lệnh vừa chạy có lỗi không, test pass hay fail, agent có đang lặp lại cùng một lệnh hoặc cùng một lỗi không.
   - *Bám đề:* việc agent đang làm còn liên quan tới đề bài không.
2. **Chấm điểm nghi ngờ** cho bước đó bằng một mô hình nhỏ học từ dữ liệu. Mô hình là GBDT: gồm nhiều cây quyết định nhỏ kiểu "nếu… thì…", kết quả các cây được cộng lại.
3. **Cộng dồn điểm** (phần này gọi là CUSUM). Hình dung một con heo đất: bước đáng ngờ thì bỏ thêm xu, bước bình thường thì rút bớt, nhưng không xuống dưới 0. Heo đầy tới vạch thì **báo động**.

Phải cộng dồn vì một lần test fail là chuyện bình thường khi đang sửa lỗi. Nhiều dấu hiệu xấu dồn lại mới đáng tin.

**Vạch báo động đặt thế nào:**
- Cho bộ giám sát chạy qua một nhóm run đã biết là tốt.
- Ghi lại mức cao nhất mà heo đất đạt tới trong mỗi run.
- Đặt vạch sao cho, ví dụ, 95% số run tốt chưa bao giờ chạm tới.

Cách này gọi là *conformal calibration*. Nó cho một cam kết toán học: tỷ lệ báo nhầm trên run tốt không quá 5%, với điều kiện các run tương tự nhau. Ở mức 5%, cần ít nhất 19 run tốt để đặt được vạch.

Cả bộ giám sát chạy trên CPU, mục tiêu dưới 200 ms mỗi bước, nên đóng được thành plugin Claude Code.

## 4. Dữ liệu: CodeTraceBench

Để dạy và chấm điểm bộ giám sát, cần những run đã biết trước bước nào bắt đầu sai. Tự gán nhãn thì phải có người làm, mà dự án đã chốt $0 và không có người gán nhãn (decisions #7).

CodeTraceBench có sẵn đúng thứ này. Nhóm tác giả bài CodeTracer công bố nó miễn phí (giấy phép MIT):
- Khoảng 4.300 run (theo card) của 4 loại agent (trong plan gọi là *scaffold*): OpenHands, mini-SWE-agent, Terminus2, SWE-agent. Các run dùng nhiều model khác nhau: Claude, GPT-5, DeepSeek, Kimi, Qwen.
- Mỗi run ghi rõ có giải được task hay không.
- Các bước sai đã được người đánh dấu. Bước bắt đầu sai gọi là **τ** (đọc là "tau"). Định nghĩa chính xác của τ sẽ chốt ở P0.

Nhờ vậy có sẵn "đáp án" để đo: bộ giám sát báo ở bước nào, so với bước người đã đánh dấu.

## 5. Khác gì bài CodeTracer?

| | CodeTracer (bài gốc) | Paper này |
|---|---|---|
| Lúc nào | Sau khi run xong ("khám nghiệm") | Trong lúc run đang chạy ("theo dõi trực tiếp") |
| Bằng gì | Gọi mô hình AI lớn, tốn hàng chục nghìn token mỗi run | Mô hình nhỏ trên CPU, không gọi AI |
| Đo gì | Có chỉ đúng bước sai không | Báo sớm đến đâu, báo nhầm bao nhiêu, mỗi bước tốn bao nhiêu ms |

Cùng một bộ dữ liệu nhưng trả lời câu hỏi khác (decisions #10).

## 6. Bốn câu hỏi nghiên cứu

- **RQ1:** Nhóm tín hiệu nào thật sự có ích? Bước cộng dồn có giúp gì không, hay chỉ chấm từng bước là đủ?
- **RQ2:** So với các cách đơn giản hơn, bộ giám sát có báo sớm hơn không, và có giữ tỷ lệ báo nhầm dưới mức đã đặt không? Các cách đơn giản gồm: luật cố định (ví dụ "test fail 3 lần thì báo"), CUSUM không học, và phương pháp của các bài khác.
- **RQ3:** Học trên 3 loại agent rồi mang sang loại thứ 4 thì có dùng được không? Cần bao nhiêu run tốt của loại mới để đặt lại vạch?
- **RQ4:** Đóng thành plugin Claude Code thì chạy nhanh đến đâu?

Plan không đặt mục tiêu "mô hình phải thắng". Thua ở chỗ nào cũng báo cáo.

## 7. Lộ trình

| Bước | Làm gì |
|---|---|
| P0 | Tải thử một ít dữ liệu, kiểm tra có đủ thứ cần không. Thiếu thì dừng sớm, chưa mất công. |
| P1 | Viết code chuyển 4 định dạng của 4 loại agent về cùng một khuôn. |
| P2 | Viết phần trích tín hiệu và các đối thủ để so sánh (*baseline*). |
| P3 | Huấn luyện mô hình, đặt vạch báo động. |
| P4 | Chạy thí nghiệm chính (RQ1–RQ3), sau đó đăng arXiv. |
| P5 | Làm plugin Claude Code, đo tốc độ (RQ4), nộp lên marketplace. |
| P6–P7 | Viết bài tiếng Việt, rồi bản tiếng Anh, rồi nộp tạp chí. |

## 8. Những luật để so sánh công bằng

Phần lớn những chỗ nghe lạ trong plan là để tránh tự lừa mình:
- **Viết luật trước (pre-registration):** định nghĩa và cách đo được commit lên git trước khi nhìn kết quả. Git lưu thời điểm commit, nên không thể đổi luật sau khi thấy số đẹp.
- **Chia dữ liệu theo task:** cùng một task được nhiều agent làm. Nếu task đó có mặt cả trong dữ liệu học lẫn dữ liệu kiểm tra thì giống học tủ trúng đề. Vì vậy dữ liệu được chia thành 5 phần (*fold*), mỗi task chỉ nằm trong một phần.
- **Giấu đáp án:** dữ liệu có sẵn các cột như "bước nào sai" hay "run có thành công không". Mô hình không được nhìn các cột này.
- **Đối xử ngang nhau với đối thủ:** baseline cũng được tinh chỉnh và đặt vạch theo cùng một cách.

## 9. Rủi ro lớn nhất

Nhóm tín hiệu *sản phẩm* cần biết agent đã viết code gì.
- OpenHands và SWE-agent sửa file bằng công cụ có cấu trúc, nên dễ biết.
- mini-SWE-agent chỉ gõ lệnh bash, còn Terminus2 gõ phím vào terminal, nên khó dựng lại nội dung file.

Điều này mới là hiểu biết chung, chưa kiểm trên dữ liệu thật. Nếu không dựng lại được, nhóm tín hiệu này sẽ yếu ở 2 trong 4 loại agent.

P0 kiểm việc này đầu tiên. Nếu yếu thật, quyết định #11 sẽ hỏi có chuyển điểm nhấn của paper sang "theo dõi trực tiếp, ít báo nhầm, rẻ" không.

Dự án chỉ dừng hẳn trong hai trường hợp:
- Không đủ run có nhãn: cần ít nhất 300 run thành công và 300 run hỏng có τ.
- Ít hơn 2 loại agent có nhật ký đủ chi tiết từng bước.

Rủi ro thứ hai nhỏ hơn: "đáp án" τ có nhiễu. Theo tác giả, khi hai người cùng gán một run, mức đồng thuận chỉ là κ = 0,73.
