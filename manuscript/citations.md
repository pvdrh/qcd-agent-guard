# Trạng thái citation của bản arXiv v1

Mỗi tài liệu được trích có đúng một dòng.

- Claude thêm dòng với trạng thái "chưa xác minh". Chỉ user đổi trạng thái thành "user đã tra (YYYY-MM-DD)", sau khi tự tra (CLAUDE.md §1).
- Cột "Bài viết nói gì" ghi mọi điều bản thảo khẳng định về tài liệu, kèm trang của câu gốc trong ghi chú đọc full text.
- `check_numbers.py` kiểm mọi khóa trích dẫn của bản thảo đều có ở đây và trong `refs.bib`, và đếm số dòng "chưa xác minh".

| Khóa | Tài liệu (tác giả, năm, tiêu đề, nơi đăng, phiên bản) | Link / DOI | Chương | Bài viết nói gì (kèm trang) | Ghi chú đọc | Trạng thái |
|---|---|---|---|---|---|---|
| `li2026codetracer` | Li, Han; Yao, Yifan; Zhu, Letian; Feng, Rili; Ye, Hongyi; Wang, Jiaming; He, Yancheng; Zou, Pengyu; Zhang, Lehan; Lei, Xinping; Huang, Haoyang; Deng, Ken; Sun, Ming; Zhang, Zhaoxiang; Ye, He; Liu, Jiaheng. 2026. "CodeTracer: Towards Traceable Agent States". Preprint arXiv, cs.SE; đã đọc v3 (2026-04-15). 16 tác giả theo trang abstract arXiv và khối citation của card CodeTraceBench; PDF v3 ghi 17, thêm Zizheng Zhan sau Ken Deng. | https://arxiv.org/abs/2604.11641; DOI 10.48550/arXiv.2604.11641 | 04 | (1) Bộ dữ liệu CodeTraceBench thuộc bài này. (2) Trajectory được chia thành các stage có thứ tự (tr. 6); nhãn bước gồm `incorrect` và `unuseful` (tr. 11). (3) Error-critical step là "the earliest decision that triggers the downstream cascade" (tr. 14). (4) Bài không nói error-critical step trùng với bước `incorrect` đầu tiên: khẳng định phủ định, căn cứ lượt đọc toàn văn tr. 1–23. | `docs/2026-10-23-related-work-v2/2604.11641-codetracer.md` | chưa xác minh |
