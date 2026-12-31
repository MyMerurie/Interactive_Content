# Tools

These tools create, voice, check and build MyMercurie SCORM 1.2 packages under the rules in [CLAUDE.md](../CLAUDE.md). If a tool and CLAUDE.md disagree, CLAUDE.md is right and the tool needs fixing.

## Before you start

| Need | For |
|---|---|
| Python 3 and Node.js | everything |
| `pip install mutagen` | measuring narration clips |
| AWS CLI with your own sign-in | the voice, Amazon Polly "Kajal" ([setup](../KAJAL_VOICE_GUIDE.md)) |
| `pip install edge-tts` | the free stand-in voice, for drafts only |
| A reference lesson beside `tools/`: `electricity/`, or `Reference/` (the Class 8 Locker Puzzle package, unpacked) | creating packages and checking the shared core. Neither is in this repository |

Run every command from the folder that holds `tools/`. Add `-h` to any Python tool for its help.

## From script to release

```powershell
python tools/new_topic.py --dir potential_difference --class 10 --subject Science --chapter 11 --topic 2 --title "Exact NCERT heading"
```

That creates three packages, because every topic is delivered as three independent ones:

```
potential_difference/p01/core/          intensive/ and accelerate/ look the same
  topic.json            IDs, names and the NCERT record
  SCRIPT.md             the short script: fill this first
  ASSET_INVENTORY.md    the picture list
  REFERENCE_PACK.md     the compulsory reference pack
  lesson/               the lesson itself; you edit topic2.js, figs.js and img/
  narration/            made by make_voice.py
```

Then, for each package folder:

1. Fill `SCRIPT.md` and get it approved.
2. Write `lesson/assets/topic2.js` from the script. Replace every `TODO-TOPIC`.
3. See what is still missing:
   ```powershell
   python tools/build_zip.py --topic potential_difference/p01/core --allow-placeholders --allow-silent
   ```
4. Record the voice and build the release zip:
   ```powershell
   python tools/make_voice.py --topic potential_difference/p01/core --provider polly
   ```
