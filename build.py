#!/usr/bin/env python3
"""Build the Complex Analysis Companion from source.

    python build.py            # writes build/guide.html, build/site/*.html (TeX),
                               # build/items.json and build/site-manifest.json

Reads content/, exercises/, appendix/, notation.yaml, figures/ and theme/.
Never reads build/. See AGENTS.md for the source format.

The published site is multi-page (hub + one page per lecture + back matter) so a
phone does not have to hold the whole book in one DOM. tools/prerender.mjs typesets
each site page; GitHub Pages deploys build/site/.
"""
import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent

# ---------------------------------------------------------------- tables
# directive name -> (display word, env class, data-label word, default reference word, label prefix)
KINDS = {
    'theorem':     ('Theorem',     'thm', 'Thm.',    'Theorem',    'thm'),
    'proposition': ('Proposition', 'thm', 'Prop.',   'Prop.',      'prop'),
    'lemma':       ('Lemma',       'thm', 'Lemma',   'Lemma',      'lem'),
    'corollary':   ('Corollary',   'thm', 'Cor.',    'Cor.',       'cor'),
    'fact':        ('Fact',        'thm', 'Fact',    'Fact',       'fact'),
    'definition':  ('Definition',  'def', 'Def.',    'Def.',       'def'),
    'convention':  ('Convention',  'def', 'Conv.',   'Convention', 'conv'),
    'example':     ('Example',     None,  'Ex.',     'Example',    'eg'),
    'remark':      ('Remark',      'rem', 'Rem.',    'Remark',     'rem'),
    'exercise':    ('Exercise',    'ex',  'Exercise', 'Exercise',  'ex'),
    'hypothesis':  ('Hypothesis',  'asm', 'Hyp.',    'Hypothesis', 'hyp'),
    'setting':     ('Setting',     'asm', 'Setting', 'Setting',    'set'),
    'assumption':  ('Assumption',  'asm', 'Assumption', 'assumption', 'asm'),
}
PREFIX_KIND = {v[4]: k for k, v in KINDS.items()}
STATUS = {'defined': ('d', 'Defined'), 'derived': ('r', 'Derived'), 'assumed': ('a', 'Assumed'),
          'cited': ('c', 'Cited'), 'context': ('p', 'Context'), 'preview': ('p', 'Preview')}
LETTER_STATUS = {'d': 'defined', 'r': 'derived', 'a': 'assumed', 'c': 'cited'}
DEFAULT_STATUS = {'thm': 'derived', 'def': 'defined', 'asm': 'assumed', 'rem': None, 'ex': None}
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']
PROBLEM_GROUPS = ['Homework 1', 'Homework 2', 'Homework 3', 'Homework 4', 'Practice midterm 1', 'Practice midterm 2', 'Practice midterm 3', 'Practice final 1', 'Practice final 2', 'Practice final 3', 'Practice final 4', 'Practice final 5', 'Practice final 6', 'Practice final 7']
EXERCISE_HEADING = ('\n<h3>Exercises</h3>\n<p class="ext">From the homework, the practice midterms and the extra practice finals. '
                    'Each has a hint and a full solution; open them only after trying.</p>\n')

LABEL_RE = r'[A-Za-z0-9]+(?:[-.][A-Za-z0-9]+)*'
REF_PREFIXES = '|'.join(sorted(PREFIX_KIND) + ['sec', 'apx'])
# [text](@label)  [text](=label)  [text](apx:ID)   (text may hold one level of [...] )
BRACKET_RE = re.compile(r'\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((@|=|apx:)((?:(?:%s):)?%s)\)' % (REF_PREFIXES, LABEL_RE))
AT_RE = re.compile(r'@((?:%s):%s)' % (REF_PREFIXES, LABEL_RE))
FIG_RE = re.compile(r'\{\{fig:([\w-]+)\}\}')


NOT_LISTED = {'How to read'}   # citations from these places get no back-link in "Cited in" rows


class BuildError(Exception):
    pass


# ---------------------------------------------------------------- source files
def read_doc(path):
    """Return (front matter dict, body) of a source file. Front matter is YAML between --- lines."""
    text = Path(path).read_text()
    if text.startswith('---\n'):
        end = text.index('\n---\n', 4)
        meta = yaml.safe_load(text[4:end]) or {}
        return meta, text[end + 5:]
    return {}, text


def write_doc(path, meta, body):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    head = ''
    if meta:
        head = '---\n' + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=10**6) + '---\n'
    path.write_text(head + body)


def parse_attrs(s):
    """Parse '#label key=value key="quoted \\" value" flag' into a dict."""
    out, i, n = {}, 0, len(s)
    while i < n:
        if s[i].isspace():
            i += 1
            continue
        if s[i] == '#':
            m = re.compile(r'#(\S+)').match(s, i)
            out['label'] = m.group(1)
            i = m.end()
            continue
        m = re.compile(r'([\w-]+)(=?)').match(s, i)
        if not m:
            raise BuildError('bad directive attributes: %r' % s)
        key, i = m.group(1), m.end()
        if not m.group(2):
            out[key] = True
            continue
        if i < n and s[i] == '"':
            j, buf = i + 1, []
            while s[j] != '"':
                if s[j] == '\\' and j + 1 < n and s[j + 1] in '"\\':
                    buf.append(s[j + 1])
                    j += 2
                else:
                    buf.append(s[j])
                    j += 1
            out[key] = ''.join(buf)
            i = j + 1
        else:
            m = re.compile(r'\S+').match(s, i)
            out[key] = m.group(0)
            i = m.end()
    return out


def quote_attr(v):
    if re.fullmatch(r'[\w.:-]+', v):
        return v
    return '"' + v.replace('\\"', '\\\\"').replace('"', '\\"') + '"'


