"""Builds the SCORM 1.2 zip for ONE package from its topic.json, and refuses to build one that breaks the rules.

Usage:  python tools/build_zip.py --topic <package folder> [--allow-placeholders] [--allow-silent]

Reads  <folder>/topic.json   identifiers, titles, zip name, mastery score, files to skip
Writes <folder>/<zip_name>   the manifest is generated, never written by hand

A release build stops on any of these
  placeholders  TODO-TOPIC anywhere in the lesson or topic.json
  content       check_lesson.py finds an error (IDs, NCERT record, screens, instructions, feedback, pictures)
  narration     a line has no clip, a clip has no line, or a listed clip file is missing
  script        check_script.py finds narration or a screen title that differs from the approved script (guide 2.0)
  time          the learner would need more than 10 minutes (check_time.py)
  structure     scorm_validate.py finds an error in the finished zip

Work in progress: --allow-placeholders prints content problems as a to-do list, and --allow-silent builds before the
voice exists. Either one writes <name>_WIP.zip, so an unfinished package cannot be mistaken for a release.

The new zip replaces the old one only after it has passed: a failed build never destroys the last good package.
Never zip a package by hand and never edit imsmanifest.xml: change topic.json or this script and rebuild."""
import argparse
import os
import sys
import zipfile
from xml.sax.saxutils import escape

import check_lesson
import check_script
import check_time
import lesson_model as lm
import scorm_validate

DEV_EXT = ('.py', '.md', '.map', '.bak', '.tpl', '.psd', '.part')
OS_FILES = ('thumbs.db', 'desktop.ini')
TEXT_EXT = ('.html', '.js', '.css', '.json', '.xml', '.txt')
MANIFEST = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="%(mid)s" version="%(version)s"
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
'''


def collect(lesson, skip):
    """Every file that ships, as sorted paths relative to the lesson folder."""
    files = []
    for d, dirs, fs in os.walk(lesson):
        dirs[:] = [x for x in dirs if not x.startswith('.')]
        for n in fs:
            rel = os.path.relpath(os.path.join(d, n), lesson).replace('\\', '/')
            if n.startswith('.') or n in skip or rel in skip or n.lower() in OS_FILES or n.lower().endswith(DEV_EXT):
                continue
            files.append(rel)
    return sorted(files)


def gate_placeholders(topic_dir, lesson, files, f):
    hits = [r for r in files if r.endswith(TEXT_EXT) and lm.TODO in lm.read_text(os.path.join(lesson, r))]
    if lm.TODO in lm.read_text(os.path.join(topic_dir, 'topic.json')):
        hits.append('topic.json')
    if hits:
        f.error('26.5', 'unfinished scaffold text (%s) in: %s' % (lm.TODO, ', '.join(hits)))


def gate_narration(topic_dir, cfg, data, f):
    """The lesson file is read afresh, so an edited line is caught even if the saved script is out of date."""
    lines, clips = lm.narration_lines(data), lm.read_clips(topic_dir, cfg)
    if clips is None:
        f.error('7.1', 'assets/audio/narration.js is missing (run tools/make_voice.py)')
        return
    saved = os.path.join(topic_dir, 'narration', 'narration_script.json')
    if not os.path.exists(saved):
        f.error('7.1', 'narration/narration_script.json is missing (run tools/make_voice.py)')
    else:
        old = lm.read_json(saved)
        changed = [k for k in lines if k in old and old[k] != lines[k]]
        if changed:
            f.error('18, rule 21', '%d line(s) changed after they were voiced, e.g. %s (run tools/make_voice.py)' % (len(changed), ', '.join(changed[:4])))
    audio = os.path.join(topic_dir, cfg['lesson_dir'], 'assets', 'audio')
    missing = [k for k in lines if k not in clips]
    stale = [k for k in clips if k not in lines]
    gone = [c['file'] for c in clips.values() if not os.path.exists(os.path.join(audio, c['file']))]
    if missing:
        f.error('7.1', '%d narration line(s) have no clip, e.g. %s (run tools/make_voice.py)' % (len(missing), ', '.join(missing[:4])))
    if stale:
        f.error('7.1', '%d clip(s) belong to lines that no longer exist, e.g. %s' % (len(stale), ', '.join(stale[:4])))
    if gone:
        f.error('7.1', '%d clip file(s) are listed but missing, e.g. %s' % (len(gone), ', '.join(gone[:4])))
    used = os.path.join(topic_dir, 'narration', 'voice_used.json')
    if not cfg['_legacy'] and os.path.exists(used) and lm.read_json(used).get('role') != 'canonical':
        f.warn('27.5', 'voiced with the stand-in voice, not the canonical MyMercurie voice')


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', required=True, help='package folder that contains topic.json')
    ap.add_argument('--allow-silent', action='store_true', help='work in progress: build before the voice exists')
    ap.add_argument('--allow-placeholders', action='store_true', help='work in progress: content problems become a to-do list')
    a = ap.parse_args()
    topic_dir = os.path.abspath(a.topic)
    cfg = lm.load_cfg(topic_dir)
    lesson = os.path.join(topic_dir, cfg['lesson_dir'])
    files = collect(lesson, set(cfg.get('skip', [])))
    if 'index.html' not in files:
        sys.exit('lesson has no index.html')
    data = lm.read_lesson(topic_dir)

    content, voice = lm.Findings(), lm.Findings()
    gate_placeholders(topic_dir, lesson, files, content)
    check_lesson.check(topic_dir, cfg, data, content)
    if not cfg['_legacy']:
        check_time.check(topic_dir, cfg, data, findings=content)
    if cfg['_v2'] and not cfg['_legacy']:
        check_script.check(topic_dir, cfg, data, content)
    gate_narration(topic_dir, cfg, data, voice)
    content.show(downgrade=a.allow_placeholders)
    voice.show(downgrade=a.allow_silent)
    if (content.errors and not a.allow_placeholders) or (voice.errors and not a.allow_silent):
        sys.exit('BUILD STOPPED: fix the errors above. Nothing was written; an earlier zip, if there is one, is unchanged.')

    wip = a.allow_placeholders or a.allow_silent
    name = cfg['zip_name'].replace('.zip', '_WIP.zip') if wip else cfg['zip_name']
    out, tmp = os.path.join(topic_dir, name), os.path.join(topic_dir, '.build_' + name)
    q = {'"': '&quot;'}
    man = MANIFEST % {
        'mid': escape(cfg['manifest_id'], q), 'version': escape(str(cfg.get('package_version', '1.0')), q),
        'title': escape(cfg['package_title']), 'mastery': int(cfg.get('mastery_score', 0)),
        'files': ''.join('      <file href="%s"/>\n' % escape(x, q) for x in files)}
    try:
        with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('imsmanifest.xml', man)
            for x in files:
                z.write(os.path.join(lesson, x), x)
        errs, warns = scorm_validate.validate(tmp)
        for w in warns:
            print('WARNING', w)
        for e in errs:
            print('ERROR  ', e)
        if errs:
            sys.exit('BUILD FAILED validation (%d error(s)). An earlier zip, if there is one, is unchanged.' % len(errs))
        os.replace(tmp, out)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    print('Built %s: %d KB, %d files, validator clean%s' % (
        name, os.path.getsize(out) // 1024, len(files) + 1, ' (%d warning(s))' % len(warns) if warns else ''))
    if wip:
        print('Work in progress only: do not upload this file.')
    elif not cfg['_legacy']:
        print('Next: test it, then record what it taught in .claude/skills/make-scorm/LESSONS.md and run python tools/learn.py check')


if __name__ == '__main__':
    main()