5. Test it in a browser (see [mock_lms.html](#mock_lmshtml)).

Finally, check the whole topic:

```powershell
python tools/check_topic.py --topic potential_difference
```

If a topic cannot be taught in 10 minutes, the content owner may approve splitting it. Run `new_topic.py` once per part with `--part 1 --parts 2`, then `--part 2 --parts 2`. In a split topic the screen-pattern checks (Section 27.3) are warnings, because the approved script decides what each part holds.

## Reading the results

| Word | Meaning |
|---|---|
| `ERROR` | A mandatory rule is broken. The build stops and the exit code is 1 |
| `WARNING` | Look at it and be ready to explain it in review |
| `TO DO` | An error shown as a reminder in a work-in-progress build |
| `[27.6]` | The section of CLAUDE.md that holds the rule |

## The tools

### new_topic.py

Copies the shared core from the reference lesson, byte for byte, and generates everything else from `templates/`.

| Option | Meaning |
|---|---|
| `--dir` | Topic folder name: lowercase letters, digits, `_` or `-` |
| `--class --subject --chapter --topic` | Position in the NCERT book |
| `--title` | The exact NCERT topic heading |
| `--ncert-textbook --ncert-edition --ncert-chapter --ncert-pages` | The NCERT record. Anything left out becomes `TODO-TOPIC` |
| `--part --parts` | Which part of a split topic, and how many there are |
| `--part-title` | The script's own name for the part. It becomes the big title, with the exact NCERT heading above it |
| `--reference` | Which reference lesson in `core.json` to start from. Default `electricity`; `Reference` has the concept index and the approved mascot |
| `--paths` | Default `core,accelerate,intensive` |
| `--subject-short` | Short subject for IDs. Default: the first three letters |
| `--with circuit` | Adds the circuit drawing library |

It checks everything before writing and never overwrites an existing package. IDs follow Section 28.2, for example `MM_C10_Sci_Ch11_T02_P01_CORE`. The manifest and zip name pattern is still marked **[PROPOSED]** there until the platform team confirms it.

The generated lesson contains one line that fixes its path, `SCORM.launchTier=function(){return 'C'};`. Keep it: without it the learner sees the old path chooser.

### make_voice.py

Records each narration line, measures it, and builds the zip. Only new or changed lines are recorded.

| Option | Meaning |
|---|---|
| `--provider polly` | Amazon Polly "Kajal", the course voice |
| `--provider edge_calm`, `edge` | The free stand-in, for drafts only |
| `--sample` | Record the word list and two approved lines with Kajal into `voice_sample/`. No `--topic` needed |
| `--force` | Record every line again |
| `--no-build` | Stop after recording |

The voice, language and speed come from `voice.json` and cannot be changed on the command line, because the whole course uses one voice. Until the project owner approves that voice and sets `approved_by_project_owner` to `true`, you must name a provider.

With Kajal, words listed in `pronunciation.json` are said exactly as listed there, and `narration.js` gets the start time of every word. A changed pronunciation is recorded again by itself.

It refuses narration that contains digits or symbols, except years such as "in 1820". Write "five volts", not "5 V": the voice and the captions share the same text. Both providers are online services, so the narration text is sent to them.

It records four lines at a time. `narration.js` also gets `cue`, the time each sentence starts, so pictures can follow the voice. With a voice service that reports no sentence times, they are estimated from sentence length.

### build_zip.py

Checks the lesson, generates the manifest, builds the zip and validates it. A failed build leaves the last good zip untouched.

| Option | Meaning |
|---|---|
| `--allow-placeholders` | Show content errors as a to-do list |
| `--allow-silent` | Build before the voice exists |

Either option writes `<name>_WIP.zip`. Never upload a `_WIP` file.

### check_lesson.py

| Area | Stops the build when |
|---|---|
| Package | IDs or names differ from the rule, the path is not fixed, a path switch or the question-bank round is present, or the end screen has no takeaways or next topic |
| NCERT | Textbook, edition, chapter title, heading or pages are blank |
| Introduction | The first scene is not an introduction (`intro:true`) with no number, turn or activity |
| Concept index | The shared core still lets a learner click the numbers |
| Progress lock | `E.LOCK` is not `true` in the shared core, so a learner could skip ahead |
| Screens | The spoken opening, tap hook, predict-then-try or recap card is missing, or an unsplit topic does not have 6 to 10 concepts |
| Narration | A line contains digits or symbols |
| Hands-on | An instruction, wrong-try message or confirmation is missing, or feedback only says "Try again" |
| Activities | The task, the success message or the reason behind a mistake is missing |
| Pictures | A picture is missing from `img/` or from `ASSET_INVENTORY.md` |

Warnings cover long lines, very short instructions, missing hints and unused pictures. The tool finds missing text. It cannot tell whether the text is good, whether NCERT names match the book, or whether a picture is right.

### check_time.py

Adds up the video, reading, the learner's turns and feedback, and stops above 10 minutes. It also stops when the introduction is longer than 20 seconds. `--detail` lists every scene. The reading speed and seconds per response in `timing.json` are **assumptions**, not values from CLAUDE.md. Correct them after timing real learners. A timed run is still required (Section 27.15).

### check_core.py

Compares every shared file with the reference lesson. If a file differs, move the change into the reference lesson through Section 21, then run it again with `--sync`, which overwrites the package's copy. An intended difference needs a decision record in `docs/adr/` and an entry in `topic.json`.

### check_topic.py

The release check. It runs all the checks above on every package, validates the finished zips, and confirms that the Reference Packs are filled. It then compares the packages: all three paths exist, no ID is used twice, and title, NCERT record and voice are the same. Use `--draft` while you are still writing.

### scorm_validate.py

Checks a finished zip. It needs no lesson source, so it also works on packages from elsewhere:

```powershell
python -I tools/scorm_validate.py package.zip
```

It covers unsafe or badly named files, the manifest, broken or external references, SCORM 2004 code, and LMS calls outside `scorm12.js`.

### mock_lms.html

A browser page that acts as a strict SCORM 1.2 LMS. Start a local server:

```powershell
python -m http.server 8770 --bind 127.0.0.1
```

Open `http://localhost:8770/tools/mock_lms.html?lesson=potential_difference/p01/core/lesson`, press **Run all tests** and keep the tab visible. It checks the introduction, that the progress numbers cannot be clicked, and that the seek bar, arrow keys and chapters list go back but not ahead. It plays every hands-on moment and activity, then tests resume, **Finish topic**, closing, an LMS that refuses to save, and running with no LMS. Copy the report into the Reference Pack.

For the reference lesson, choose the path in the page. Its one expected failure is `cmi.interactions.0.type = "other"`, the known defect TD-05. New packages do not trigger it, because they have no question-bank round.

### Tools for guide 2.0

Packages with `guidelines_version` 2.0 follow the current [CLAUDE.md](../CLAUDE.md). Where an older part of this page differs, for example on the introduction, the clickable numbers or the progress lock, CLAUDE.md is right.

| Tool | What it does |
|---|---|
| `setup_reference.py` | Rebuilds `Reference_v2/` from the finished package in this repository, and compares every shared file |
| `new_topic.py --reference Reference_v2` | Writes the IDs, version, title lines and congratulations message of guide 2.0, from `templates/scene_topic_v2.js.tpl`. Refuses to start while the last package is not recorded in `LESSONS.md` |
| `check_script.py` | Compares narration, screen titles, on-screen text and feedback with the approved script. `build_zip.py` runs it too |
| `mock_lms.html` | Recognises the exact-percentage player and tests it: clicking or skipping adds nothing, no **Finish topic** below 100%, the right message at 100%, damaged saved data |
| `learn.py` | `start` prints the open lessons, `check` fails when knowledge was removed or a package was not recorded, `archive` keeps the old text of an approved replacement |
| `render/` | Draws 3D objects as code in the browser; `render/pack.py` saves them as WebP |
| `render/geoboard_pack.py` | Packs the geoboard pictures and the repeating cardboard used for paper cutouts |
| `render/graph_pack.py` | Packs the desk with paper, the chalkboard, the ruler and the title picture for lessons with graphs |
| `render/graph_pack.py`, ramps and tiles | It also packs the two ramps (GRAPHRAMP, GRAPHSLOPE) and the clay tiles (GRAPHTILES) |
| `look_test.html` | Steps through every screen and reports labels that cover each other or leave the stage, and pictures that differ after seeking back. `&labels=<css selector>` for lessons with other label classes |
| `look_test.html`, hands-on moments | It also opens every hands-on moment and fails when a button or card is off the stage or covered |

### Support files

| File | Purpose |
|---|---|
| `extract_lines.js` | Reads the narration, scenes and activities out of a lesson file |
| `lesson_model.py` | Code shared by the Python tools: IDs, paths, timing, messages |
| `core.json` | The shared core files of each reference lesson (`electricity`, and `Reference` under `other_references`) |
| `voice.json`, `timing.json` | The voice profile and the time allowances |
| `templates/` | What `new_topic.py` writes into a new package. `scene_topic.js.tpl` is for lessons that draw their own scenes (`--reference Reference`). Their activities keep their wording in `A.<name>.info`, which the checks read |

## What the tools cannot fix

These rules need a change to the shared core in the reference lesson (Section 21):

| Rule | Today |
|---|---|
| Concept index, 1 to n (27.13) | Built in `Reference`, progress only. Not built in `electricity` (TD-21); there the tools record the concept titles and warn |
| Progress lock (9.7) | On in `Reference`. The `electricity` core still has it off, so packages based on it do not build until it is switched on |
| Drag activities by keyboard (28.5) | Cards cannot be dropped with the keyboard |
| Hint after 7 or 12 seconds (28.5) | Only tap moments do this |

The reference lesson itself predates version 1.5. It has three paths in one package, and the time tool estimates it at 13 to 16 minutes. The tools still build it unchanged, but it is the source of the shared core, not the model for a new package.