DIRECTIVE_RE = re.compile(r'^::: (\w+)(?: \{([^\n]*)\})?\n(.*?)\n:::$', re.M | re.S)


def split_directives(body):
    """Yield ('text', str) and ('dir', name, attrs, inner) chunks in order."""
    pos = 0
    for m in DIRECTIVE_RE.finditer(body):
        if m.start() > pos:
            yield ('text', body[pos:m.start()])
        yield ('dir', m.group(1), parse_attrs(m.group(2) or ''), m.group(3))
        pos = m.end()
    if pos < len(body):
        yield ('text', body[pos:])


# ---------------------------------------------------------------- the guide model
class Guide:
    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.items = []          # dicts in document order
        self.labels = {}         # label -> item / section / appendix dict
        self.sections = []
        self.errors = []

    def err(self, msg):
        self.errors.append(msg)

    # ---- loading
    def load(self):
        r = self.root
        self.parts = yaml.safe_load((r / 'content/parts.yaml').read_text())
        self.front = (r / 'content/front.md').read_text()
        self.index = yaml.safe_load((r / 'content/index.yaml').read_text())
        self.notation = yaml.safe_load((r / 'notation.yaml').read_text())
        self.apx_parts = yaml.safe_load((r / 'appendix/parts.yaml').read_text())
        self.exercises = []
        for p in sorted((r / 'exercises').glob('*.md')):
            meta, body = read_doc(p)
            meta['file'] = str(p.relative_to(r))
            meta['body'] = body
            self.exercises.append(meta)
        self.lectures = []
        for part in self.parts:
            for L in part['lectures']:
                d = r / 'content' / ('L%02d' % L)
                meta, body = read_doc(d / 'lecture.md')
                meta.update(number=L, part=part, body=body, sections=[])
                for k, p in enumerate(sorted(x for x in d.glob('*.md') if x.name != 'lecture.md'), 1):
                    smeta, sbody = read_doc(p)
                    smeta.update(lecture=L, k=k, number='%d.%d' % (L, k), body=sbody,
                                 file=str(p.relative_to(r)))
                    meta['sections'].append(smeta)
                    self.sections.append(smeta)
                self.lectures.append(meta)
        self.apx = []
        for p in sorted((r / 'appendix').glob('*.md'), key=lambda p: (p.name[0], int(re.match(r'.(\d+)', p.name).group(1)))):
            meta, body = read_doc(p)
            meta.update(body=body, file=str(p.relative_to(r)))
            self.apx.append(meta)

    # ---- pass 1: numbers and labels
    def number(self):
        for s in self.sections:
            self.add_label('sec:' + s['id'], dict(kind='section', id=s['id'], number=s['number'], ref='§' + s['number']))
        for a in self.apx:
            n = a['id'][0] + '.' + a['id'][1:]
            self.add_label('apx:' + a['id'], dict(kind='appendix', id=a['id'], number=n, ref='Appendix ' + n))
        exs = {}
        for e in self.exercises:
            exs.setdefault(e['placement'], []).append(e)
        known = {s['id'] for s in self.sections}
        for sid in exs:
            if sid not in known:
                self.err('exercise placement %r is not a section id (%s)' % (sid, [e['file'] for e in exs[sid]]))
        for s in self.sections:
            k = 0
            s['chunks'] = list(split_directives(s['body']))
            s['exercises'] = sorted(exs.get(s['id'], []), key=lambda e: e['order'])
            for n, c in enumerate(s['chunks']):
                if c[0] == 'dir' and c[1] in KINDS:
                    k += 1
                    s['chunks'][n] = ('item', self.make_item(c[1], c[2], c[3], s, k, s['file']))
                elif c[0] == 'dir' and c[1] in ('motivation', 'plain'):
                    s['chunks'][n] = ('note', c[1], c[3])
            for e in s['exercises']:
                k += 1
                attrs = {'label': e['label'], 'name': '%s; %s' % (e['title'], e['source'])}
                e['item'] = self.make_item('exercise', attrs, e['body'].rstrip('\n'), s, k, e['file'])
            for c in s['chunks']:
                if c[0] == 'dir' and c[1] != 'proof':
                    self.err('%s: unknown directive "::: %s"' % (s['file'], c[1]))

    def add_label(self, label, obj):
        if label in self.labels:
            self.err('duplicate label %s' % label)
        self.labels[label] = obj

    def make_item(self, kind, attrs, inner, sec, k, file):
        word, cls, short, refw, prefix = KINDS[kind]
        word = attrs.get('kind', word)
        status = attrs.get('status')
        if kind == 'example':
            status = status or 'defined'
            cls = 'thm' if status == 'derived' else 'def'
        cls = attrs.get('class', cls)
        if status is None:
            status = DEFAULT_STATUS[cls]
        if status == 'none':
            status = None
        num = '%s.%d' % (sec['number'], k)
        label = attrs.get('label')
        if not label:
            self.err('%s: item %s has no #label' % (file, num))
            label = '%s:%s' % (prefix, num)
        elif not label.startswith(prefix + ':'):
            self.err('%s: label %s should start with %s:' % (file, label, prefix))
        it = dict(label=label, kind=kind, word=word, cls=cls, status=status, number=num,
                  id='it-' + num.replace('.', '-'), short=attrs.get('short', short) + ' ' + num,
                  ref=attrs.get('ref', refw), name=attrs.get('name'), inner=inner, file=file,
                  section=sec['id'], attrs=attrs)
        self.items.append(it)
        self.add_label(label, it)
        return it

    # ---- pages and references
    def lecture_page(self, n):
        return 'L%d.html' % n

    def page_of_obj(self, obj):
        kind = obj.get('kind')
        if kind == 'appendix':
            return 'back.html'
        if kind == 'section':
            for s in self.sections:
                if s['id'] == obj['id']:
                    return self.lecture_page(s['lecture'])
            return 'index.html'
        # numbered item
        for s in self.sections:
            if s['id'] == obj.get('section'):
                return self.lecture_page(s['lecture'])
        return 'index.html'

    def href_for_id(self, tid):
        """Return page#id using id_page when built, else a bare hash (monolith)."""
        page = getattr(self, 'id_page', {}).get(tid)
        if not page:
            return '#' + tid
        return '%s#%s' % (page, tid)

    def resolve(self, text, where):
        def lookup(label):
            obj = self.labels.get(label)
            if obj is None:
                self.err('%s: unknown label %s' % (where, label))
                return None
            return obj

        def bracket(m):
            txt, mode, target = m.groups()
            if mode == 'apx:':
                if 'apx:' + target not in self.labels:
                    self.err('%s: unknown appendix entry apx:%s' % (where, target))
                return '<a class="x" href="#%s">%s</a>' % (target, txt)
            obj = lookup(target)
            if obj is None:
                return txt
            txt = txt.replace('#', obj['number'], 1)
            return txt if mode == '=' else '<a class="ir" href="#%s">%s</a>' % (obj['id'], txt)

        def at(m):
            obj = lookup(m.group(1))
            if obj is None:
                return m.group(0)
            text = obj['ref'] if obj['kind'] in ('section', 'appendix') else obj['ref'] + ' ' + obj['number']
            return '<a class="ir" href="#%s">%s</a>' % (obj['id'], text)

        text = BRACKET_RE.sub(bracket, text)
        return AT_RE.sub(at, text)

    def figures(self, text, where):
        def f(m):
            p = self.root / 'figures' / (m.group(1) + '.svg')
            if not p.exists():
                self.err('%s: missing figure %s' % (where, p.name))
                return ''
            return p.read_text()
        return FIG_RE.sub(f, text)

    def content(self, text, where):
        out = []
        for c in split_directives(text):
            if c[0] == 'text':
                out.append(c[1])
            elif c[1] == 'proof':
                out.append(self.render_proof(c[2], c[3]))
            else:
                self.err('%s: "::: %s" is only allowed in section files' % (where, c[1]))
        return self.resolve(self.figures(''.join(out), where), where)

    # ---- rendering blocks
    def render_item(self, it):
        tag = ''
        if it['status']:
            letter, word = STATUS[it['status']]
            tag = '<span class="tag %s">%s</span>' % (letter, word)
        nm = ' <span class="nm">(%s)</span>' % it['name'] if it['name'] else ''
        inner = it['inner']
        sep = '' if it['attrs'].get('tight') or (inner.startswith('\n') and it['cls'] != 'thm') else ' '
        if it['cls'] == 'thm':
            inner = '<span class="body">%s</span>' % inner
        return ('<div class="env %s" id="%s" data-label="%s">%s<span class="hd">%s %s%s.</span>%s%s</div>'
                % (it['cls'], it['id'], it['short'], tag, it['word'], it['number'], nm, sep, inner))

    def render_proof(self, attrs, inner):
        title = attrs.get('title', 'Proof.')
        sep = '' if inner.startswith('\n') or attrs.get('tight') else ' '
        qed = '' if (attrs.get('noqed') or 'class="qed"' in inner) else ' <span class="qed">∎</span>'
        return '<div class="proof"><span class="hd">%s</span>%s%s%s</div>' % (title, sep, inner, qed)

    def render_note(self, kind, inner):
        word = 'Motivation' if kind == 'motivation' else 'In plain words'
        return '<div class="%s"><span class="k">%s</span>%s</div>\n' % (kind, word, inner.strip())

    def render_section(self, s):
        out = []
        for c in s['chunks']:
            if c[0] == 'text':
                out.append(c[1])
            elif c[0] == 'item':
                out.append(self.render_item(c[1]))
            elif c[0] == 'note':
                out.append(self.render_note(c[1], c[2]))
            else:
                out.append(self.render_proof(c[2], c[3]))
        body = ''.join(out)
        if s['exercises']:
            if 'class="env ex"' not in body:
                body += EXERCISE_HEADING
            for e in s['exercises']:
                body += self.render_item(e['item']) + '\n'
        slide = s['slide']
        comment = '<!-- ============ L%d %s ============ -->' % (s['lecture'], slide.upper().replace('–', '-'))
        head = ('%s\n<section id="%s">\n<header><span class="eyebrow">L%d · %s</span><h2>%s %s</h2></header>\n'
                % (comment, s['id'], s['lecture'], slide, s['number'], s['title']))
        return head + self.content(body, s['file']) + '</section>'

    def render_unit(self, p):
        mot = self.render_note('motivation', p.get('motivation') or '')
        return ('<div class="unit" id="%s">\n  <span class="eyebrow">Part %s</span>\n  <h2>%s</h2>\n  %s\n  %s\n</div>'
                % (p['id'], p['numeral'], p['title'], self.content(mot, 'parts.yaml'),
                   self.content(p['intro'], 'parts.yaml')))

    def render_lecture(self, lec):
        p = lec['part']
        rows = [('Motivation', lec.get('motivation') or ''), ('Goal', lec['goal']),
                ('Main results', lec['main_results']), ('Uses', lec['uses']), ('Used later', lec['used_later'])]
        ov = '<div class="ov">' + ''.join(
            '<div class="ov-row%s"><span class="ov-k">%s</span><div>%s</div></div>'
            % (' is-mot' if i == 0 else '', k, v) for i, (k, v) in enumerate(rows)) + '</div>'
        where = 'content/L%02d/lecture.md' % lec['number']
        return ('<div class="lecture" id="L%d">\n  <span class="eyebrow">Part %s · %s</span>\n  <h2>Lecture %d · %s</h2>\n  %s%s</div>'
                % (lec['number'], p['numeral'], p['title'], lec['number'], lec['title'],
                   self.content(ov, where), self.content(lec['body'], where)))

    # ---- generated tables
    def roadmap_rows(self):
        rows = []
        for p in self.parts:
            ls = p['lectures']
            if len(ls) == 1:
                lec = 'Lecture %d' % ls[0]
            elif ls == list(range(ls[0], ls[-1] + 1)):
                lec = 'Lectures %d–%d' % (ls[0], ls[-1])
            else:
                lec = 'Lectures ' + ', '.join(map(str, ls))
            rows.append('<tr><td><a href="#%s">%s</a> · %s</td><td>%s</td><td>%s</td></tr>'
                        % (p['id'], p['numeral'], lec, p['question'], p['answer']))
        return '\n'.join(rows)

    def toc(self):
        o = ''
        for p in self.parts:
            o += '<p class="toc-unit"><a href="#%s">Part %s · %s</a></p>\n' % (p['id'], p['numeral'], p['title'])
            for lec in self.lectures:
                if lec['part'] is not p:
                    continue
                o += '<p class="toc-part"><a href="#L%d">Lecture %d · %s</a></p>\n<ol class="toc">\n' % (
                    lec['number'], lec['number'], lec.get('toc', lec['title']))
                for s in lec['sections']:
                    o += '  <li><span class="n">%s</span><a href="#%s">%s</a></li>\n' % (
                        s['slide'], s['id'], s.get('toc', s['title']))
                o += '</ol>\n'
        return o

    def problems_table(self):
        rows = []
        for e in self.exercises:
            for part in e['source'].split('; '):
                g = next((i for i, x in enumerate(PROBLEM_GROUPS) if part.startswith(x)), None)
                if g is None:
                    self.err('%s: source %r is not in %s' % (e['file'], part, PROBLEM_GROUPS))
                    continue
                m = re.search(r'Problem (\d+)(?:\(([a-z])\))?', part)
                pn = (int(m.group(1)), m.group(2) or '') if m else (99, '')
                rows.append((g, pn, part, e))
        rows.sort(key=lambda r: (r[0], r[1]))
        t = ('<div class="tbl"><table>\n<thead><tr><th>Problem</th><th>Topic</th><th>Exercise</th>'
             '<th>Lecture</th></tr></thead><tbody>\n')
        last = None
        for g, _, part, e in rows:
            grp = PROBLEM_GROUPS[g]
            if grp != last:
                t += '<tr><td colspan="4" class="idx-part">%s</td></tr>\n' % grp
                last = grp
            it = e['item']
            t += '<tr><td>%s</td><td>%s</td><td><a class="ir" href="#%s">Exercise %s</a></td><td>%s</td></tr>\n' % (
                part[len(grp):].lstrip(', ') or part, e['title'], it['id'], it['number'], it['number'].split('.')[0])
        return t + '</tbody></table></div>\n'

    def render_index(self):
        ix = self.index
        rows = []
        for group in ix['groups']:
            rows.append('<tr><td colspan="3" class="idx-part">%s</td></tr>' % group['title'])
            for status, text, labels in group['rows']:
                letter, word = STATUS[status]
                links = ', '.join('[#](@%s)' % lb for lb in labels)
                rows.append('<tr><td><span class="tag %s">%s</span></td><td>%s</td><td>%s</td></tr>'
                            % (letter, word, text, links))
        body = ('<!-- ============ INDEX ============ -->\n<section id="index">\n'
                '<header><span class="eyebrow">Index</span><h2>Index of the main text</h2></header>\n'
                '%s\n<div class="tbl"><table>\n<thead><tr><th>Status</th><th>Item</th><th>Where</th></tr></thead>\n'
                '<tbody>\n%s\n</tbody></table></div>\n</section>') % (ix['intro'], '\n'.join(rows))
        return self.content(body, 'content/index.yaml')

    def note_entries(self):
        """[(key, entry, target id, target label)] in notation.yaml order."""
        out = []
        for key, e in self.notation['entries'].items():
            obj = self.labels.get(e['target'])
            if obj is None:
                self.err('notation.yaml: %s: unknown target %s' % (key, e['target']))
                continue
            tl = obj['ref'] if obj['kind'] == 'appendix' else obj['short']
            e = dict(e, h=self.resolve(e['h'], 'notation.yaml'), d=self.resolve(e['d'], 'notation.yaml'))
            out.append((key, e, obj['id'], tl))
        return out

    def render_notation(self):
        def esc(s):
            parts = re.split(r'(<[a-zA-Z/][^<>]*>)', s)
            for i in range(0, len(parts), 2):
                parts[i] = parts[i].replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&#x27;')
            return ''.join(parts)
        pos = {i['id']: n for n, i in enumerate(self.items)}
        pos.update({a['id']: len(pos) + n for n, a in enumerate(self.apx)})
        ents = self.note_entries()
        ents.sort(key=lambda e: pos.get(e[2], len(pos)))
        rows, last = [], None
        for key, e, tid, tl in ents:
            m = re.match(r'it-(\d+)-', tid)
            grp = 'Lecture %s' % m.group(1) if m else 'Background'
            if grp != last:
                rows.append('<tr><td colspan="3" class="idx-part">%s</td></tr>' % grp)
                last = grp
            rows.append('<tr><td class="ntn-sym">%s</td><td>%s</td><td><a class="ir" href="#%s">%s</a></td></tr>'
                        % (esc(e['h']), esc(e['d']), tid, tl))
        return ('<!-- ============ NOTATION ============ -->\n<section id="notation">\n'
                '<header><span class="eyebrow">Notation</span><h2>Index of notation</h2></header>\n'
                '%s\n<div class="tbl"><table class="ntn-tbl"><thead><tr><th>Symbol</th><th>Meaning</th>'
                '<th>Defined in</th></tr></thead><tbody>%s</tbody></table></div>\n</section>'
                % (self.content(self.notation['intro'], 'notation.yaml'), ''.join(rows)))

    def note_json(self):
        d = {}
        for k, e, tid, tl in self.note_entries():
            page = self.page_of_obj(self.labels[e['target']])
            d[k] = {'h': e['h'], 'd': e['d'], 't': tid, 'tp': page, 'tl': tl}
        return json.dumps(d, ensure_ascii=False)

    def render_appendix(self):
        out = ['<!-- ================================================================ -->\n'
               '<!-- ========================= APPENDIX ============================= -->\n'
               '<!-- ================================================================ -->']
        for letter, part in self.apx_parts.items():
            ents = []
            for a in self.apx:
                if a['id'][0] != letter:
                    continue
                n = a['id'][0] + '.' + a['id'][1:]
                tags = ''.join('<span class="tag %s">%s</span>' % (
                    STATUS[s][0], 'Proved here' if s == 'derived' else STATUS[s][1]) for s in a['status'])
                ents.append('<div class="apx" id="%s">\n<div class="apx-hd"><span class="apx-n">%s</span><h3>%s</h3>%s</div>\n%s</div>'
                            % (a['id'], n, a['title'], tags, self.content(a['body'], a['file'])))
            intro = self.content(part['intro'], 'appendix/parts.yaml')
            out.append('<section id="apx%s" class="part">\n<header><span class="eyebrow">Appendix %s</span><h2>%s</h2></header>\n%s\n%s\n</section>'
                       % (letter, letter, part['title'], intro + '\n' if intro else '', '\n\n'.join(ents)))
        return '\n\n'.join(out)

    # ---- appendix citations: ids, data-from, chips, "Cited in" rows
    def cite_pass(self, doc):
        counts, cites = {}, {}
        state = {'where': '', 'item': ''}
        tok = re.compile(r'<!--CTX:(.*?)-->|<div class="env [a-z]+" id="it-[\d-]+" data-label="([^"]*)">'
                         r'|<a class="x" href="#(\w+)">(.*?)</a>', re.S)

        def sub(m):
            if m.group(1) is not None:
                state['where'], state['item'] = m.group(1), ''
                return ''
            if m.group(2) is not None:
                state['item'] = m.group(2)
                return m.group(0)
            tid, text = m.group(3), m.group(4)
            counts[tid] = counts.get(tid, 0) + 1
            rid = 'r-%s-%d' % (tid, counts[tid])
            where = state['where'] + (' · ' + state['item'] if state['item'] and state['where'].startswith('L') else '')
            cites.setdefault(tid, []).append((rid, where))
            lab = tid[0] + '.' + tid[1:]
            chip = '' if re.sub('<.*?>', '', text).strip() == lab else '<span class="xl">%s</span>' % lab
            return '<a class="x" id="%s" href="#%s" data-from="%s">%s%s</a>' % (rid, tid, html.escape(where), text, chip)

        doc = tok.sub(sub, doc)

        def usedin(m):
            tid = m.group(1)
            seen, links = set(), ''
            for rid, where in cites.get(tid, []):
                if where in seen or where in NOT_LISTED:
                    continue
                seen.add(where)
                links += '<a class="bk" href="#%s" data-from="Appendix %s">%s</a>' % (
                    rid, tid[0] + '.' + tid[1:], html.escape(where))
            row = '<p class="usedin"><span>Cited in</span>%s</p>\n' % links if links else ''
            return m.group(0) + row
        return re.sub(r'<div class="apx" id="(\w+)">\n<div class="apx-hd">.*?</div>\n', usedin, doc, flags=re.S)

    def simple_sentences(self, text):
        """Sentences of an explanation, with math, labels and tags removed."""
        t = re.sub(r'\\\[.*?\\\]', ' ', text, flags=re.S)
        t = re.sub(r'\$[^$]*\$', ' ', t)
        t = re.sub(r'\[[^\]]*\]\((?:@|=|apx:)[^)]*\)', ' ', t)
        t = re.sub(r'@[\w:.-]+', ' ', t)
        t = re.sub(r'<[^>]+>', ' ', t)
        t = html.unescape(t)
        t = re.sub(r'\s+', ' ', t).strip()
        if not t:
            return []
        return [s.strip() for s in re.split(r'(?<=[.!?])\s+', t) if s.strip()]

    def check_simple(self, text, where, max_sentences, max_words):
        """A motivation or plain explanation must stay short. The proof carries the detail."""
        if re.search(r'\b(clearly|obviously|trivially)\b|\bit is easy\b', text, re.I):
            self.err('%s: drop "clearly", "obviously", "trivially" and "it is easy"' % where)
        sentences = self.simple_sentences(text)
        if not sentences:
            self.err('%s: empty explanation' % where)
            return
        if len(sentences) > max_sentences:
            self.err('%s: %d sentences; use at most %d' % (where, len(sentences), max_sentences))
        for s in sentences:
            n = len(s.split())
            if n > max_words:
                self.err('%s: %d words in one sentence (max %d): %s' % (where, n, max_words, s[:90]))

    def check_story(self):
        """Parts, lectures and main results need a short motivation, and main results a plain restatement."""
        for i, p in enumerate(self.parts):
            mot = p.get('motivation') or ''
            where = 'Part %s motivation' % p['id']
            if not str(mot).strip():
                self.err('%s is missing' % where)
            else:
                self.check_simple(mot, where, 5, 25)
                if i and '@' not in mot:
                    self.err('%s must link an earlier item with @' % where)
        for lec in self.lectures:
            mot = lec.get('motivation') or ''
            where = 'Lecture %d motivation' % lec['number']
            if not str(mot).strip():
                self.err('%s is missing' % where)
            else:
                self.check_simple(mot, where, 5, 25)
                if lec['number'] != 1 and '@' not in mot:
                    self.err('%s must link an earlier item with @' % where)
        for lec in self.lectures:
            for label in AT_RE.findall(lec.get('main_results') or ''):
                self.check_main_result(label, lec['number'])

    def check_main_result(self, label, lecture_number):
        for s in self.sections:
            chunks = s['chunks']
            for i, c in enumerate(chunks):
                if c[0] != 'item' or c[1]['label'] != label:
                    continue
                j = i - 1
                while j >= 0 and chunks[j][0] == 'text' and not chunks[j][1].strip():
                    j -= 1
                if j < 0 or chunks[j][0] != 'note' or chunks[j][1] != 'motivation':
                    self.err('%s: %s needs ::: motivation directly before it' % (s['file'], label))
                else:
                    self.check_simple(chunks[j][2], '%s motivation' % label, 4, 22)
                    if lecture_number != 1 and '@' not in chunks[j][2]:
                        self.err('%s motivation must link an earlier item with @' % label)
                plain_at = None
                last_proof = None
                for k in range(i + 1, len(chunks)):
                    c = chunks[k]
                    if c[0] == 'item' or (c[0] == 'note' and c[1] == 'motivation'):
                        break
                    if c[0] == 'dir' and c[1] == 'proof':
                        last_proof = k
                    if c[0] == 'note' and c[1] == 'plain' and plain_at is None:
                        plain_at = k
                if plain_at is None:
                    self.err('%s: %s needs ::: plain after its statement and proof' % (s['file'], label))
                elif last_proof is not None and plain_at < last_proof:
                    self.err('%s: plain explanation of %s must follow the proof' % (s['file'], label))
                else:
                    self.check_simple(chunks[plain_at][2], '%s plain explanation' % label, 4, 22)
                return
        self.err('main result %s is not an item in the guide' % label)

    # ---- whole page / multi-page site
    def assemble_blocks(self):
        """Return ordered (page, block_html) pieces with bare #hrefs (pre–cite_pass)."""
        front = self.front
        front = front.replace('{{roadmap-rows}}', self.roadmap_rows())
        front = front.replace('{{problems-table}}', self.problems_table())
        front = front.replace('{{toc}}', self.toc())
        pieces = [('index.html', '<!--CTX:How to read-->' + self.content(front, 'content/front.md').rstrip('\n'))]
        for p in self.parts:
            pieces.append(('index.html', self.render_unit(p)))
            for lec in self.lectures:
                if lec['part'] is not p:
                    continue
                page = self.lecture_page(lec['number'])
                pieces.append((page, '<!--CTX:L%d · Overview-->' % lec['number'] + self.render_lecture(lec)))
                for s in lec['sections']:
                    pieces.append((page, '<!--CTX:L%d · %s-->' % (s['lecture'], s['slide']) + self.render_section(s)))
        pieces.append(('back.html', '<!--CTX:Index-->' + self.render_index()))
        pieces.append(('back.html', self.render_notation()))
        apx = self.render_appendix()
        apx = re.sub(r'(<div class="apx" id="(\w)(\d+)">)', r'<!--CTX:Appendix \2.\3-->\1', apx)
        pieces.append(('back.html', apx))
        return pieces

    def base_id_page(self):
        """Known targets before cite_pass invents r-* citation anchors."""
        m = {'roadmap': 'index.html'}
        for p in self.parts:
            m[p['id']] = 'index.html'
        for lec in self.lectures:
            page = self.lecture_page(lec['number'])
            m['L%d' % lec['number']] = page
            for s in lec['sections']:
                m[s['id']] = page
        for it in self.items:
            m[it['id']] = self.page_of_obj(it)
        for a in self.apx:
            m[a['id']] = 'back.html'
        m['index'] = 'back.html'
        m['notation'] = 'back.html'
        for letter in self.apx_parts:
            m['apx%s' % letter] = 'back.html'
        return m

    def assign_citation_pages(self, body_by_page):
        """Map r-* ids (and any other ids) to the page that contains them."""
        skip = {'tip', 'backbtn'}
        for page, html_body in body_by_page.items():
            for tid in re.findall(r'\bid="([^"]+)"', html_body):
                if tid in skip or tid.startswith('MJX-'):
                    continue
                self.id_page[tid] = page

    def rewrite_hrefs(self, html_body, current_page):
        def repl(m):
            tid = m.group(1)
            page = self.id_page.get(tid)
            if page is None:
                self.err('href="#%s" has no owning page' % tid)
                return m.group(0)
            if page == current_page:
                return 'href="#%s"' % tid
            return 'href="%s#%s"' % (page, tid)
        return re.sub(r'href="#([^"]+)"', repl, html_body)

    @staticmethod
    def plain_title(t):
        """Title without TeX markup, for the drawer filter and the top bar's 'you are here'."""
        t = re.sub(r'\\class\{ntn-[\w-]+\}', '', t)
        t = re.sub(r'\\(?:operatorname|mathrm|text|mathbb|mathcal)\{([^}]*)\}', r'\1', t)
        t = re.sub(r'\\([A-Za-z]+)', r'\1', t)
        return re.sub(r'\s+', ' ', re.sub(r'[${}_^]', '', t)).strip()

    def nav_entries(self):
        """Ordered drawer entries: (group, page, id, number, title). group: front|part|lecture|section|back|apx."""
        if getattr(self, '_nav', None) is None:
            e = [('front', 'index.html', 'howto', '', 'How to read this guide'),
                 ('front', 'index.html', 'roadmap', '', 'How the course fits together'),
                 ('front', 'index.html', 'problems', '', 'Homework, midterms and finals'),
                 ('front', 'index.html', 'final', '', 'Final exam checklist'),
                 ('front', 'index.html', 'contents', '', 'Full contents')]
            for p in self.parts:
                e.append(('part', 'index.html', p['id'], 'Part %s' % p['numeral'], p['title']))
                for lec in self.lectures:
                    if lec['part'] is not p:
                        continue
                    page = self.lecture_page(lec['number'])
                    e.append(('lecture', page, 'L%d' % lec['number'], str(lec['number']), lec.get('toc', lec['title'])))
                    for s in lec['sections']:
                        e.append(('section', page, s['id'], s['number'], s.get('toc', s['title'])))
            e += [('back', 'back.html', 'index', '', 'Index'), ('back', 'back.html', 'notation', '', 'Notation')]
            for letter, part in self.apx_parts.items():
                e.append(('apxpart', 'back.html', 'apx' + letter, 'App. ' + letter, part['title']))
                for a in self.apx:
                    if a['id'][0] == letter:
                        e.append(('apx', 'back.html', a['id'], a['id'][0] + '.' + a['id'][1:], a['title']))
            self._nav = e
        return self._nav

    def nav_bar(self, page):
        """Sticky top bar + contents drawer. Same-page links are bare #ids (guide.js jumps with go())."""
        def href(pg, tid):
            return '#' + tid if pg == page else '%s#%s' % (pg, tid)

        def link(cls, pg, tid, num, title):
            t = re.sub(r'\\class\{ntn-[\w-]+\}', '', title)  # no notation tooltips inside the menu
            n = '<span class="n">%s</span>' % num if num else ''
            return ('<a class="%s" href="%s" data-t="%s">%s<span class="t">%s</span></a>'
                    % (cls, href(pg, tid), html.escape(((num + ' ') if num else '') + self.plain_title(title)), n, t))

        out, open_list = [], None
        def close():
            nonlocal open_list
            if open_list:
                out.append('</ol></details>' if open_list == 'det' else '</ol>')
            open_list = None
        out.append('<p class="dr-h">Start</p><ol class="dr-list">')
        open_list = 'ol'
        for grp, pg, tid, num, title in self.nav_entries():
            if grp == 'front':
                out.append('<li>%s</li>' % link('dr-a', pg, tid, num, title))
            elif grp == 'part':
                close()
                out.append('<p class="dr-h">%s</p>' % link('dr-a dr-part', pg, tid, num, title))
            elif grp in ('lecture', 'apxpart'):
                close()
                cur = ' open' if pg == page and grp == 'lecture' else ''
                lab = 'Lecture %s' % num if grp == 'lecture' else num
                out.append('<details class="dr-lec"%s><summary>%s</summary><ol class="dr-list">'
                           % (cur, link('dr-a dr-lt', pg, tid, lab, title)))
                open_list = 'det'
            elif grp == 'back':
                if open_list != 'back':
                    close()
                    out.append('<p class="dr-h">Back matter</p><ol class="dr-list">')
                    open_list = 'back'
                out.append('<li>%s</li>' % link('dr-a', pg, tid, num, title))
            else:
                out.append('<li>%s</li>' % link('dr-a', pg, tid, num, title))
        close()

        n = None
        m = re.fullmatch(r'L(\d+)\.html', page)
        if m:
            n = int(m.group(1))
        nums = [L['number'] for L in self.lectures]
        prev_l = next_l = ''
        if n is not None:
            i = nums.index(n)
            if i > 0:
                prev_l = '<a class="tb-btn" href="L%d.html" title="Lecture %d">← L%d</a>' % (nums[i - 1], nums[i - 1], nums[i - 1])
            if i + 1 < len(nums):
                next_l = '<a class="tb-btn" href="L%d.html" title="Lecture %d">L%d →</a>' % (nums[i + 1], nums[i + 1], nums[i + 1])
        elif page == 'index.html':
            next_l = '<a class="tb-btn" href="L%d.html">L%d →</a>' % (nums[0], nums[0])
        bar = ('<header class="topbar">'
               '<button type="button" class="tb-btn tb-menu" aria-controls="drawer" aria-expanded="false" title="Contents (c)">'
               '<span aria-hidden="true">☰</span> <span class="tb-lbl">Contents</span></button>'
               '<span class="tb-where" aria-live="polite">%s</span>'
               '<span class="tb-steps"><button type="button" class="tb-btn" data-step="-1" title="Previous section ([)" aria-label="Previous section">↑</button>'
               '<button type="button" class="tb-btn" data-step="1" title="Next section (])" aria-label="Next section">↓</button></span>'
               '%s%s</header>\n'
               % (html.escape(self.page_title(page).split(' · Holomorphic')[0]), prev_l, next_l))
        drawer = ('<div class="dr-shade" hidden></div>'
                  '<nav id="drawer" class="drawer" aria-label="Contents">'
                  '<div class="dr-top"><a class="dr-home" href="index.html">Holomorphic Functions</a>'
                  '<button type="button" class="dr-x" aria-label="Close contents">×</button></div>'
                  '<input class="dr-q" type="search" placeholder="Filter sections…" aria-label="Filter sections">'
                  '<div class="dr-body">%s</div></nav>\n' % ''.join(out))
        return bar + drawer

    def wrap_monolith(self, body):
        page = (self.root / 'theme/page.html').read_text()
        js = (self.root / 'theme/guide.js').read_text().replace('__NOTE__', self.note_json())
        for k, v in (('{{STYLE}}', (self.root / 'theme/style.css').read_text()),
                     ('{{MATHJAX_CONFIG}}', (self.root / 'theme/mathjax-config.js').read_text()),
                     ('{{GUIDE_JS}}', js), ('{{BODY}}', body)):
            page = page.replace(k, v, 1)
        return page

    def wrap_site_page(self, title, body, page_name):
        tpl = (self.root / 'theme/page-site.html').read_text()
        js = (self.root / 'theme/guide.js').read_text().replace('__NOTE__', self.note_json())
        return (tpl.replace('{{TITLE}}', html.escape(title), 1)
                   .replace('{{MATHJAX_CONFIG}}', (self.root / 'theme/mathjax-config.js').read_text(), 1)
                   .replace('{{GUIDE_JS}}', js, 1)
                   .replace('{{BODY}}', self.nav_bar(page_name) + body, 1)
                   .replace('{{PAGE}}', page_name, 1))

    def page_title(self, page):
        if page == 'index.html':
            return 'Holomorphic Functions'
        if page == 'back.html':
            return 'Index, notation and appendix · Holomorphic Functions'
        m = re.fullmatch(r'L(\d+)\.html', page)
        if m:
            n = int(m.group(1))
            lec = next(L for L in self.lectures if L['number'] == n)
            return 'Lecture %d · %s' % (n, lec['title'])
        return 'Holomorphic Functions'

    def render(self):
        """Build the monolith (bare # links) for checks/roundtrip and the multi-page site."""
        self.load()
        self.number()
        self.check_story()
        pieces = self.assemble_blocks()
        combined = self.cite_pass('\n\n'.join(html for _, html in pieces))
        self.check_tex(combined)
        monolith = self.wrap_monolith(combined)

        # Split cite_pass output back into pages by walking the same piece order with markers.
        self.id_page = self.base_id_page()
        body_by_page = {}
        # Re-cite on a tagged concatenation so we can split after cite_pass.
        tagged = []
        for page, block in pieces:
            tagged.append('<!--PAGE:%s-->\n%s' % (page, block))
        tagged_body = self.cite_pass('\n\n'.join(tagged))
        parts = re.split(r'<!--PAGE:([a-zA-Z0-9_.]+)-->\n', tagged_body)
        # parts[0] is preamble (empty), then page, body, page, body, ...
        for i in range(1, len(parts), 2):
            page, chunk = parts[i], parts[i + 1]
            body_by_page.setdefault(page, [])
            body_by_page[page].append(chunk.strip('\n'))
        body_by_page = {p: '\n\n'.join(chunks) for p, chunks in body_by_page.items()}
        self.assign_citation_pages(body_by_page)
        site_pages = {}
        for page, body in body_by_page.items():
            site_pages[page] = self.wrap_site_page(self.page_title(page), self.rewrite_hrefs(body, page), page)
        return monolith, site_pages

    def check_tex(self, body):
        keys = set(self.notation['entries'])
        for k in sorted(set(re.findall(r'\\class\{ntn-([\w-]+)\}', body)) - keys):
            self.err('\\class{ntn-%s} used but %s is not in notation.yaml' % (k, k))
        for m in re.finditer(r'\\(?:frac|sqrt|dfrac|tfrac)\s*\\class', body):
            self.err('"%s": put braces around \\class after an argument-taking command' % m.group(0))
        for m in re.finditer(r'\\frac\s*\\\w+\s*\\class', body):
            self.err('"%s": put braces around \\class after an argument-taking command' % m.group(0))

    def items_json(self):
        out = []
        for i in self.items:
            text = re.sub(r'<[^>]+>', '', i['inner'])
            text = re.sub(r'\s+', ' ', self.resolve_plain(text)).strip()
            m = None
            for m in re.finditer(r'[.!?](?=\s+[A-Z(]|$)', text):
                if not re.search(r'\b(?:Cor|Def|Rem|Hyp|Thm|Ex|Conv|Props?|cf|e\.g|i\.e|resp)$', text[:m.start()]):
                    break
            out.append(dict(label=i['label'], number=i['number'], id=i['id'], kind=i['word'],
                            name=i['name'], status=i['status'], file=i['file'], section=i['section'],
                            page=self.page_of_obj(i),
                            statement_first_sentence=(text[:m.end()] if m else text)[:300]))
        return out

    def resolve_plain(self, text):
        return re.sub(r'<[^>]+>', '', self.resolve(text, 'items.json'))

    def site_manifest(self, site_pages):
        pages = sorted(site_pages)
        blob = json.dumps({'pages': pages, 'ids': self.id_page}, sort_keys=True).encode()
        return {
            'version': hashlib.sha256(blob).hexdigest()[:16],
            'pages': pages,
            'ids': self.id_page,
        }

    def copy_site_assets(self, site_dir):
        assets = site_dir / 'assets'
        fonts_dst = assets / 'fonts'
        if assets.exists():
            shutil.rmtree(assets)
        fonts_dst.mkdir(parents=True)
        shutil.copy2(self.root / 'theme/style.css', assets / 'style.css')
        shutil.copy2(self.root / 'theme/fonts.css', assets / 'fonts.css')
        for f in (self.root / 'theme/assets/fonts').glob('*.woff2'):
            shutil.copy2(f, fonts_dst / f.name)
        shutil.copy2(self.root / 'theme/sw.js', site_dir / 'sw.js')


def main():
    g = Guide()
    monolith, site_pages = g.render()
    if g.errors:
        for e in g.errors:
            print('error:', e, file=sys.stderr)
        print('build failed: %d error(s)' % len(g.errors), file=sys.stderr)
        sys.exit(1)
    out = ROOT / 'build'
    out.mkdir(exist_ok=True)
    (out / 'guide.html').write_text(monolith)
    (out / 'items.json').write_text(json.dumps(g.items_json(), ensure_ascii=False, indent=1) + '\n')
    site = out / 'site'
    if site.exists():
        shutil.rmtree(site)
    site.mkdir()
    for name, html_page in site_pages.items():
        (site / name).write_text(html_page)
    g.copy_site_assets(site)
    manifest = g.site_manifest(site_pages)
    (out / 'site-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + '\n')
    (site / 'site-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + '\n')
    print('built build/guide.html (%d bytes, %d items, %d sections)' % (
        len(monolith.encode()), len(g.items), len(g.sections)))
    print('built build/site/ (%d pages)' % len(site_pages))


if __name__ == '__main__':
    main()
