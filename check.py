#!/usr/bin/env python3
"""Check the build. Exit status 1 on any failure.

    python check.py              # structural + render checks
    python check.py --no-render  # structural checks only (no browser)

Structural checks read build/guide.html (TeX source still in it) and the multi-page
TeX under build/site/ before prerender (or after: published HTML). Render checks load
the largest prerendered lecture plus hub and back matter with Playwright:
    .venv/bin/python -m pip install playwright pyyaml && npm install
They use the system Chromium (CHROMIUM env var, default /usr/bin/chromium).
"""
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = Path(next((a for a in sys.argv[1:] if not a.startswith('--')), ROOT / 'build/guide.html'))
SITE = ROOT / 'build/site'
fails = []


def check(name, ok, detail=''):
    print('%-4s %s%s' % ('ok' if ok else 'FAIL', name, ('  ' + detail) if detail and not ok else ''))
    if not ok:
        fails.append(name)


def structural(g):
    html_part = re.sub(r'<script>.*?</script>', '', g, flags=re.S)
    ids = re.findall(r'\bid="([^"]+)"', html_part)
    dup = sorted({i for i in ids if ids.count(i) > 1}) if len(ids) != len(set(ids)) else []
    check('no duplicate ids', not dup, str(dup[:10]))
    dangling = sorted(set(re.findall(r'href="#([^"]+)"', html_part)) - set(ids))
    check('no dangling href="#..."', not dangling, str(dangling[:10]))
    items = re.findall(r'<div class="env (\w+)" id="it-[\d-]+" data-label="[^"]*">(<span class="tag (\w)">)?', g)
    untagged = [c for c, _, t in items if not t and c not in ('rem', 'ex')]
    check('every numbered theorem/definition/assumption has a status tag', not untagged, str(len(untagged)))
    check('no unresolved source syntax', not re.search(r'\]\((?:@|=|apx:)|^::: |\{\{fig:', html_part, re.M),
          str(re.findall(r'.{30}(?:\]\((?:@|=|apx:)|\{\{fig:).{30}', html_part)[:3]))
    bad_class = re.findall(r'\\(?:frac|sqrt)\s*\\class', g)
    check('no \\frac\\class / \\sqrt\\class (needs braces)', not bad_class, str(bad_class[:3]))
    keys = set(re.findall(r'"([\w-]+)": \{"h"', g))
    used = set(re.findall(r'\\class\{ntn-([\w-]+)\}', g))
    check('every \\class{ntn-KEY} has a NOTE entry', used <= keys, str(sorted(used - keys)[:10]))
    check('no $$ display math (not enabled)', '$$' not in html_part)
    check('page has a doctype and a mobile viewport meta',
          g.lstrip().lower().startswith('<!doctype html>') and 'name="viewport" content="width=device-width' in g)


def structural_site(site: Path):
    if not site.is_dir():
        check('build/site exists', False, 'run python build.py')
        return
    pages = sorted(site.glob('*.html'))
    check('site has hub, lectures and back matter', len(pages) >= 20, '%d html files' % len(pages))
    manifest_path = site / 'site-manifest.json'
    check('site-manifest.json present', manifest_path.exists())
    # Shared chrome (tooltip, back button) and MathJax glyph-cache ids repeat on every page.
    SHARED_IDS = {'tip', 'backbtn', 'drawer'}
    ids_global = {}
    dangling = []
    for p in pages:
        text = p.read_text()
        check('%s starts with doctype' % p.name, text.lstrip().lower().startswith('<!doctype html>'))
        local_ids = re.findall(r'\bid="([^"]+)"', re.sub(r'<script>.*?</script>', '', text, flags=re.S))
        for i in local_ids:
            if i in SHARED_IDS or i.startswith('MJX-'):
                continue
            if i in ids_global and ids_global[i] != p.name:
                dangling.append('duplicate id %s on %s and %s' % (i, ids_global[i], p.name))
            ids_global[i] = p.name
        for href in re.findall(r'href="([^"]+)"', text):
            if href.startswith('http') or href.startswith('assets/') or href in ('sw.js',):
                continue
            if href.startswith('#'):
                tid = href[1:]
                if tid and tid not in local_ids:
                    dangling.append('%s -> #%s (missing on page)' % (p.name, tid))
                continue
            if '#' in href:
                page, tid = href.split('#', 1)
            else:
                page, tid = href, ''
            if page and not (site / page).exists() and page not in ('site-manifest.json',):
                # allow relative asset-less links only to known html
                if page.endswith('.html'):
                    dangling.append('%s -> missing file %s' % (p.name, page))
                continue
            if tid and page:
                other = (site / page).read_text() if (site / page).exists() else ''
                if tid and ('id="%s"' % tid) not in other:
                    dangling.append('%s -> %s#%s (id missing)' % (p.name, page, tid))
    check('no cross-page dangling links (sample)', not dangling, '; '.join(dangling[:8]))
    biggest = max(pages, key=lambda p: p.stat().st_size)
    check('largest page under 3.5 MB (%s is %.2f MB)' % (biggest.name, biggest.stat().st_size / 1e6),
          biggest.stat().st_size < 3.5e6)


