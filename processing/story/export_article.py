"""Export the Markdown manuscript to the reading page and illustrated PDF.

Dependencies: Pillow and reportlab. Run from any directory.
The manuscript is the single source for both exports.
"""
from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, KeepTogether, Flowable

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'docs/blog/listening-beneath-munkholmen.md'
INK = colors.HexColor('#102e39')
TEAL = colors.HexColor('#2f797d')
MUTED = colors.HexColor('#4e6268')
PAPER = colors.HexColor('#f6f4ed')


class PhotoBanner(Flowable):
    """Crop the displayed frame while retaining the original photograph."""
    def __init__(self, path, width, height):
        super().__init__()
        self.path, self.width, self.height = str(path), width, height

    def draw(self):
        iw, ih = PILImage.open(self.path).size
        scale = max(self.width / iw, self.height / ih)
        self.canv.saveState()
        clip = self.canv.beginPath()
        clip.rect(0, 0, self.width, self.height)
        self.canv.clipPath(clip, stroke=0)
        self.canv.drawImage(self.path, (self.width-iw*scale)/2, (self.height-ih*scale)/2,
                            width=iw*scale, height=ih*scale)
        self.canv.restoreState()


def inline(text, pdf=False):
    text = html.escape(text)
    if pdf:
        text = text.replace('–', '-').replace('—', '-').replace('‑', '-').replace('−', '-')
    def link(match):
        label, url = match.groups()
        if pdf:
            return f'<link href="{url}" color="#2f797d">{label}</link>' if url.startswith('https://') else label
        url = url.replace('../../site/', '')
        return f'<a href="{url}">{label}</a>'
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, text)
    text = re.sub(r'\*([^*]+)\*', r'<i>\1</i>' if pdf else r'<em>\1</em>', text)
    return text


def tokens():
    parts = SOURCE.read_text().strip().split('\n\n')
    index = 0
    while index < len(parts):
        block = parts[index]
        if block == '<!-- pagebreak -->':
            yield ('break', '')
        elif block.startswith('# '):
            yield ('title', block[2:])
        elif block.startswith('## '):
            yield ('heading', block[3:])
        elif block.startswith('> '):
            attribution = parts[index + 1]
            assert attribution.startswith('*') and attribution.endswith('*'), attribution
            yield ('quote', (block[2:], attribution[1:-1]))
            index += 1
        elif block.startswith('!['):
            match = re.fullmatch(r'!\[(.*?)\]\((.*?)\)', block)
            if not match:
                raise ValueError(block)
            caption = parts[index + 1]
            assert caption.startswith('*') and caption.endswith('*'), caption
            yield ('image', (match[1], match[2], caption[1:-1]))
            index += 1
        else:
            yield ('paragraph', block)
        index += 1


def page_decoration(canvas, doc):
    width, height = A4
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, width, height, fill=1, stroke=0)
    canvas.setFillColor(INK)
    canvas.setFont('Times-Roman', 15)
    canvas.drawString(49, height - 35, 'OceanStream')
    canvas.setFont('Helvetica', 7)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(width - 49, height - 33, 'FIELD NOTES   /   TRONDHEIM FJORD   /   APRIL 2026')
    canvas.setStrokeColor(colors.HexColor('#c8d2cc'))
    canvas.setLineWidth(.5)
    canvas.line(49, height - 46, width - 49, height - 46)
    canvas.line(49, 40, width - 49, 40)
    canvas.setFont('Helvetica', 7)
    canvas.drawString(49, 27, 'Listening beneath Munkholmen  |  Updated 12 December 2026')
    canvas.drawRightString(width - 49, 27, f'{doc.page:02d}')


