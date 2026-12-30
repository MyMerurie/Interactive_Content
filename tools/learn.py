"""Keeps what each package taught, so that the next one is more accurate, in every session and on every computer.

Usage:  python tools/learn.py start      before a package: prints the open lessons, the results so far and what is still owed
        python tools/learn.py check      after a package: fails when knowledge was removed or a package was not recorded
        python tools/learn.py archive --why "<reason>" --approved-by "<who said yes>"
                                         keeps the old text of an approved replacement in ARCHIVE.md, so nothing is lost

The rule: knowledge is only added to. `check` compares the files with the last commit, with origin/main when it is known, and with
the commit that brought this tool:
  text      every line of CLAUDE.md, the guides, the skills and the lessons is still there, or is kept in ARCHIVE.md
  words     every word of tools/pronunciation.json is still listed
  checks    every error, warning and test message of the checking tools is still there
  files     no tool, template, skill or picture source was deleted
To correct a line, add the correction below it. Replacing a line needs a person's approval; then run `archive`.

LESSONS.md, beside the make-scorm skill, holds the lessons and one History row per package and stage. Exit code 1 on errors."""
import argparse
import ast
import datetime
import glob
import json
import os
import re
import subprocess
import sys

import lesson_model as lm

SKILL = '.claude/skills/make-scorm/'
LESSONS, ARCHIVE = SKILL + 'LESSONS.md', SKILL + 'ARCHIVE.md'
CHECKERS = re.compile(r'^tools/(check_\w+\.py|scorm_validate\.py|build_zip\.py|learn\.py|mock_lms\.html)$')
KEPT = re.compile(r'^(CLAUDE\.md|KAJAL_VOICE_GUIDE\.md|README\.md|\.claude/(skills|agents)/.+|tools/.+)$')
ROW = re.compile(r'^\|\s*(\d{4}-\d\d-\d\d)\s*\|\s*(MM_\w+)\s*\|\s*(\w+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(.*?)\s*\|$', re.M)


