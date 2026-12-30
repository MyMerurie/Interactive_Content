"""Checks that a package still uses the shared lesson core unchanged (guideline rules 25 and 27: reuse, never fork).

Usage:  python tools/check_core.py --topic <package folder> [--sync]

Compares every core file listed in tools/core.json with the package's reference lesson (topic.json "reference_lesson"),
byte for byte.
  OK        identical
  DIFFERS   the package edited a core file: move the change into the reference lesson (Section 21), then --sync
  MISSING   the file is absent from the package
  OVERRIDE  different on purpose, with an approved decision
  REJECTED  listed as an override, but no decision record was found

A file may differ only when topic.json names the approved decision and its record exists as docs/adr/<id>-<title>.md:
  "core_overrides": [{"file": "assets/kit.js", "adr": "0003"}]

--sync copies the reference version over every DIFFERS or MISSING file. Local edits to those files are lost, so move
them into the reference first. Exit code 1 when anything still differs."""
import argparse
import glob
import hashlib
import os
import shutil
import sys

import lesson_model as lm


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def decision(adr):
    """The decision record for an id, or None. Only plain ids are accepted."""
    if not adr or not str(adr).replace('-', '').isalnum():
        return None
    found = glob.glob(os.path.join(lm.ROOT, 'docs', 'adr', str(adr) + '*.md'))
    return os.path.relpath(found[0], lm.ROOT) if found else None


def reference_lesson(name=None):
    """(core, lesson folder) of a reference lesson from core.json, or a clear message when it is not here."""
    core = lm.read_json(os.path.join(lm.HERE, 'core.json'))
    others = core.get('other_references', {})
    if name and name != core['reference']:
        if name not in others:
            sys.exit('%r is not a reference lesson in tools/core.json. Known: %s' % (name, ', '.join([core['reference']] + list(others))))
        core = dict(core, reference=name, core_files=others[name]['core_files'],
                    guidelines_version=others[name].get('guidelines_version', '1.5'))
    ref = os.path.join(lm.ROOT, core['reference'])
    if not os.path.exists(os.path.join(ref, 'topic.json')):
        sys.exit('The reference lesson "%s" is not in %s.\nThe shared core is copied from it and compared with it, so add that '
                 'folder first (Section 26.1).' % (core['reference'], lm.ROOT))
    return core, os.path.join(ref, lm.read_json(os.path.join(ref, 'topic.json'))['lesson_dir'])


def check(topic_dir, sync=False, verbose=True):
    """Returns the number of core files that still differ."""
    cfg = lm.load_cfg(topic_dir)
    core, ref_lesson = reference_lesson(cfg.get('reference_lesson'))
    lesson = os.path.join(topic_dir, cfg['lesson_dir'])
    over = {o.get('file'): o.get('adr') for o in cfg.get('core_overrides', [])}
    bad = 0
    for rel in core['core_files']:
        r, t, note = os.path.join(ref_lesson, rel), os.path.join(lesson, rel), ''
        if not os.path.exists(r):
            state, note = 'MISSING', ' (absent from the reference lesson itself)'
        elif not os.path.exists(t):
            state = 'MISSING'
        else:
            state = 'OK' if sha(r) == sha(t) else 'DIFFERS'
        if state != 'OK' and rel in over:
            record = decision(over[rel])
            state, note = ('OVERRIDE', ' (%s)' % record) if record else (
                'REJECTED', ' (no docs/adr/%s*.md: an override needs an approved decision, Section 21)' % (over[rel] or '<id>'))
        elif state != 'OK' and sync and os.path.exists(r):
            os.makedirs(os.path.dirname(t), exist_ok=True)
            shutil.copyfile(r, t)
            state = 'SYNCED'
        bad += state in ('MISSING', 'DIFFERS', 'REJECTED')
        if verbose or state != 'OK':
            print('%-8s %s%s' % (state, rel, note))
    print('core check: %s' % ('clean' if not bad else '%d file(s) drifted' % bad))
    return bad


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', required=True, help='package folder that contains topic.json')
    ap.add_argument('--sync', action='store_true', help='copy the reference version over files that differ')
    a = ap.parse_args()
    sys.exit(1 if check(os.path.abspath(a.topic), a.sync) else 0)


if __name__ == '__main__':
    main()
