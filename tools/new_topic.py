"""Creates a new topic folder from the reference lesson: same engine, same design, same shell, same build.

Usage (run from poc/):
  python tools/new_topic.py --dir electricity_t2 --class 10 --subject Science --chapter 11 --topic 2 \
         --title "Potential Difference and Circuit Diagrams" [--subject-short Sci] [--with circuit]

What it does
  1. Copies the shared core (tools/core.json) UNCHANGED from the reference topic.
  2. Generates lesson/index.html from the reference index.html (title, topic code, script list).
  3. Writes a starter lesson file (assets/topic<N>.js) with the same scene pattern as the reference lesson,
     a stub assets/figs.js, an empty narration table, topic.json and REFERENCE_PACK.md.
  4. Marks every place the author must fill with TODO-TOPIC. The build refuses to produce a release package
     while any remain.
Then: write the lesson, add pictures from the image library, run make_voice.py, build, check (Section 26 of the guidelines)."""
import argparse
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def words(s):
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')


def js_str(s):
    return s.replace('\\', '\\\\').replace("'", "\\'")


def fill(text, m):
    for k, v in m.items():
        text = text.replace('@@%s@@' % k, v)
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', required=True, help='new topic folder name, created inside poc/')
    ap.add_argument('--class', dest='cls', type=int, required=True)
    ap.add_argument('--subject', required=True, help='for example Science')
    ap.add_argument('--subject-short', default=None, help='short form for the manifest id, default first 3 letters')
    ap.add_argument('--chapter', type=int, required=True)
    ap.add_argument('--topic', type=int, required=True)
    ap.add_argument('--title', required=True)
    ap.add_argument('--with', dest='with_lib', default='', help='optional drawing library to copy: circuit')
    ap.add_argument('--from', dest='ref', default=None, help='reference topic folder (default: tools/core.json reference)')
    a = ap.parse_args()

    core = json.load(open(os.path.join(HERE, 'core.json'), encoding='utf-8'))
    ref = os.path.join(ROOT, a.ref or core['reference'])
    ref_cfg = json.load(open(os.path.join(ref, 'topic.json'), encoding='utf-8'))
    ref_lesson = os.path.join(ref, ref_cfg['lesson_dir'])
    dest = os.path.join(ROOT, a.dir)
    if os.path.exists(dest):
        sys.exit('%s already exists; choose a new folder name' % dest)

    ss = a.subject_short or a.subject[:3]
    code = 'ch%d_t%d' % (a.chapter, a.topic)
    tw = words(a.title)
    m = {
        'CLASS_LABEL': 'Class %d %s' % (a.cls, a.subject),
        'CHAPTER': str(a.chapter), 'TOPIC': str(a.topic),
        'TITLE': a.title, 'TITLE_JS': js_str(a.title),
        'CODE': code,
        'CRUMB': js_str('Class %d %s · Ch %d' % (a.cls, a.subject, a.chapter)),
        'KICKER': js_str('Class %d · %s · Chapter %d · Topic %d' % (a.cls, a.subject, a.chapter, a.topic)),
        'CHECKPOINT_ID': 'CH%d-T%02d-PC' % (a.chapter, a.topic),
    }
    topic_file = 'topic%d.js' % a.topic
    cfg = {
        'code': code, 'class': a.cls, 'subject': a.subject, 'subject_short': ss, 'chapter': a.chapter, 'topic': a.topic,
        'title': a.title, 'lms_version': '1.2', 'lesson_dir': 'lesson', 'topic_file': topic_file,
        'manifest_id': 'MM_C%d_%s_Ch%d_T%d_%s_Video' % (a.cls, ss, a.chapter, a.topic, tw),
        'package_title': 'Class %d %s: %s (video lesson) - Chapter %d, Topic %d' % (a.cls, a.subject, a.title, a.chapter, a.topic),
        'zip_name': 'C%d_%s_Ch%d_T%d_%s_SCORM12.zip' % (a.cls, a.subject, a.chapter, a.topic, tw),
        'mastery_score': 0, 'skip': ['contact.html'], 'reference_lesson': core['reference'], 'core_overrides': [],
    }

    lesson = os.path.join(dest, 'lesson')
    for rel in core['core_files']:                       # 1. the shared core, byte for byte
        s, d = os.path.join(ref_lesson, rel), os.path.join(lesson, rel)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copyfile(s, d)
    if a.with_lib:
        lib = os.path.join(ref_lesson, 'assets', a.with_lib + '.js')
        if not os.path.exists(lib):
            sys.exit('No drawing library %s in the reference lesson' % a.with_lib)
        shutil.copyfile(lib, os.path.join(lesson, 'assets', a.with_lib + '.js'))

    html = open(os.path.join(ref_lesson, 'index.html'), encoding='utf-8').read()   # 2. index.html
    html = re.sub(r'<title>.*?</title>', lambda _: '<title>%s · Class %d %s · Ch %d</title>' % (a.title, a.cls, a.subject, a.chapter), html, 1)
    html = re.sub(r'aria-label="[^"]*: interactive video lesson"', lambda _: 'aria-label="%s: interactive video lesson"' % a.title, html, 1)
    html = re.sub(r"<script>window\.TOPIC=\{[^}]*\};</script>", lambda _: "<script>window.TOPIC={code:'%s',cls:%d};</script>" % (code, a.cls), html, 1)
    html = html.replace('assets/%s' % ref_cfg['topic_file'], 'assets/%s' % topic_file)
    for lib in ('circuit',):                             # drawing libraries are optional, per topic
        if lib != a.with_lib:
            html = re.sub(r'<script src="assets/%s\.js"></script>\n' % lib, '', html)
    open(os.path.join(lesson, 'index.html'), 'w', encoding='utf-8', newline='').write(html)

    tpl = open(os.path.join(HERE, 'templates', 'topic.js.tpl'), encoding='utf-8').read()          # 3. starter lesson
    open(os.path.join(lesson, 'assets', topic_file), 'w', encoding='utf-8', newline='').write(fill(tpl, m))
    open(os.path.join(lesson, 'assets', 'figs.js'), 'w', encoding='utf-8', newline='').write(
        '/* Figures for %s. Each figure is a function that returns an SVG string on a 1200 x 800 canvas, built from\n'
        '   pictures in the project image library (assets/img/). Register them as window.FIG.<name>. */\n'
        '(function(){var A=window.ART,FG=window.FIG={};})();\n' % a.title)
    os.makedirs(os.path.join(lesson, 'assets', 'audio'), exist_ok=True)
    open(os.path.join(lesson, 'assets', 'audio', 'narration.js'), 'w', encoding='utf-8', newline='').write('var NARRATION = {};\n')
    os.makedirs(os.path.join(dest, 'narration'), exist_ok=True)
    json.dump(cfg, open(os.path.join(dest, 'topic.json'), 'w', encoding='utf-8'), indent=2)
    rp = open(os.path.join(HERE, 'templates', 'REFERENCE_PACK.md.tpl'), encoding='utf-8').read()
    open(os.path.join(dest, 'REFERENCE_PACK.md'), 'w', encoding='utf-8', newline='').write(fill(rp, m))

    print('Created %s' % dest)
    print('  topic.json, REFERENCE_PACK.md, lesson/ (core copied unchanged from %s)' % core['reference'])
    print('Next:  1) write lesson/assets/%s  2) add pictures to lesson/assets/img (project library only)' % topic_file)
    print('       3) python tools/make_voice.py --topic %s --provider edge   4) python tools/check_core.py --topic %s' % (a.dir, a.dir))


if __name__ == '__main__':
    main()
