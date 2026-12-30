"""Checks the content of one new package against the authoring rules of CLAUDE.md (version 1.5).

Usage:  python tools/check_lesson.py --topic <package folder>

What it checks (section in brackets)
  package     IDs, zip and manifest names, one fixed path, no path chooser [2.1a, 16.2, 28.2]
  NCERT       textbook, edition, chapter title, heading and pages are recorded [27.14]
  screens     opening hook, predict-then-try, recap and bridge, 6 to 10 concepts, chapter and concept titles [27.3, 27.13]
  introduction  an unnumbered first scene with the topic name and learning objectives, 20 seconds at most [27.16]
  removed     no practice question-bank round in new packages [change log 1.5]
  narration   numbers and symbols in words, line length [27.5, 28.8]
  hands-on    a full instruction, a specific hint and a confirmation for every moment [27.6]
  activities  the task and the rule are stated, feedback says why, a hint exists [27.7]
  pictures    every picture used exists and is listed in ASSET_INVENTORY.md [27.9]

A tool can prove that an instruction is missing, not that it is good. Wording, teaching quality, NCERT accuracy and
pictures still need a person. The reference lesson predates version 1.5 and is skipped. Exit code 1 on errors."""
import argparse
import os
import re
import sys

import lesson_model as lm
import scorm_validate

SCENE_ID = re.compile(r'^[a-z][a-z0-9]*(_[a-z0-9]+)*$')
GENERIC = re.compile(r'^\W*(wrong|incorrect|no|oops|try again|not quite|wrong[,.!]? try again|not quite[,.!]? try again)\W*$', re.I)
SYMBOLS = re.compile(r'[0-9²³⁰¹⁴⁵⁶⁷⁸⁹⁻₀₁₂₃₄×÷=√%°µμΩ₹$&<>/+^]')


def said(value, tier):
    return lm.plain(lm.for_path(value, tier)) if value != '[function]' else '[function]'


def check_package(cfg, lesson, f):
    p = lm.PATHS[cfg['path']]
    want = lm.derive_ids(cfg['class'], cfg['subject'], cfg['subject_short'], cfg['chapter'], cfg['topic'],
                         cfg['title'], cfg['part'], cfg['path'])
    for k in ('code', 'package_id', 'manifest_id', 'zip_name'):
        if cfg[k] != want[k]:
            f.error('28.2', 'topic.json %s is %r; the naming rule gives %r' % (k, cfg[k], want[k]))
    T = lesson['topic']
    if T.get('code') != cfg['code']:
        f.error('16.2', 'TOPIC.code (%r) differs from topic.json code (%r): resume data would be stored under the wrong name'
                % (T.get('code'), cfg['code']))
    if lesson.get('fixedPath') != p['tier']:
        f.error('2.1a', "the lesson does not fix its path, so learners would see the path chooser. "
                        "Keep this line in the lesson file: SCORM.launchTier=function(){return '%s'};" % p['tier'])
    if T.get('tiers'):
        f.error('2.1a', 'TOPIC.tiers describes a path chooser; a new package has one path')
    if T.get('checkpoint'):
        f.error('1.5', 'TOPIC.checkpoint is the practice question-bank round, removed from new packages')
    # a part of a split topic may show its own name, as long as the exact NCERT heading stands above it (27.14)
    shown = cfg.get('part_title') or cfg['title']
    if lm.plain(T.get('title')) != shown:
        f.error('27.14', 'TOPIC.title (%r) differs from topic.json %s (%r)' % (T.get('title'), 'part_title' if cfg.get('part_title') else 'title', shown))
    if cfg.get('part_title') and cfg['title'] not in lm.plain(T.get('kicker')):
        f.error('27.14', 'the line above the title (TOPIC.kicker) must show the NCERT heading %r' % cfg['title'])
    blank = [k for k in lm.NCERT_FIELDS if not str(cfg['ncert'].get(k) or '').strip()]
    if blank:
        f.error('27.14', 'topic.json ncert is missing: ' + ', '.join(blank))
    if not T.get('takeaways'):
        f.error('27.8', 'the end screen needs key takeaways (TOPIC.takeaways)')
    if not lm.plain(T.get('nextTopic')):
        f.error('27.8', 'the end screen must name the next part or topic (TOPIC.nextTopic)')


