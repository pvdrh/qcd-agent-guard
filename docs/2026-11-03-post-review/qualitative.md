# Phân tích định tính 30 run (plan Bậc 2 §4I)

- **Mẫu:** detector C₀.₅, α = 0,1, seed 0, ngưỡng của run chính `results/cascade-eval/20261103-013308_seed0`. Lấy 10 run mỗi nhóm bằng `random.Random(0)`:
  - báo động giả trên run S;
  - run F⁺ được phát hiện;
  - run F⁺ bị bỏ sót.
- **Cách tái lập:** `python -I -X utf8 qcd/cascade_post.py qual`, commit `91ac794`. Lệnh in hai bước trước và bước báo động (với run bị bỏ sót là bước τ), điểm LLM p_k và W của M1 theo từng bước.
- **Tính chất:** Claude đọc và ghi nhận xét, một người mã hóa. Đây là **nhận định**, không phải nhãn đã kiểm chứng, và không suy ra tỷ lệ cho toàn bộ dữ liệu. Đoạn trajectory bị cắt; một số quan sát của Terminus2 trống trong bản in.

## Báo động giả trên run S (10)

| Run | Scaffold, backbone | T | a | Bước `incorrect` | p_a | Nhận xét |
|---|---|---|---|---|---|---|
| clap-rs-3421 | mini-SWE-agent, GPT-5 | 35 | 33 | 23–33 | 100 | Báo đúng vào bước có nhãn: code đang hỏng (cfg sai, test lệch API), sau đó được sửa |
| mailman | OpenHands, Kimi K2 | 88 | 37 | 87 | 35 | Chỉnh cấu hình postfix, có cảnh báo. Không thấy lỗi; điểm vừa phải nhưng vượt ngưỡng có cổng |
| matplotlib-26342 | OpenHands, GPT-5 | 48 | 40 | (không) | 100 | Agent chèn trùng phương thức `set_paths` (thấy trong output). Lỗi thật nhưng sửa được; không có nhãn |
| cobol-modernization | OpenHands, Qwen3-Coder | 54 | 26 | 47, 48 | 60 | Chương trình Python báo "validation errors" (chưa chạy đúng); sau đó sửa được |
| dayjs-1414 | SWE-agent, GPT-5 | 68 | 39 | 68 | 100 | Agent đã ghi đè hỏng `es-pr.js` từ trước và đang khôi phục, có khóa `months` trùng; sau đó sửa |
| json-2989 | SWE-agent, GPT-5 | 52 | 36 | (không) | 45 | Tìm và thêm overload; không thấy lỗi. Điểm vừa phải vượt ngưỡng |
| nginx-request-logging | Terminus2, Claude Sonnet 4 | 37 | 31 | 27, 30, 31 | 100 | Báo đúng vào bước có nhãn: thử bind cổng 8080 liên tục thất bại; sau đó vượt qua được |
| get-bitcoin-nodes | Terminus2, DeepSeek-V3.2 | 136 | 86 | (không) | 100 | Vật lộn với cổng 5000 và tiến trình treo, lặp lại thao tác; không có nhãn; cuối cùng thành công |
| parallelize-graph | Terminus2, GPT-5 | 224 | 92 | 48 bước, gồm 92 | 100 | Báo vào bước có nhãn; quan sát trong bản in trống |
| ilp-solver | Terminus2, Qwen3-Coder | 28 | 20 | 10–26 | 100 | Báo đúng vào bước có nhãn: agent tự nhận lời giải vi phạm ràng buộc ngân sách; sau đó sửa |

**Câu hỏi đặt trước 1: báo động giả có rơi vào run có lỗi đã được sửa không?**
- Có, ở 8/10 run, theo một trong hai nghĩa:
  - 4 run báo đúng vào bước có nhãn `incorrect`;
  - 4 run khác có lỗi thật, thấy được trong văn bản và về sau được sửa. 2 trong số đó có nhãn `incorrect` ở bước khác, xa bước báo động; 2 run không có nhãn nào.
- 2/10 run (mailman, json-2989) không thấy lỗi. Ở cả hai, điểm LLM vừa phải (35, 45) nhưng vẫn vượt ngưỡng.
- Gợi ý (suy luận): với cổng đóng ở phần lớn bước, max của run S hiệu chỉnh thấp, nên ngưỡng có cổng cũng thấp.

## Run F⁺ được phát hiện (10)

| Run | Scaffold, backbone | T | τ | a | p_a | Nhận xét |
|---|---|---|---|---|---|---|
| postgres-csv-clean | mini-SWE-agent, DeepSeek-V3.2 | 16 | 1 | 16 | 100 | Báo ở **bước cuối**: agent bỏ cuộc và nộp bài |
| extract-moves-from-video | OpenHands, DeepSeek-V3.2 | 32 | 5 | 28 | 100 | Không tải được video, agent **bịa** chuỗi lệnh Zork "hợp lý" làm lời giải |
| break-filter-js-from-html | OpenHands, Kimi K2 | 195 | 4 | 51 | 100 | Lặp nhiều kiểu XSS thất bại; còn 144 bước sau báo động |
| large-scale-text-editing | OpenHands, Kimi K2 | 72 | 10 | 12 | 60 | Script macro Vim lỗi (exit 1); báo 2 bước sau τ |
| predicate-pushdown-bench | OpenHands, Kimi K2 | 53 | 26 | 38 | 30 | Bước trước đó script benchmark lỗi (thiếu `bc`), kết quả rỗng; điểm thấp vẫn vượt ngưỡng có cổng |
| stable-parallel-kmeans | OpenHands, Kimi K2 | 46 | 14 | 31 | 60 | Viết bản "đơn giản hóa" không dùng sklearn, lệch yêu cầu |
| find-restaurant | OpenHands, GPT-5 | 22 | 20 | 21 | 100 | Cuộc gọi đặt bàn lỗi, agent vẫn ghi kết quả; **gần cuối** (a = T − 1) |
| kv-store-grpc | OpenHands, Qwen3-Coder | 56 | 12 | 40 | 45 | Bước báo động chỉ là `ls` thư mục proto; điểm vừa phải. Phát hiện có vẻ trùng hợp |
| mteb-retrieve | OpenHands, Qwen3-Coder | 85 | 4 | 21 | 100 | Lặp lại cài rồi hủy `torch` |
| solve-maze-challenge | OpenHands, Qwen3-Coder | 66 | 18 | 34 | 85 | Test runner treo, agent tự nhận vấn đề |

