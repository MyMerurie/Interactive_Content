"""Creates the packages of a new topic from the reference lesson: one independent package per path (Section 2.1a).

Usage (from the folder that holds tools/ and the reference lesson):
  python tools/new_topic.py --dir potential_difference --class 10 --subject Science --chapter 11 --topic 2 \
         --title "Electric Potential and Potential Difference" \
         [--ncert-textbook "Science, Class X" --ncert-edition "Reprint 2025-26" --ncert-chapter "Electricity" --ncert-pages "173-174"] \
         [--part 1 --parts 2 --part-title "Potential difference"] [--paths core,accelerate,intensive] [--subject-short Sci]
         [--reference electricity|Reference] [--with circuit]

--title must be the exact NCERT topic heading: do not shorten or reword it (Section 27.14).
--part-title is the script's own name for one part. It becomes the big title, with the NCERT heading above it.
--reference chooses which reference lesson in core.json supplies the shared core and the look. Reference has the concept
index and the approved mascot; its lessons draw their own scenes, so they start from scene_topic.js.tpl and have no figs.js.

Creates
  <dir>/p01/core/          CORE package
  <dir>/p01/accelerate/    ACC package
  <dir>/p01/intensive/     INT package
      topic.json             IDs, names, NCERT record: every per-package value
      SCRIPT.md              the short script to fill in first (Section 28.1)
      REFERENCE_PACK.md      the compulsory reference pack (Section 1.6)
      ASSET_INVENTORY.md     the picture list (Section 27.9)
      lesson/index.html      generated from the reference index.html
      lesson/assets/         the shared core, copied unchanged, plus topic<N>.js and figs.js for this package
A topic that cannot be taught in 10 minutes is split into parts, with the content owner's approval (Section 27.15):
run this again with --part 2 --parts 2 to add <dir>/p02/.

Every place the author must fill is marked TODO-TOPIC, and no release package can be built while one remains.
Next: write the scripts, then the lessons, then make_voice.py, then check_topic.py (Section 26)."""
import argparse
import html
import json
import os
import re
import shutil
import sys

import check_core
import check_lesson
import learn
import lesson_model as lm

TPL = os.path.join(lm.HERE, 'templates')


def js_str(s):
    return s.replace('\\', '\\\\').replace("'", "\\'")


def fill(text, values, path):
    """Keeps the blocks written for this path (//@@IF CORE,ACC ... //@@END) and replaces @@NAMES@@."""
    def keep(m):
        return m.group(2) if path in m.group(1).split(',') else ''
    text = re.sub(r'^[ \t]*(?://|<!--)@@IF ([A-Z,]+)[^\n]*\n(.*?)^[ \t]*(?://|<!--)@@END[^\n]*\n', keep, text, flags=re.S | re.M)
    for k, v in values.items():
        text = text.replace('@@%s@@' % k, v)
    left = re.search(r'@@\w+', text)
    if left:
        sys.exit('Template problem: %s was not replaced' % left.group(0))
    return text


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def replace_once(pattern, new, text, what):
    text, n = re.subn(pattern, lambda _: new, text, count=1, flags=re.S)
    if not n:
        sys.exit('The reference index.html has no %s; new_topic.py must be updated to match it.' % what)
    return text


def make_index(src, a, ids, ref_topic_file, topic_file):
    title = html.escape(a.part_title or a.title)
    src = replace_once(r'<title>.*?</title>', '<title>%s · Class %d %s · Ch %d</title>' % (title, a.cls, html.escape(a.subject), a.chapter), src, '<title>')
    src = replace_once(r'aria-label="[^"]*: interactive video lesson"', 'aria-label="%s: interactive video lesson"' % title, src, 'lesson label')
    src = replace_once(r'<script>window\.TOPIC=\{[^}]*\};</script>', "<script>window.TOPIC={code:'%s',cls:%d};</script>" % (ids['code'], a.cls), src, 'TOPIC line')
    src = replace_once(re.escape('assets/' + ref_topic_file), 'assets/' + topic_file, src, 'lesson script')
    src = src.replace('assets/' + ref_topic_file.replace('.js', '.css'), 'assets/' + topic_file.replace('.js', '.css'))
    if a.with_lib != 'circuit':
        src = re.sub(r'<script src="assets/circuit\.js"></script>\r?\n', '', src)
    return src