def check_screens(cfg, lesson, f):
    S = lesson['scenes']
    if not S:
        f.error('27.3', 'the lesson has no scenes')
        return
    ids = [s.get('id') or '' for s in S]
    for i in sorted({x for x in ids if ids.count(x) > 1}):
        f.error('16.2', 'scene id %r is used twice: clips and progress would overwrite each other' % i)
    for i in ids:
        if not SCENE_ID.match(i):
            f.error('16.2', 'scene id %r must be lowercase words joined by _' % i)
    for s in S:
        if s.get('tiers') or any(h.get('tiers') for h in s.get('hands') or []) or isinstance(s.get('activity'), dict):
            f.error('2.1a', 'scene %s still switches by path (tiers); write it for this package only' % s['id'])
        if not s.get('chapter'):
            f.error('27.3', 'scene %s has no chapter name' % s['id'])
    # the introduction comes first and has no number (27.16); the rules below are about the numbered screens
    intro = [s for s in S if s.get('intro')]
    if not S[0].get('intro') or len(intro) != 1:
        f.error('27.16', 'the lesson must open with one introduction scene (intro:true) that gives the topic name and the learning objectives')
    if any(s.get('concept') or s.get('hands') or s.get('activity') for s in intro):
        f.error('27.16', 'the introduction has no concept number, hands-on moment or activity')
    S = [s for s in S if not s.get('intro')]
    if not S:
        return
    concepts = [s['concept'] for s in S if s.get('concept')]
    if not S[0].get('concept'):
        f.error('27.13', "the first scene needs a concept title, for example concept:'Why it matters'")
    for c in sorted({c for c in concepts if concepts.count(c) > 1}):
        f.error('27.13', 'concept title %r is used twice' % c)
    n = len(concepts)
    if n and not 6 <= n <= 10:
        text = 'a topic has 6 to 10 screens; this package has %d numbered concepts' % n
        f.warn('27.3', text + ' (it is one part of a split topic)') if cfg['parts'] > 1 else f.error('27.3', text)

    # the script decides the content (28.1). In a split topic the pattern runs across the parts, so one part may not hold it all
    pattern = f.warn if cfg['parts'] > 1 else f.error
    first, last = S[0], S[-1]
    if not first.get('speak'):
        pattern('27.3', 'the opening scene must start with the big spoken-text screen (speak:1)')
    if not first.get('hands'):
        pattern('27.3', 'the opening scene needs a tap-to-explore hands-on')
    order = [h.get('helper') or next((k for k in ('tap', 'drag', 'scrub') if h.get(k) is not None), 'custom')
             for s in S for h in s.get('hands') or []]
    if 'choiceHand' not in order or order.index('choiceHand') == len(order) - 1:
        pattern('27.3', 'predict-then-try is missing: a K.choiceHand prediction followed by a hands-on that tests it')
    recap = last.get('cards') or []
    if not any(c.get('list') for c in recap) and len(recap) < 3:
        pattern('27.3', 'the last scene must recap with a key-takeaway card (a card with a list, or three recap cards)')
    if last.get('hands') or last.get('activity'):
        f.warn('27.3', 'the last scene is the recap; it normally has no hands-on or activity')
    if not any('?' in t for t in last.get('lines') or []):
        f.warn('27.3', 'the recap should end with a question that leads to the next part or topic')
    if cfg['path'] == 'ACC' and not any(h == 'thinkHand' for h in order) and not any(
            re.search('challenge|think|deeper', str(a.get('kind') or ''), re.I) for a in lesson['activities'].values()):
        f.warn('27.4', 'Accelerate should add deeper reasoning: a K.thinkHand or a Challenge activity')


# A year stays in digits, as in the approved packages ("in 1820"): the voice reads it as a year
YEARS = re.compile(r'\b(?:in|since|until|by|around|year) (?:1[0-9]|20)[0-9][0-9]\b|\b(?:1[0-9]|20)[0-9][0-9]s\b', re.I)


def check_narration(lesson, f):
    for key, text in lm.narration_lines(lesson).items():
        bad = sorted(set(SYMBOLS.findall(YEARS.sub('', text))))
        if bad:
            f.error('28.8', 'narration %s contains %s: write numbers and symbols as words, because voice and captions share this text'
                    % (key, ' '.join(bad)))
        if len(text.split()) > 35:
            f.warn('27.5', 'narration %s has %d words; keep a line to about 35' % (key, len(text.split())))


