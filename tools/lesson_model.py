"""Shared library: everything the other tools need to know about one package, read in one place.

Not run directly. Used by new_topic, build_zip, make_voice, check_core, check_lesson, check_time and check_topic,
so that a rule (a path name, an ID pattern, how a timeline is laid out) is written once (guideline rule 2).

Words used here
  package folder  a folder with topic.json and lesson/. It builds exactly one zip.
  path            CORE, ACC or INT: which of the three packages of a topic this is (Section 2.1a).
  legacy          a reference lesson named in core.json. It still builds, but the rules for new packages are not
                  applied to it."""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAX_MINUTES = 10                                    # Section 27.15
MAX_INTRO = 20      # seconds, the introduction scene (27.16)

# id: the suffix used in IDs and file names (28.2); tier: the letter the shared engine uses; folder: the package folder
PATHS = {
    'CORE': {'tier': 'C', 'folder': 'core', 'label': 'Core'},
    'ACC': {'tier': 'A', 'folder': 'accelerate', 'label': 'Accelerate'},
    'INT': {'tier': 'I', 'folder': 'intensive', 'label': 'Intensive'},
}
REQUIRED = ('code', 'title', 'manifest_id', 'package_title', 'zip_name', 'lesson_dir', 'topic_file')
REQUIRED_NEW = ('package_id', 'path', 'part', 'parts', 'class', 'subject', 'subject_short', 'chapter', 'topic', 'ncert')
NCERT_FIELDS = ('textbook', 'edition', 'chapter_title', 'heading', 'pages')      # Section 27.14
TODO = 'TODO-TOPIC'


def utf8_output():
    """Windows consoles default to a code page that cannot print every character in a lesson."""
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, 'reconfigure'):
            s.reconfigure(encoding='utf-8', errors='replace')


def read_json(path):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit('Missing file: %s' % path)
    except ValueError as e:
        sys.exit('%s is not valid JSON: %s' % (path, e))