def make_package(a, path, core, ref_lesson, ref_cfg):
    p = lm.PATHS[path]
    dest = os.path.join(lm.ROOT, a.dir, 'p%02d' % a.part, p['folder'])
    short = a.subject_short or lm.words(a.subject)[:3]
    v2 = core.get('guidelines_version', '1.5').startswith('2')             # set for the reference lesson in core.json
    ids = (lm.derive_ids_v2(a.cls, short, a.chapter, a.topic, a.part_title or a.title, a.part, path) if v2 else
           lm.derive_ids(a.cls, a.subject, short, a.chapter, a.topic, a.title, a.part, path))
    topic_file, part = 'topic%d.js' % a.topic, ' · Part %d' % a.part if a.parts > 1 else ''
    cfg = dict(ids, **{
        'guidelines_version': '2.0' if v2 else '1.5', 'path': path, 'part': a.part, 'parts': a.parts,
        'class': a.cls, 'subject': a.subject, 'subject_short': short, 'chapter': a.chapter, 'topic': a.topic, 'title': a.title,
        'package_title': 'Class %d %s: %s (video lesson) - Chapter %d, Topic %d%s, %s' % (
            a.cls, a.subject, a.title, a.chapter, a.topic, ', Part %d' % a.part if a.parts > 1 else '', p['label']),
        'package_version': '1.0', 'lms_version': '1.2', 'mastery_score': 0,
        'ncert': {'textbook': a.ncert_textbook, 'edition': a.ncert_edition, 'chapter_title': a.ncert_chapter,
                  'heading': a.title, 'pages': a.ncert_pages},
        'lesson_dir': 'lesson', 'topic_file': topic_file, 'skip': ['contact.html'],
        'reference_lesson': core['reference'], 'core_overrides': []})
    if a.part_title:
        cfg['part_title'] = a.part_title
        cfg['package_title'] = cfg['package_title'].replace('Part %d' % a.part, 'Part %d: %s' % (a.part, a.part_title))
    names = {
        'CLASS_LABEL': 'Class %d %s' % (a.cls, a.subject), 'CLASS': str(a.cls), 'SUBJECT': a.subject,
        'CHAPTER': str(a.chapter), 'TOPIC': str(a.topic), 'TITLE': a.title, 'TITLE_JS': js_str(a.part_title or a.title),
        'CODE': ids['code'], 'PACKAGE_ID': ids['package_id'], 'MANIFEST_ID': ids['manifest_id'], 'ZIP_NAME': ids['zip_name'],
        'PATH': path, 'PATH_LABEL': p['label'], 'TIER': p['tier'], 'PART': str(a.part), 'PARTS': str(a.parts), 'TOPIC_FILE': topic_file,
        'CRUMB': js_str('Class %d %s · Ch %d' % (a.cls, a.subject, a.chapter)),
        'KICKER': js_str('Class %d · %s · Chapter %d · %s<br>%d.%d %s · Part %d of %d · %s' % (a.cls, a.subject, a.chapter, a.ncert_chapter,
                          a.chapter, a.topic, a.title, a.part, a.parts, p['label']) if a.part_title else
                          'Class %d · %s · Chapter %d · Topic %d%s' % (a.cls, a.subject, a.chapter, a.topic, part)),
        'PRAISE': js_str(check_lesson.PRAISE[path]),
        'NEXT': 'part' if a.part < a.parts else 'topic',
        'NCERT_TEXTBOOK': a.ncert_textbook, 'NCERT_EDITION': a.ncert_edition, 'NCERT_CHAPTER': a.ncert_chapter, 'NCERT_PAGES': a.ncert_pages,
    }
    if v2:                                                              # the exact NCERT chapter and topic headings, above our own title
        names['KICKER'] = js_str('Class %d · %s · Chapter %d<br>%s<br>%d.%d %s%s' % (a.cls, a.subject, a.chapter, a.ncert_chapter,
                                 a.chapter, a.topic, a.title, ' · Part %d of %d' % (a.part, a.parts) if a.parts > 1 else ''))
    lesson = os.path.join(dest, 'lesson')
    libs = [core['optional_libraries'][a.with_lib]] if a.with_lib else []
    for rel in core['core_files'] + libs:                               # the shared core, byte for byte
        os.makedirs(os.path.dirname(os.path.join(lesson, rel)), exist_ok=True)
        shutil.copyfile(os.path.join(ref_lesson, rel), os.path.join(lesson, rel))
    write(os.path.join(lesson, 'index.html'), make_index(lm.read_text(os.path.join(ref_lesson, 'index.html')), a, ids, ref_cfg['topic_file'], topic_file))
    style = topic_file.replace('.js', '.css')
    ref_style = os.path.join(ref_lesson, 'assets', ref_cfg['topic_file'].replace('.js', '.css'))
    if os.path.exists(ref_style):                                       # a lesson that draws its own scenes
        css = lm.read_text(ref_style)
        if v2:                                                          # the look stays; the reference lesson's own pictures do not
            shared = {r.split('/')[-1] for r in core['core_files']}
            css = re.sub(r'url\(img/([^)]+)\)', lambda m: m.group(0) if m.group(1) in shared else 'url(img/%s.webp)' % lm.TODO, css)
        write(os.path.join(lesson, 'assets', style), css)
        code = [('scene_topic_v2.js.tpl' if v2 else 'scene_topic.js.tpl', os.path.join('lesson', 'assets', topic_file))]
    else:
        code = [('topic.js.tpl', os.path.join('lesson', 'assets', topic_file)), ('figs.js.tpl', os.path.join('lesson', 'assets', 'figs.js'))]
    for tpl, out in (*code,
                     ('SCRIPT.md.tpl', 'SCRIPT.md'), ('REFERENCE_PACK.md.tpl', 'REFERENCE_PACK.md'), ('ASSET_INVENTORY.md.tpl', 'ASSET_INVENTORY.md')):
        write(os.path.join(dest, out), fill(lm.read_text(os.path.join(TPL, tpl)), names, path))
    write(os.path.join(lesson, 'assets', 'audio', 'narration.js'), 'var NARRATION = {};\n')
    os.makedirs(os.path.join(dest, 'narration'), exist_ok=True)
    write(os.path.join(dest, 'topic.json'), json.dumps(cfg, indent=2, ensure_ascii=False) + '\n')
    return dest, ids


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dir', required=True, help='topic folder name, created beside tools/')
    ap.add_argument('--class', dest='cls', type=int, required=True)
    ap.add_argument('--subject', required=True, help='for example Science')
    ap.add_argument('--subject-short', help='short form for IDs, default the first 3 letters')
    ap.add_argument('--chapter', type=int, required=True)
    ap.add_argument('--topic', type=int, required=True)
    ap.add_argument('--title', required=True, help='the exact NCERT topic heading')
    ap.add_argument('--part', type=int, default=1, help='which part of a split topic (default 1)')
    ap.add_argument('--parts', type=int, default=1, help='how many parts the topic has (default 1)')
    ap.add_argument('--part-title', default='', help="the script's name for this part, shown as the big title")
    ap.add_argument('--reference', help='which reference lesson in core.json to start from')
    ap.add_argument('--paths', default='core,accelerate,intensive', help='default: all three')
    ap.add_argument('--ncert-textbook', default=lm.TODO)
    ap.add_argument('--ncert-edition', default=lm.TODO)
    ap.add_argument('--ncert-chapter', default=lm.TODO, help='the exact NCERT chapter title')
    ap.add_argument('--ncert-pages', default=lm.TODO)
    ap.add_argument('--with', dest='with_lib', default='', choices=['', 'circuit'], help='optional drawing library')
    a = ap.parse_args()

    # everything is checked before the first file is written
    if not re.match(r'^[a-z0-9][a-z0-9_-]*$', a.dir):
        sys.exit('--dir must be lowercase letters, digits, _ or - only (Section 5.2 P5), not %r' % a.dir)
    if min(a.cls, a.chapter, a.topic, a.part, a.parts) < 1 or a.part > a.parts:
        sys.exit('--class, --chapter, --topic, --part and --parts start at 1, and --part cannot be larger than --parts')
    if re.search('[<>"]', a.title + a.subject + a.part_title):
        sys.exit('--title, --part-title and --subject cannot contain < > or a double quote')
    if not lm.words(a.title) or not lm.words(a.subject):
        sys.exit('--title and --subject need at least one A-Z letter, because they are used in file names')
    wanted = [x.strip().lower() for x in a.paths.split(',') if x.strip()]
    paths = [k for k, v in lm.PATHS.items() if v['folder'] in wanted]
    if not wanted or len(paths) != len(set(wanted)):
        sys.exit('--paths takes any of: ' + ', '.join(v['folder'] for v in lm.PATHS.values()))
    owed = learn.unrecorded()
    if owed:
        sys.exit('Record what the last package taught before starting a new one: %s\nAdd the lessons and a History row to %s, then run '
                 'python tools/learn.py check' % (', '.join(owed), learn.LESSONS))
    core, ref_lesson = check_core.reference_lesson(a.reference)
    ref_cfg = lm.read_json(os.path.join(lm.ROOT, core['reference'], 'topic.json'))
    need = core['core_files'] + ['index.html'] + ([core['optional_libraries'][a.with_lib]] if a.with_lib else [])
    absent = [r for r in need if not os.path.exists(os.path.join(ref_lesson, r))]
    if absent:
        sys.exit('The reference lesson is incomplete. Missing: ' + ', '.join(absent))
    for k in paths:
        d = os.path.join(lm.ROOT, a.dir, 'p%02d' % a.part, lm.PATHS[k]['folder'])
        if os.path.exists(d):
            sys.exit('%s already exists; nothing was changed' % d)

    base = '%s/p%02d' % (a.dir, a.part)
    print('Created %s' % os.path.join(lm.ROOT, a.dir, 'p%02d' % a.part))
    for k in paths:
        _, ids = make_package(a, k, core, ref_lesson, ref_cfg)
        print('  %-11s %s' % (lm.PATHS[k]['folder'], ids['package_id']))
    one = '%s/%s' % (base, lm.PATHS[paths[0]]['folder'])
    print('''
Next, for each package folder (example: %s)
  1. Fill SCRIPT.md, and get it approved
  2. Write lesson/assets/%s from the script; add approved pictures to lesson/assets/img and ASSET_INVENTORY.md
  3. python tools/build_zip.py --topic %s --allow-placeholders --allow-silent     (shows what is left to do)
  4. python tools/make_voice.py --topic %s --provider polly     (KAJAL_VOICE_GUIDE.md)
  5. Test it in a browser with tools/mock_lms.html
Then, for the whole topic
  6. python tools/check_topic.py --topic %s''' % (one, 'topic%d.js' % a.topic, one, one, a.dir))


if __name__ == '__main__':
    main()
