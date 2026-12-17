"""Copies Ezangâh's store texts and pictures into this site.

  python3 sync.py <ezangah repo> <ffmpeg> [salah screenshots folder]

Writes content.json (store titles, descriptions and the short texts of the
store graphics, per language) and img/<lang>/*.webp. The salah screenshots are
taken by hand (salah-<lang>.png, 1080x2340); without the folder they are kept.
"""
import json, os, re, subprocess, sys

REPO, FFMPEG = sys.argv[1], sys.argv[2]
SALAH = sys.argv[3] if len(sys.argv) > 3 else None
FOLDERS = dict(tr='tr-TR', en='en-US', ar='ar', bn='bn-BD', de='de-DE', fr='fr-FR', id='id',
               ms='ms', ru='ru-RU', ur='ur', uz='uz')
SHOTS = 'home alerts widget panel quran qibla ram stats qada dhikr'.split()


def dart_copy():
    """The `copy` map of tool/store/copy.dart: {lang: {shot: [str, ...]}}."""
    src = open(f'{REPO}/tool/store/copy.dart', encoding='utf-8').read()
    src = src[src.index('const copy'):]
    out, lang = {}, None
    lit = r"'((?:[^'\\]|\\.)*)'"
    for m in re.finditer(r"^  '(\w+)': \{|^    '(\w+)': \[(.*?)\],", src, re.M | re.S):
        if m.group(1):
            lang = m.group(1); out[lang] = {}
            continue
        items, cur = [], None
        for t in re.finditer(lit + r'|,', m.group(3), re.S):
            if t.group(0) == ',':
                if cur is not None: items.append(cur)
                cur = None
            else:
                s = re.sub(r'\\(.)', lambda e: '\n' if e.group(1) == 'n' else e.group(1), t.group(1))
                cur = (cur or '') + s
        if cur is not None: items.append(cur)
        out[lang][m.group(2)] = items
    return out


def description(path):
    """Intro paragraphs and the headed bullet sections of a Play description."""
    intro, sections = [], []
    for block in open(path, encoding='utf-8').read().strip().split('\n\n'):
        lines = block.strip().split('\n')
        if len(lines) > 1 and lines[1].startswith('•'):
            sections.append(dict(head=lines[0], items=[l.lstrip('• ').strip() for l in lines[1:]]))
        elif not sections:
            intro.append(block.strip())
    return intro, sections


def webp(src, dst, vf):
    subprocess.run([FFMPEG, '-loglevel', 'error', '-y', '-i', src, '-vf', vf, '-quality', '82', dst],
                   check=True)


copy = dart_copy()
content = {}
for l, f in FOLDERS.items():
    d = f'{REPO}/store/{f}'
    read = lambda n: open(f'{d}/{n}', encoding='utf-8').read().strip()
    intro, sections = description(f'{d}/full-description.txt')
    video = read('video.txt') if os.path.exists(f'{d}/video.txt') else ''
    content[l] = dict(title=read('title.txt'), short=read('short-description.txt'), intro=intro,
                      sections=sections, copy=copy[l],
                      youtube=video.rsplit('v=', 1)[-1] if video else '')
    os.makedirs(f'img/{l}', exist_ok=True)
    phone = 'crop=1080:2214:0:0,scale=600:-2'  # without the system navigation bar
    for s in SHOTS:
        webp(f'{REPO}/store/raw/{l}-{s}.png', f'img/{l}/{s}.webp', phone)
    if SALAH:
        webp(f'{SALAH}/salah-{l}.png', f'img/{l}/salah.webp', phone)
    subprocess.run([FFMPEG, '-loglevel', 'error', '-y', '-ss', '2', '-i', f'{d}/promo.mp4', '-frames:v', '1',
                    '-vf', 'scale=1280:-2', '-quality', '80', f'img/{l}/video.webp'], check=True)
    if not video:  # not on YouTube: served from here
        subprocess.run(['cp', f'{d}/promo.mp4', f'img/{l}/promo.mp4'], check=True)
json.dump(content, open('content.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok:', ', '.join(f"{l} {len(c['sections'])} bölüm" for l, c in content.items()))
