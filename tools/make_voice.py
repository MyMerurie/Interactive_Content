"""Voices every narration line of ONE package, measures the clips, then builds the zip.

Usage:  python tools/make_voice.py --topic <package folder> [--provider polly|edge] [--force] [--no-build]

One voice for all of MyMercurie (Section 27.5): the provider, voice, language and speed come from tools/voice.json and
cannot be changed here. Until the project owner has approved the canonical voice in that file, name the provider
yourself so that nobody uses a stand-in without knowing it:
  --provider polly   the canonical voice (Amazon Polly "Kajal"). Needs the AWS CLI; run `aws configure` once yourself.
  --provider edge    the free stand-in used until AWS access exists. Needs `pip install edge-tts`.
Both need `pip install mutagen` and Node.js. Both send the narration text to that provider's online service.

Writes
  narration/narration_script.json   the lines, taken from the lesson file
  narration/voice_used.json         which voice this package has, compared across packages by check_topic.py
  lesson/assets/audio/*.mp3         one clip per line
  lesson/assets/audio/narration.js  file name and measured length of every clip

Only lines whose text or voice changed are recorded again. If a run is interrupted, run it again: finished clips are kept."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from xml.sax.saxutils import escape

import check_lesson
import lesson_model as lm


def choose_profile(provider):
    cfg = lm.read_json(os.path.join(lm.HERE, 'voice.json'))
    if not provider:
        if not cfg.get('approved_by_project_owner'):
            sys.exit('The canonical MyMercurie voice is not approved yet (tools/voice.json, Section 27.5).\n'
                     'Ask the project owner to confirm it, or choose for now: --provider %s' % ' or --provider '.join(cfg['profiles']))
        provider = cfg['canonical']
    if provider not in cfg['profiles']:
        sys.exit('No voice profile %r in tools/voice.json' % provider)
    p = dict(cfg['profiles'][provider], provider=provider)
    if p['role'] != 'canonical':
        print('NOTE: using the %s voice %s. Record this in the Reference Pack and re-voice with the canonical voice later.' % (p['role'], p['voice']))
    return p


def record(p, text, mp3):
    """Records to a temporary file first, so a failure never leaves half a clip behind."""
    tmp = mp3 + '.part'
    if p['provider'] == 'polly':
        ssml = '<speak><prosody rate="%d%%">%s</prosody></speak>' % (100 + p['rate'], escape(text))
        cmd = ['aws', 'polly', 'synthesize-speech', '--region', p['region'], '--engine', p['engine'], '--voice-id', p['voice'],
               '--language-code', p['lang'], '--output-format', 'mp3', '--text-type', 'ssml', '--text', ssml, tmp]
    else:
        cmd = [sys.executable, '-m', 'edge_tts', '--voice', p['voice'], '--rate=+%d%%' % p['rate'], '--text', text, '--write-media', tmp]
    try:
        r = subprocess.run(cmd, capture_output=True, encoding='utf-8', errors='replace')
    except FileNotFoundError:
        return 'The AWS CLI is not installed. Install it and run `aws configure`, or use --provider edge.'
    if r.returncode or not os.path.exists(tmp) or not os.path.getsize(tmp):
        if os.path.exists(tmp):
            os.remove(tmp)
        return (r.stderr or 'no audio was returned').strip()
    os.replace(tmp, mp3)
    return None


def write_json(path, data, **kw):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, **kw)


def main():
    lm.utf8_output()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--topic', required=True, help='package folder that contains topic.json')
    ap.add_argument('--provider', choices=['polly', 'edge'], help='needed until the canonical voice is approved')
    ap.add_argument('--force', action='store_true', help='record every line again')
    ap.add_argument('--no-build', action='store_true', help='do not build the zip afterwards')
    a = ap.parse_args()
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
    clips = {}
    for i, (key, text) in enumerate(lines.items(), 1):
        mp3 = os.path.join(audio, key + '.mp3')
        h = hashlib.sha1(('%s|%s|%s|%s|%s|%d' % (p['provider'], p['voice'], p['engine'], p['lang'], text, p['rate'])).encode('utf-8')).hexdigest()
        if cache.get(key) != h or not os.path.exists(mp3):
            problem = record(p, text, mp3)
            if problem:
                sys.exit('%s failed on %s (finished clips are kept; run the same command again):\n%s' % (p['provider'], key, problem))
            cache[key] = h
            write_json(cache_path, cache)
            print('[%d/%d] voiced %s' % (i, len(lines), key))
        else:
            print('[%d/%d] kept   %s' % (i, len(lines), key))
        clips[key] = {'file': key + '.mp3', 'dur': round(MP3(mp3).info.length, 3)}

    for n in os.listdir(audio):                     # clips of lines that no longer exist
        if n.endswith('.mp3') and n[:-4] not in lines:
            os.remove(os.path.join(audio, n))
            print('removed %s (its line no longer exists)' % n)
    write_json(cache_path, {k: v for k, v in cache.items() if k in lines})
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
