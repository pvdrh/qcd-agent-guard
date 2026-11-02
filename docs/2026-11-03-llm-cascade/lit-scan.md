# Khảo cứu nhanh: phát hiện lỗi sớm/online cho coding agent (2026-11-02)

- Thực hiện: subagent general-purpose, 2026-11-02, mở abs/HTML arXiv của từng bài (WebFetch có tóm tắt bằng model nhỏ). **Số liệu phải đối chiếu PDF trước khi đưa vào bài. Mọi citation chưa được user tra (CLAUDE.md §1).**

| arXiv | Bài (tác giả đầu, năm) | Nhiệm vụ / dữ liệu | Online? | Số chính (metric) | Chi phí |
|---|---|---|---|---|---|
| 2607.09510 | Failure as a Process (X. Zhao, 2026) | Terminal-Bench; OpenHands/MiniSWE/Terminus2; 7 model; 1.794 run gán nhãn (Opus 4.6 nháp, 2 người chốt; κ 0,78–0,94); monitor Sonnet 4.6 trên 2.659 prefix của 600 run | Prefix | Lead time trung vị so với t_lock = 0; chỉ 3,7–8,7% lỗi được báo trước lock-in; recall 18,2% (28,8% khi có requirements); precision 82% trên run đã lock-in; FP 2–3% trên prefix sớm của run thành công; t_err trung vị = step 7, t_obs ≈ 16; t_lock không nhất quán (≈12 hay ≈8) | Không báo |
| 2608.02464 | Real-Time Detection and Repair of LLM Agent Failures (S. Dubey, 2026) | ESN một lớp + CUSUM, train trên run lành; 2.823 episode; chuyển sang AFTraj-2K, ATBench; abstract không nói là coding | Chủ yếu phát lại offline | Bắt 0,71 lỗi ở ngân sách báo giả 5%; AUROC 0,872; cold AUROC 0,527 so với 0,885 sau hiệu chỉnh lại; sửa chữa nâng thành công 52% → 73% | ~200 µs/step |
| 2608.23670 | Automata from Agent Traces (S. Cho, 2026) | FSM 7–43 trạng thái; 12 dataset | Chấm prefix online | AUROC held-out tới 0,94; không có đảm bảo | ms |
| 2605.08715 | AgentForesight (B. Zhang, 2026) | Auditor 7B huấn luyện RL; AFTraj-2K (coding/math/agentic); bước lỗi quyết định gán bằng đồng thuận nhiều LLM judge; cả Who&When | Prefix | Cải thiện tới +19,9%; lỗi định vị step thấp hơn 3× so với GPT-4.1 / DeepSeek-V4-Pro | Không báo |
| 2604.11641 | CodeTracer / CodeTraceBench (H. Li, 2026) | 3,32K run (full), 1,06K verified; 5 benchmark, 4 framework; nhãn step do tác giả (người) gán, 15% gán đôi, κ = 0,73 | Offline, cả trajectory | Macro F1 mức step: LLM trần 16,22–18,78; CodeTracer 46,14 (DeepSeek-V3.2) tới 48,02 (GPT-5) | 31–105K token/instance |
| 2605.06455 | PrefixGuard (X. Huang, 2026) | GRU + DFA; WebArena, τ²-Bench, SkillsBench, TerminalBench | Prefix | Ngưỡng split-conformal trên run thành công, chỉ chặn "in expectation"; recall 56,1–93,0% ở FAR 10%; LLM-judge tham chiếu AUPRC 0,107 trên TerminalBench | Không gọi LLM khi chấm |
| 2609.02783 | EarlyEval (Y. Shi, 2026) | Cặp LightGBM; SWE-bench Verified, TerminalBench, Toolathlon | Prefix | Cắt 13–26% step; accuracy 89–97%; không đảm bảo | Không đáng kể |
| 2608.03222 | Fail-Fast, Restart-Smart (C. Wang, 2026) | Monitor 0,6B; SWE-bench Verified | Prefix | FPR mục tiêu 5% tiết kiệm 14,6–20,4% token; ngưỡng đặt theo FPR mục tiêu, không đảm bảo | Không báo |
| 2610.25525 | StopLoss (J. Liang, 2026) | LM nhỏ tinh chỉnh vs 6 LLM judge; SWE-bench Verified + tập con Pro | Cửa sổ | Giữ 99% lời giải đúng; tiết kiệm 4,5–48% chi phí mỗi lời giải giữ lại; ngưỡng hiệu chỉnh trên run thành công, không đảm bảo hình thức | Rẻ hơn judge 10–100× mỗi lần kiểm |
| 2509.02360 | SWE-PRM (S. Gandhi, 2025) | Process reward model khi suy luận; SWE-bench Verified | Trong run | Tỷ lệ giải 40,0% → 50,6% | Tới 0,2 USD (đơn vị chưa rõ) |
| 2505.00212 | Who&When (S. Zhang, 2025) | Hệ đa agent, 127 hệ | Offline | Accuracy mức step tốt nhất 14,2% | – |
| 2505.08638 | TRAIL (D. Deshpande, 2025) | 148 trace người gán (SWE + IR) | Offline | Model tốt nhất (Gemini-2.5-pro) 11% | – |
| 2509.25370 | AgentDebug / AgentErrorBench (K. Zhu, 2025) | ALFWorld, GAIA, WebShop; không coding | Offline | +17% accuracy mức step so với baseline mạnh nhất | – |
| 2512.03109 | E-valuator (S. Sadhuka, 2025) | e-process trên điểm LLM judge (Haiku 3.5) hoặc PRM; chỉ math và QA | Tuần tự | Kiểm soát FAR ở mọi α; ví dụ α = 0,4, HotpotQA: FAR 0,31, power 0,78 | ~84% token giữ (MATH) |
| 2608.27808 | CURA (D. Kumar, 2026) | CUSUM trên telemetry, kiểm soát báo giả có chứng nhận; OSWorld, không coding | Online | Ở α = 0,10: bắt 42,3% lỗi, trung vị 31 step trước khi kết thúc; FAR thực 0,066; báo động quyết định gọi "frontier overseer": 38 lần leo thang cứu 23/70 lỗi | Không gọi LLM ở tầng phát hiện |
| 2608.06701 | LivePlan (S. Liu, 2026) | Monitor luật trên SWE-bench Verified/Pro kích hoạt LLM advisor | Online | Tỷ lệ giải +9,9% trung bình, ~0,08 USD/instance; LLM đề xuất sửa, không phát hiện; không có đường phát hiện–chi phí | 0,08 USD |
| 2507.15886 | Hua et al. (2025) | Kết hợp monitor dưới ngân sách chi phí, AI control, review code | – | Recall hơn gấp đôi; hai monitor Pareto-trội từng cái | – |
| 2607.06503 | Doomed from the Start (2026) | Cascade probe hidden-state kiểm soát recall (white-box); TextCraft, WebShop | Prefix | – | – |

