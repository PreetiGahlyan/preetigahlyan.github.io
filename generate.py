#!/usr/bin/env python3
"""
PlinkyPenny static site generator.

Reads songs.js (the single source of truth) and bakes the home-page song
grid, every footer song list, and the song count directly into the HTML —
so search engines and link-preview bots see them without running JavaScript.

WORKFLOW (whenever you add/change a song):
  1. Edit songs.js
  2. (create /songs/<slug>/ and /games/<slug>/ for a brand-new song)
  3. Run:   python3 generate.py
  4. Commit the changed files.

It is safe to run repeatedly. It produces the exact same markup that pp.js
renders in the browser, so nothing visibly changes for visitors.
"""
import re, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def parse_songs():
    js = open(os.path.join(ROOT, 'songs.js'), encoding='utf-8').read()
    blocks = re.findall(r'\{[^{}]*\}', js)          # each song object (no nested braces)
    keys = ['slug', 'song', 'card', 'eyebrow', 'color', 'emoji', 'printable']
    songs = []
    for b in blocks:
        rec = {}
        for k in keys:
            m = re.search(k + r"""\s*:\s*(['"])(.*?)\1""", b)
            rec[k] = m.group(2) if m else ''
        if rec['slug']:
            songs.append(rec)
    return songs

def grid_html(songs):
    out = []
    for s in songs:
        out.append(
            '<div class="song">'
            '<div class="st" style="background:' + s['color'] + ';"><span class="emo">' + s['emoji'] + '</span></div>'
            '<div class="sb">'
            '<div class="eyebrow" style="color:' + s['color'] + ';">' + esc(s['eyebrow']) + '</div>'
            '<h3>' + esc(s['card']) + '</h3>'
            '<div class="links">'
            '<a href="/songs/' + s['slug'] + '/#watch">\u25b6 Song</a>'
            '<a href="/games/' + s['slug'] + '/">\U0001f3ae Game</a>'
            '<a href="/songs/' + s['slug'] + '/' + s['printable'] + '" download>\U0001f5a8\ufe0f Printable</a>'
            '</div></div></div>'
        )
    return ''.join(out)

def footer_html(songs):
    return ''.join(
        '<a class="sng" href="/songs/' + s['slug'] + '/">' + esc(s['song']) + '</a>'
        for s in songs
    )

def replace_inner(html, cid, inner):
    """Replace the inner content of <div id="cid"> ... </div>, matching the
    correct closing tag even when the content has nested <div>s (re-run safe)."""
    m = re.search(r'<div[^>]*id="' + re.escape(cid) + r'"[^>]*>', html)
    if not m:
        return html, False
    start = m.end()
    depth = 1
    for mm in re.finditer(r'<div\b|</div>', html[start:]):
        if mm.group() == '</div>':
            depth -= 1
            if depth == 0:
                end = start + mm.start()
                return html[:start] + inner + html[end:], True
        else:
            depth += 1
    return html, False

def set_count(html, n):
    return re.sub(r'(<span data-pp-count[^>]*>).*?(</span>)',
                  lambda m: m.group(1) + str(n) + m.group(2), html)

def main():
    songs = parse_songs()
    if not songs:
        print('ERROR: no songs parsed from songs.js'); sys.exit(1)
    grid = grid_html(songs)
    pills = footer_html(songs)
    n = len(songs)

    # Home page: grid + count
    idx_path = os.path.join(ROOT, 'index.html')
    idx = open(idx_path, encoding='utf-8').read()
    idx, ok = replace_inner(idx, 'pp-song-grid', grid)
    if not ok:
        print('WARNING: #pp-song-grid not found in index.html')
    idx = set_count(idx, n)
    open(idx_path, 'w', encoding='utf-8').write(idx)

    # Every song page: footer pills + count
    songs_dir = os.path.join(ROOT, 'songs')
    changed = 0
    for d in sorted(os.listdir(songs_dir)):
        p = os.path.join(songs_dir, d, 'index.html')
        if not os.path.isfile(p):
            continue
        s = open(p, encoding='utf-8').read()
        s2, ok = replace_inner(s, 'pp-song-footer', pills)
        s2 = set_count(s2, n)
        if s2 != s:
            open(p, 'w', encoding='utf-8').write(s2)
            changed += 1

    print(f'Baked {n} songs -> home grid + {changed} song-page footers (count={n}).')

if __name__ == '__main__':
    main()
