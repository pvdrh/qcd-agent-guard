### Cấu hình đã chọn: các biến thể dùng LightGBM

Nguồn: `results/p3-tune/20261021-223406_seed0/params.json`, `results/p3-tune/20261022-000540_seed0/params.json`, `results/p4-ablate-tune/20261022-134500_seed0/params.json`, `results/p4-amend3-tune/20261026-113502_seed0/params.json`.

| Phương pháp, outer fold | c | δ | `num_leaves` | `learning_rate` | `n_estimators` | `min_child_samples` | `feature_fraction` | `bagging_fraction` | `lambda_l2` |
|---|---|---|---|---|---|---|---|---|---|
| M1, outer 0 | 3 | 0 | 15 | 0,1 | 600 | 50 | 1,0 | 0,7 | 0 |
| M1, outer 1 | ∞ | 0 | 31 | 0,1 | 100 | 20 | 1,0 | 1,0 | 0 |
| M1, outer 2 | ∞ | 0 | 15 | 0,03 | 600 | 20 | 1,0 | 1,0 | 1 |
| M1, outer 3 | 3 | 0 | 31 | 0,1 | 100 | 50 | 0,7 | 0,7 | 1 |
| M1, outer 4 | ∞ | 0 | 7 | 0,03 | 300 | 50 | 1,0 | 0,7 | 1 |
| A1, outer 0 | ∞ | 0 | 7 | 0,03 | 300 | 50 | 1,0 | 0,7 | 1 |
| A1, outer 1 | ∞ | 0 | 63 | 0,03 | 600 | 20 | 1,0 | 0,7 | 1 |
| A1, outer 2 | 3 | 0 | 15 | 0,1 | 600 | 50 | 1,0 | 0,7 | 0 |
| A1, outer 3 | ∞ | 0 | 63 | 0,03 | 300 | 50 | 0,7 | 0,7 | 10 |
| A1, outer 4 | ∞ | 0 | 7 | 0,03 | 300 | 50 | 1,0 | 0,7 | 1 |
| A2, outer 0 | 3 | 0 | 7 | 0,1 | 600 | 20 | 1,0 | 1,0 | 1 |
| A2, outer 1 | ∞ | 0 | 31 | 0,1 | 100 | 20 | 1,0 | 1,0 | 0 |
| A2, outer 2 | ∞ | 0 | 63 | 0,03 | 300 | 50 | 0,7 | 0,7 | 10 |
| A2, outer 3 | 3 | 0 | 7 | 0,1 | 600 | 20 | 1,0 | 1,0 | 1 |
| A2, outer 4 | 3 | 0 | 7 | 0,1 | 600 | 20 | 1,0 | 1,0 | 1 |
| A3, outer 0 | ∞ | 0 | 63 | 0,03 | 300 | 50 | 0,7 | 0,7 | 10 |
| A3, outer 1 | 3 | 0,5 | 63 | 0,1 | 100 | 20 | 1,0 | 0,7 | 10 |
| A3, outer 2 | ∞ | 0 | 7 | 0,03 | 300 | 50 | 1,0 | 0,7 | 1 |
| A3, outer 3 | 3 | 0 | 15 | 0,1 | 600 | 50 | 1,0 | 0,7 | 0 |
| A3, outer 4 | 3 | 0 | 31 | 0,1 | 100 | 50 | 0,7 | 0,7 | 1 |
| A1e, outer 0 | ∞ | 0 | 7 | 0,03 | 300 | 50 | 1,0 | 0,7 | 1 |
| A1e, outer 1 | 3 | 0 | 31 | 0,1 | 100 | 50 | 0,7 | 0,7 | 1 |
| A1e, outer 2 | ∞ | 0 | 63 | 0,03 | 600 | 20 | 1,0 | 0,7 | 1 |
| A1e, outer 3 | 3 | 0 | 15 | 0,1 | 100 | 50 | 1,0 | 0,7 | 0 |
| A1e, outer 4 | 3 | 0 | 15 | 0,1 | 600 | 50 | 1,0 | 0,7 | 0 |
| A1t, outer 0 | 3 | 0 | 31 | 0,1 | 100 | 50 | 0,7 | 0,7 | 1 |
| A1t, outer 1 | ∞ | 0 | 63 | 0,03 | 600 | 20 | 1,0 | 0,7 | 1 |
| A1t, outer 2 | ∞ | 0 | 63 | 0,03 | 600 | 20 | 1,0 | 0,7 | 1 |
| A1t, outer 3 | 3 | 0 | 15 | 0,1 | 600 | 50 | 1,0 | 0,7 | 0 |
| A1t, outer 4 | ∞ | 0 | 7 | 0,03 | 300 | 50 | 1,0 | 0,7 | 1 |
| M1k, outer 0 | 3 | 1 | 31 | 0,1 | 600 | 100 | 1,0 | 0,7 | 10 |
| M1k, outer 1 | ∞ | 0 | 63 | 0,03 | 300 | 50 | 0,7 | 0,7 | 10 |
| M1k, outer 2 | 3 | 0 | 15 | 0,1 | 600 | 50 | 1,0 | 0,7 | 0 |
| M1k, outer 3 | 3 | 1 | 15 | 0,1 | 300 | 100 | 0,7 | 0,7 | 0 |
| M1k, outer 4 | 3 | 1 | 63 | 0,1 | 300 | 20 | 0,7 | 1,0 | 1 |
| M1-out, outer 0 | ∞ | 0 | 15 | 0,03 | 600 | 20 | 1,0 | 1,0 | 1 |
| M1-out, outer 1 | ∞ | 0,5 | 15 | 0,1 | 100 | 100 | 0,7 | 1,0 | 10 |
| M1-out, outer 2 | ∞ | 0 | 7 | 0,03 | 300 | 50 | 1,0 | 0,7 | 1 |
| M1-out, outer 3 | 3 | 0 | 15 | 0,1 | 600 | 50 | 1,0 | 0,7 | 0 |
| M1-out, outer 4 | ∞ | 0 | 63 | 0,03 | 300 | 50 | 0,7 | 0,7 | 10 |

