"""Estimates how long a learner needs for one package, and fails when it is over 10 minutes (Sections 27.15, 28.7).

Usage:  python tools/check_time.py --topic <package folder> [--detail]

Estimate = narration (real clip lengths, or 2.15 words per second before the voice exists)
         + reading the on-screen text of the title screen, hands-on moments, activities and end screen
         + time to respond, longer for Intensive and shorter for Accelerate (Section 28.5)
         + the time feedback stays on screen (as the engine shows it).
Cards that appear while the narrator is speaking are not counted again.

The response and reading allowances are in tools/timing.json. They are assumptions until real learners have been timed:
this tool supports the timed run Section 27.15 asks for, it does not replace it.
Exit code 1 when a package is over the limit."""
import argparse
import os
import sys

import lesson_model as lm


def count(text):
    return len(lm.plain(text).split())


def texts(items, tier, *keys):
    return sum(count(lm.for_path(x.get(k), tier)) for x in lm.for_tier(items, tier) for k in keys)


def units(kind, o, tier):
    """How many times the response allowance applies to one hands-on moment or activity."""
    if kind == 'tap':
        return max(1, sum(1 for s in o.get('spots') or [] if len(s) > 3 and s[3]))
    if kind == 'viewsHand':
        return max(1, len(o.get('views') or []))
    if kind in ('sort', 'order', 'pick'):
        return max(1, len(lm.for_tier(o.get('items'), tier)))
    if kind == 'label':
        return max(1, len(lm.for_tier(o.get('points'), tier)))
    if kind == 'numeric':
        return max(1, len(o.get('rows') or []))
    return 1


def feedback(text, low, high, base=0.0, per_char=0.055):
    n = 60 if text == '[function]' else len(lm.plain(text))
    return max(low, min(high, n * per_char + base))


def hand_kind(h):
    return h.get('helper') or next((k for k in ('tap', 'drag', 'scrub') if h.get(k) is not None), 'custom')


def estimate(lesson, clips, tier, rules):
    """Returns (rows, totals): one row per scene, all times in seconds."""
    factor, wps, table = rules['path_factor'][tier], rules['reading_words_per_second'], rules['seconds_per_response']
    T = lesson['topic']

    def respond(kind, o):
        # an activity written for one lesson may state its own allowance: seconds:40
        own = o.get('seconds')
        return (own if own else table.get(kind, table['other'])['seconds'] * units(kind, o, tier)) * factor

    rows = [{'id': '(title)', 'video': 0, 'read': (count(T.get('title')) + count(T.get('sub'))) / wps, 'respond': 2, 'feedback': 0}]
    for seg in lm.timeline(lesson, clips, tier):
        s, r = seg['scene'], {'id': seg['scene']['id'], 'video': seg['dur'], 'read': 0, 'respond': 0, 'feedback': 0}
        for h in lm.for_tier(s.get('hands'), tier):
            kind = hand_kind(h)
            n = count(h.get('prompt')) + texts(h.get('options'), tier, 't') + count(h.get('label')) + count(h.get('answer'))
            right = [o.get('fb') for o in h.get('options') or [] if o.get('ok')]
            r['read'] += n / wps
            r['respond'] += respond(kind, h)
            r['feedback'] += feedback((right or [h.get('win') or h.get('ok') or ''])[0] or '', 1.7, 6)
        a = lesson['activities'].get(seg['act']) if seg['act'] else None
        if seg['act'] and not a:                    # reflect, or an activity defined outside the kit
            r['respond'] += respond(seg['act'], {})
        elif a:
            n = sum(count(x) for x in {lm.for_path(a.get(k), tier) for k in ('title', 'sub', 'say', 'q')})    # repeated text once
            n += texts(a.get('items'), tier, 't') + texts(a.get('bins'), tier, 't', 's') + texts(a.get('options'), tier, 't')
            n += texts(a.get('points'), tier, 't') + texts(a.get('rows'), tier, 'label')
            r['read'] += n / wps
            r['respond'] += respond(a['helper'], a)
            r['feedback'] += feedback(lm.for_path(a.get('win'), tier), 3.2, 8, 1.5, .06)
        rows.append(r)
    end = sum(count(x) for x in T.get('takeaways') or []) + count(T.get('nextTopic')) + count(T.get('endNote'))
    rows.append({'id': '(end)', 'video': 0, 'read': end / wps, 'respond': 2, 'feedback': 0})
    totals = {k: sum(r[k] for r in rows) for k in ('video', 'read', 'respond', 'feedback')}
    totals['all'] = sum(totals.values())
    return rows, totals


