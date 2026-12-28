"""Voices every narration line of ONE topic, writes the mp3 clips and assets/audio/narration.js (file + measured
duration per line), then rebuilds the SCORM zip.

Usage:  python tools/make_voice.py --topic electricity [--provider polly|edge] [--voice Kajal] [--force]

Two providers: --provider polly (default, voice Kajal, en-IN) or --provider edge (free, no AWS login,
voice en-IN-NeerjaExpressiveNeural, the stand-in used until AWS credentials exist).
Polly needs the AWS CLI with working credentials (run `aws configure` once in your own terminal) and `pip install mutagen`.
Edge needs `pip install edge-tts mutagen`.
Re-running only voices lines whose text changed (a hash of provider+voice+engine+text is kept in audio/.cache.json,
which is never shipped). Use the SAME provider, voice and rate for every topic so the course sounds like one teacher."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--topic', required=True, help='topic folder that contains topic.json')
    ap.add_argument('--region', default='ap-south-1')
    ap.add_argument('--engine', default='neural', choices=['neural', 'generative', 'standard'])
    ap.add_argument('--provider', default='polly', choices=['polly', 'edge'])
    ap.add_argument('--voice', default=None)
    ap.add_argument('--lang', default='en-IN')
    ap.add_argument('--rate', type=int, default=12, help='speaking speed, percent faster than normal (default 12)')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()
    a.voice = a.voice or ('Kajal' if a.provider == 'polly' else 'en-IN-NeerjaExpressiveNeural')
    topic_dir = os.path.abspath(a.topic)
    cfg = json.load(open(os.path.join(topic_dir, 'topic.json'), encoding='utf-8'))
    audio = os.path.join(topic_dir, cfg['lesson_dir'], 'assets', 'audio')
    script = os.path.join(topic_dir, 'narration', 'narration_script.json')
    try:
        from mutagen.mp3 import MP3
    except ImportError:
        sys.exit('Please run:  pip install mutagen')

    os.makedirs(audio, exist_ok=True)
    os.makedirs(os.path.dirname(script), exist_ok=True)
    node = subprocess.run(['node', os.path.join(HERE, 'extract_lines.js'), topic_dir], capture_output=True, text=True, check=True)
    lines = json.loads(node.stdout)
    with open(script, 'w', encoding='utf-8') as f:
        json.dump(lines, f, indent=1, ensure_ascii=False)
    print('%d narration lines found' % len(lines))

    cache_path = os.path.join(audio, '.cache.json')
    cache = {} if a.force or not os.path.exists(cache_path) else json.load(open(cache_path))
    narr = {}
    for i, (key, text) in enumerate(lines.items(), 1):
        mp3 = os.path.join(audio, key + '.mp3')
        h = hashlib.sha1(('%s|%s|%s|%s|%s' % (a.provider, a.voice, a.engine, a.lang, text) + '|%d' % a.rate).encode('utf-8')).hexdigest()
        if cache.get(key) != h or not os.path.exists(mp3):
            if a.provider == 'polly':
                ssml = '<speak><prosody rate="%d%%">%s</prosody></speak>' % (100 + a.rate, escape(text))
                cmd = ['aws', 'polly', 'synthesize-speech', '--region', a.region, '--engine', a.engine,
                       '--voice-id', a.voice, '--language-code', a.lang, '--output-format', 'mp3',
                       '--text-type', 'ssml', '--text', ssml, mp3]
            else:
                cmd = [sys.executable, '-m', 'edge_tts', '--voice', a.voice, '--rate=+%d%%' % a.rate, '--text', text, '--write-media', mp3]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit('%s failed on %s:\n%s' % (a.provider, key, r.stderr))
            cache[key] = h
            print('[%d/%d] voiced %s' % (i, len(lines), key))
        else:
            print('[%d/%d] kept   %s' % (i, len(lines), key))
        narr[key] = {'file': key + '.mp3', 'dur': round(MP3(mp3).info.length, 3)}

    # drop clips of lines that no longer exist
    for f in os.listdir(audio):
        if f.endswith('.mp3') and f[:-4] not in lines:
            os.remove(os.path.join(audio, f))
    json.dump(cache, open(cache_path, 'w'))
    with open(os.path.join(audio, 'narration.js'), 'w', encoding='utf-8') as f:
        f.write('var NARRATION = %s;\n' % json.dumps(narr))
    print('Total narration: %.1f minutes' % (sum(v['dur'] for v in narr.values()) / 60))
    subprocess.run([sys.executable, os.path.join(HERE, 'build_zip.py'), '--topic', topic_dir], check=True)


if __name__ == '__main__':
    main()