def check_hands(cfg, lesson, f):
    tier = lm.PATHS[cfg['path']]['tier']
    for s in lesson['scenes']:
        for n, h in enumerate(s.get('hands') or [], 1):
            where = 'hands-on %d of scene %s' % (n, s['id'])
            prompt = said(h.get('prompt'), tier)
            if not prompt:
                f.error('27.6', '%s has no instruction (prompt)' % where)
            elif len(prompt.split()) < 4:
                f.warn('27.6', '%s: "%s" may not tell a new learner what to do, to what, and where' % (where, prompt))
            if any(h.get(k) is not None for k in ('tap', 'drag')):
                if not said(h.get('miss'), tier):
                    f.error('27.6', '%s has no miss message for a wrong try' % where)
                if not h.get('win'):
                    f.error('27.6', '%s has no confirmation (win)' % where)
            elif h.get('scrub') is not None and not h.get('win'):
                f.error('27.6', '%s has no confirmation (win)' % where)
            opts = h.get('options') or []
            if opts and sum(1 for o in opts if o.get('ok')) != 1:
                f.error('27.6', '%s must have exactly one right option' % where)
            for o in opts:
                if not said(o.get('fb'), tier) and not (o.get('ok') and h.get('win')):
                    f.error('27.6', '%s: option "%s" has no feedback (fb)' % (where, lm.plain(o.get('t'))))
            if h.get('helper') in ('numericHand', 'numeric'):
                for k, what in (('ok', 'confirmation'), ('bad', 'specific correction')):
                    if not said(h.get(k), tier):
                        f.error('27.6', '%s has no %s (%s)' % (where, what, k))
                if not said(h.get('hint'), tier):
                    f.warn('28.5', '%s has no hint for the second wrong try' % where)
            for t in [h.get('miss'), h.get('bad'), h.get('nudge')] + [o.get('fb') for o in opts]:
                if t and GENERIC.match(said(t, tier)):
                    f.error('27.6', '%s: "%s" does not tell the learner what to try next' % (where, said(t, tier)))


def check_activities(cfg, lesson, f):
    tier, acts, used = lm.PATHS[cfg['path']]['tier'], lesson['activities'], set()
    for s in lesson['scenes']:
        a = lm.activity_of(s, tier)
        if not a:
            continue
        if a == 'checkpoint':
            f.error('1.5', 'scene %s opens the practice question-bank round, removed from new packages' % s['id'])
        elif a != 'reflect' and a not in acts:
            f.error('27.7', 'scene %s opens activity %r, which is not defined' % (s['id'], a))
        elif a in used:
            f.error('27.7', 'activity %r is opened by two scenes: the second is already finished' % a)
        used.add(a)
    for i in lesson.get('duplicateActivities') or []:
        f.error('27.7', 'activity %r is defined twice' % i)
    for i, a in acts.items():
        if i not in used:
            f.warn('27.7', 'activity %r is never opened' % i)
        if not said(a.get('title'), tier):
            f.error('27.7', 'activity %r has no title' % i)
        task = said(a.get('sub'), tier) + ' ' + said(a.get('q'), tier)
        if not task.strip():
            f.error('27.7', 'activity %r does not say what to do (sub or q). The built-in default never states the rule' % i)
        elif len(task.split()) < 8:
            f.warn('27.7', 'activity %r: "%s" may not state the task, the controls and the rule' % (i, task.strip()))
        if not said(a.get('win'), tier) and not any(o.get('win') for o in a.get('options') or []):
            f.error('27.7', 'activity %r has no success feedback (win)' % i)
        parts = {'sort': 'items', 'order': 'items', 'label': 'points', 'pick': 'items', 'choice': 'options', 'numeric': 'rows'}
        for x in a.get(parts.get(a['helper'], '')) or []:
            name = lm.plain(x.get('t') or x.get('label')) or 'a card'
            if a['helper'] == 'numeric':
                why = x.get('bad')
                if not x.get('unit') and not x.get('sci'):
                    f.warn('27.7', 'activity %r: "%s" shows no unit' % (i, name))
            elif a['helper'] in ('choice', 'pick') and x.get('ok'):
                continue
            else:
                why = x.get('why')
            if not said(why, tier):
                f.error('27.7', 'activity %r: "%s" has no feedback that explains the mistake' % (i, name))
            elif GENERIC.match(said(why, tier)):
                f.error('27.7', 'activity %r: "%s" does not explain the mistake' % (i, said(why, tier)))
        hint = said(a.get('hint'), tier) or any(said(r.get('hint'), tier) for r in a.get('rows') or [])
        if not hint and a['helper'] != 'choice':
            f.warn('28.5', 'activity %r has no hint' % i)
        if cfg['path'] == 'INT' and not said(a.get('say'), tier):
            f.error('28.5', 'activity %r: Intensive shows the hint from the start, so put it in say' % i)


