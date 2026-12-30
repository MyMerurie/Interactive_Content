"""Compares a lesson with its approved script, because script text is used word for word (CLAUDE.md, Section 1 rule 6).

Usage:  python tools/check_script.py --topic <package folder> --script <approved script .docx, .md or .txt>
            saves the script's text, unchanged, as SCRIPT.md in the package folder, then checks
        python tools/check_script.py --topic <package folder>
            checks again with the saved SCRIPT.md

  ERROR    narration: a word was changed, left out, added or moved. Numbers and symbols count as equal to their words
           ("7 squared is 49" and "seven squared is forty-nine"), because voice and captions share the spoken form
  ERROR    screens: a numbered screen's title or the number of screens differs from the script
  WARNING  on-screen text, instructions, feedback and hints that were not found word for word in the lesson. Look at each
           one: text put together from pieces in the code can be right and still not be found

A difference the content owner approved goes in topic.json, with the reason:
  "script_exceptions": [{"text": "the words as reported", "why": "who approved it, and why"}]
Exit code 1 on errors."""
import argparse
import difflib
import html
import os
import re
import sys
import zipfile

import lesson_model as lm

SCREEN = re.compile(r'^\W*(SCREEN\s+(\d+)|FINAL SCREEN)\s*(?:[–—:·-]\s*(.*))?$', re.I)
FIELD = re.compile(r'^\W*(Learning objective|Narration|On-screen content|Visual placement|Visual description|Interaction|Interaction type|'
                   r'Learner action|Expected response|Feedback|Hint|Completion|Key takeaways|Next|Next topic|Next part)\W*?:\W*(.*)$', re.I)
UNITS = {'V': 'volt', 'A': 'ampere', 'W': 'watt', 'cm': 'centimetre', 'mm': 'millimetre', 'm': 'metre', 'km': 'kilometre',
         'kg': 'kilogram', 'g': 'gram', 'sq': 'square'}
MARKS = (('²', ' squared '), ('³', ' cubed '), ('×', ' times '), ('÷', ' divided by '), ('%', ' per cent '), ('°C', ' degrees celsius '),
         ('=', ' equals '), ('+', ' plus '), ('−', ' minus '), ('√', ' square root of '), ('&', ' and '))
ONES = ('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen '
        'nineteen').split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
ORD = {'one': 'first', 'two': 'second', 'three': 'third', 'five': 'fifth', 'eight': 'eighth', 'nine': 'ninth', 'twelve': 'twelfth'}
NUMBER = set(ONES + TENS + ['hundred', 'thousand', 'lakh', 'crore', 'million'])


def number(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + (' ' + ONES[n % 10] if n % 10 else '')
    for size, name in ((10000000, 'crore'), (100000, 'lakh'), (1000, 'thousand'), (100, 'hundred')):
        if n >= size:
            return number(n // size) + ' ' + name + (' ' + number(n % size) if n % size else '')


def ordinal(n):
    w = number(n).split()
    w[-1] = ORD.get(w[-1]) or (w[-1][:-1] + 'ieth' if w[-1].endswith('y') else w[-1] + 'th')
    return ' '.join(w)


def tokens(text):
    """The words of a text in one spoken form, so that digits in the script equal words in the caption."""
    t = html.unescape(text).replace('’', "'").replace('‘', "'")
    for a, b in MARKS:
        t = t.replace(a, b)
    t = re.sub(r'(?<=\d),(?=\d)', '', t)
    t = re.sub(r'\b(\d+)(?:st|nd|rd|th)\b', lambda m: ordinal(int(m.group(1))), t)
    t = re.sub(r'(\d+)\.(\d+)', lambda m: number(int(m.group(1))) + ' point ' + ' '.join(ONES[int(d)] for d in m.group(2)), t)
    t = re.sub(r'(\d+) ?(%s)\b' % '|'.join(UNITS), lambda m: m.group(1) + ' ' + UNITS[m.group(2)] + 's', t)
    t = re.sub(r'\d+', lambda m: ' %s ' % number(int(m.group(0))), t)
    w = re.findall(r"[^\W_]+(?:'[^\W_]+)*", t.lower())
    return [x for i, x in enumerate(w) if not (x == 'and' and 0 < i < len(w) - 1 and w[i - 1] in ('hundred', 'thousand') and w[i + 1] in NUMBER)]


def read_script(path):
    if not path.lower().endswith('.docx'):
        return lm.read_text(path)
    with zipfile.ZipFile(path) as z:
        x = z.read('word/document.xml').decode('utf-8')
    out = []
    for p in re.findall(r'<w:p[ >].*?</w:p>', x, re.S):
        p = re.sub(r'<w:del [^>]*>.*?</w:del>', '', p, flags=re.S)                      # tracked deletions are not script text
        p = re.sub(r'<w:br(?: [^>]*)?/>', '\n', re.sub(r'<w:tab(?: [^>]*)?/>', ' ', p))
        out.append(html.unescape(re.sub(r'<[^>]+>', '', p)))
    return '\n'.join(out) + '\n'


def parse(text):
    """[{title, final, narration:[...], shown:[...]}] in script order."""
    screens, field = [], None
    for raw in text.splitlines():
        line = raw.strip().strip('*#').strip()
        if not line:
            continue
        m = SCREEN.match(line)
        if m:
            screens.append({'title': (m.group(3) or '').strip(' *'), 'final': not m.group(2), 'narration': [], 'shown': []})
            field = None
            continue
        if not screens:
            continue
        s, m = screens[-1], FIELD.match(line)
        if m:
            field, line = m.group(1).lower(), m.group(2).strip()
            if not line:
                continue
        if field == 'narration':
            if not re.match(r'^\(.*\)$', line):                                          # "(The learner's turn opens here...)"
                s['narration'].append(line)
        elif field == 'on-screen content':
            line = re.sub(r'^[-•*]\s*', '', line)
            line = re.sub(r'^[A-Z][^:"“]{0,40}(?:\([^)]*\))?:\s+', '', line)            # "Heading: ", "Card 1: "
            s['shown'] += [('on-screen', x) for x in re.split(r'\s+·\s+', line)]
        elif field in ('feedback', 'hint'):
            s['shown'] += [(field, x) for x in re.findall(r'["“]([^"”]+)["”]', line)]
        elif field == 'learner action':
            s['shown'].append(('instruction', line))
        elif field == 'key takeaways':
            s['shown'].append(('takeaway', re.sub(r'^[-•*]\s*', '', line)))
    return screens


def lesson_text(topic_dir, cfg):
    """Every word the lesson files can show, as one line of tokens."""
    core = lm.read_json(os.path.join(lm.HERE, 'core.json'))
    names = {'engine.js', 'kit.js', 'kitx.js', 'scorm12.js', 'mascot.js', 'boot.js'} | {x.split('/')[-1] for x in core['core_files']}
    folder = os.path.join(topic_dir, cfg['lesson_dir'], 'assets')
    src = ' '.join(lm.read_text(os.path.join(folder, n)) for n in sorted(os.listdir(folder)) if n.endswith('.js') and n not in names)
    src = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), src).replace("\\'", "'").replace('\\"', '"').replace('\\n', ' ')
    src = src.replace('<sup>2</sup>', '²').replace('<sup>3</sup>', '³')
    src = re.sub(r'</?(?:b|i|em|strong|sup|sub|span)(?:\s[^<>]*)?>', '', src)
    return ' ' + ' '.join(tokens(re.sub(r'</?[a-z][a-z0-9]*(?:\s[^<>]*)?/?>', ' ', src))) + ' '        # tags only, never "i<n"


