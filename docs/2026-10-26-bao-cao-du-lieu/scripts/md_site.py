"""Đổi các file markdown của một báo cáo thành trang HTML để publish artifact, nội dung giữ nguyên văn.

File đầu là trang chính (không khung trang, nền tảng artifact tự bọc); các file sau là trang đầy đủ, publish qua `files`.
Mỗi trang có thanh điều hướng tới các trang còn lại.
  python -I -X utf8 docs/2026-10-26-bao-cao-du-lieu/scripts/md_site.py <thư mục ra> "<tiêu đề>" <chính.md> [<phụ.md> ...]
"""
import pathlib
import re
import sys

import markdown

CSS = """<style>
  *, *::before, *::after { box-sizing: border-box; }
  :root { --paper: #ffffff; --paper-2: #f6f6f4; --ink: #111111; --muted: #555555; --rule: rgba(0,0,0,0.12); --accent: #b2182b;
    --font: Arial, Helvetica, sans-serif; --mono: Consolas, "SFMono-Regular", Menlo, monospace; }
  @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
    --paper: #16171a; --paper-2: #1f2125; --ink: #ececec; --muted: #a9adb3; --rule: rgba(255,255,255,0.14); --accent: #ef6b78; color-scheme: dark; } }
  :root[data-theme="dark"] { --paper: #16171a; --paper-2: #1f2125; --ink: #ececec; --muted: #a9adb3; --rule: rgba(255,255,255,0.14); --accent: #ef6b78; color-scheme: dark; }
  body { margin: 0; font-family: var(--font); background: var(--paper); color: var(--ink); line-height: 1.55; font-size: 15px; padding-block: 2rem 4rem;
    padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
  main { max-width: 1080px; margin: 0 auto; }
  h1 { font-size: 1.7rem; font-weight: 400; text-wrap: balance; } h2 { font-size: 1.2rem; margin-top: 2.2rem; text-wrap: balance; } h3 { font-size: 1rem; }
  p, li { max-width: 86ch; } li { margin-bottom: .2rem; }
  code { font-family: var(--mono); font-size: .86em; background: var(--paper-2); padding: 0 .25em; border-radius: 3px; overflow-wrap: anywhere; }
  .scroll { overflow-x: auto; margin: .6rem 0 1rem; }
  table { border-collapse: collapse; font-size: .8rem; font-variant-numeric: tabular-nums; }
  th, td { padding: .3rem .55rem; border-bottom: 1px solid var(--rule); text-align: left; vertical-align: top; }
  thead th { color: var(--muted); border-bottom: 1.5px solid var(--ink); }
  nav { display: flex; flex-wrap: wrap; gap: .4rem 1rem; font-size: .82rem; padding-bottom: .8rem; border-bottom: 1px solid var(--rule); margin-bottom: 1rem; }
  nav a { color: var(--accent); } nav b { color: var(--ink); }
  a:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  .src { font-size: .78rem; color: var(--muted); }
</style>"""


def md_html(text):
    """Markdown → HTML. Danh sách lồng thụt 2 dấu cách được nhân đôi (Python-Markdown cần 4); chèn dòng trống trước danh sách dính đoạn văn."""
    text = re.sub(r"(?m)^( +)(?=\S)", lambda m: m.group(1) * 2, text)
    text = re.sub(r"(?m)^((?![-*] |\d+\. |\s|\|).+)\n(?=[-*] |\d+\. )", r"\1\n\n", text)
    out = markdown.markdown(text, extensions=["tables"])
    return out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


def main(out_dir, title, *mds):
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    pages = [(pathlib.Path(m), "./" if i == 0 else pathlib.Path(m).stem + ".html") for i, m in enumerate(mds)]
    for i, (src, href) in enumerate(pages):
        nav = "<nav>" + "".join(f"<b>{p.name}</b>" if j == i else f'<a href="{h}">{p.name}</a>' for j, (p, h) in enumerate(pages)) + "</nav>"
        note = f'<p class="src">Bản HTML nguyên văn của <code>{src.as_posix()}</code>.</p>'
        body = f"<main>{nav}{note}{md_html(src.read_text(encoding='utf-8'))}</main>"
        if i == 0:
            page = f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n{CSS}\n{body}\n'
            name = src.stem + ".html"
        else:
            page = (f'<!DOCTYPE html>\n<html lang="vi">\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0, '
                    f'viewport-fit=cover">\n<title>{title} — {src.name}</title>\n{CSS}\n{body}\n')
            name = href
        (out_dir / name).write_text(page, encoding="utf-8")
        print(out_dir / name)


if __name__ == "__main__":
    main(*sys.argv[1:])
