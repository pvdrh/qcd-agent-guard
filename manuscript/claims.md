# Claim — số được ghim vào hàng nguồn

Mỗi dòng ghim một chuỗi số của bản thảo vào đúng một hàng nguồn (plan `plans/2026-10-23-arxiv-v1.md`, Task 1).

- **Tệp:** tên tệp chứa chuỗi, ví dụ `07-ket-qua.md`.
- **Run:** `e1` (E1, `results/p4-eval/20261022-201757_seed0`), `e2` (E2, `results/p4-latency/20261022-202514_seed0`), `p3` (P3 final, `results/p3-final/20261022-003359_seed0`); hoặc đường dẫn một tệp văn bản nguồn, khi đó Mẫu phải có nguyên văn trong tệp đó.
- **Lọc:** các cặp `cột=giá trị` cách nhau bằng dấu chấm phẩy; phải lọc ra đúng 1 hàng của `table.csv`.
- **Mẫu:** chuỗi kỳ vọng; `{cột}` điền 3 chữ số thập phân, `{cột:5}` điền 5 chữ số, `{cột:i}` điền số nguyên có dấu chấm hàng nghìn.

`check_numbers.py` báo lỗi khi lọc không ra đúng 1 hàng, hoặc khi chuỗi kỳ vọng không có trong Tệp. Mọi số ở `00-tom-tat.md`, `01-mo-dau.md`, `10-ket-luan.md` phải có claim; các số chính của chương 07, 08 cũng nên có.

| Tệp | Run | Lọc | Mẫu |
|---|---|---|---|
