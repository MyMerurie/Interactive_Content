"""Voices every narration line of ONE package, measures the clips, then builds the zip.

Usage:  python tools/make_voice.py --topic <package folder> [--provider polly|edge|edge_calm] [--force] [--no-build]
        python tools/make_voice.py --sample        listen to Kajal and compare the pace before recording a package

One voice for all of MyMercurie (CLAUDE.md, Section 3): the provider, voice, language and speed come from tools/voice.json and
cannot be changed here. Until the project owner has approved the canonical voice in that file, name the provider
yourself so that nobody uses a stand-in without knowing it:
  --provider polly   the canonical voice (Amazon Polly "Kajal"). Needs the AWS CLI; sign in once yourself (KAJAL_VOICE_GUIDE.md).
                     Words listed in tools/pronunciation.json are said exactly as listed; the captions do not change.
  --provider edge    the free stand-in used until AWS access exists. Needs `pip install edge-tts`.
Both need `pip install mutagen` and Node.js. Both send the narration text to that provider's online service.

Writes
  narration/narration_script.json   the lines, taken from the lesson file
  narration/voice_used.json         which voice this package has, compared across packages by check_topic.py
  lesson/assets/audio/*.mp3         one clip per line
  lesson/assets/audio/narration.js  file name, measured length and sentence start times (cue) of every clip

Only lines whose text or voice changed are recorded again. If a run is interrupted, run it again: finished clips are kept."""
import argparse
import hashlib
import json
import math
import os
import subprocess
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from xml.sax.saxutils import escape

import check_lesson
import lesson_model as lm


def choose_profile(provider):
    cfg = lm.read_json(os.path.join(lm.HERE, 'voice.json'))
    if not provider:
        if not cfg.get('approved_by_project_owner'):
            sys.exit('No one has listened to and approved the canonical MyMercurie voice yet (tools/voice.json; CLAUDE.md, Section 3).\n'
                     'Ask the project owner to confirm it, or choose for now: --provider %s' % ' or --provider '.join(cfg['profiles']))
        provider = cfg['canonical']
    if provider not in cfg['profiles']:
        sys.exit('No voice profile %r in tools/voice.json' % provider)
    p = dict(cfg['profiles'][provider], provider=provider)
    if p['role'] != 'canonical':
        print('NOTE: using the %s voice %s. Record this in the Reference Pack and re-voice with the canonical voice later.' % (p['role'], p['voice']))
    return p


def sentences(text):
    return [s for s in re.split(r'(?<=[.?!])\s+', text.strip()) if s]


def cues(text, dur, measured):
    """When each sentence of a clip starts, in seconds, so pictures can follow the voice. Taken from the voice service when it
    reports one time per sentence; otherwise shared out by sentence length."""
    parts = sentences(text)
    if len(measured or []) == len(parts):
        return measured
    total, out, at = sum(map(len, parts)), [], 0
    for s in parts:
        out.append(round(dur * at / total, 2))
        at += len(s)
    return out


def cardinal(n):
    """1225 -> one thousand two hundred and twenty-five. For the numbers from 1000 to 9999, which a voice may mistake for a year."""
    a, b = divmod(n, 1000)
    h, r = divmod(b, 100)
    one = 'x one two three four five six seven eight nine'.split()
    out = one[a] + ' thousand' + (' ' + one[h] + ' hundred' if h else '')
    return out + (' and ' + two_digits(r) if r else '')


