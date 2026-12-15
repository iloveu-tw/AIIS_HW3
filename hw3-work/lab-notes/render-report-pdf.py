"""Render the approved HW3 Markdown report as a self-contained PDF."""

from pathlib import Path
import re

import fitz
import mistune


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "hw3-work/submission/final-security-report.md"
OUTPUT = SOURCE.with_suffix(".pdf")
PAGE = fitz.paper_rect("a4")
CONTENT = fitz.Rect(45, 43, PAGE.width - 45, PAGE.height - 48)


def image_to_archive_path(match: re.Match[str]) -> str:
    alt, target = match.groups()
    path = (SOURCE.parent / target).resolve()
    if not path.is_file() or not path.is_relative_to(ROOT):
        raise ValueError(f"Invalid report image: {target}")
    return f"![{alt}]({path.relative_to(ROOT).as_posix()})"


markdown = re.sub(
    r"!\[([^\]]*)\]\(([^)]+)\)",
    image_to_archive_path,
    SOURCE.read_text(encoding="utf-8"),
)
html = mistune.create_markdown(renderer="html", plugins=["table"])(markdown)
html = re.sub(r"<img ([^>]+)>", r'<img \1 width="490">', html)
section_start = '<h2>八、功能驗收、限制與結論</h2>'
first, last = html.split(section_start, maxsplit=1)

css = """
body { font-family: sans-serif; font-size: 10pt; line-height: 1.46; color: #1a2940; }
h1 { font-size: 19pt; color: #10243c; margin: 0 0 12pt; }
h2 { font-size: 13.5pt; color: #0b6659; margin: 18pt 0 7pt; }
h3 { font-size: 11pt; color: #263e5b; margin: 13pt 0 6pt; }
p { margin: 0 0 8pt; }
blockquote { margin: 10pt 0; padding: 6pt 10pt; background: #eef4f7; border-left: 3pt solid #0b846d; }
blockquote p { margin: 0; }
table { width: 100%; border-collapse: collapse; margin: 8pt 0 11pt; font-size: 7.8pt; }
th { background: #e7eff3; font-weight: bold; }
th, td { border: 0.6pt solid #c8d5df; padding: 4pt; vertical-align: top; }
tr:nth-child(even) { background: #f7fafc; }
code { font-family: monospace; font-size: 8.6pt; background: #f0f3f6; }
img { display: block; margin: 7pt auto; }
em { color: #52657b; }
strong { color: #10243c; }
a { color: #096c88; }
ul { margin: 3pt 0 9pt; padding-left: 19pt; }
li { margin-bottom: 3pt; }
"""

document = fitz.open()
for fragment in (first, section_start + last):
    story = fitz.Story(fragment, user_css=css, archive=fitz.Archive(str(ROOT)))
    part = story.write_with_links(lambda *_: (PAGE, CONTENT, fitz.Identity))
    document.insert_pdf(part)
for number, page in enumerate(document, start=1):
    page.insert_text(
        (CONTENT.x0, PAGE.height - 25),
        f"AIIS HW3  |  2026-12-15  |  {number}/{len(document)}",
        fontsize=8,
        color=(0.38, 0.46, 0.55),
    )
document.set_metadata({"title": "AIIS HW3 台灣氣象網站安全掃描與修補報告"})
document.save(OUTPUT, garbage=4, deflate=True)
print(f"{OUTPUT}: {len(document)} pages")