def check(topic_dir, cfg, lesson, f):
    path = os.path.join(topic_dir, 'SCRIPT.md')
    screens = parse(lm.read_text(path)) if os.path.exists(path) else []
    if not any(s['narration'] for s in screens):
        f.error('1', 'SCRIPT.md does not hold the approved script: run tools/check_script.py --topic <folder> --script <file>')
        return
    allowed = []
    for x in cfg.get('script_exceptions', []):
        if len(str(x.get('why') or '').split()) < 3:
            f.error('1', 'script exception %r needs a reason: who approved it, and why' % x.get('text'))
        allowed.append(' '.join(tokens(x.get('text') or '')))
    ok = lambda words: ' '.join(words) in allowed

    S = [s for s in lesson['scenes'] if not s.get('intro')]
    want, got, at = [], [], []
    for n, s in enumerate(screens, 1):
        w = tokens(' '.join(s['narration']))
        want += w
        at += [n] * len(w)
    where = []
    for s in S:
        w = tokens(' '.join(s.get('lines') or []))
        got += w
        where += [s['id']] * len(w)
    for op, a, b, c, d in difflib.SequenceMatcher(None, want, got, autojunk=False).get_opcodes():
        if op == 'equal' or (ok(want[a:b]) and b > a) or (ok(got[c:d]) and d > c):
            continue
        place = 'screen %d' % at[min(a, len(at) - 1)] + (', scene %s' % where[min(c, len(where) - 1)] if where else '')
        near = ' '.join(want[max(0, a - 4):a])
        f.error('1', 'narration, %s, after "%s": script "%s", lesson "%s"' % (place, near, ' '.join(want[a:b])[:160], ' '.join(got[c:d])[:160]))
    if len(S) != len(screens):
        f.error('2', 'the script has %d screens, the lesson has %d scenes' % (len(screens), len(S)))
    for s, sc in zip(screens, S):
        if s['title'] and tokens(s['title']) != tokens(lm.plain(sc.get('concept') or sc.get('chapter'))) and not ok(tokens(s['title'])):
            f.error('2', 'the script calls a screen %r, the lesson calls it %r' % (s['title'], lm.plain(sc.get('concept') or sc.get('chapter'))))
    text, seen, short = lesson_text(topic_dir, cfg), set(), 0
    for n, s in enumerate(screens, 1):
        for kind, x in s['shown']:
            w = tokens(x)
            if len(re.findall(r'[^\W\d_]{2,}', x)) < 3:                  # labels and sums are often drawn from pieces
                short += x not in seen
                seen.add(x)
                continue
            if w and x not in seen and ' %s ' % ' '.join(w) not in text and not ok(w):
                f.warn('1', '%s text of screen %d was not found word for word: %s' % (kind, n, x[:180]))
            seen.add(x)
    if short:
        print('note: %d label(s) or sums of one or two words are not checked here; compare them on the screen' % short)


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', required=True, help='package folder that contains topic.json')
    ap.add_argument('--script', help='the approved script; its text is saved as SCRIPT.md')
    a = ap.parse_args()
    topic_dir = os.path.abspath(a.topic)
    if a.script:
        text = read_script(a.script)
        if not any(s['narration'] for s in parse(text)):
            sys.exit('No "SCREEN 01 – title" with a "Narration:" field was found in %s. Nothing was saved.' % a.script)
        with open(os.path.join(topic_dir, 'SCRIPT.md'), 'w', encoding='utf-8', newline='\n') as out:
            out.write(text)
    cfg, f = lm.load_cfg(topic_dir), lm.Findings()
    check(topic_dir, cfg, lm.read_lesson(topic_dir), f)
    f.show()
    print('script check: %d error(s), %d to look at' % (len(f.errors), len(f.warnings)))
    sys.exit(1 if f.errors else 0)


if __name__ == '__main__':
    main()
