"""Builds the SCORM 1.2 package for ONE topic from its topic.json.

Usage:  python tools/build_zip.py --topic electricity [--allow-silent] [--allow-placeholders]

Reads  <topic>/topic.json  (identifiers, titles, zip name, mastery score, files to skip)
Writes <topic>/<zip_name>, then validates it with scorm_validate.py and fails on any error.

Gates (a build stops unless the flag is given):
  * placeholders: the text TODO-TOPIC anywhere in the lesson means unfinished scaffold content
        (--allow-placeholders to build a work-in-progress package)
  * narration: every line in narration/narration_script.json needs a clip listed in assets/audio/narration.js
        (--allow-silent to build before the voice has been generated)
Never zip a package by hand and never edit imsmanifest.xml: change topic.json or this script and rebuild."""
import argparse
import json
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scorm_validate  # noqa: E402

DEV_EXT = ('.py', '.md', '.map', '.bak')
TEXT_EXT = ('.html', '.js', '.css', '.json', '.xml', '.txt')


def load_cfg(topic_dir):
    p = os.path.join(topic_dir, 'topic.json')
    if not os.path.exists(p):
        sys.exit('No topic.json in %s' % topic_dir)
    cfg = json.load(open(p, encoding='utf-8'))
    for k in ('code', 'title', 'manifest_id', 'package_title', 'zip_name', 'lesson_dir', 'topic_file'):
        if not cfg.get(k):
            sys.exit('topic.json is missing "%s"' % k)
    if str(cfg.get('lms_version', '1.2')) != '1.2':
        sys.exit('This builder produces SCORM 1.2 only (topic.json lms_version=%s)' % cfg.get('lms_version'))
    return cfg


def collect(lesson, skip):
    files = []
    for d, dirs, fs in os.walk(lesson):
        dirs[:] = [x for x in dirs if not x.startswith('.')]
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), lesson).replace('\\', '/')
            if f.startswith('.') or f in skip or rel in skip or f.endswith(DEV_EXT):
                continue
            files.append(rel)
    return sorted(files)


def gate_placeholders(lesson, files):
    hits = []
    for rel in files:
        if rel.endswith(TEXT_EXT):
            with open(os.path.join(lesson, rel), encoding='utf-8', errors='replace') as f:
                if 'TODO-TOPIC' in f.read():
                    hits.append(rel)
    return hits


def gate_narration(topic_dir, lesson):
    script = os.path.join(topic_dir, 'narration', 'narration_script.json')
    nar = os.path.join(lesson, 'assets', 'audio', 'narration.js')
    if not os.path.exists(script):
        return ['narration/narration_script.json is missing (run tools/make_voice.py)']
    if not os.path.exists(nar):
        return ['assets/audio/narration.js is missing (run tools/make_voice.py)']
    lines = json.load(open(script, encoding='utf-8'))
    have = set(re.findall(r'"([^"]+)":\s*\{"file"', open(nar, encoding='utf-8').read()))
    missing = [k for k in lines if k not in have]
    stale = [k for k in have if k not in lines]
    out = []
    if missing:
        out.append('%d narration line(s) have no clip, e.g. %s (run tools/make_voice.py)' % (len(missing), ', '.join(missing[:4])))
    if stale:
        out.append('%d clip(s) belong to lines that no longer exist, e.g. %s' % (len(stale), ', '.join(stale[:4])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--topic', required=True, help='topic folder that contains topic.json')
    ap.add_argument('--allow-silent', action='store_true')
    ap.add_argument('--allow-placeholders', action='store_true')
    a = ap.parse_args()
    topic_dir = os.path.abspath(a.topic)
    cfg = load_cfg(topic_dir)
    lesson = os.path.join(topic_dir, cfg['lesson_dir'])
    out = os.path.join(topic_dir, cfg['zip_name'])
    files = collect(lesson, set(cfg.get('skip', [])))
    if 'index.html' not in files:
        sys.exit('lesson has no index.html')

    problems = []
    ph = gate_placeholders(lesson, files)
    if ph and not a.allow_placeholders:
        problems.append('unfinished scaffold text (TODO-TOPIC) in: %s' % ', '.join(ph))
    if not a.allow_silent:
        problems += gate_narration(topic_dir, lesson)
    if problems:
        sys.exit('BUILD STOPPED:\n  - ' + '\n  - '.join(problems))

    res = ''.join('      <file href="%s"/>\n' % escape(f, {'"': '&quot;'}) for f in files)
    man = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="%(mid)s" version="1.0"
  xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2"
  xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:schemaLocation="http://www.imsproject.org/xsd/imscp_rootv1p1p2 imscp_rootv1p1p2.xsd http://www.imsglobal.org/xsd/imsmd_rootv1p2p1 imsmd_rootv1p2p1.xsd http://www.adlnet.org/xsd/adlcp_rootv1p2 adlcp_rootv1p2.xsd">
  <metadata><schema>ADL SCORM</schema><schemaversion>1.2</schemaversion></metadata>
  <organizations default="org1">
    <organization identifier="org1">
      <title>%(title)s</title>
      <item identifier="item1" identifierref="res1" isvisible="true">
        <title>%(title)s</title>
        <adlcp:masteryscore>%(mastery)d</adlcp:masteryscore>
      </item>
    </organization>
  </organizations>
  <resources>
    <resource identifier="res1" type="webcontent" adlcp:scormtype="sco" href="index.html">
%(files)s    </resource>
  </resources>
</manifest>
''' % {'mid': escape(cfg['manifest_id'], {'"': '&quot;'}), 'title': escape(cfg['package_title']),
       'mastery': int(cfg.get('mastery_score', 0)), 'files': res}

    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('imsmanifest.xml', man)
        for f in files:
            z.write(os.path.join(lesson, f), f)

    errs, warns = scorm_validate.validate(out)
    for w in warns:
        print('WARNING', w)
    for e in errs:
        print('ERROR  ', e)
    if errs:
        os.remove(out)
        sys.exit('BUILD FAILED validation (%d error(s)); the zip was removed.' % len(errs))
    print('Built %s: %d KB, %d files, validator clean%s' % (
        cfg['zip_name'], os.path.getsize(out) // 1024, len(files) + 1, ' (%d warning(s))' % len(warns) if warns else ''))


if __name__ == '__main__':
    main()