Chỉ thấy trong snippet, chưa mở (CHƯA XÁC MINH): "What the Monitor Saw" (NeurIPS 2026), FinHarness 2605.27333.

Bổ sung 2026-11-03 (Claude mở trang abs): **Calibrate-Then-Delegate** (arXiv 2604.14251, E. Pona et al., v1 2026-04-15, v2 2026-08-21) — cascade cho giám sát an toàn LLM: probe rẻ trên biểu diễn trong của model sàng mọi input, probe "delegation value" dự đoán lợi ích gọi expert đắt hơn; ngưỡng hiệu chỉnh bằng dữ liệu giữ lại + kiểm định đa giả thuyết, có đảm bảo mẫu hữu hạn cho chi phí hoặc hiệu năng an toàn. Quyết định theo từng input (không tuần tự trên prefix trajectory), white-box, không phải coding agent. Đã thêm vào §3.4 bản tiếng Anh.

Bổ sung từ agent soạn §3 (đọc PDF/ghi chú related-work-v2): số của Dubey (0,71; AUROC 0,872) là từ mô phỏng; Dubey có mô phỏng leo thang tới LLM judge (83% phát hiện ở 8% lời gọi với oracle nhiễu; 43% ở 6% với rate đo của gemini-2.5-flash) — tiền lệ gần nhất cho cascade, không có đảm bảo báo giả, không coding. StopLoss: judge đắt hơn 8–326× (PDF Bảng 6), 99% giữ lời giải chỉ ở một cấu hình (cấu hình khác 72,2%). AgentForesight "+19,9%" là điểm phần trăm; "3× lỗi thấp hơn" chỉ so với DeepSeek.

## Trả lời ba câu hỏi
1. **LLM monitor có ngưỡng báo giả được hiệu chỉnh trên coding agent?** Chưa thấy. Failure-as-a-Process báo FP 2–3% nhưng ngưỡng không hiệu chỉnh; E-valuator có đảm bảo nhưng chỉ math/QA; PrefixGuard có TerminalBench nhưng detector là GRU và chỉ đảm bảo kỳ vọng; CURA có chứng nhận nhưng không LLM, không coding; StopLoss/Fail-Fast nhắm FPR không đảm bảo.
2. **Cascade feature rẻ → LLM có đường chi phí–phát hiện?** Chỉ một phần, không cho phát hiện lỗi coding agent (CURA: computer-use; LivePlan: sửa chứ không phát hiện; Hua et al.: không phải lỗi agent; Doomed: white-box).
3. **Khoảng trống (suy luận):** monitor hai tầng cho coding agent: detector CPU (CUSUM/conformal) mọi step, chỉ leo thang một phần prefix tới LLM; đảm bảo báo giả theo run cho cả chuỗi; báo cáo trên dữ liệu nhãn người (CodeTraceBench); có baseline LLM-only dưới cùng ngưỡng hiệu chỉnh.

## Ghi chú sửa
`docs/2026-10-22-arxiv-prep/novelty-scan.md` ghi StopLoss "Terminus-2 only" và Fail-Fast "mini-SWE-agent only"; abstract hiện tại nói SWE-bench Verified (+ tập con Pro cho StopLoss). Cần kiểm lại trước khi trích.
