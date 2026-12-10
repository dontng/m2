"""核查385张题图、白边和全仓Markdown显示尺寸。
"""
import hashlib
import json
import re
from urllib.parse import urlsplit, parse_qs
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
# 题图按 2 倍图截取，正文 16px 时 1:1 显示：1440 / 29 * 16 = 794px
DISPLAY_DIVISOR = 29.0


def main():
    manifest = json.loads((ROOT / 'data/image-display.json').read_text(encoding='utf-8'))
    assert manifest['canvas_width'] == 1440
    assert manifest['display_width'] == round(1440 * 16 / DISPLAY_DIVISOR) == 794
    images = manifest['images']
    assert len(images) == 385

    chapter_files = sorted([*ROOT.glob('calculus/*.md'), *ROOT.glob('linear-algebra/*.md')])
    chapter_set = set(chapter_files)
    chapter_refs = {}

    md_files = sorted(
        p for p in REPO.rglob('*.md')
        if '.git' not in p.parts and 'node_modules' not in p.parts
    )
    embedded_files = 0
    total_tags = 0

    for md in md_files:
        tags = [
            tag for tag in re.findall(r'<img\b[^>]*>', md.read_text(encoding='utf-8'))
            if '/bank/' in tag
        ]
        if not tags:
            continue
        embedded_files += 1
        for tag in tags:
            src_match = re.search(r'src="([^"]+)"', tag)
            assert src_match, (md, tag)
            src = src_match[1]
            parts = urlsplit(src)
            if md in chapter_set:
                match = re.fullmatch(r'\.\./bank/(\d{4})/q(\d{2})\.png', parts.path)
            else:
                match = re.fullmatch(r'(?:\.\./)+chapters/bank/(\d{4})/q(\d{2})\.png', parts.path)
            assert match, (md, src)
            key = f'{match[1]}-{match[2]}'
            item = images[key]
            assert item['canvas_width'] == 1440 and item['display_width'] == 794, key
            assert parse_qs(parts.query).get('v') == [item['sha256'][:12]], (md, key, 'stale image version')
            assert (md.parent / parts.path).resolve() == (ROOT / item['path']).resolve(), (md, src)
            width_px = round(item['canvas_width'] * 16 / DISPLAY_DIVISOR)
            width_em = round(item['canvas_width'] / DISPLAY_DIVISOR, 2)
            assert f'width="{width_px}"' in tag and f'width: {width_em:g}em;' in tag, (md, key, tag)
            total_tags += 1
            if md in chapter_set:
                chapter_refs[key] = chapter_refs.get(key, 0) + 1

    assert len(chapter_files) == 25 and set(chapter_refs) == set(images)
    assert all(n == 1 for n in chapter_refs.values())

    for key, item in images.items():
        path = ROOT / item['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], key
        with Image.open(path) as opened:
            im = opened.convert('RGB')
        w, h = item['original_size']
        assert im.size == (1440, h), key
        if w < 1440:
            padding = im.crop((w, 0, 1440, h))
            assert ImageChops.difference(padding, Image.new('RGB', padding.size, 'white')).getbbox() is None, key
        gray = im.convert('L')
        box = gray.point(lambda v: 255 if v < 236 else 0).getbbox()
        assert box and min(box[0], box[1], im.width-box[2], im.height-box[3]) >= 10, key

    for year in range(2010, 2027):
        source = manifest['sources'][str(year)]
        src_files = dict(
            html=(f'exams/years/{year}.html', True),
            css=('exams/assets/exam.css', True),
            js=('exams/assets/exam.js', True),
            serif=('exams/assets/exam-song.otf', False),
            sans=('exams/assets/exam-hei.otf', False),
        )
        for kind, (rel, is_text) in src_files.items():
            raw = (REPO / rel).read_bytes()
            if is_text:
                raw = raw.replace(b'\r\n', b'\n')
            assert hashlib.sha256(raw).hexdigest() == source[kind], (year, kind, 'stale source')
    print(f'PASS: {embedded_files}份Markdown（25章385个唯一引用 + 其余{total_tags - 385}个引用，共{total_tags}个）；尺寸、哈希、纯白补边一致。')


if __name__ == '__main__':
    main()
