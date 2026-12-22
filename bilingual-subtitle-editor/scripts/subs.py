"""Deterministic preparation, validation and export for bilingual UTF-8 SRT."""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[1] / 'config.json'
STAMP = r'\d{2,}:[0-5]\d:[0-5]\d,\d{3}'
TIMING = re.compile(fr'({STAMP})[ \t]+-->[ \t]+({STAMP})')
BAD = re.compile(r'<[^>]+>|\\[Nn"]|[\x00-\x1f\u200b\ufeff\ufffd]|\[(?:TODO|FIXME|EN không rõ)\]', re.I)
try:
    from PIL import ImageFont
    FONT = ImageFont.truetype('arial.ttf', 56)
    FONT.getlength('Việt')
except (ImportError, OSError, AttributeError):
    FONT = None


def worker_model():
    model = json.loads(CONFIG.read_text('utf-8-sig'))['WORKER_MODEL']
    if (
        not isinstance(model, str)
        or not model.strip()
        or model != model.strip()
        or model == 'WORKER_MODEL'
        or re.search(r'[\x00-\x1f\x7f]', model)
    ):
        raise ValueError('WORKER_MODEL phải là tên hiển thị hoặc ID model Antigravity hợp lệ (ví dụ: Gemini Helium (Medium))')
    return model


def ms(stamp):
    h, m, s, frac = map(int, re.split('[:,]', stamp))
    return ((h * 60 + m) * 60 + s) * 1000 + frac


@dataclass(frozen=True)
class Cue:
    num: int
    start: int
    end: int
    en: str
    vi: str
    pos: int
    time: str


def parse(data, name):
    # Retain all separators and the original BOM for exact reconstruction.
    lines = re.split(r'(\r\n|\n|\r)', data.decode('utf-8'))
    rows = []
    i = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 2
            continue
        index = lines[i].removeprefix('\ufeff').strip() if i == 0 else lines[i].strip()
        timing = TIMING.fullmatch(lines[i+2].strip()) if i+2 < len(lines) else None
        if not index.isdecimal() or not timing or i+6 >= len(lines) or not lines[i+4].strip() or (i+8 < len(lines) and lines[i+8].strip()):
            raise ValueError(f'{name}, dòng {i//2+1}: cần số, thời gian, một dòng Anh và một dòng Việt')
        a, b = map(ms, timing.groups())
        if b <= a or (rows and int(index) <= rows[-1].num):
            raise ValueError(f'{name} #{index}: thời lượng hoặc thứ tự không hợp lệ')
        rows.append(Cue(int(index), a, b, lines[i+4].strip(), lines[i+6], i+6, lines[i+2]))
        i += 8
    if not rows:
        raise ValueError(f'{name}: không có cue')
    return lines, rows


def paired(prev, row):
    return prev.end == row.start and row.start % 30000 == 0 and prev.en == row.en


def runs(rows, split):
    groups = []
    for c in rows:
        if groups and c.num not in split and paired(groups[-1][-1], c):
            groups[-1].append(c)
        else:
            groups.append([c])
    return groups


def prepare(args):
    src = args.source.resolve(strict=True)
    files = [src] if src.is_file() else sorted((p for p in src.iterdir() if p.is_file() and p.suffix.lower() == '.srt'), key=lambda p:p.name.casefold())
    if args.only:
        files = [p for p in files if p.name in args.only]
        if {p.name for p in files} != set(args.only):
            raise ValueError('Có tên không khớp tệp nguồn trong --only')
    if not files or any(p.suffix.lower() != '.srt' for p in files):
        raise ValueError('Không tìm thấy SRT phù hợp')
    manifest, drafts = [], []
    for n, f in enumerate(files, 1):
        data = f.read_bytes()
        _, rows = parse(data, f.name)
        manifest.append([str(f), hashlib.sha256(data).hexdigest()])
        drafts.append(''.join(f'{c.num}|{c.vi.strip()}\n' for c in rows))
        print(n, f.name, 'cue:', len(rows), 'biên lặp:', len(rows)-len(runs(rows, set())),
              'dài >42:', sum(len(c.vi.strip()) > 42 for c in rows),
              'trên 25 ký tự/s:', sum(len(c.vi.strip())*1000 > 25*(c.end-c.start) for c in rows),
              'chồng thời gian:', sum(a.end > b.start for a,b in zip(rows,rows[1:])))
    args.work.mkdir(parents=True, exist_ok=False)
    for n, draft in enumerate(drafts, 1):
        (args.work/f'draft-{n}.txt').write_text(draft, 'utf-8')
    (args.work/'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False), 'utf-8')
    for file in ['glossary.md','notes.md','separate.txt']:
        (args.work/file).touch(exist_ok=False)


def read_job(work, manifest, n):
    if not 1 <= n <= len(manifest):
        raise ValueError(f'Mã tệp ngoài phạm vi: {n}')
    path, digest = manifest[n-1]
    f = Path(path)
    data = f.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f'Nguồn đã thay đổi: {f}')
    lines, rows = parse(data, f.name)
    split = set()
    for line in (work/'separate.txt').read_text('utf-8-sig').splitlines():
        if not line.strip():
            continue
        k, j = map(int, line.split('|'))
        if not 1 <= k <= len(manifest):
            raise ValueError('Sai mã tệp trong separate.txt')
        if k == n:
            split.add(j)
    if split - {b.num for a,b in zip(rows,rows[1:]) if paired(a,b)}:
        raise ValueError(f'{f.name}: separate.txt chỉ nhận cue thứ hai của cặp lặp ở biên')
    vi = {}
    for line in (work/f'draft-{n}.txt').read_text('utf-8-sig').splitlines():
        if not line.strip():
            continue
        key, sep, text = line.partition('|')
        if not sep or not key.isdecimal() or int(key) in vi:
            raise ValueError(f'draft-{n}: dòng sai hoặc trùng: {line[:60]}')
        vi[int(key)] = unicodedata.normalize('NFC',text.strip())
    diff = vi.keys() ^ {c.num for c in rows}
    if diff:
        raise ValueError(f'draft-{n}: thiếu hoặc thừa cue {sorted(diff)}')
    return f, lines, runs(rows, split), vi


