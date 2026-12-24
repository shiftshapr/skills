"""Check a learning pad made with this skill. Standard library only.
Usage: python3 check_pad.py <pad.json> [--images <folder>]
<pad.json> is the definition, or an object with a "definition" key. Exit code 1 means something to fix."""
import argparse, json, os, re, sys

MAX_WORDS = 95


def seconds(value):
    parts = str(value).split(':')
    if not 1 <= len(parts) <= 3 or not all(p.isdigit() for p in parts):
        return None
    total = 0
    for p in parts:
        total = total * 60 + int(p)
    return total


def check(pad, images=None):
    problems, notes, ids, frames_seen, questions = [], [], set(), 0, 0
    sections = pad.get('sections') or []
    if not sections:
        problems.append('no sections')
    for section in sections:
        content = section.get('content') or {}
        name = section.get('title') or section.get('id') or '?'
        frames = content.get('frames') or []
        frame_ids = {f.get('id') for f in frames}
        for f in frames:
            fid = f.get('id') or '?'
            where = f'{name} / {fid}'
            frames_seen += 1
            if fid in ids:
                problems.append(f'{where}: id used twice')
            ids.add(fid)
            for key in ('eyebrow', 'heading', 'body', 'plain'):
                if not str(f.get(key) or '').strip():
                    problems.append(f'{where}: no {key}')
            if not f.get('sources'):
                problems.append(f'{where}: no sources')
            words = len(str(f.get('body') or '').split())
            if words > MAX_WORDS:
                problems.append(f'{where}: body has {words} words, over {MAX_WORDS}')
            commentary = fid.endswith('-meta')
            partner = fid[:-5] if commentary else fid + '-meta'
            if partner not in frame_ids:
                problems.append(f'{where}: its pair "{partner}" is missing from this part')
            if commentary and f.get('video'):
                problems.append(f'{where}: a commentary frame should not carry the clip')
            visual = f.get('image') or f.get('figure')
            if not visual:
                problems.append(f'{where}: no image or figure')
            elif not str(visual.get('alt') or '').strip():
                problems.append(f'{where}: picture has no alt text')
            src = (f.get('image') or {}).get('src', '')
            if images and src and not src.startswith('https://'):
                if not os.path.exists(os.path.join(images, src.lstrip('/'))):
                    problems.append(f'{where}: {src} not found')
            clip = f.get('video')
            if clip and (clip.get('start') or clip.get('end')):
                start, end = seconds(clip.get('start', '0')), seconds(clip.get('end', ''))
                if start is None or end is None or end <= start:
                    problems.append(f'{where}: clip times {clip.get("start")} to {clip.get("end")} do not work')
        for q in content.get('questions') or []:
            questions += 1
            if not q.get('source') and not q.get('sources'):
                notes.append(f'{name} / {q.get("id")}: question has no source')
    if not any('care' in str(s.get('title', '')).lower() for s in sections):
        notes.append('no "Claims to take with care" section')
    dashes = len(re.findall('\u2014', json.dumps(pad, ensure_ascii=False)))
    if dashes:
        notes.append(f'{dashes} em dashes')
    return problems, notes, frames_seen, questions


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pad')
    ap.add_argument('--images', help='folder that the image paths are relative to')
    a = ap.parse_args()
    with open(a.pad, encoding='utf-8') as fh:
        data = json.load(fh)
    problems, notes, frames, questions = check(data.get('definition', data), a.images)
    for p in problems:
        print('FIX ', p)
    for n in notes:
        print('LOOK', n)
    print(f'{frames} frames, {questions} questions, {len(problems)} to fix, {len(notes)} to look at')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
