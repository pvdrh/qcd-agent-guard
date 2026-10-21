"""P2 (#15): đo quy tắc ảnh chụp màn hình Terminus2 trên mọi step có observation. Chỉ đọc traj_id, k, command, obs (không cột nhãn).

Terminus2 không có exit code, nên p_err = mẫu lỗi thực thi (exec_error) trên phần output mới. Ba quy tắc:
- B: trừ observation không rỗng ngay trước (bản duyệt, code f6b57bf);
- A: trừ màn hình gần nhất + output mới từ sau nó (review cuối, ff46496);
- C: như A, nhưng màn hình còn echo lệnh của step thì chỉ lấy các dòng sau echo cuối (quy tắc chốt, #15).
Step có p_err B = 1, A = 0 được phân loại theo vị trí dòng lỗi trên màn hình (heuristic, hàm `classify`), rồi đối chiếu với C.

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-21-p2-design/scripts/screen_rule.py data/processed/codetracebench-aa213b8
Ghi results/p2-screen-rule/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt.
"""
import datetime, hashlib, json, os, pathlib, platform, subprocess, sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
import pandas as pd

from qcd.features import PREV_OBS_MAX
from qcd.textops import PROMPT, SCREEN_MARKER, exec_error, scan_text

first = lambda c: next((l.strip() for l in (c or "").split("\n") if l.strip()), "")


def classify(i, cmds, obss, ta, tb):
    """Vị trí các dòng lỗi mà A trừ còn B giữ. Còn echo lệnh của step: lỗi sau echo là mới. Không còn echo: lỗi trên dòng prompt
    cuối là cũ; lỗi dưới nó (hoặc cả màn hình khi không có prompt) thuộc lệnh gần nhất: do step này gõ → mới; step đang chờ →
    cũ nếu dòng đã hiện ở observation nào từ lúc lệnh bắt đầu, không thì mới."""
    lines = obss[i].replace("\r\n", "\n").split("\n")
    err = [l for l in Counter(tb.split("\n")) - Counter(ta.split("\n")) if exec_error(l + "\n")]  # "Error:" cuối dòng cần \n
    pos = [j for j, l in enumerate(lines) if l in err]
    anchors = [(j, m.group(1)) for j, l in enumerate(lines) if (m := PROMPT.match(l))]
    f = first(cmds[i])[:25]
    own = max((j for j, c in anchors if f and c.startswith(f)), default=None)
    if own is not None:
        return "echo: lỗi mới sau echo" if any(exec_error(l + "\n") for l in lines[own + 1:]) else "echo: chỉ lỗi cũ trên echo"
    e, c = anchors[-1] if anchors else (-1, None)
    if pos and all(p < e for p in pos):
        return "không echo: lỗi cũ trên prompt cuối"
    ok = (lambda g: c[:20] in g or g[:20] in c[:25]) if c else (lambda g: True)
    r = next((j for j in range(i, -1, -1) if first(cmds[j]) and ok(first(cmds[j]))), None)
    if r is None:
        return "không xác định"
    if r == i:
        return "không echo: lỗi mới của lệnh step này"
    seen = any(l.rstrip() and l.rstrip() in (obss[j] or "") for l in err for j in range(r, i))
    return "không echo: lỗi cũ của lệnh đang chạy" if seen else "không echo: lỗi mới của lệnh đang chạy"


def main(processed):
    path = os.path.join(processed, "steps.parquet")
    steps = pd.read_parquet(path, columns=["traj_id", "k", "command", "obs"],
                            filters=[("traj_id", ">=", "terminus2"), ("traj_id", "<", "terminus3")]).sort_values(["traj_id", "k"])
    n_obs = n_screen = 0
    pos = Counter()
    flips, other = Counter(), Counter()
    for _, g in steps.groupby("traj_id", sort=False):
        cmds, obss = list(g.command.fillna("")), list(g.obs.fillna(""))
        pa = pb = ""
        for i, (cmd, obs) in enumerate(zip(cmds, obss)):
            if not obs:
                continue
            n_obs += 1
            n_screen += SCREEN_MARKER in obs
            ta, tb, tc = scan_text(obs, pa), scan_text(obs, pb), scan_text(obs, pa, cmd)
            ea, eb, ec = (int(exec_error(t)) for t in (ta, tb, tc))
            pos.update({"B": eb, "A": ea, "C": ec})
            if eb and not ea:
                flips[(classify(i, cmds, obss, ta, tb), ec)] += 1
            elif ea != ec:
                other[f"A={ea},C={ec}"] += 1
            tail = obs[-PREV_OBS_MAX:]  # cập nhật như Tracker.update
            pa = (tail if SCREEN_MARKER in obs or not pa else pa + "\n" + tail)[-PREV_OBS_MAX:]
            pb = tail
    rows = [("terminus2", "all", "steps_with_obs", n_obs), ("terminus2", "all", "screen_obs", n_screen)]
    rows += [("p_err_positive", rule, "count", pos[rule]) for rule in "BAC"]
    rows += [("flips_B1_A0", cls, f"C={ec}", n) for (cls, ec), n in sorted(flips.items())]
    rows += [("other_A_ne_C", "all", k, n) for k, n in sorted(other.items())]
    res = pathlib.Path("results", "p2-screen-rule", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
    res.mkdir(parents=True)
    pd.DataFrame(rows, columns=["section", "scope", "metric", "value"]).to_csv(res / "table.csv", index=False)
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()
    (res / "params.json").write_text(json.dumps({
        "processed": processed, "scaffold": "Terminus2 (mọi run, không lọc include)", "columns_read": ["traj_id", "k", "command", "obs"],
        "inputs_sha256": {"steps.parquet": hashlib.sha256(open(path, "rb").read()).hexdigest()}, "prev_obs_max": PREV_OBS_MAX,
        "code_commit": git("rev-parse", "HEAD"), "code_dirty": bool(git("status", "--porcelain", "qcd", __file__))},
        indent=2, ensure_ascii=False), encoding="utf-8")
    (res / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npandas={pd.__version__}\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    print(main(sys.argv[1]))
