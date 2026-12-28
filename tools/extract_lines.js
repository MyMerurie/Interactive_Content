/* Prints every narration line of one topic as JSON {"<sceneId>_<n>": "text"}, straight from the topic's lesson file,
   so the voice always matches the captions.
   Usage:  node tools/extract_lines.js <topic folder> > <topic folder>/narration/narration_script.json
   The topic folder holds topic.json, which names lesson_dir and topic_file. */
const fs = require('fs'), path = require('path'), vm = require('vm');
const topicDir = path.resolve(process.argv[2] || '.');
const cfg = JSON.parse(fs.readFileSync(path.join(topicDir, 'topic.json'), 'utf8'));
const src = fs.readFileSync(path.join(topicDir, cfg.lesson_dir, 'assets', cfg.topic_file), 'utf8');
const scenes = [];
/* a stand-in for every helper the lesson file calls: it records scenes and swallows everything else */
function sink() { return new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : sink(), apply: () => sink() }); }
const K = new Proxy({}, { get: (t, k) => k === 'scene' ? (o => { scenes.push(o); }) : sink() });
const win = { ART: sink(), FIG: sink(), K, E: { scenes, S: { hands: {} } } };
win.window = win;
vm.runInNewContext(src, Object.assign(win, { K, ART: win.ART, FIG: win.FIG, E: win.E, performance: { now: () => 0 } }));
const out = {};
scenes.forEach(s => (s.lines || []).forEach((t, i) => { out[s.id + '_' + (i + 1)] = t; }));
process.stdout.write(JSON.stringify(out, null, 1) + '\n');