def read_text(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        return f.read()


def words(s):
    """'Electric Current & Circuit' -> 'Electric_Current_Circuit' (the title form used in file names)."""
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')


def is_legacy(topic_dir):
    core = read_json(os.path.join(HERE, 'core.json'))
    here = os.path.normcase(os.path.realpath(topic_dir))
    return any(here == os.path.normcase(os.path.realpath(os.path.join(ROOT, r)))
               for r in [core['reference']] + list(core.get('other_references', {})))


def load_cfg(topic_dir):
    """Reads topic.json, checks the fields every package needs, and adds cfg['_legacy']."""
    cfg = read_json(os.path.join(topic_dir, 'topic.json'))
    cfg['_legacy'] = is_legacy(topic_dir)
    cfg['_v2'] = str(cfg.get('guidelines_version', '')).startswith('2')     # the developer guide of 29 December 2026
    need = REQUIRED + (() if cfg['_legacy'] else REQUIRED_NEW)
    missing = [k for k in need if cfg.get(k) in (None, '')]
    if missing:
        sys.exit('%s: topic.json is missing: %s%s' % (
            topic_dir, ', '.join(missing),
            '' if cfg['_legacy'] else '\n(Scaffold new packages with tools/new_topic.py; one package per path, Section 2.1a.)'))
    if str(cfg.get('lms_version', '1.2')) != '1.2':
        sys.exit('These tools produce SCORM 1.2 only (topic.json lms_version=%s, Section 4.3)' % cfg.get('lms_version'))
    if not cfg['_legacy'] and cfg['path'] not in PATHS:
        sys.exit('topic.json path must be one of %s, not %r' % (', '.join(PATHS), cfg['path']))
    return cfg


def derive_ids(cls, subject, short, chapter, topic, title, part, path):
    """Every identifier of a package, from Sections 16.2 and 28.2."""
    tw = words(title)
    tail = 'P%02d_%s' % (part, path)
    return {
        'code': 'ch%d_t%d_p%d_%s' % (chapter, topic, part, PATHS[path]['folder']),
        'package_id': 'MM_C%d_%s_Ch%02d_T%02d_%s' % (cls, short, chapter, topic, tail),
        'manifest_id': 'MM_C%d_%s_Ch%d_T%d_%s_%s_Video' % (cls, short, chapter, topic, tw, tail),
        'zip_name': 'C%d_%s_Ch%d_T%d_%s_%s_SCORM12.zip' % (cls, words(subject), chapter, topic, tw, tail),
    }


def derive_ids_v2(cls, short, chapter, topic, title, part, path):
    """Every identifier of a package under the new developer guide, Section 2. The subject is part of the code, as in the
    reference package, because Mathematics and Science would otherwise share saved progress."""
    base = 'C%d_%s_Ch%02d_T%02d_P%02d' % (cls, short, chapter, topic, part)
    return {
        'code': 'c%d_%s_ch%d_t%d_p%d_%s' % (cls, short.lower(), chapter, topic, part, path.lower()),
        'package_id': 'MM_%s_%s' % (base, path),
        'manifest_id': 'MM_%s_%s' % (base, path),
        'zip_name': '%s_%s_%s_SCORM12.zip' % (base, words(title), path),
    }


def read_lesson(topic_dir):
    """The lesson file as data: {topic, scenes, activities, fixedPath}. Runs extract_lines.js, which needs Node."""
    try:
        r = subprocess.run(['node', os.path.join(HERE, 'extract_lines.js'), topic_dir, '--full'],
                           capture_output=True, encoding='utf-8')      # never the Windows code page: it garbles accents
    except FileNotFoundError:
        sys.exit('Node.js is needed to read the lesson file. Install it from https://nodejs.org and try again.')
    if r.returncode:
        sys.exit('The lesson file could not be read:\n%s' % r.stderr.strip())
    return json.loads(r.stdout)


def narration_lines(lesson):
    """{'<sceneId>_<n>': text}, the keys the engine looks clips up by (Section 16.2)."""
    lines = {'%s_%d' % (s['id'], i): t for s in lesson['scenes'] for i, t in enumerate(s.get('lines') or [], 1)}
    T = lesson.get('topic') or {}
    if T.get('praiseClip'):                         # the congratulations message is spoken on the end screen, outside the timeline
        lines[T['praiseClip']] = T['praise']
    lines.update(T.get('clips') or {})             # short texts read aloud inside a hands-on moment
    return lines


def read_clips(topic_dir, cfg):
    """{key: {file, dur}} from assets/audio/narration.js, or None when the file is absent."""
    p = os.path.join(topic_dir, cfg['lesson_dir'], 'assets', 'audio', 'narration.js')
    if not os.path.exists(p):
        return None
    m = re.search(r'\{.*\}', read_text(p), re.S)
    try:
        return json.loads(m.group(0)) if m else {}
    except ValueError:
        sys.exit('%s is damaged; run tools/make_voice.py again' % p)


def for_tier(items, tier):
    return [x for x in items or [] if not x.get('tiers') or tier in x['tiers']]


def activity_of(scene, tier):
    a = scene.get('activity')
    return a.get(tier) if isinstance(a, dict) else a


def for_path(value, tier):
    """Text may be one string, or {I:, C:, A:} in the reference lesson."""
    if isinstance(value, dict):
        value = value.get(tier) or value.get('C')
    return value if isinstance(value, str) else ''


def plain(text):
    text = '' if text is None else str(text)        # an answer may be a number
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', text)).strip()


def timeline(lesson, clips, tier):
    """Scene lengths in seconds, laid out exactly as E.build() does in engine.js (Section 27.5).

    Line start 1.4 s into the scene, 0.9 s between lines, 1.6 s tail (1.0 s before an activity), 2.8 s of picture
    time in front of a line that has a scrub. A line without a clip is estimated at 2.15 words per second."""
    out = []
    for s in for_tier(lesson['scenes'], tier):
        x = 1.4
        scrubs = {h.get('scrub') for h in s.get('hands') or [] if h.get('scrub') is not None}
        for i, text in enumerate(s.get('lines') or []):
            clip = (clips or {}).get('%s_%d' % (s['id'], i + 1))
            d = clip['dur'] + .15 if clip and clip.get('dur') else max(2.4, len(text.split()) / 2.15 + .6)
            x += (2.8 if i in scrubs else 0) + d + .9
        act = activity_of(s, tier)
        out.append({'scene': s, 'dur': x + (1.0 if act else 1.6) + (s.get('tail') or 0), 'act': act})
    return out


class Findings:
    """Collects results so every checker reports in the same way: what is wrong, and which section says so."""

    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, section, text):
        self.errors.append((section, text))

    def warn(self, section, text):
        self.warnings.append((section, text))

    def show(self, downgrade=False):
        for sec, t in self.errors:
            print('%s [%s] %s' % ('TO DO  ' if downgrade else 'ERROR  ', sec, t))
        for sec, t in self.warnings:
            print('WARNING [%s] %s' % (sec, t))