def core_pictures(cfg):
    """Logos and mascot pictures that belong to the shared core are not listed in a package's own inventory."""
    core = lm.read_json(os.path.join(lm.HERE, 'core.json'))
    files = core.get('other_references', {}).get(cfg.get('reference_lesson'), core)['core_files']
    return {x.split('/')[-1] for x in files if '/img/' in x}


def check_pictures(topic_dir, cfg, f):
    lesson = os.path.join(topic_dir, cfg['lesson_dir'])
    img, text = os.path.join(lesson, 'assets', 'img'), ''
    for name in (cfg['topic_file'], cfg['topic_file'].replace('.js', '.css'), 'figs.js', 'circuit.js'):
        p = os.path.join(lesson, 'assets', name)
        text += scorm_validate.no_comments(lm.read_text(p)) if os.path.exists(p) else ''
    have = {n for n in os.listdir(img) if not n.startswith('.')} if os.path.isdir(img) else set()
    named = set(re.findall(r'[\w.-]+\.(?:webp|png|jpe?g|svg)\b', re.sub(r'\bE\.svg\b', '', text), re.I))
    for n in sorted(named - have):
        f.error('27.9', 'picture %s is used but is not in assets/img (names are case-sensitive)' % n)
    inv = os.path.join(topic_dir, 'ASSET_INVENTORY.md')
    if not os.path.exists(inv):
        f.error('27.9', 'ASSET_INVENTORY.md is missing: every package lists its pictures')
        return
    listed = lm.read_text(inv)
    if lm.TODO in listed:
        f.error('27.9', 'ASSET_INVENTORY.md still contains %s' % lm.TODO)
    for n in sorted(have - core_pictures(cfg)):
        if n not in listed:
            f.error('27.9', 'picture %s is not listed in ASSET_INVENTORY.md' % n)
        if n not in named and "'%s'" % n.rsplit('.', 1)[0] not in text:      # or named without its ending, by a drawing helper
            f.warn('27.9', 'picture %s ships but is not used' % n)


PRAISE = {
    'CORE': 'Well done! You explored every idea in this lesson and put it to work. Keep that curiosity going!',
    'ACC': 'Brilliant thinking! You took on every challenge in this lesson and reasoned your way through. What will you work out next?',
    'INT': 'You did it! You worked through this lesson step by step and finished every part. Be proud of your effort!',
}