### Cấu hình đã chọn: M2

Nguồn: `results/p3-tune/20261021-223406_seed0/params.json`, `results/p3-tune/20261022-000540_seed0/params.json`, `results/p4-ablate-tune/20261022-134500_seed0/params.json`, `results/p4-amend3-tune/20261026-113502_seed0/params.json`.

| Phương pháp, outer fold | C | δ | c |
|---|---|---|---|
| M2, outer 0 | 0,1 | 0 | ∞ |
| M2, outer 1 | 1 | 0 | ∞ |
| M2, outer 2 | 1 | 0 | 3 |
| M2, outer 3 | 1 | 0 | 3 |
| M2, outer 4 | 0,1 | 0 | 3 |

### Cấu hình đã chọn: B2

Nguồn: `results/p3-tune/20261021-223406_seed0/params.json`, `results/p3-tune/20261022-000540_seed0/params.json`, `results/p4-ablate-tune/20261022-134500_seed0/params.json`, `results/p4-amend3-tune/20261026-113502_seed0/params.json`.

| Phương pháp, outer fold | p1 | Ước lượng |
|---|---|---|
| B2, outer 0 | 1,25 × p0 | theo scaffold |
| B2, outer 1 | 1,25 × p0 | gộp |
| B2, outer 2 | MLE | theo scaffold |
| B2, outer 3 | MLE | theo scaffold |
| B2, outer 4 | 1,25 × p0 | theo scaffold |

### Cấu hình đã chọn: B3

Nguồn: `results/p3-tune/20261021-223406_seed0/params.json`, `results/p3-tune/20261022-000540_seed0/params.json`, `results/p4-ablate-tune/20261022-134500_seed0/params.json`, `results/p4-amend3-tune/20261026-113502_seed0/params.json`.

| Phương pháp, outer fold | Kênh | K | reservoir | leak | spectral radius | `cusum_k` |
|---|---|---|---|---|---|---|
| B3, outer 0 | e+m+x | 8 | 256 | 0,1 | 0,8 | 1,0 |
| B3, outer 1 | e+m+x | 8 | 128 | 0,1 | 0,9 | 0,25 |
| B3, outer 2 | e+m | 8 | 128 | 0,1 | 0,9 | 0,25 |
| B3, outer 3 | e+m | 8 | 128 | 0,1 | 0,9 | 0,25 |
| B3, outer 4 | e+m | 8 | 128 | 0,1 | 0,9 | 0,25 |

### Cấu hình đã chọn: u_min của B4 theo scaffold

Nguồn: `results/p3-tune/20261021-223406_seed0/params.json`, `results/p3-tune/20261022-000540_seed0/params.json`, `results/p4-ablate-tune/20261022-134500_seed0/params.json`, `results/p4-amend3-tune/20261026-113502_seed0/params.json`.

| Phương pháp, outer fold | OpenHands | SWE-agent | Terminus2 | mini-SWE-agent |
|---|---|---|---|---|
| B4, outer 0 | 4 | 5 | 2 | 4 |
| B4, outer 1 | 2 | 5 | 2 | 4 |
| B4, outer 2 | 2 | 3 | 2 | 4 |
| B4, outer 3 | 2 | 2 | 2 | 4 |
| B4, outer 4 | 2 | 5 | 2 | 4 |