def show(args, manifest):
    f, _, groups, vi = read_job(args.work, manifest, args.number)
    print(f.name)
    for g in groups:
        if g[-1].num < args.start or (args.end is not None and g[0].num > args.end):
            continue
        cap = min(42, 17*(g[-1].end-g[0].start)//1000)
        print('='.join(str(c.num) for c in g), f'[{cap}]',g[0].en,'|',' / '.join(dict.fromkeys(vi[c.num] for c in g)))


def safe_cell(text):
    if isinstance(text,str) and text.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + text
    return text


def build(job, log, warnings):
    f, lines, groups, vi = job
    original = lines.copy()
    stats = Counter()
    for g in groups:
        c = g[0]
        ref = f'{f.name} #{c.num}'
        text = vi[c.num]
        if BAD.search(text) or not any(ch.isalnum() or ch in '♪♫' for ch in text):
            raise ValueError(f'{ref}: bản Việt rỗng, lỗi ký tự hoặc chỉ có dấu câu: {text}')
        if any(vi[x.num] != text for x in g):
            raise ValueError(f'{ref}: bản dịch lệch ở cặp trùng biên, kiểm tra ngữ cảnh')
        dur = g[-1].end-c.start
        speed = len(text)*1000/dur
        stats['runs'] += 1
        stats['pairs'] += len(g)-1
        stats['diff'] += sum(a.vi.strip()!=b.vi.strip() for a,b in zip(g,g[1:]))
        stats['continuous17'] += speed>17
        stats['continuous25'] += speed>25
        if speed>25 or len(text)>42 or re.search(r'[\u0400-\u04ff]|  ',text) or (re.fullmatch(r'\[.+\]',c.en) and not re.fullmatch(r'\[.+\]',text)):
            warnings.append(f'{ref}: {len(text)} ký tự, {speed:.1f} ký tự/s | {c.en} | {text}')
        for x in g:
            old = x.vi.strip()
            stats['count'] += 1
            stats['changed'] += old!=text
            for prefix, value in (('old',old),('new',text)):
                stats[prefix+'42'] += len(value)>42
                for limit in (17,25):
                    stats[prefix+str(limit)] += len(value)*1000>limit*(x.end-x.start)
                if FONT:
                    stats[prefix+'wide'] += FONT.getlength(value.replace('<br>',' '))>1536
            if FONT:
                stats['enwide'] += FONT.getlength(x.en)>1536
            if x.vi != text:
                log.writerow(map(safe_cell,[f.name,x.num,x.time,x.en,x.vi,text,len(text),round(speed,2)]))
            lines[x.pos] = text
    data = ''.join(lines).encode('utf-8')
    check, rows = parse(data, f.name)
    for row in rows:
        if row.vi != vi[row.num]:
            raise ValueError(f'{f.name}: lỗi dựng bản Việt #{row.num}')
        check[row.pos] = original[row.pos]
    if check != original or len(rows)!=len(vi):
        raise ValueError(f'{f.name}: cấu trúc, tiếng Anh hoặc thời gian đã thay đổi')
    return f.name, data, stats


def verify(args, manifest):
    table = io.StringIO(newline='')
    writer = csv.writer(table)
    writer.writerow(['Tệp','Cue','Thời gian','Anh','Việt cũ','Việt mới','Ký tự Việt','Ký tự/s liên tục'])
    outputs, warnings, per_file = {}, [], []
    total = Counter()
    for n in range(1,len(manifest)+1):
        name, data, s = build(read_job(args.work,manifest,n), writer, warnings)
        outputs[name] = data
        total.update(s)
        per_file.append(f"| {name.replace('|','&#124;')} | {s['count']} | {s['changed']} | {s['pairs']} | {s['continuous17']} | {s['continuous25']} |")
    t = total
    print(dict(t))
    for w in warnings:
        print(w)
    if args.command=='check':
        return
    glossary, notes = [(args.work/file).read_text('utf-8-sig').strip() for file in ('glossary.md','notes.md')]
    if not glossary or not notes:
        raise ValueError('Cần điền glossary.md và notes.md (phạm vi đã rà, phương thức kiểm tra và ngoại lệ)')
    report = [f'# Kiểm định phụ đề Anh - Việt\n\n{len(outputs)} tệp, {t["count"]} cue. Đã đổi nội dung {t["changed"]} dòng Việt sau khi bỏ khoảng trắng đầu cuối. Giữ nguyên số thứ tự, thời gian, dòng Anh và định dạng xuống dòng. Nhật ký gồm cả thay đổi khoảng trắng.',
              '\n| Chỉ số theo từng cue | Gốc | Sau sửa |\n|---|---:|---:|',
              f"| Dài hơn 42 ký tự | {t['old42']} | {t['new42']} |",
              f"| Trên 17 ký tự/giây | {t['old17']} | {t['new17']} |",
              f"| Trên 25 ký tự/giây | {t['old25']} | {t['new25']} |",
              f"| Cặp lặp ở biên có lời Việt khác nhau | {t['diff']} | 0 |"]
    if FONT:
        report.extend([f"| Việt rộng hơn 1.536 px | {t['oldwide']} | {t['newwide']} |",
                       f"\nMô phỏng Arial 56 px trên khung 1.920 px với vùng chữ 80%. Có {t['enwide']} dòng Anh vượt vùng này. Hiển thị thực tế tùy trình phát."])
    else:
        report.append('\nThiếu Pillow hoặc Arial, chưa đo chiều rộng theo pixel.')
    report.extend([f"\nTính chung thời lượng cho {t['pairs']} cặp cùng lời ở biên 30 giây, giữ nguyên từng cue trong SRT. Trong {t['runs']} đoạn liên tục, {t['continuous17']} đoạn trên 17 và {t['continuous25']} đoạn trên 25 ký tự/giây. Tính cả dấu câu và khoảng trắng giữa các từ.",
                   '\n| Tệp | Cue | Đổi nội dung | Cặp lặp | Đoạn >17 | Đoạn >25 |\n|---|---:|---:|---:|---:|---:|',*per_file,'\n## Ghi chú đối chiếu\n',notes])
    if warnings:
        report.extend(['\n## Cảnh báo còn lại\n', *['- '+w for w in warnings]])
    fixed, qa = args.out/'fixed', args.out/'QA'
    if fixed.exists() or qa.exists():
        raise FileExistsError('Đã có fixed hoặc QA, hãy chọn thư mục cha mới')
    fixed.mkdir(parents=True,exist_ok=False)
    qa.mkdir(exist_ok=False)
    result = {fixed/k:v for k,v in outputs.items()}
    result.update({qa/'changes.csv':table.getvalue().encode('utf-8-sig'),
                   qa/'glossary.md':(glossary+'\n').encode('utf-8-sig'),
                   qa/'quality-report.md':('\n'.join(report)+'\n').encode('utf-8-sig')})
    for p,data in result.items():
        with p.open('xb') as out:
            out.write(data)
        if p.read_bytes()!=data:
            raise OSError(f'Đọc lại không khớp: {p}')
    print('Đã kiểm tra:',fixed.resolve(),qa.resolve())


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest='command', required=True)
    commands.add_parser('model')
    for cmd in ('prepare','show','check','export'):
        p = commands.add_parser(cmd)
        if cmd=='prepare':
            p.add_argument('source',type=Path)
            p.add_argument('--only',nargs='+')
        p.add_argument('work',type=Path)
        if cmd=='show':
            p.add_argument('number',type=int)
            p.add_argument('--start',type=int,default=0)
            p.add_argument('--end',type=int)
        if cmd=='export':
            p.add_argument('out',type=Path)
    args = cli.parse_args()
    if args.command=='model':
        print(worker_model())
    elif args.command=='prepare':
        prepare(args)
    else:
        manifest = json.loads((args.work/'manifest.json').read_text('utf-8'))
        if args.command=='show':
            show(args, manifest)
        else:
            verify(args, manifest)


if __name__=='__main__':
    try:
        main()
    except (ValueError, OSError, KeyError) as exc:
        sys.exit(f'Lỗi: {exc}')
