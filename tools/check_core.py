"""Checks that a topic still uses the shared lesson core unchanged (guideline rule 25: reuse, never fork).

Usage:  python tools/check_core.py --topic <topic folder> [--sync]

Compares every file listed in tools/core.json with the reference topic (default: electricity), byte for byte.
  OK        identical
  DIFFERS   the topic edited a core file: move the change into the reference topic (Section 21), then --sync
  MISSING   the file is absent from the topic
A file may differ only if topic.json lists it in "core_overrides" with an approved decision (ADR) id, e.g.
  "core_overrides": [{"file": "assets/kit.js", "adr": "0003"}]
--sync copies the reference version over every DIFFERS/MISSING file that has no override. Exit code 1 when drift remains."""
import argparse
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--topic', required=True)
    ap.add_argument('--sync', action='store_true')
    a = ap.parse_args()
    core = json.load(open(os.path.join(HERE, 'core.json'), encoding='utf-8'))
    topic_dir = os.path.abspath(a.topic)
    cfg = json.load(open(os.path.join(topic_dir, 'topic.json'), encoding='utf-8'))
    ref = os.path.join(ROOT, core['reference'])
    ref_lesson = os.path.join(ref, json.load(open(os.path.join(ref, 'topic.json'), encoding='utf-8'))['lesson_dir'])
    lesson = os.path.join(topic_dir, cfg['lesson_dir'])
    over = {o['file']: o.get('adr') for o in cfg.get('core_overrides', [])}
    bad = 0
    for rel in core['core_files']:
        r, t = os.path.join(ref_lesson, rel), os.path.join(lesson, rel)
        if rel in over:
            print('OVERRIDE %s (ADR %s)' % (rel, over[rel]))
            continue
        if not os.path.exists(t):
            state = 'MISSING'
        elif sha(r) != sha(t):
            state = 'DIFFERS'
        else:
            state = 'OK'
        if state != 'OK' and a.sync and os.path.abspath(r) != os.path.abspath(t):
            os.makedirs(os.path.dirname(t), exist_ok=True)
            shutil.copyfile(r, t)
            state += ' -> synced'
        elif state != 'OK':
            bad += 1
        print('%-8s %s' % (state.split(' ')[0] if '->' not in state else 'SYNCED', rel))
    print('core check: %s' % ('clean' if not bad else '%d file(s) drifted' % bad))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
