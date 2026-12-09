"""核查385张题图、白边和Markdown显示尺寸。
"""
import hashlib
import json
import re
from urllib.parse import urlsplit, parse_qs
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / 'data/image-display.json').read_text())
    images = manifest['images']
    assert len(images) == 385
    refs = {}
    files = sorted([*ROOT.glob('calculus/*.md'), *ROOT.glob('linear-algebra/*.md')])
    for md in files:
        for tag in re.findall(r'<img\b[^>]*>', md.read_text()):
            if 'src="../bank/' not in tag:
                continue
            src = re.search(r'src="([^"]+)"', tag)[1]
            parts = urlsplit(src)
            m_key = re.search(r'bank/(\d{4})/q(\d{2})\.png$', parts.path)
            assert m_key, (md, src)
            key = f'{m_key.group(1)}-{m_key.group(2)}'
            assert (md.parent / parts.path).resolve() == (ROOT / images[key]['path']).resolve()
            w = images[key]['original_size'][0]
            expected_w = round(w * 16 / 28)
            expected_em = f'{w / 28:.2f}em'
            assert f'width="{expected_w}"' in tag and f'width: {expected_em};' in tag, (md, key, tag)
            refs[key] = refs.get(key, 0) + 1
    assert len(files) == 25 and set(refs) == set(images)
    assert all(n == 1 for n in refs.values())
    for key, item in images.items():
        path = ROOT / item['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], key
        with Image.open(path) as opened:
            im = opened.convert('RGB')
        w, h = item['original_size']
        assert im.size == (w, h) and w <= 1440, key
        gray = im.convert('L')
        box = gray.point(lambda v: 255 if v < 236 else 0).getbbox()
        assert box and min(box[0], box[1], im.width-box[2], im.height-box[3]) >= 10, key
    for year in range(2010, 2027):
        source = manifest['sources'][str(year)]
        files = dict(html=f'exams/years/{year}.html', css='exams/assets/exam.css', js='exams/assets/exam.js', serif='exams/assets/exam-song.otf', sans='exams/assets/exam-hei.otf')
        for kind, rel in files.items():
            assert hashlib.sha256((ROOT.parent / rel).read_bytes()).hexdigest() == source[kind], (year, kind, 'stale source')
    print('PASS: 25章、385个唯一引用；尺寸、哈希、白边边距与源文件一致。')


if __name__ == '__main__':
    main()
