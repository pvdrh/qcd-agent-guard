# Trích dẫn cần user tự tra trước khi nộp (CLAUDE.md §1)

Bản thảo định vị B, `manuscript/en-short/` (2026-11-03). Claude không xác nhận các mục này.

## A. Chỗ giữ chỗ trong văn bản: chưa có trong `refs.bib`

Các mục mới ở bản này (do review độc lập gợi ý; ID theo ghi chú của người review, xem `docs/2026-11-03-paper-review/r1-editor.md` §4):

| Chỗ trong bài | Công trình | Việc cần làm |
|---|---|---|
| §2.3 | Xiong et al. 2024, "Can LLMs Express Their Uncertainty?", arXiv 2306.13063 (ICLR 2024) | Tra; xác nhận câu "verbalised scores cluster at a few high values" đúng với bài |
| §3.1 | Bouzenia & Pradel, ASE 2025, arXiv 2506.18824 | Tra; xác nhận "failed runs are longer and show recognisable anti-patterns" |
| §3.1 | Mehtiyev & Assunção 2026, arXiv 2604.02547 | Tra; xác nhận "link between length and failure changes when task difficulty is controlled" |
| §3.3 | Opoku & Banahene 2026, ToolChain-CRC, arXiv 2606.18467 | Tra; xác nhận "conformal risk control at the trajectory level to tool-using agents" |
| §3.4 | Jung et al., Trust or Escalate, ICLR 2025, arXiv 2407.18370 | Tra; xác nhận "per instance", "guarantee on agreement with humans" |
| §3.4 | Hua et al. 2025, arXiv 2507.15886 | Tra; "monitors of agent actions are combined under a budget" |
| §3.4 | Bhatt et al. 2025, Ctrl-Z, arXiv 2504.10374 | Tra; "evaluated at fixed false-positive rates" |
| §3.4 | Kale et al. 2025, arXiv 2508.19461 | Tra; như trên |

Các mục đã có từ bản trước, vẫn chưa tra:

| Chỗ | Công trình |
|---|---|
| §2.3 | Zheng et al. 2023, MT-Bench / Chatbot Arena |
| §3.1 | arXiv 2505.00212 (Zhang 2025); arXiv 2505.08638 (Deshpande 2025) |
| §3.4 | LivePlan, arXiv 2608.06701 (Liu 2026); Calibrate-Then-Delegate, arXiv 2604.14251 (Pona et al. 2026) |
| S1 | arXiv 2509.25370 (Zhu 2025); Hua et al. 2507.15886 |

## B. Trích dẫn tự thân

`[CITE: own earlier report — TBD]` xuất hiện 6 lần. Cách xử lý phụ thuộc tạp chí (ẩn danh hai chiều hay không, Q5).

## C. Các khóa trong `refs.bib` đang được trích

`manuscript/citations.md` ghi 44 mục ở trạng thái "chưa xác minh". Các khóa bản này trích:

angelopoulos2023, cho2026, dubey2026, esfandyaridoulabi2026disentangling, fan2026agentprocessbench, feng2026conformal, gandhi2025sweprm, gong2024neuralcusum, holm1979, huang2026prefixguard, jimenez2024swebench, ke2017, kumar2026cura, lei2018, li2026codetracer, liang2026stoploss, lorden1971, merrill2026terminalbench, moustakides1986, page1954, pan2026webagents, papadopoulos2002, pham2026agentstop, rahman2026traverse, ruan2026doomed, ruff, sadhuka2025evaluator, schirmer2026safety, shen2026prefixvalues, shi2026earlyeval, volkhonskiy2017, vovk2005, wang2025openhands, wang2026failfast, wu2023scusum, yang2024sweagent, zhang2026agentforesight, zhang2026longrca, zhao2026faap.

Mới được trích ở bản này: `esfandyaridoulabi2026disentangling` (§3.1), trước đây có trong bib nhưng không dùng.

## D. Chi tiết cần tra trong nguồn đã có

- §9: quy tắc "default to incorrect" của CodeTracer (`li2026codetracer`). Người review R3 trích từ bản HTML; cần số trang.
