"""Dựng PDF hai cột (IEEEtran) từ một thư mục Markdown của bản thảo.

Chạy từ gốc repo:
  python -X utf8 manuscript/scripts/build_pdf.py manuscript/en-short/main
Đọc <src>/[0-9]*.md rồi <src>/appendix*.md theo thứ tự tên file; ghi manuscript/build/<đường dẫn nối bằng ->.pdf
(vd. en-short-main.pdf).
Chú thích bảng/hình viết "Table \\ref{tab:x}. ..." / "Figure \\ref{fig:x}. ... File: `figures/x.svg`."
được đánh số theo thứ tự xuất hiện. Cần pandoc, latexmk + xelatex (MiKTeX) và Edge (đổi SVG sang PDF).
"""
import re
import subprocess
import sys
import time
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
ROOT = Path(__file__).resolve().parents[2]

META = r"""---
title: "{prefix}Calibration Choices Decide Whether an LLM Monitor Beats Cheap Detectors on Coding-Agent Runs: An Empirical Study with One LLM Monitor on CodeTraceBench"
documentclass: IEEEtran
classoption: [journal]
mainfont: TeX Gyre Termes
mathfont: TeX Gyre Termes Math
header-includes:
  - \usepackage[numbers,sort&compress]{natbib}
  - \usepackage{adjustbox}
  - \usepackage{stfloats}
---
"""


def svg_to_pdf(svg, pdf, build):
    w, h = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg.read_text(encoding="utf-8")).groups()
    html = build / f"{svg.stem}.html"
    html.write_text(f'<!doctype html><meta charset="utf-8"><style>@page{{size:{w}px {h}px;margin:0}}'
                    f'html,body{{margin:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>'
                    + svg.read_text(encoding="utf-8"), encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={build / 'edge'}", f"--print-to-pdf={pdf}", html.as_uri()], check=True)
    for _ in range(60):  # msedge.exe có thể thoát trước tiến trình con ghi PDF
        if pdf.exists() and pdf.stat().st_size:
            return
        time.sleep(0.5)
    raise RuntimeError(f"Edge không ghi được {pdf}")


def to_markdown(src, build):
    files = sorted(src.glob("[0-9]*.md")) + sorted(src.glob("appendix*.md"))
    text = "\n\n".join(p.read_text(encoding="utf-8") for p in files)
    caps = re.findall(r"^(Table|Figure) \\ref\{([^}]+)\}\.", text, flags=re.M)
    num, seen = {}, {"Table": 0, "Figure": 0}
    for kind, key in caps:
        if key not in num:
            seen[kind] += 1
            num[key] = seen[kind]
    missing = set(re.findall(r"\\ref\{([^}]+)\}", text)) - set(num)
    assert not missing, f"ref không có chú thích: {missing}"
    text = re.sub(r"^(Table|Figure) \\ref\{([^}]+)\}\.", lambda m: f"**{m[1]} {num[m[2]]}.**", text, flags=re.M)
    text = re.sub(r"\\ref\{([^}]+)\}", lambda m: str(num[m[1]]), text)

    def figure(m):
        svg = src / m[2]
        svg_to_pdf(svg, build / f"{svg.stem}.pdf", build)
        return ("```{=latex}\n\\begin{figure*}[t]\\centering"
                f"\\includegraphics[width=\\textwidth]{{{svg.stem}.pdf}}\n```\n\n{m[1]}\n\n"
                "```{=latex}\n\\end{figure*}\n```")
    text = re.sub(r"^(\*\*Figure \d+\.\*\*.*?) File: `([^`]+\.svg)`\.", figure, text, flags=re.M)
    return text + "\n\n```{=latex}\n\\bibliographystyle{IEEEtranN}\n\\bibliography{refs}\n```\n"


def floats(tex):
    """longtable không chạy ở chế độ hai cột: đổi thành table/table* và kéo chú thích đứng trước vào float."""
    pat = re.compile(r"(\\textbf\{Table \d+\.\}.*?)\n\n\{\\def\\LTcaptype\{none\}.*?\n"
                     r"\\begin\{longtable\}\[\]\{(.*?)\}\n(.*?)\\end\{longtable\}\n\}", re.S)

    def repl(m):
        cap, spec, body = m.groups()
        body = re.sub(r"^\\end(head|firsthead|foot|lastfoot)\n", "", body, flags=re.M)
        body = body.replace("\\bottomrule\\noalign{}\n", "") + "\\bottomrule\n"
        env = "table" if spec.count("l") + spec.count("r") + spec.count("c") <= 4 else "table*"
        width = "\\columnwidth" if env == "table" else "\\textwidth"
        return (f"\\begin{{{env}}}[t]\\footnotesize\\raggedright {cap}\\par\\smallskip\\centering\n"
                f"\\begin{{adjustbox}}{{max width={width}}}\\begin{{tabular}}{{{spec}}}\n{body}"
                f"\\end{{tabular}}\\end{{adjustbox}}\n\\end{{{env}}}")
    tex, n = pat.subn(repl, tex)
    assert "longtable}[]" not in tex.split("\\begin{document}")[1], "còn longtable chưa đổi"
    return tex, n


def main(src):
    src = Path(src).resolve()
    name = "-".join(src.relative_to(ROOT / "manuscript").parts)
    build = ROOT / "manuscript" / "build" / name
    build.mkdir(parents=True, exist_ok=True)
    # Tài liệu bổ sung: một cột, để longtable và bảng chữ dài tự xuống dòng.
    supp = src.name == "supplement"
    meta = META.replace("{prefix}", "Supplementary Material: " if supp else "")
    if supp:
        meta = meta.replace("classoption: [journal]", "classoption: [journal, onecolumn]")
    (build / "paper.md").write_text(meta + to_markdown(src, build), encoding="utf-8")
    (build / "refs.bib").write_bytes((ROOT / "manuscript" / "refs.bib").read_bytes())
    subprocess.run(["pandoc", "paper.md", "-f", "markdown+lists_without_preceding_blankline", "--shift-heading-level-by=-1",
                    *([] if supp else ["--columns=10000"]), "-t", "latex", "-s", "-o", "paper.tex"], cwd=build, check=True)
    tex = (build / "paper.tex").read_text(encoding="utf-8")
    tex, n = (tex, 0) if supp else floats(tex)
    (build / "paper.tex").write_text(tex, encoding="utf-8")
    subprocess.run(["latexmk", "-xelatex", "-interaction=nonstopmode", "-halt-on-error", "paper.tex"],
                   cwd=build, check=True, stdout=subprocess.DEVNULL)
    log = (build / "paper.log").read_text(encoding="utf-8", errors="replace")
    pages = re.search(r"Output written on paper\.xdv \((\d+) pages", log)[1]
    out = build.parent / f"{name}.pdf"
    out.write_bytes((build / "paper.pdf").read_bytes())
    print(f"{out}: {pages} trang, {n} bảng; ký tự thiếu: {log.count('Missing character')}; "
          f"citation chưa định nghĩa: {log.count('Citation `')}")


if __name__ == "__main__":
    main(*sys.argv[1:])
