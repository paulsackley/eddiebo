#!/usr/bin/env python3
"""Extract label intros, per-release notes and label scans from the Soul Generation mirror.
Usage: python3 -I extract_sg.py <discography-2 dir> <out.json>"""
import re, sys, os, json, glob, html

SRC, OUT = sys.argv[1], sys.argv[2]
SKIP = re.compile(r'wm_tb|wayback|transp-|graph|blank\.|backblue|fade\.gif', re.I)

def fix(t):
    try:
        return t.encode('cp1252').decode('utf-8')
    except Exception:
        return t

def to_paras(frag):
    frag = re.sub(r'(?is)<script.*?</script>|<style.*?</style>', '', frag)
    frag = re.sub(r'(?i)<br\s*/?>\s*<br\s*/?>|</p>|<p[^>]*>', '\n\n', frag)
    frag = re.sub(r'(?i)<br\s*/?>', ' ', frag)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', frag))
    t = fix(t)
    out = []
    for p in re.split(r'\n\s*\n', t):
        p = re.sub(r'\s+', ' ', p).strip()
        if p:
            out.append(p)
    return out

data = {}
for f in sorted(glob.glob(os.path.join(SRC, '*.htm'))):
    key = os.path.basename(f)[:-4]
    s = open(f, 'rb').read().decode('cp1252', errors='replace')
    i = s.find('<!-- END WAYBACK TOOLBAR INSERT -->')
    s = s[i:] if i >= 0 else s
    j = s.find('JAVASCRIPT APPENDED BY WAYBACK')
    if j >= 0:
        s = s[:j]
    chunks = re.split(r'(?i)<hr[^>]*>', s)
    page = {'intro': [], 'logo': [], 'releases': []}
    for n, ch in enumerate(chunks):
        imgs = [m for m in re.findall(r'(?i)<img[^>]+src="([^"]+)"', ch)
                if '_files/' in m and not SKIP.search(m) and re.search(r'(?i)\.(jpe?g|gif|png)$', m)]
        heads = [h for h in re.finditer(r'(?is)<(?:span|td)[^>]*class="boldbodyhead"[^>]*>\s*(?:<br[^>]*>\s*)*(.*?)(?=<br|</span|</td)', ch)
                 if to_paras(h.group(1))]
        # a heading with no quoted title (e.g. "SECOND REVISION!") is an update to the previous note
        if heads and not any('"' in html.unescape(h.group(1)) for h in heads) and page['releases']:
            page['releases'][-1]['notes'] += to_paras(ch)
            continue
        heads = [h for h in heads if '"' in html.unescape(h.group(1))] or heads
        if heads:
            for k, h in enumerate(heads):
                heading = ' '.join(to_paras(h.group(1)))
                end = heads[k + 1].start() if k + 1 < len(heads) else len(ch)
                notes = to_paras(ch[h.end():end])
                notes = [x for x in notes if 'soulgeneration.co.uk' not in x and x != heading]
                mine = imgs
                if len(heads) > 1:
                    num = re.findall(r'\d{3,5}', heading)
                    mine = [im for im in imgs if any(x in im for x in num)] or (imgs if k == 0 else [])
                page['releases'].append({'heading': heading, 'notes': notes, 'images': mine})
        elif n == 0 or not page['releases']:
            paras = to_paras(ch)
            if paras:
                page['intro'] += paras
            page['logo'] += imgs
    data[key] = page

json.dump(data, open(OUT, 'w'), indent=1, ensure_ascii=False)
print('pages', len(data), 'releases', sum(len(p['releases']) for p in data.values()))
for k, p in data.items():
    if not p['releases']:
        print('NO RELEASES:', k)