def check_v2(topic_dir, cfg, lesson, f):
    """The developer guide of 29 December 2026 (topic.json guidelines_version 2.0). Section numbers are that guide's."""
    want = lm.derive_ids_v2(cfg['class'], cfg['subject_short'], cfg['chapter'], cfg['topic'], cfg.get('part_title') or cfg['title'], cfg['part'], cfg['path'])
    for k, v in want.items():
        if cfg[k] != v:
            f.error('2', 'topic.json %s is %r; the naming rule gives %r' % (k, cfg[k], v))
    T, tier = lesson['topic'], lm.PATHS[cfg['path']]['tier']
    if T.get('code') != cfg['code']:
        f.error('2', 'TOPIC.code (%r) differs from topic.json code (%r)' % (T.get('code'), cfg['code']))
    index = lm.read_text(os.path.join(topic_dir, cfg['lesson_dir'], 'index.html'))
    if "code:'%s'" % cfg['code'] not in index:
        f.error('2', 'index.html does not set this package\'s TOPIC.code')
    if lesson.get('fixedPath') != tier:
        f.error('1', "the lesson does not fix its pathway: SCORM.launchTier=function(){return '%s'}" % tier)
    if lm.plain(T.get('title')) != (cfg.get('part_title') or cfg['title']):
        f.error('2', 'TOPIC.title differs from topic.json')
    shown = lm.plain(T.get('kicker')) + ' ' + lm.plain(T.get('sub'))
    for name in (cfg['title'], cfg['ncert'].get('chapter_title')):
        if lm.plain(name) not in shown:
            f.error('2', 'the title screen must show the NCERT heading %r' % name)
    for k in lm.NCERT_FIELDS:
        if not str(cfg['ncert'].get(k) or '').strip():
            f.error('9', 'topic.json ncert.%s is missing' % k)
    if T.get('praise') != PRAISE[cfg['path']] or not T.get('praiseClip'):
        f.error('6', 'TOPIC.praise must be the %s message, word for word, with a praiseClip' % cfg['path'])
    if not T.get('takeaways') or not lm.plain(T.get('nextTopic')):
        f.error('3', 'the end screens need key takeaways and the next part')
    S = lesson['scenes']
    ids, names = [s.get('id') or '' for s in S], [s.get('concept') for s in S if s.get('concept')]
    for i in ids:
        if not SCENE_ID.match(i) or ids.count(i) > 1:
            f.error('2', 'scene id %r must be unique, lowercase words joined by _' % i)
    if not S or not S[0].get('concept') or len(set(names)) != len(names):
        f.error('6', 'every numbered screen needs its own concept title, starting with the first scene')
    check_narration(lesson, f)
    for key, text in lm.narration_lines(lesson).items():
        if key != T.get('praiseClip') and len(text.split()) > 25:
            f.warn('3.2', 'narration %s has %d words; approved clips never pass 25, so cut it into two clips' % (key, len(text.split())))
    for s in S:
        if s.get('tiers') or isinstance(s.get('activity'), dict):
            f.error('1', 'scene %s switches by pathway; write it for this package only' % s['id'])
        if lm.activity_of(s, tier) == 'checkpoint':
            f.error('1', 'scene %s opens the old Practice Round' % s['id'])
        for n, h in enumerate(s.get('hands') or [], 1):
            if not h.get('next') and len(lm.plain(h.get('prompt')).split()) < 4:
                f.error('4', 'hands-on %d of scene %s does not tell the learner what to do' % (n, s['id']))
    check_pictures(topic_dir, cfg, f)
    engine, boot = (lm.read_text(os.path.join(topic_dir, cfg['lesson_dir'], 'assets', n)) for n in ('engine.js', 'boot.js'))
    if not re.search(r'^E\.LOCK\s*=\s*false;', engine, re.M):
        f.error('7', 'E.LOCK must be false in the shared player: learners move freely between numbers')
    # The project owner may ask for a locked lesson: topic.json progress_lock, and the lesson itself turns the lock on.
    locks = bool(re.search(r'^E\.LOCK\s*=\s*true;', lm.read_text(os.path.join(topic_dir, cfg['lesson_dir'], 'assets', cfg['topic_file'])), re.M))
    if locks != bool(cfg.get('progress_lock')):
        f.error('7', 'topic.json progress_lock and E.LOCK in the lesson disagree')
    if 'E.percent=' not in engine or 'S.played' not in engine:
        f.error('6', 'the shared player has no exact percentage; use the Reference_v2 core')
    if 'E.percent()!==100' not in boot:
        f.error('6', 'Finish topic is not limited to 100%; use the Reference_v2 core')


def check(topic_dir, cfg, lesson, f):
    if cfg['_legacy']:
        return
    if cfg['_v2']:
        return check_v2(topic_dir, cfg, lesson, f)
    check_package(cfg, lesson, f)
    check_screens(cfg, lesson, f)
    check_narration(lesson, f)
    check_hands(cfg, lesson, f)
    check_activities(cfg, lesson, f)
    check_pictures(topic_dir, cfg, f)
    engine = os.path.join(topic_dir, cfg['lesson_dir'], 'assets', 'engine.js')
    if os.path.exists(engine):
        core = lm.read_text(engine)
        if 'aria-label="Concepts"' not in core and "'aria-label':'Concepts'" not in core:
            f.warn('27.13', 'the shared core has no concept index yet (TD-21). The concept titles are recorded and ready for it')
        elif 'role="list" aria-label="Concepts"' not in core:
            f.error('27.13', 'the concept index can still be clicked: it must only show progress. Update the shared core, then check_core.py --sync')
        if not re.search(r'^E\.LOCK\s*=\s*true;', core, re.M):
            f.error('9.7', 'the progress lock is off, so learners can skip ahead. Set E.LOCK=true in the shared core, then check_core.py --sync')


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', required=True, help='package folder that contains topic.json')
    a = ap.parse_args()
    topic_dir = os.path.abspath(a.topic)
    cfg = lm.load_cfg(topic_dir)
    if cfg['_legacy']:
        print('lesson check: skipped. The reference lesson predates version 1.5 and keeps its three paths in one package.')
        return
    f = lm.Findings()
    check(topic_dir, cfg, lm.read_lesson(topic_dir), f)
    f.show()
    print('lesson check: %d error(s), %d warning(s)' % (len(f.errors), len(f.warnings)))
    sys.exit(1 if f.errors else 0)


if __name__ == '__main__':
    main()