def two_digits(n):
    ones = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
    tens = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
    return ones[n] if n < 20 else tens[n // 10] + ('' if n % 10 == 0 else '-' + ones[n % 10])


def year(m):
    """How a year is read out: 1820 -> eighteen twenty, 1905 -> nineteen oh five, 1700s -> seventeen hundreds."""
    n, many = int(m[:4]), m.endswith('s')
    a, b = divmod(n, 100)
    if 2000 <= n < 2010:
        out = 'two thousand' + ('' if b == 0 else ' ' + two_digits(b))
    else:
        out = two_digits(a) + ' ' + ('hundred' if b == 0 else 'oh ' + two_digits(b) if b < 10 else two_digits(b))
    return out if not many else out[:-1] + 'ies' if out.endswith('y') else out + 's'


YEAR = re.compile(r'(1[0-9]|20)[0-9][0-9]s?$')
YEAR_AFTER = ('in', 'since', 'until', 'by', 'around', 'year')     # "in 1820" is a year; "35 squared is 1225" is not
WORD = re.compile(r"^(\W*)(.*?)(\W*)$", re.S)


def fixed_words():
    return {w['word'].lower(): w for w in lm.read_json(os.path.join(lm.HERE, 'pronunciation.json'))['words']}


def to_ssml(p, text, fixed):
    """The line as Polly reads it, and where every caption word sits in it: [[word, start byte, end byte], ...].
    The SSML is plain ASCII, so a position in it is also the byte position that Polly reports."""
    def esc(s):
        return escape(s, {'"': '&quot;'}).encode('ascii', 'xmlcharrefreplace').decode('ascii')
    last = ''
    out, spans = '<speak><prosody rate="%d%%" volume="%+ddB">' % (100 + p['rate'], p.get('volume_db', 0)), []
    for bit in re.split(r'(\s+)', text.strip()):
        before, word, after = WORD.match(bit).groups()
        if not word:
            out += esc(bit)
            continue
        out += esc(before)
        f = fixed.get(word.lower().replace('\u2019', "'")) or {}
        if f.get('xsampa'):
            tag = '<phoneme alphabet="x-sampa" ph="%s">%s</phoneme>' % (esc(f['xsampa']), esc(word))
        elif f.get('alias'):
            tag = '<sub alias="%s">%s</sub>' % (esc(f['alias']), esc(word))
        elif YEAR.match(word) and (word.endswith('s') or last in YEAR_AFTER):
            tag = '<sub alias="%s">%s</sub>' % (esc(year(word)), esc(word))
        elif re.match('[1-9][0-9]{3}$', word):
            tag = '<sub alias="%s">%s</sub>' % (esc(cardinal(int(word))), esc(word))
        else:
            tag = esc(word)
        last = word.lower()
        spans.append([word, len(out), len(out) + len(tag)])
        out += tag + esc(after)
    return out + '</prosody><break time="300ms"/></speak>', spans          # the pause keeps the last sound whole


def word_times(spans, marks):
    """[[word, start in seconds], ...] for the captions, from Polly's word marks. None if they do not fit the line."""
    found = []
    for _, a, b in spans:
        hit = [m['time'] for m in marks if a <= m['start'] < b]
        found.append(min(hit) / 1000 if hit else None)
    known = [i for i, x in enumerate(found) if x is not None]
    if not known or len(known) < .8 * len(found):
        return None
    for i, x in enumerate(found):                   # a word Polly joined to its neighbour: share the time between the two
        if x is None:
            a, b = max([k for k in known if k < i], default=known[0]), min([k for k in known if k > i], default=known[-1])
            found[i] = found[a] if a >= b else found[a] + (found[b] - found[a]) * (i - a) / (b - a)
    return [[s[0], round(x, 2)] for s, x in zip(spans, found)]


def polly(p, ssml, out, *kind):
    """One request to Amazon Polly. Returns a problem or None. Writes to a temporary file first, so a failure leaves nothing behind."""
    tmp = out + '.part'
    cmd = ['aws', 'polly', 'synthesize-speech', '--region', p['region'], '--engine', p['engine'], '--voice-id', p['voice'],
           '--language-code', p['lang'], '--text-type', 'ssml', '--text', ssml] + list(kind) + [tmp]
    try:
        r = subprocess.run(cmd, capture_output=True, encoding='utf-8', errors='replace')
    except FileNotFoundError:
        return 'The AWS CLI is not installed. See KAJAL_VOICE_GUIDE.md, or use --provider edge_calm for a draft.'
    if r.returncode or not os.path.exists(tmp) or not os.path.getsize(tmp):
        if os.path.exists(tmp):
            os.remove(tmp)
        return (r.stderr or 'nothing was returned').strip()
    os.replace(tmp, out)
    return None


def record_polly(p, text, mp3, fixed):
    """Records one clip with Kajal and returns (problem, [[word, start], ...]). Polly gives the sound and the word times in two requests."""
    ssml, spans = to_ssml(p, text, fixed)
    marks = mp3 + '.marks'
    problem = polly(p, ssml, marks, '--speech-mark-types', 'word', '--output-format', 'json')     # the list of types must not come last
    if problem:
        return problem, None
    times = word_times(spans, [json.loads(x) for x in lm.read_text(marks).splitlines() if x.strip()])
    os.remove(marks)
    if times is None:
        return 'Polly returned no usable word times for: ' + text, None
    return polly(p, ssml, mp3, '--output-format', 'mp3'), times


def record(p, text, mp3):
    """Free voice, older packages. Records to a temporary file first, so a failure never leaves half a clip behind."""
    tmp = mp3 + '.part'
    cmd = [sys.executable, '-m', 'edge_tts', '--voice', p['voice'], '--rate=%+d%%' % p['rate'], '--text', text, '--write-media', tmp,
           '--write-subtitles', mp3 + '.srt']
    r = subprocess.run(cmd, capture_output=True, encoding='utf-8', errors='replace')
    if r.returncode or not os.path.exists(tmp) or not os.path.getsize(tmp):
        if os.path.exists(tmp):
            os.remove(tmp)
        return (r.stderr or 'no audio was returned').strip()
    os.replace(tmp, mp3)
    return None


# Two lines of the approved package MM_C8_Sci_Ch04_T01_P01_CORE, and the seconds from the start of the first word to the start of the last
SAMPLE = [('The magnetic effect of electric current is used in many devices around us: electromagnets, electric bells, motors, fans, '
           'loudspeakers, and more.', 10.74),
          ('The region around a magnet, or around a current carrying wire, where its magnetic effect can be felt is said to have a '
           'magnetic field.', 8.09)]


def sample():
    """Records the word list and two approved lines with Kajal, and compares their pace with the approved one."""
    p, fixed = choose_profile('polly'), fixed_words()
    d = os.path.join(lm.ROOT, 'voice_sample')
    os.makedirs(d, exist_ok=True)
    words = [w['word'] for w in fixed.values()]
    for i in range(0, len(words), 10):              # said twice: as Kajal says it by itself, then corrected
        ssml = '<speak>' + ''.join('%s, <break time="400ms"/>%s. <break time="900ms"/>' % tuple(
            re.sub('</?(speak|prosody|break)[^>]*>', '', to_ssml(p, w, f)[0]) for f in ({}, fixed)) for w in words[i:i + 10]) + '</speak>'
        problem = polly(p, ssml, os.path.join(d, 'words_%d.mp3' % (i // 10 + 1)), '--output-format', 'mp3')
        if problem:
            sys.exit(problem)
    mine = 0
    for i, (text, _) in enumerate(SAMPLE, 1):
        problem, times = record_polly(p, text, os.path.join(d, 'line_%d.mp3' % i), fixed)
        if problem:
            sys.exit(problem)
        mine += times[-1][1] - times[0][1]
    target = sum(s for _, s in SAMPLE)
    print('Listen to the files in %s' % d)
    print('Words, in this order, each said twice (by itself, then corrected): ' + ', '.join(words))
    print('The two lines take %.1f s; they took %.1f s when the packages were approved.' % (mine, target))


TAIL = .4         # seconds kept after the last word, so that no sound is cut


def record_words(p, text, mp3):
    """Free voice only. Records one clip and returns (problem, [[word, start], ...]) so that pictures can follow single words."""
    import edge_tts
    audio, times, end = b'', [], 0
    try:
        for x in edge_tts.Communicate(text, p['voice'], rate='%+d%%' % p['rate'], boundary='WordBoundary').stream_sync():
            if x['type'] == 'audio':
                audio += x['data']
            elif x['type'] == 'WordBoundary':
                times.append([x['text'], round(x['offset'] / 1e7, 2)])
                end = (x['offset'] + x['duration']) / 1e7
    except Exception as e:                          # any network or service problem: report it, keep the finished clips
        return str(e), None
    if not audio:
        return 'no audio was returned', None
    if end and audio[:3] == b'\xff\xf3\x64':         # 48 kbit/s, 24 kHz: 144 bytes per 24 ms. Drop the long silence after the last word.
        audio = audio[:math.ceil((end + TAIL) / .024) * 144]
    with open(mp3 + '.part', 'wb') as f:
        f.write(audio)
    os.replace(mp3 + '.part', mp3)
    return None, times


def measured_starts(mp3):
    """Sentence start times from the subtitle file the free voice writes next to a clip; the file is then removed."""
    if not os.path.exists(mp3 + '.srt'):
        return None
    found = re.findall(r'(\d+):(\d+):(\d+)[,.](\d+) -->', lm.read_text(mp3 + '.srt'))
    os.remove(mp3 + '.srt')
    return [round(int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000, 2) for h, m, s, ms in found]


def write_json(path, data, **kw):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, **kw)


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', help='package folder that contains topic.json')
    ap.add_argument('--provider', choices=['polly', 'edge', 'edge_calm'], help='needed until the canonical voice is approved')
    ap.add_argument('--force', action='store_true', help='record every line again')
    ap.add_argument('--no-build', action='store_true', help='do not build the zip afterwards')
    ap.add_argument('--sample', action='store_true', help='record a short Kajal sample into voice_sample/')
    a = ap.parse_args()
    if a.sample:
        return sample()
    if not a.topic:
        ap.error('--topic is needed')
    topic_dir = os.path.abspath(a.topic)
    cfg = lm.load_cfg(topic_dir)
    p = choose_profile(a.provider)
    try:
        from mutagen.mp3 import MP3
    except ImportError:
        sys.exit('Please run:  pip install mutagen')

    lesson = lm.read_lesson(topic_dir)
    lines = lm.narration_lines(lesson)
    print('%d narration lines found' % len(lines))
    unfinished = [k for k, t in lines.items() if lm.TODO in t]
    if unfinished:
        sys.exit('%d line(s) still contain %s, e.g. %s. Finish the narration before recording it.' % (len(unfinished), lm.TODO, ', '.join(unfinished[:4])))
    if not cfg['_legacy']:                          # recording digits wastes a run: the voice and captions would differ
        f = lm.Findings()
        check_lesson.check_narration(lesson, f)
        f.show()
        if f.errors:
            sys.exit('Nothing was recorded. Correct the narration first.')

    audio, notes = os.path.join(topic_dir, cfg['lesson_dir'], 'assets', 'audio'), os.path.join(topic_dir, 'narration')
    os.makedirs(audio, exist_ok=True)
    os.makedirs(notes, exist_ok=True)
    cache_path = os.path.join(audio, '.cache.json')
    cache = {} if a.force or not os.path.exists(cache_path) else lm.read_json(cache_path)
    starts_path = os.path.join(notes, 'sentence_starts.json')
    starts = lm.read_json(starts_path) if cache and os.path.exists(starts_path) else {}
    clips, todo, fixed = {}, [], fixed_words() if p['provider'] == 'polly' else {}
    for key, text in lines.items():
        mp3 = os.path.join(audio, key + '.mp3')
        h = hashlib.sha1(('%s|%s|%s|%s|%s|%d' % (p['provider'], p['voice'], p['engine'], p['lang'], text, p['rate'])).encode('utf-8')).hexdigest()
        if fixed:                                   # a changed pronunciation is recorded again too
            h = hashlib.sha1(json.dumps([p['voice'], p['engine'], p['lang'], to_ssml(p, text, fixed)[0]]).encode('utf-8')).hexdigest()
        if cache.get(key) != h or not os.path.exists(mp3):
            todo.append((key, text, mp3, h))
        else:
            print('kept   %s' % key)
    problems = []
    with ThreadPoolExecutor(4) as pool:             # four at a time: quick, and gentle on the voice service
        by_word = cfg['_v2'] or p['provider'] == 'polly'
        spoken = {}

        def job(x):
            if not by_word:
                return record(p, x[1], x[2])
            problem, spoken[x[0]] = record_polly(p, x[1], x[2], fixed) if p['provider'] == 'polly' else record_words(p, x[1], x[2])
            if not cfg['_v2'] and spoken[x[0]]:     # older packages store the start of each sentence, not of each word
                counts = [len(to_ssml(p, s, fixed)[1]) for s in sentences(x[1])]
                spoken[x[0]] = [spoken[x[0]][sum(counts[:i])][1] for i in range(len(counts))]
            return problem
        for (key, _, mp3, h), problem in zip(todo, pool.map(job, todo)):
            if problem:
                problems.append((key, problem))
                continue
            cache[key], starts[key] = h, spoken[key] if by_word else measured_starts(mp3)
            write_json(cache_path, cache)
            write_json(starts_path, starts, indent=1)
            print('voiced %s' % key)
    if problems:
        sys.exit('%s failed on %s (finished clips are kept; run the same command again):\n%s' % (p['provider'], ', '.join(k for k, _ in problems), problems[0][1]))
    for key, text in lines.items():
        dur = round(MP3(os.path.join(audio, key + '.mp3')).info.length, 3)
        if cfg['_v2']:
            clips[key] = {'file': key + '.mp3', 'dur': dur, 'w': starts.get(key) or []}
        else:
            clips[key] = {'file': key + '.mp3', 'dur': dur, 'cue': cues(text, dur, starts.get(key))}

    for n in os.listdir(audio):                     # clips of lines that no longer exist
        if n.endswith('.mp3') and n[:-4] not in lines:
            os.remove(os.path.join(audio, n))
            print('removed %s (its line no longer exists)' % n)
    write_json(cache_path, {k: v for k, v in cache.items() if k in lines})
    write_json(starts_path, {k: v for k, v in starts.items() if k in lines}, indent=1)
    write_json(os.path.join(notes, 'narration_script.json'), lines, indent=1)
    write_json(os.path.join(notes, 'voice_used.json'), p, indent=1)
    with open(os.path.join(audio, 'narration.js'), 'w', encoding='utf-8', newline='\n') as out:
        out.write('var NARRATION = %s;\n' % json.dumps(clips))
    print('Total narration: %.1f minutes' % (sum(c['dur'] for c in clips.values()) / 60))
    if not a.no_build:
        sys.stdout.flush()
        sys.exit(subprocess.call([sys.executable, os.path.join(lm.HERE, 'build_zip.py'), '--topic', topic_dir]))


if __name__ == '__main__':
    main()