def main():
    nodes = list(tokens())
    body = []
    prose_index = 0
    for kind, value in nodes:
        if kind == 'break':
            continue
        if kind == 'image':
            alt, path, caption = value
            web_path = path.replace('../../site/', '')
            if '/illustrations/' in web_path:
                web_path = str(Path(web_path).with_suffix('.svg'))
            body.append(f'<figure><img src="{web_path}" alt="{html.escape(alt)}"><figcaption>{inline(caption)}</figcaption></figure>')
        elif kind == 'quote':
            quote, attribution = value
            body.append(f'<figure class="mission-quote"><blockquote><p>{inline(quote)}</p></blockquote><figcaption>{inline(attribution)}</figcaption></figure>')
        elif kind == 'title':
            body.append(f'<h1>{inline(value)}</h1>')
        elif kind == 'heading':
            slug = re.sub(r'[^a-z0-9]+', '-', value.lower()).strip('-')
            body.append(f'<h2 id="{slug}">{inline(value)}</h2>')
        else:
            prose_index += 1
            css_class = ' class="article-deck"' if prose_index == 1 else ' class="article-meta"' if prose_index == 2 else ''
            body.append(f'<p{css_class}>{inline(value)}</p>')
    markup = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="An echosounder in the floor of the SINTEF OceanLab buoy off Trondheim, April 2026: how it got there, what it heard, and what we would do differently."><title>Listening beneath Munkholmen · OceanStream field note</title><link rel="stylesheet" href="styles.css"></head><body class="article-page"><header class="site-header"><a class="brand" href="index.html">OceanStream <span>Field notes</span></a><nav aria-label="Article navigation"><a href="index.html">Storymap ↗</a><a class="nav-download" href="assets/listening-beneath-munkholmen.pdf">Download PDF ↓</a></nav></header><main class="article"><div class="article-actions"><a href="index.html">← Explore the storymap</a><a href="assets/listening-beneath-munkholmen.pdf">Illustrated PDF ↓</a></div>'''
    (ROOT / 'site/article.html').write_text(markup + '\n'.join(body) + '</main><footer><a class="brand" href="index.html">OceanStream</a><p>Pine View Software AS · SINTEF Ocean AS<br>Co-funded by Akershus fylkeskommune</p></footer></body></html>\n')

    normal = ParagraphStyle('body', fontName='Times-Roman', fontSize=10.5, leading=14.2, textColor=INK, spaceAfter=10, allowWidows=0, allowOrphans=0)
    title = ParagraphStyle('title', fontName='Times-Roman', fontSize=34, leading=36, textColor=INK, spaceAfter=16)
    heading = ParagraphStyle('heading', fontName='Times-Roman', fontSize=22, leading=25, textColor=INK, spaceBefore=9, spaceAfter=13, keepWithNext=True)
    deck = ParagraphStyle('deck', parent=normal, fontName='Times-Italic', fontSize=14, leading=19, spaceAfter=13)
    meta = ParagraphStyle('meta', fontName='Helvetica', fontSize=7.5, leading=11, textColor=MUTED, spaceAfter=16)
    caption_style = ParagraphStyle('caption', fontName='Helvetica', fontSize=7.2, leading=10, textColor=MUTED, spaceBefore=6, spaceAfter=12)
    source_style = ParagraphStyle('source', parent=normal, fontSize=9, leading=12, spaceAfter=9)
    quote_style = ParagraphStyle('quote', parent=normal, fontName='Times-Italic', fontSize=12, leading=16, leftIndent=14, rightIndent=14, textColor=TEAL, spaceBefore=4, spaceAfter=6)
    attribution_style = ParagraphStyle('attribution', parent=caption_style, leftIndent=14, spaceBefore=0, spaceAfter=14)
    output = ROOT / 'output/pdf/listening-beneath-munkholmen.pdf'
    doc = SimpleDocTemplate(str(output), pagesize=A4, rightMargin=49, leftMargin=49, topMargin=64, bottomMargin=56,
                            title='Listening beneath Munkholmen', author='OceanStream', subject='Munkholmen EK80 field deployment, April 2026')
    story = []
    sources = False
    paragraph_number = 0
    for kind, value in nodes:
        if kind == 'break':
            story.append(PageBreak())
        elif kind == 'title':
            story.append(Paragraph(inline(value, True), title))
        elif kind == 'quote':
            quote, attribution = value
            story.append(KeepTogether([Paragraph(inline(quote, True), quote_style), Paragraph(inline(attribution, True), attribution_style)]))
        elif kind == 'heading':
            if value == 'Sources and credits':
                sources = True
            story.append(Paragraph(inline(value, True), heading))
        elif kind == 'image':
            alt, relative, caption = value
            path = (SOURCE.parent / relative).resolve()
            width, height = PILImage.open(path).size
            max_height = 138 if 'echograms' in str(path) else (205 if width > height else 450)
            if 'illustrations' in path.parts:
                max_height = 310
            scale = min(doc.width / width, max_height / height)
            img = Image(str(path), width * scale, height * scale)
            img.hAlign = 'CENTER'
            if 'photos' in str(path) and width > height:
                img = PhotoBanner(path, doc.width, 205)
            story.append(KeepTogether([img, Paragraph(inline(caption, True), caption_style)]))
        else:
            paragraph_number += 1
            style = deck if paragraph_number == 1 else meta if paragraph_number == 2 else source_style if sources else normal
            story.append(Paragraph(inline(value, True), style))
    doc.build(story, onFirstPage=page_decoration, onLaterPages=page_decoration)
    shutil.copyfile(output, ROOT / 'site/assets/listening-beneath-munkholmen.pdf')
    print(output)
    print(ROOT / 'site/article.html')


if __name__ == '__main__':
    main()