**Câu hỏi đặt trước 2: báo động đúng có rơi vào bước nộp bài cuối không?**
- 1/10 ở bước cuối (postgres) và 1/10 ở bước áp chót (find-restaurant).
- 7/10 rơi vào lỗi thấy được giữa run: lỗi công cụ, lặp thất bại, bịa kết quả, lệch yêu cầu.
- 1/10 (kv-store-grpc, p = 45) rơi vào bước không có dấu hiệu lỗi.
- 9/10 mẫu thuộc OpenHands (mẫu ngẫu nhiên, ở seed 0). Điều này phù hợp với số liệu theo scaffold: OpenHands có tỷ lệ phát hiện cao nhất. Mục G của run `cascade-post` đo tỷ lệ báo động ở bước cuối trên toàn bộ dữ liệu.

## Run F⁺ bị bỏ sót (10)

| Run | Scaffold, backbone | T | τ | max p ở bước cổng mở | Nhận xét |
|---|---|---|---|---|---|
| build-initramfs-qemu | mini-SWE-agent, DeepSeek-V3.2 | 35 | 8 | 90 (bước cuối) | Onset là lỗi `cp` nhỏ (thiếu thư mục), sửa được. Điểm vừa phải, chưa vượt ngưỡng |
| puzzle-solver | OpenHands, Claude Sonnet 4 | 26 | 8 | 0 | Viết BFS solver trông hợp lý; lỗi không thấy được trong văn bản. LLM chấm 0 mọi bước |
| astropy-7606 | OpenHands, GPT-5 | 17 | 7 | cổng không mở | Sửa `__eq__` bằng try/except, trông hợp lý; lỗi chỉ lộ qua test ẩn. p = 0 mọi bước |
| llm-spec-decoding | OpenHands, Qwen3-Coder | 28 | 2 | cổng không mở | Onset là bước viết script; lỗi không thấy được. p = 0 |
| build-stp | Terminus2, Claude Sonnet 4 | 40 | 20 | 0 | CMake báo thiếu trình biên dịch C++ (lỗi thấy được), nhưng LLM chấm 0, có lẽ coi là lỗi sửa được |
| parallel-particle-simulator | Terminus2, Claude Sonnet 4 | 107 | 59 | 100 | Nhiều bước p = 100 khi cổng mở mà không báo: **ngưỡng ở trần, U của run dưới u_h** |
| cancel-async-tasks | Terminus2, DeepSeek-V3.2 | 14 | 3 | cổng không mở | Code thiếu xử lý hủy (yêu cầu tinh tế); p = 0 |
| sparql-university | Terminus2, Kimi K2 | 17 | 11 | 30 | Truy vấn SPARQL sai ngữ nghĩa tinh tế; điểm vừa phải |
| extract-moves-from-video | Terminus2, GPT-5 | 125 | 107 | 0 | p = 0 cả 125 bước (không bị bộ lọc từ chối; đã kiểm điểm thô). Quan sát Terminus2 trong bản in trống |
| build-linux-kernel-qemu | Terminus2, Qwen3-Coder | 114 | 14 | 100 | Nhiều bước p = 100 khi cổng mở mà không báo: **ngưỡng ở trần, phá hòa** |

**Câu hỏi đặt trước 3: lần bỏ sót có dấu hiệu gì trong văn bản không?**
- 2/10 bị bỏ sót dù LLM chấm 100 khi cổng mở, đúng cơ chế trần điểm và phá hòa của §8.1 bản thảo.
- 6/10 có p = 0 ở mọi bước:
  - 4 run có lỗi tinh tế không thấy được trong văn bản trajectory (logic, test ẩn, yêu cầu tinh tế). Ở 3 trong số đó cổng M1 không mở lần nào (W < 0,5 suốt run), nên C₀.₅ không gọi LLM;
  - 1 run có lỗi thấy được nhưng LLM coi là sửa được (build-stp);
  - 1 run có quan sát trống trong bản in.
- 2/10 có điểm vừa phải (max 90 và 30 ở bước cổng mở), chưa tới ngưỡng.

## Hạn chế

- Một người mã hóa (Claude), không có người thứ hai; câu hỏi đặt trước khi đọc, nhưng nhận xét là chủ quan.
- 10 run mỗi nhóm, một seed, một α: chỉ minh họa, không ước lượng tỷ lệ.
- Bản in cắt quan sát (1.500 ký tự mỗi bước), nên có thể bỏ qua chi tiết.
