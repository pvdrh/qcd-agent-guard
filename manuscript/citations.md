# Trạng thái citation của bản arXiv v1

Mỗi tài liệu được trích có đúng một dòng.

- Claude thêm dòng với trạng thái "chưa xác minh". Chỉ user đổi trạng thái thành "user đã tra (YYYY-MM-DD)", sau khi tự tra (CLAUDE.md §1).
- Cột "Bài viết nói gì" ghi mọi điều bản thảo khẳng định về tài liệu, kèm trang của câu gốc trong ghi chú đọc full text.
- `check_numbers.py` kiểm mọi khóa trích dẫn của bản thảo đều có ở đây và trong `refs.bib`, và đếm số dòng "chưa xác minh".

| Khóa | Tài liệu (tác giả, năm, tiêu đề, nơi đăng, phiên bản) | Link / DOI | Chương | Bài viết nói gì (kèm trang) | Ghi chú đọc | Trạng thái |
|---|---|---|---|---|---|---|
