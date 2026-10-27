"""Dựng trang báo cáo dữ liệu: nhúng table.csv của run data-splits, Bảng A2 (49 feature), các bảng chương 07 và các bảng RQ4 của P5 vào template.html.

Không tính số nào: trang tự xoay bảng từ dữ liệu nhúng; số ghi tay trong template đều ghi nguồn.
Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-26-bao-cao-du-lieu/scripts/make_report.py results/data-splits/<run> [--artifact <file>]
Ghi docs/2026-10-26-bao-cao-du-lieu/bao-cao-du-lieu.html; --artifact ghi thêm bản không khung trang để publish artifact.
"""
import csv
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))  # -I bỏ thư mục script khỏi sys.path; thư mục này đáng tin
from md_site import md_html  # noqa: E402


def md(s):
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(s, quote=False))
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)


def features():
    """Bảng A2 → ([kênh, feature, định nghĩa, thiếu khi], các định nghĩa chung và ghi chú quanh bảng), markdown → HTML."""
    lines = (ROOT / "manuscript/vi/phu-luc.md").read_text(encoding="utf-8").splitlines()
    i = lines.index("| Kênh | Feature | Định nghĩa | Thiếu khi |") + 2
    out = []
    while lines[i].startswith("|"):
        out.append([md(c.strip().replace("\\|", "|")) for c in re.split(r"(?<!\\)\|", lines[i])[1:-1]])
        i += 1
    assert sum(9 if "*" in r[1] else 1 for r in out) == 49, "Bảng A2 không còn đủ 49 feature"
    a = next(j for j, x in enumerate(lines) if x.startswith("Các định nghĩa chung"))
    b = next(j for j in range(i, len(lines)) if lines[j].startswith("###"))
    defs = [md(x[2:]) for x in lines[a + 1:i] if x.startswith("- ")] + [md(x) for x in lines[i:b] if x.strip()]
    return out, defs


def results():
    """Các bảng chương 07 dẫn tới (manuscript/tables/*.md), theo thứ tự xuất hiện, kèm chú thích của bản thảo → HTML."""
    out = []
    for line in (ROOT / "manuscript/vi/07-ket-qua.md").read_text(encoding="utf-8").splitlines():
        m = re.search(r"\(\[[^]]+\]\(\.\./tables/([a-z0-9-]+)\.md\)\)", line)
        if not m:
            continue
        cap = line[:m.start()].strip() if line.startswith("Bảng") else "Danh sách các ô mà phương pháp khác có số thuận chiều hơn M1 (mục 7.7)"
        body = md_html((ROOT / f"manuscript/tables/{m.group(1)}.md").read_text(encoding="utf-8"))
        out.append(f"<h3>{html.escape(cap.rstrip('.'))}</h3>" + body.replace("<h3>", "<h4>").replace("</h3>", "</h4>"))
    assert len(out) == 8, f"chương 07 dẫn {len(out)} bảng, không phải 8"
    return "\n".join(out)


def p5(*names):
    """Các bảng RQ4 (docs/2026-10-27-p5-results/bang.md) theo tên "Bảng N", nguyên văn → HTML."""
    secs = re.split(r"(?m)^## ", (ROOT / "docs/2026-10-27-p5-results/bang.md").read_text(encoding="utf-8"))[1:]
    out = [md_html("### " + s) for s in secs if s.split(" — ", 1)[0] in names]
    assert len(out) == len(names), f"bang.md thiếu bảng trong {names}"
    return "\n".join(out).replace("<p>Nguồn: ", "<p>Nguồn (<code>docs/2026-10-27-p5-results/bang.md</code>): ")


def main(run, artifact=None):
    run = pathlib.Path(run)
    with open(run / "table.csv", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    cols, body = rows[0], rows[1:]
    num = {"outer", "runs", "tasks", "steps", "pos_steps"}
    feats, defs = features()
    data = {"columns": cols, "rows": [[int(v) if c in num else v for c, v in zip(cols, r)] for r in body], "features": feats, "defs": defs,
            "run": run.as_posix().split("results/", 1)[-1], **{k: v for k, v in json.loads((run / "params.json").read_text(encoding="utf-8")).items()
                                                               if k in ("code_commit", "code_dirty", "finished_at", "input_sha256")}}
    page = (HERE / "template.html").read_text(encoding="utf-8").replace("__RESULTS__", results())
    page = page.replace("__P5_SPLIT__", p5("Bảng 1")).replace("__P5_RES__", p5("Bảng 3", "Bảng 8", "Bảng 10", "Bảng 11"))
    page = page.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    out = HERE.parent / "bao-cao-du-lieu.html"
    out.write_text('<!DOCTYPE html>\n<html lang="vi">\n<meta charset="UTF-8">\n'
                   '<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">\n' + page, encoding="utf-8")
    print(out)
    if artifact:  # bản publish: không khung trang, nền tảng artifact tự bọc
        pathlib.Path(artifact).write_text(page, encoding="utf-8")
        print(artifact)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[3] if sys.argv[2:3] == ["--artifact"] else None)