def git(*args):
    r = subprocess.run(['git', '-c', 'core.quotepath=off', *args], cwd=lm.ROOT, capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


def now_text(rel):
    p = os.path.join(lm.ROOT, rel)
    return lm.read_text(p) if os.path.exists(p) else None


def lines(text):
    return [re.sub(r'\s+', ' ', x).strip() for x in text.splitlines() if x.strip()]


def messages(rel, text):
    """The fixed words of every error, warning and test result: if one disappears, a check may have disappeared."""
    if rel.endswith('.html'):
        found = re.findall(r"""say\([^;]*?'([^'\n]{12,})'""", text)
    else:
        found = []
        try:
            tree = ast.parse(text)
        except SyntaxError:
            return ['(the file does not parse)']
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and getattr(n.func, 'attr', getattr(n.func, 'id', '')) in ('error', 'warn', 'exit', 'pattern', 'append', 'errs', 'warns'):
                found += [c.value for a in n.args for c in ast.walk(a) if isinstance(c, ast.Constant) and isinstance(c.value, str) and len(c.value) > 11]
    return [re.sub(r'\s+', ' ', x).strip() for x in found]


def removed():
    """[(file, what, text)] for everything that was there in a commit and is gone from the folder and from ARCHIVE.md."""
    out, seen = [], set()
    kept = set(lines(re.sub(r'^> ?', '', now_text(ARCHIVE) or '', flags=re.M)))
    first = (git('log', '--diff-filter=A', '--format=%H', '--', 'tools/learn.py') or '').split()[-1:]     # also what a later commit removed
    for base in ['HEAD', 'origin/main'] + first:
        for rel in (git('ls-tree', '-r', '--name-only', base) or '').splitlines():
            if not KEPT.match(rel) or '__pycache__' in rel:
                continue
            old, new = git('show', '%s:%s' % (base, rel)), now_text(rel)
            if old is None:
                continue
            if new is None:
                gone = [('file', rel)]
            elif rel.endswith('pronunciation.json'):
                try:
                    have = {w['word'] for w in json.loads(new)['words']}
                except (ValueError, KeyError, TypeError):
                    have = set()
                gone = [('word', w['word']) for w in json.loads(old)['words'] if w['word'] not in have]
            elif rel.endswith('.md'):
                have = set(lines(new))
                gone = [('line', x) for x in lines(old) if x not in have]
            elif CHECKERS.match(rel):
                have = set(messages(rel, new))
                gone = [('check', x) for x in messages(rel, old) if x not in have]
            else:
                gone = []
            for what, text in gone:
                if (rel, text) not in seen and text not in kept:
                    seen.add((rel, text))
                    out.append((rel, what, text))
    return out


def lessons():
    """[(title, body, status)]; the last Status line of a lesson counts, so a status is changed by adding a line."""
    out = []
    for part in re.split(r'^### ', now_text(LESSONS) or '', flags=re.M)[1:]:
        title, _, body = part.partition('\n')
        body = re.split(r'^## ', body, flags=re.M)[0].strip()
        status = re.findall(r'^- Status: (.+)$', body, re.M)
        out.append((title.strip(), body, status[-1].strip() if status else ''))
    return out


def history():
    return [dict(zip(('date', 'package', 'stage', 'tools', 'people', 'note'), m)) for m in ROW.findall(now_text(LESSONS) or '')]


def built():
    """Package IDs of every finished package in the working folders on this computer."""
    out = []
    for p in glob.glob(os.path.join(lm.ROOT, '*', 'p[0-9][0-9]', '*', 'topic.json')):
        cfg = lm.read_json(p)
        if cfg.get('package_id') and os.path.exists(os.path.join(os.path.dirname(p), cfg.get('zip_name') or '-')):
            out.append(cfg['package_id'])
    return sorted(out)


def unrecorded():
    done = {r['package'] for r in history()}
    return [x for x in built() if x not in done]


def awaiting_review():
    done = {r['package'] for r in history() if r['stage'] == 'reviewed'}
    return sorted({r['package'] for r in history()} - done)


def start():
    L, H = lessons(), history()
    is_open = [x for x in L if x[2].lower().startswith('open')]
    print('OPEN LESSONS: apply every one of these\n')
    for t, b, _ in is_open:
        print('%s\n%s\n' % (t, b))
    print('COVERED by a check, a tool or a step (%d): %s\n' % (len(L) - len(is_open), '; '.join(t for t, _, _ in L if (t not in [o[0] for o in is_open])) or 'none'))
    reviewed = [r for r in H if r['stage'] == 'reviewed']
    print('RESULTS: %d package(s) recorded, %d reviewed by a person' % (len({r['package'] for r in H}), len(reviewed)))
    for r in reviewed[-6:]:
        print('  %s  %-32s %s problem(s) a person found' % (r['date'], r['package'], r['people']))
    for x in awaiting_review():
        print('ASK the user for the listening check and review notes of %s' % x)
    for x in unrecorded():
        print('OWED: %s was built, but what it taught was never recorded in LESSONS.md' % x)


def check():
    f = lm.Findings()
    for rel, what, text in removed():
        f.error('learning', '%s: %s was removed: %s' % (rel, {'file': 'the file', 'word': 'a word', 'line': 'a line', 'check': 'a check message'}[what], text[:150]))
    for t, _, s in lessons():
        if not re.match(r'(open|covered by \S+)', s, re.I):
            f.error('learning', 'lesson %r needs a line "- Status: open" or "- Status: covered by <check, tool or step>"' % t)
    for x in unrecorded():
        f.error('learning', '%s was built but has no History row in LESSONS.md' % x)
    for r in history():
        if r['stage'] not in ('built', 'reviewed'):
            f.error('learning', 'History stage must be built or reviewed, not %r' % r['stage'])
    f.show()
    waiting = [x for x in (git('status', '--porcelain', '--untracked-files=all') or '').splitlines() if KEPT.match(x[3:].strip('"'))]
    if waiting:
        print('note: %d knowledge file(s) are not committed yet. Other computers and new worktrees do not have them' % len(waiting))
    print('learning check: %s' % ('clean' if not f.errors else '%d error(s)' % len(f.errors)))
    return len(f.errors)


def archive(why, who):
    gone = [x for x in removed() if x[1] != 'file']
    if not gone:
        sys.exit('Nothing was removed, so there is nothing to archive')
    if min(len(why.split()), len(who.split())) < 1 or len(why.split()) < 3:
        sys.exit('--why needs a real reason, and --approved-by the person who said yes')
    out = ['', '## %s · approved by %s' % (datetime.date.today().isoformat(), who), '', 'Why: ' + why]
    for rel in sorted({g[0] for g in gone}):
        out += ['', 'From `%s`:' % rel, ''] + ['> ' + t for r, _, t in gone if r == rel]
    with open(os.path.join(lm.ROOT, ARCHIVE), 'a', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')
    print('Kept %d old line(s) in %s' % (len(gone), ARCHIVE))


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('do', choices=['start', 'check', 'archive'])
    ap.add_argument('--why', default='')
    ap.add_argument('--approved-by', default='')
    a = ap.parse_args()
    if a.do == 'start':
        start()
    elif a.do == 'archive':
        archive(a.why, a.approved_by)
    else:
        sys.exit(1 if check() else 0)


if __name__ == '__main__':
    main()