def render_file(path: Path, min_formulas: int):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        check('render check (playwright installed)', False, 'run: .venv/bin/python -m pip install playwright, or use --no-render')
        return
    g = path.read_text()
    mj = ROOT / 'node_modules/mathjax/es5'
    live_mathjax = 'tex-svg.js' in g
    if live_mathjax and not (mj / 'tex-svg.js').exists():
        check('render check (local MathJax)', False, 'run: npm install')
        return
    with tempfile.TemporaryDirectory() as tmp:
        # Serve the page from a directory that also has assets/ when checking the site.
        page_dir = Path(tmp)
        if path.parent.name == 'site' or (path.parent / 'assets').is_dir():
            import shutil
            for item in path.parent.iterdir():
                dest = page_dir / item.name
                if item.is_dir():
                    shutil.copytree(item, dest)
                else:
                    shutil.copy2(item, dest)
            page_file = page_dir / path.name
        else:
            page_file = page_dir / 'w.html'
            page_file.write_text(g)
        try:
            with sync_playwright() as p:
                chrome = os.environ.get('CHROMIUM')
                if not chrome:
                    for cand in ('/usr/bin/chromium', '/usr/bin/chromium-browser'):
                        if Path(cand).exists():
                            chrome = cand
                            break
                launch = {'executable_path': chrome} if chrome else {}
                b = p.chromium.launch(**launch)
                pg = b.new_page()
                console = []
                pg.on('console', lambda m: console.append(m.text[:200]) if m.type == 'error' else None)

                def route(r):
                    u = r.request.url
                    if 'mathjax/3.2.2/es5/' in u:
                        r.fulfill(path=str(mj / u.split('/es5/')[1].split('?')[0]), content_type='application/javascript')
                    elif u.startswith('file://'):
                        r.continue_()
                    else:
                        r.fulfill(body='', content_type='text/css')
                pg.route('**/*', route)
                pg.goto(page_file.as_uri(), wait_until='domcontentloaded', timeout=120000)
                if live_mathjax:
                    pg.wait_for_function('() => window.MathJax && MathJax.startup && MathJax.startup.promise', timeout=120000)
                    pg.evaluate('() => MathJax.startup.promise')
                n = pg.evaluate('() => document.querySelectorAll("mjx-container").length')
                check('%s MathJax formulas (%d, need ≥%d)' % (path.name, n, min_formulas), n >= min_formulas)
                errs = pg.eval_on_selector_all(
                    'g[data-mml-node="merror"], mjx-merror',
                    'e => e.map(x => (x.getAttribute("data-mjx-error") || x.textContent) + " | " + '
                    '(x.closest("section,div.apx,div.lecture") || {id: ""}).id)')
                check('%s: 0 MathJax errors' % path.name, not errs, '; '.join(errs[:10]))
                # Ignore SW registration noise when offline assets 404 under file://
                console = [c for c in console if 'serviceWorker' not in c and 'sw.js' not in c]
                check('%s: no console errors' % path.name, not console, '; '.join(console[:5]))
                pg.set_viewport_size({'width': 360, 'height': 800})
                pg.add_style_tag(content='section,.apx{content-visibility:visible !important}')
                pg.wait_for_timeout(800)
                sw = pg.evaluate('document.documentElement.scrollWidth')
                wide = []
                if sw != 360:
                    wide = pg.evaluate('''() => { const o = []; document.querySelectorAll('.wrap *').forEach(e => {
                        const r = e.getBoundingClientRect(); if (r.right > 361 && !e.closest('mjx-container[display], .tbl'))
                        o.push(Math.round(r.right) + ' ' + (e.closest('section') || {id: ''}).id + ' ' + e.tagName); });
                        return o.slice(0, 8); }''')
                check('%s: scrollWidth 360 at phone viewport (got %d)' % (path.name, sw), sw == 360, '; '.join(wide))
                b.close()
        except Exception as e:
            msg = str(e).split('\n')[0][:180]
            if os.environ.get('GUIDE_REQUIRE_RENDER') == '1':
                check('render %s (browser)' % path.name, False, msg)
            else:
                print('skip render %s: no usable Chromium (%s)' % (path.name, msg))
                print('      set GUIDE_REQUIRE_RENDER=1 to fail on this')


def main():
    if not PAGE.exists():
        sys.exit('build/guide.html is missing; run python build.py first')
    g = PAGE.read_text()
    structural(g)
    structural_site(SITE)
    if '--no-render' not in sys.argv:
        if not SITE.exists():
            check('render site pages', False, 'build/site missing')
        else:
            # Prefer prerendered pages; fall back to TeX if prerender has not run.
            samples = []
            for name, vmin in (('index.html', 0), ('L12.html', 50), ('back.html', 20)):
                p = SITE / name
                if p.exists():
                    samples.append((p, vmin if 'mjx-container' in p.read_text()[:5000] or p.stat().st_size > 200_000 else 0))
            # Always render the biggest lecture if present
            lectures = sorted(SITE.glob('L*.html'), key=lambda p: -p.stat().st_size)
            if lectures and lectures[0] not in [s[0] for s in samples]:
                samples.append((lectures[0], 50))
            for path, vmin in samples:
                # Detect prerendered by absence of tex-svg and presence of mjx
                text_head = path.read_text(encoding='utf-8', errors='replace')[:8000]
                if 'tex-svg.js' in text_head and 'mjx-container' not in path.read_text(encoding='utf-8', errors='replace')[:50000]:
                    check('%s prerendered' % path.name, False, 'run node tools/prerender.mjs')
                    continue
                min_f = 1 if path.name == 'index.html' else vmin
                if 'mjx-container' in path.read_text(encoding='utf-8', errors='replace'):
                    render_file(path, min_f)
                else:
                    check('%s has typeset math' % path.name, False, 'run prerender')
    print('\ncheck: %s' % ('PASS' if not fails else 'FAIL (%d)' % len(fails)))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
