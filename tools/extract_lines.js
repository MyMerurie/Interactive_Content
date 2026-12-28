/* Reads one package's lesson file (topic<N>.js) and prints it as JSON.

   Usage:  node tools/extract_lines.js <package folder>           {"<sceneId>_<n>": "narration text"}
           node tools/extract_lines.js <package folder> --full    the whole lesson as data, for the checking tools:
                                                                  {topic, fixedPath, scenes:[...], activities:{...}}

   The lesson file is run in a sandbox with stand-ins for the engine, so voice and captions always come from the same
   text (guideline rule 21). The folder holds topic.json, which names lesson_dir and topic_file. */
const fs = require('fs'), path = require('path'), vm = require('vm');

const topicDir = path.resolve(process.argv[2] || '.');
const full = process.argv.includes('--full');
const cfg = JSON.parse(fs.readFileSync(path.join(topicDir, 'topic.json'), 'utf8'));
const file = path.join(topicDir, cfg.lesson_dir, 'assets', cfg.topic_file);
const src = fs.readFileSync(file, 'utf8');

const scenes = [], activities = {};
let duplicateActivities = [];

/* a stand-in for every drawing helper the lesson file calls: it accepts anything and yields empty text */
function sink() {
  return new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : sink(), apply: () => sink() });
}

/* K is the activity kit. K.scene records a scene; K.<name>Hand(line, options) records a hands-on moment;
   K.<name>('id', {...}) records an activity; everything else is a drawing or state helper. */
const K = new Proxy({}, {
  get: (t, k) => {
    if (k === 'scene') return o => { scenes.push(o); };
    if (/Hand$/.test(String(k))) return (line, o) => Object.assign({ custom: line, helper: String(k) }, o);
    return (id, o) => {
      if (typeof id === 'string' && o && typeof o === 'object' && (o.title || o.q || o.items || o.rows || o.options || o.points)) {
        if (activities[id]) duplicateActivities.push(id);
        activities[id] = Object.assign({ helper: String(k) }, o);
      }
      return sink();
    };
  }
});

const SCORM = { launchTier: () => null };
const win = { ART: sink(), FIG: sink(), K, SCORM, E: { scenes, ACTS: {}, S: { hands: {}, data: {} } } };
win.window = win;
try {
  vm.runInNewContext(src, Object.assign(win, { performance: { now: () => 0 }, console }), { filename: file });
} catch (e) {
  console.error((e && e.stack ? String(e.stack).split('\n').slice(0, 4).join('\n') : String(e)));
  process.exit(1);
}

let out = {};
if (full) {
  /* pictures are dropped (they are drawn by helpers that do not exist here); functions are kept as a marker */
  const tidy = (k, v) => (k === 'art' || k === 'hero') ? undefined : typeof v === 'function' ? '[function]' : v;
  out = { topic: win.TOPIC || {}, fixedPath: win.SCORM.launchTier(), scenes, activities, duplicateActivities };
  process.stdout.write(JSON.stringify(out, tidy, 1) + '\n');
} else {
  scenes.forEach(s => (s.lines || []).forEach((t, i) => { out[s.id + '_' + (i + 1)] = t; }));
  process.stdout.write(JSON.stringify(out, null, 1) + '\n');
}
