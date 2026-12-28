"""The release check for a whole topic: runs every other check on all of its packages, then compares them with each other.

Usage:  python tools/check_topic.py --topic <topic folder> [--draft]

  each package   shared core unchanged, content rules, 10-minute limit, finished zip valid and newer than its sources,
                 Reference Pack complete with references that exist in CLAUDE.md
  each part      CORE, ACC and INT are all there (Section 2.1a)
  the topic      no ID used twice (28.2); same title, NCERT record and voice everywhere (27.5, 27.14); no part missing

--draft leaves out the finished zip and the Reference Pack, for use while the packages are still being written.
It cannot judge the teaching, the pictures or how the lesson feels: the browser test (tools/mock_lms.html), an LMS test and
a human review are still needed. Exit code 1 when there are errors."""
import argparse
import os
import re
import sys

import check_core
import check_lesson
import check_time
import lesson_model as lm
import scorm_validate


def newest(folder):
    return max((os.path.getmtime(os.path.join(d, n)) for d, _, fs in os.walk(folder) for n in fs), default=0)


def check_zip(folder, cfg, f):
    path = os.path.join(folder, cfg['zip_name'])
    if not os.path.exists(path):
        f.error('26.5', 'the release zip %s has not been built (tools/build_zip.py)' % cfg['zip_name'])
        return
    if max(newest(os.path.join(folder, cfg['lesson_dir'])), os.path.getmtime(os.path.join(folder, 'topic.json'))) > os.path.getmtime(path):
        f.error('26.5', '%s is older than its sources: build it again' % cfg['zip_name'])
    errs, warns = scorm_validate.validate(path)
    for e in errs:
        f.error('7.4', e)
    for w in warns:
        f.warn('7.4', w)


def check_pack(folder, f):
    p = os.path.join(folder, 'REFERENCE_PACK.md')
    if not os.path.exists(p):
        f.error('1.6', 'REFERENCE_PACK.md is missing')
        return
    text = lm.read_text(p)
    if lm.TODO in text:
        f.error('1.6', 'REFERENCE_PACK.md still has %d %s place(s) to fill' % (text.count(lm.TODO), lm.TODO))
    for k in ('R-SPEC', 'R-LESSON', 'R-DOC', 'R-SRC'):
        if k not in text:
            f.error('1.6', 'REFERENCE_PACK.md has no %s section' % k)
    open_boxes = len(re.findall(r'- \[ \]', text))
    if open_boxes:
        f.warn('1.6', '%d evidence box(es) in REFERENCE_PACK.md are not ticked' % open_boxes)
    rules = os.path.join(lm.ROOT, 'CLAUDE.md')
    if os.path.exists(rules):
        known = set(re.findall(r'^\| (REF-[A-Z]\d+) \|', lm.read_text(rules), re.M))
        for r in sorted(set(re.findall(r'REF-[A-Z]\d+', text)) - known):
            f.error('25.2', '%s is cited but is not in the reference register' % r)


def compare(packages, f):
    """packages: [(name, cfg, voice)]"""
    for k in ('package_id', 'manifest_id', 'code', 'zip_name'):
        seen = {}
        for name, cfg, _ in packages:
            seen.setdefault(cfg[k], []).append(name)
        for v, where in seen.items():
            if len(where) > 1:
                f.error('28.2', '%s %s is used by %s' % (k, v, ' and '.join(where)))
    first = packages[0]
    for k, section in (('title', '27.14'), ('ncert', '27.14'), ('parts', '28.1'), ('class', '27.14'), ('subject', '27.14'), ('chapter', '27.14'), ('topic', '27.14')):
        for name, cfg, _ in packages[1:]:
            if k == 'ncert' and cfg['part'] != first[1]['part']:       # a later part covers other pages
                same = all(cfg[k].get(x) == first[1][k].get(x) for x in lm.NCERT_FIELDS if x != 'pages')
            else:
                same = cfg[k] == first[1][k]
            if not same:
                f.error(section, '%s differs between %s and %s' % (k, first[0], name))
    voices = {tuple(v.get(k) for k in ('provider', 'voice', 'engine', 'lang', 'rate')) for _, _, v in packages if v}
    if len(voices) > 1:
        f.error('27.5', 'the packages use different voices: ' + '; '.join(' '.join(map(str, v)) for v in sorted(voices)))
    parts = {}
    for name, cfg, _ in packages:
        parts.setdefault(cfg['part'], set()).add(cfg['path'])
    for n in range(1, first[1]['parts'] + 1):
        missing = set(lm.PATHS) - parts.get(n, set())
        if missing:
            f.error('2.1a', 'part %d has no %s package' % (n, ', '.join(sorted(missing))))


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', required=True, help='topic folder that holds the package folders')
    ap.add_argument('--draft', action='store_true', help='skip the finished zip and the Reference Pack')
    a = ap.parse_args()
    top = os.path.abspath(a.topic)
    folders = sorted(d for d, _, fs in os.walk(top) if 'topic.json' in fs)
    if not folders:
        sys.exit('No package (topic.json) found in %s' % top)
    if any(lm.is_legacy(d) for d in folders):
        sys.exit('That is the reference lesson. It predates version 1.5; use build_zip.py and check_core.py for it.')
    packages, errors, warnings = [], 0, 0
    for d in folders:
        name = os.path.relpath(d, top).replace('\\', '/')
        cfg, f = lm.load_cfg(d), lm.Findings()
        print('\n== %s   %s' % (name, cfg['package_id']))
        if check_core.check(d, verbose=False):
            f.error('18, rule 25', 'the shared core was changed in this package')
        lesson = lm.read_lesson(d)
        check_lesson.check(d, cfg, lesson, f)
        check_time.check(d, cfg, lesson, findings=f)
        if not a.draft:
            check_zip(d, cfg, f)
            check_pack(d, f)
        used = os.path.join(d, 'narration', 'voice_used.json')
        packages.append((name, cfg, lm.read_json(used) if os.path.exists(used) else None))
        if not a.draft and packages[-1][2] and packages[-1][2].get('role') != 'canonical':
            f.warn('27.5', 'voiced with the stand-in voice, not the canonical MyMercurie voice')
        f.show()
        errors, warnings = errors + len(f.errors), warnings + len(f.warnings)
    print('\n== the packages together')
    f = lm.Findings()
    compare(packages, f)
    f.show()
    errors, warnings = errors + len(f.errors), warnings + len(f.warnings)
    print('\ntopic check: %d package(s), %d error(s), %d warning(s)%s' % (
        len(packages), errors, warnings, ' (draft: zip and Reference Pack not checked)' if a.draft else ''))
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