def fmt(sec):
    return '%d:%02d' % divmod(int(round(sec)), 60)


def check(topic_dir, cfg=None, lesson=None, detail=False, findings=None):
    """Prints the estimate and adds findings. Returns {tier: seconds}."""
    cfg = cfg or lm.load_cfg(topic_dir)
    lesson = lesson or lm.read_lesson(topic_dir)
    f = findings if findings is not None else lm.Findings()
    rules = lm.read_json(os.path.join(lm.HERE, 'timing.json'))
    clips = lm.read_clips(topic_dir, cfg) or {}
    voiced = all(k in clips for k in lm.narration_lines(lesson))
    result = {}
    for tier in ('C', 'A', 'I') if cfg['_legacy'] else (lm.PATHS[cfg['path']]['tier'],):
        rows, t = estimate(lesson, clips, tier, rules)
        result[tier] = t['all']
        label = next(p['label'] for p in lm.PATHS.values() if p['tier'] == tier)
        if detail:
            print('%-16s %7s %7s %8s %9s' % (label, 'video', 'read', 'respond', 'feedback'))
            for r in rows:
                print('  %-14s %7s %7s %8s %9s' % (r['id'][:14], fmt(r['video']), fmt(r['read']), fmt(r['respond']), fmt(r['feedback'])))
        print('%-10s estimated %s  (video %s, reading %s, responding %s, feedback %s; %s)' % (
            label, fmt(t['all']), fmt(t['video']), fmt(t['read']), fmt(t['respond']), fmt(t['feedback']),
            'measured voice' if voiced else 'voice not complete, narration estimated'))
        if cfg['_legacy']:
            continue
        for seg in lm.timeline(lesson, clips, tier):
            if seg['scene'].get('intro'):
                print('           introduction %.1f s (limit %d s)' % (seg['dur'], lm.MAX_INTRO))
                if seg['dur'] > lm.MAX_INTRO:
                    f.error('27.16', 'the introduction lasts %.1f seconds, over the %d-second limit. Shorten its narration.' % (seg['dur'], lm.MAX_INTRO))
        if t['all'] > lm.MAX_MINUTES * 60:
            f.error('27.15', 'estimated %s, over the %d-minute limit. Shorten the content or raise it with the content owner; '
                             'do not speed up the voice.' % (fmt(t['all']), lm.MAX_MINUTES))
        elif t['all'] > lm.MAX_MINUTES * 60 * .9:
            f.warn('27.15', 'estimated %s: close to the limit, so time a real learner before release' % fmt(t['all']))
        shown = lesson['topic'].get('minutes')
        if not isinstance(shown, (int, float)) or shown > lm.MAX_MINUTES:
            f.error('27.15', 'TOPIC.minutes (the title-screen chip) must be a number up to %d, not %r' % (lm.MAX_MINUTES, shown))
        elif abs(shown - t['all'] / 60) > 1:
            f.warn('28.7', 'the title screen says %s minutes but the estimate is %s: update TOPIC.minutes' % (shown, fmt(t['all'])))
    return result


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', required=True, help='package folder that contains topic.json')
    ap.add_argument('--detail', action='store_true', help='show every scene')
    a = ap.parse_args()
    f = lm.Findings()
    check(os.path.abspath(a.topic), detail=a.detail, findings=f)
    f.show()
    sys.exit(1 if f.errors else 0)


if __name__ == '__main__':
    main()
