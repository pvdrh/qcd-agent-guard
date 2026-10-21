# B3 Dubey — môi trường và cách gọi code gốc

Ngày: 2026-10-21. Thuộc Task 10 của `plans/2026-10-21-p2-implementation.md` (`design.md` §4.3).

## Code và môi trường

- **Code:** `agent-trajectory-sentinel` @ `d756e2d509f7e01967aee43b713112ef29eb89ba`, clone vào `D:\paper_ai_data\ext\agent-trajectory-sentinel`. Cây làm việc sạch (`git status` rỗng).
- **venv:** `D:\paper_ai_data\envs\dubey-d756e2d`, Python 3.13.10, cài bằng uv theo `requirements-core.lock.txt` của tác giả.
- **sentence-transformers:** không cài. Với `use_sentence_transformers` = None hoặc False, tác giả dùng hash embedding (`derail/telemetry/adapter.py`, dòng 147–149). Embedding vì vậy tất định.

## API gọi tại commit này

- `episode_from_trace(steps, episode_id, tau=None, failure_class=None, severity=None, use_sentence_transformers=None, extended=False, grounding=False)`:
  - `extended=True` thêm kênh x (`CHANNEL_SLICES["x"] = EXT_SLICE`);
  - `validate_steps` kiểm kiểu từng trường của step.
- `Standardizer().fit(episodes)`: z-score theo chiều, trên các step của run khỏe.
- `ChannelMaxESNMonitor(standardizer, K=8, cusum=True, seed=0, name=..., channels=("e", "u", "m"), **esn_kwargs)`:
  - mỗi kênh có một `ESNEnsembleMonitor`, với seed = seed·100 + i;
  - `score_step` = max qua các kênh;
  - `esn_kwargs` gồm reservoir_size, spectral_radius, leak_rate, cusum_k, …
- `ESNEnsembleMonitor.score_episode_components(ep)["fused"]` trùng với luồng `score_step` (docstring của tác giả) và tự gọi `start_episode()`.

## Cách pipeline gọi (`qcd/dubey.py`, `qcd/dubey_runner.py`)

- Pipeline chính ghi request JSON vào một thư mục tạm riêng. Sau đó gọi `<venv>\Scripts\python.exe -I qcd/dubey_runner.py request.json response.json`.
- Runner tự chèn đường dẫn repo vào `sys.path` và chỉ gọi API Python ở trên, không dùng runner có tên dataset gắn cứng của tác giả.
- Lỗi trong venv được trả về kèm stderr (`RuntimeError`).
- Kiểm bằng `tests/test_dubey.py`:
  - kênh e+m và e+m+x;
  - thống kê bằng max của các kênh tại mọi bước;
  - 3 bước đầu bằng 0.

## pip freeze (venv)

```
anyio==4.15.1
certifi==2026.10.19
cloudpickle==3.1.2
colorama==0.4.6
contourpy==1.4.0
cycler==0.12.1
fonttools==4.67.0
h11==0.16.0
httpcore==1.0.9
httpx==0.28.1
idna==3.20
iniconfig==2.3.1
joblib==1.6.0
kiwisolver==1.5.1
matplotlib==3.11.0
narwhals==2.27.1
numpy==2.4.6
packaging==26.3
pandas==3.0.3
pillow==13.0.0
pluggy==1.7.0
pygments==2.21.0
pyparsing==3.3.3
pytest==9.1.0
python-dateutil==2.9.0.post0
scikit-learn==1.9.0
scipy==1.17.1
six==1.17.0
threadpoolctl==3.7.0
typing-extensions==4.16.0
tzdata==2026.5
```
