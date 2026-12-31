# Lessons from earlier packages

`python tools/learn.py start` prints the open lessons before each package. `python tools/learn.py check` confirms afterwards that nothing was removed.

How to write here: add, never delete. To change a lesson, add a line below it. The last `- Status:` line counts: `open`, or `covered by <check, tool or step>`.

## Lessons

### L1 · checks · old rules in the check-package skill
- Found: 30 December 2026. Its item 5 says progress numbers cannot be clicked and the learner cannot skip ahead. CLAUDE.md sections 6 and 7 say the opposite.
- Do: follow CLAUDE.md for every package with `guidelines_version` 2.0.
- Status: covered by the "Packages made with guide 2.0" section of that skill

### L2 · checks · the browser test expected the progress lock
- Found: 30 December 2026. `tools/mock_lms.html` failed every package made with guide 2.0.
- Do: never turn `E.LOCK` on to pass a test.
- Status: covered by the percentage tests in `tools/mock_lms.html`

### L3 · setup · Reference_v2 is not in the repository
- Found: 30 December 2026.
- Do: run `python tools/setup_reference.py`. It rebuilds the folder from the Topic 4.1, Part 2, INTENSIVE package and compares every shared file.
- Status: covered by `tools/setup_reference.py` and step 1

### L4 · setup · the scaffolder wrote lessons for the old guide
- Found: 30 December 2026. `new_topic.py` gave old IDs, an extra introduction, the old "Part complete" screen, no congratulations message, and styles that pointed to another lesson's pictures.
- Status: covered by `tools/templates/scene_topic_v2.js.tpl`, used with `--reference Reference_v2`

### L5 · script · nothing compared the lesson with the script
- Found: 30 December 2026. "Word for word" was a rule without a check.
- Status: covered by `tools/check_script.py`, which `build_zip.py` runs

### L6 · docs · tools/README.md still describes some older rules
- Found: 30 December 2026. Its lists for the introduction, the concept index and the progress lock are for packages made before guide 2.0.
- Do: follow CLAUDE.md where they differ.
- Status: open

### L7 · pictures · how to render a new object
- Scene code is in `tools/render/scenes/`: `core.glsl` + one scene + `tail.glsl`. Start the `picture-render` server, open `http://127.0.0.1:8774/r.html`, call `job(...)` with a preset from `jobs.js`, then `await window.wait()`. The PNG lands in `out/`. Save it with `tools/render/pack.py`.
- Tested on 30 December 2026 with the electric cell only.
- Status: open

### L8 · pictures · no source for the Topic 4.1 CORE pictures
- Found: 30 December 2026. Their render code was not found.
- Do: reuse those image files as they are. Do not redraw an object that already has an approved picture.
- Status: open

### L9 · player · reduced motion differs between player versions
- Found: 30 December 2026. The player in Topic 4.1 Parts 3 and 4 INTENSIVE and Topic 4.3 Part 3 jumps to the end state of a movement when reduced motion is on, as CLAUDE.md section 3.4 asks. The player in `Reference_v2` does so only for the confetti and some styles.
- Do: until the technical owner decides which player is the reference, test each new package with reduced motion on.
- Status: open

### L10 · checks · "the narrator is visible" can be a false alarm
- Found: 30 December 2026. `tools/mock_lms.html` reported it for Topic 4.3 Part 1 CORE while its tab was in the background, where the browser delays fades. In the lesson itself the mascot was hidden in every hands-on moment.
- Do: keep the test tab visible. If the message appears, open that moment in the lesson and look before changing anything.
- Status: open

### L11 · pictures · labels that cover each other for less than a second
- Found: 30 December 2026, Class 8 Maths 4.5 Part 1. Length labels on moving cards overlapped between the moments looked at by eye.
- Do: run `tools/look_test.html`. Hide the labels of a card while it moves.
- Status: covered by `tools/look_test.html` and step 4 of the skill

### L12 · pictures · an object hidden exactly under its twin
- Found: 30 December 2026 by the second agent, 4.5 Part 1, screen 6. Two equal triangles lay on the same place, so the learner was asked to turn one that could not be seen. No tool noticed, and neither did the builder.
- Do: in every screenshot, count the objects and compare the number with the script. Keep equal objects apart until the moment they join.
- Status: open

### L13 · activities · "Drag one …" when only one of two can move
- Found: 30 December 2026 by the second agent, 4.5 Part 1, screen 4.
- Do: when the script says "one" of several equal objects, let the learner move any of them, or show clearly which one moves. Try the object that is not expected.
- Status: open

### L14 · script · the gold bar needs words when the script has only numbered steps
- Found: 30 December 2026 by the second agent, 4.5 Part 1. The builder had joined two steps into a new sentence.
- Do: show step 1 in the bar, then change it to step 2 when step 1 is done. See `ask()` in `quadrilaterals_t5/p01/intensive/lesson/assets/topic5.js`.
- Status: open

### L15 · pictures · three facts about the renderer
- Found: 30 December 2026. Rays stop after 40 units, so a camera further away gives an empty picture; use a nearer camera with a smaller `fov`. A picture taken from straight above has its shadows to the upper right; `tools/render/geoboard_pack.py` turns it over so that they fall to the lower right. Gold marks cannot be seen on a yellow object; use white with a dark edge.
- Reuse: `tools/render/scenes/geoboard.glsl` with the presets GEO, GEOHERO and GEOTABLE draws a geoboard, a title picture and a table with four stands.
- Status: open

### L16 · checks · reference codes that no longer exist
- Found: 30 December 2026. `new_topic.py` writes codes such as REF-S1 into `REFERENCE_PACK.md`. `check_topic.py` looks for them in a table of `CLAUDE.md` that guide 2.0 does not have, and reports 7 errors.
- Do: write the names of the sources without the codes. Whether the template or the check should change is for the technical owner.
- Status: open

### L17 · checks · hand testing can make the LMS test fail
- Found: 30 December 2026. `tools/mock_lms.html` stopped in its part without an LMS, because this browser still held the lesson at 100% from hand testing.
- Status: covered by `tools/mock_lms.html`, which now clears that lesson's saved progress first

### L18 · player · no progress lock in any package
- Decided by the project owner on 31 December 2026: learners move freely between the numbers in every package. The lock was taken out of 13 finished packages: Maths 1.1 P02, P04 and P06 (all three each), and Science 4.3 P01 and P02 (CORE and INTENSIVE).
- Do: never add `lock.js`, `E.LOCK=true` or `progress_lock`. Sources of those packages that are kept on another computer still have the lock; take it out there before building again. For packages older than guide 2.0, `tools/check_lesson.py` still asks for the lock.
- Know: the older Maths player shows **Finish topic** to anyone who reaches the end, and only the lock had prevented skipping there. The player of guide 2.0 allows it at 100% only.
- Status: open

### L19 · checks · a hidden browser pane makes the LMS test time out
- Found: 31 December 2026. With the pane hidden the page drew 2 pictures a second, and "the end of a scene did not play" appeared for good packages.
- Do: show the Browser pane before running `tools/mock_lms.html`, and run a few packages at a time.
- Status: open

### L20 · checks · the simple Python server drops requests
- Found: 31 December 2026, Class 8 Maths 4.3. With several test browsers open, `python -m http.server` refused some requests on Windows. The mascot showed as a broken picture, and sometimes `engine.js` was missing. The package was not at fault.
- Do: serve tests with `ThreadingHTTPServer` and `request_queue_size = 256`. Before you search a package for a "broken picture", load it alone and look at the file.
- Status: open

### L21 · pictures · a length label beside a diagonal looked like the length of a side
- Found: 31 December 2026, Class 8 Maths 4.3 Part 2, screen 6. The label 8.7 cm of the diagonal lay on the 5 cm side. `tools/look_test.html` passed, because no label covered another label.
- Do: put a length label on its own line. In every screenshot ask of each number: which line would a learner say this belongs to?
- Status: open

### L22 · time · the time estimate counted a Continue button as a full activity
- Found: 31 December 2026, Class 8 Maths 4.3. `tools/check_time.py` gives every custom moment 10 seconds, times 1.25 in INTENSIVE.
- Do: state `seconds` in the moment: 3 for a button, more than 10 for a task of several steps. A scene wrapper must pass `seconds` on. Never lower it for a real task to get under 10 minutes.
- Status: open

### L23 · activities · 0 used both for "nothing" and for the first object
- Found: 31 December 2026, Class 8 Maths 4.3 Part 1, screen 2. The first card had the shadow of a lifted card during the whole task.
- Do: use -1 or null for "nothing is held". Look at the objects that the learner does not touch.
- Status: open

### L24 · activities · an empty hint shows "Not quite" after a correct step
- Found: 31 December 2026, Class 8 Maths 4.5 CORE, screens 2 and 3. After a correct drag the gold bar said "Not quite. Have another look and try again.", because `api.hint('')` shows the general text of the player.
- Do: never call `api.hint('')`. To remove a message, use `quiet()` from `quadrilaterals_t5/src/core.js`: it empties `#hands .fb`. In a task of several steps read the gold bar after every correct step too.
- Reuse: the preset GEOSHELF in `tools/render/scenes/jobs.js` with `tools/render/shelf_pack.py` draws a shelf with five stands.
- Status: open

### L25 · activities · a helper that is missing is only noticed when its button is pressed
- Found: 31 December 2026, Class 9 Maths 2.6 Part 1. `quiet()` and `moveTo()` were called but not copied. `node --check` passed. The missing `quiet()` stopped the code of the Slip buttons, and for `moveTo()` the browser used its own `window.moveTo`, so labels went to the top left without any error.
- Do: when helpers are copied from another topic, list every function that is called but not defined, and read the console after each activity.
- Status: open

### L26 · pictures · graphs: the numbers of an axis under a line or a point
- Found: 31 December 2026, same package. The line y = 2x + 1 ran through the number -1, and the point (0, 1) covered the 1. `tools/look_test.html` does not look at numbers inside a drawing.
- Do: look at each axis number near the line. `grid()` in `linear_polynomials_t6/src/lib_graph.js` has `neg:1` for this.
- Reuse: that file draws grids, lines, points and dotted paths for all of topic 2.6. `tools/render/scenes/graphdesk.glsl` with the presets GRAPHDESK, GRAPHBOARD, GRAPHRULER and GRAPHHERO, packed by `tools/render/graph_pack.py`, draws the desk, the chalkboard, the ruler and the title picture.
- Status: open

### L27 · pictures · the gold bar covers the top of the picture and the right-hand column
- Found: 31 December 2026, same package. It hid the first card and the name "Pair B".
- Do: move the column down while a task is open, and keep names below y = 160 on the stage. A message of two lines makes the bar higher, so look at it with a message.
- Status: open

### L28 · code · a new style name may already be taken
- Found: 31 December 2026, MM_C9_Math_Ch02_T06_P01_CORE. The names `q1`, `an` and `pk` already had a meaning in the shared player: one line turned into a red block and an answer jumped out of its place.
- Do: before using a new class name, search for it in the lesson's `lesson.css` and `video.css`. Also measure card positions only about 2 seconds after the gold bar opens, because the right-hand column moves down.
- Reuse: the presets GRAPHCORK (cork board with pins) and GRAPHTWO (title picture with two points) in `tools/render/scenes/graphdesk.glsl`.
- Status: open

### L29 · checks · the open Browser pane can make screenshots too small to judge
- Found: 31 December 2026, MM_C9_Math_Ch02_T06_P01_INT. With the pane open and narrow, a 1280 × 720 page came back 348 pixels wide, and clicks would have been measured on that small picture.
- Do: close the pane (`close_pane`, "preview") to look at screens and to click; show it again for `tools/mock_lms.html`, which needs a page that is drawn at full speed. After showing it, wait until it runs smoothly before pressing Run.
- Also: "timed out: the end of a scene did not play" on the first run of CORE and INT was not a fault of the lesson. Measured: 1 to 2 frames a second while the app window was behind another window, and the player moves at most 0.1 s per frame. Keep the window in front, or in the test tab only replace `requestAnimationFrame` of the lesson frame by a 16 ms timer. Do not change the test or the player.
- Reuse: `linear_polynomials_t6/src/lib_p01.js` holds what CORE and INTENSIVE of Part 1 share. `tapGrid()`, `tapDraw()` and `way()` in `p01_int.js` give a grid to tap, with dotted steps across and up, by mouse, touch and keyboard.
- Status: open

### L30 · voice · the letter "a" may be read as the word "a"
- Found: 31 December 2026, MM_C9_Math_Ch02_T06_P02_ACC. The stand-in voice said "a is three" with the short sound of the article: 0.08 to 0.12 s, but 0.20 to 0.25 s for the letter. After "equals", "set" and "find" it was right.
- Do: for y = ax + b, look at the time from "a" to the next word in `sentence_starts.json`. Below 0.15 s it is the article. `python linear_polynomials_t6/src/voice_a.py <package> <clip> ...` records these clips again; the caption stays the same. With Kajal, listen to every such line.
- Status: open

### L31 · pictures · pinned cards, an open register and falling lines
- Found: 31 December 2026, same package. `seg()` and `graph()` in `lib_graph.js` work only for a > 0.
- Do: use `seg2()` and `graph2()` in `linear_polynomials_t6/src/lib_p02.js` for any a. A hint makes the gold bar higher (to about y = 155), so headings on the picture start below y = 170.
- Reuse: `pinned()`, `thread()`, `layRuler()` and `pick8()` (answers A to D) in the same file; the presets GRAPHPINS, GRAPHCARD, GRAPHBOOK and GRAPHCLUE in `tools/render/scenes/jobs.js`.
- Status: open

### L32 · checks · a style name used twice can push task boxes off the screen
- Found: 31 December 2026, MM_C9_Math_Ch02_T06_P02_CORE. The class `two8` already existed in `core.css` with a fixed place, so the two equation boxes of a drag task stood right of the stage. Scripted clicks still worked, and no tool saw it.
- Do: `tools/look_test.html` now opens every hands-on moment and fails when a button or card is off the stage or covered. Before naming a class, search the shared styles in `linear_polynomials_t6/src/*.css` for it.
- Also: `.ck6b` parts of one written point, such as "(", "4" and ",", stand close together on purpose. Give the look test `&labels=.len,.sd8,.xy9` for such a screen.
- Status: open

### L33 · pictures · pebbles on sand, two lines on one grid, a steep and a gentle line
- Found: 31 December 2026, MM_C9_Math_Ch02_T06_P02_CORE and _INT. A two-line caption reaches up to about y = 890, so the lowest point of a graph should stand above y = 875.
- Reuse: GRAPHSAND and GRAPHSHORE in `tools/render/scenes/jobs.js`; `peb(k)`, `sandw()`, `chalk8()`, `xyTable()`, `lastScene()` and the grids V2, VD and VB in `linear_polynomials_t6/src/lib_p02b.js`; `lib_tap.js` for a grid to tap.
- Status: open

### L34 · activities · an empty place lay over the card that was dropped on it
- Found: 1 January 2027, MM_C9_Math_Ch02_T06_P03_CORE. The places were added after the tray, so a dropped card looked faded and could not be picked up again with the mouse. Scripted clicks and the look test passed; only a real drag showed it.
- Do: add the places to the hands-on layer first and the cards after them. For every drag task, drop a card, look at it, and drag the same card again with the real mouse.
- Status: open

### L35 · voice · "a gets", "a times", "a tells": a capital A is not enough
- Found: 1 January 2027, same package. See L30. Before "is" a capital A gives the letter; before "gets", "times" and "tells" it stayed at 0.08 s.
- Do: `linear_polynomials_t6/src/voice_a.py` now sends the letter in quotation marks there (0.3 s). Add other verbs to its list when they appear.
- Status: open

### L36 · pictures · ramps, clay tiles, turning lines and tasks that put cards in order
- Found: 1 January 2027, MM_C9_Math_Ch02_T06_P03_ACC, _CORE and _INT. A two-line caption starts at about y = 815 and a one-line caption at about y = 860, so names below a graph end above y = 812. A feedback text used at the wrong box can be false ("half x" beside y = x): tie it to its box.
- Reuse: GRAPHRAMP, GRAPHSLOPE and GRAPHTILES in `tools/render/scenes/jobs.js`; in `linear_polynomials_t6/src/lib_p03.js`: `gridS()`, `gap9()`, `slider9()`, `slidePanel()`, `fill9()`, `order9()`, `meet9()`, `drawScene()`, `meetScene()`, `tileScene()`, `lastRamps()`; `lines.js` writes the narration file from the built lesson.
- Status: open

## History

`built`: problems the tools, you or the second agent found before hand-over. `reviewed`: problems a person found after it; this number should fall. Add a new row for each stage, and never edit an old one.

| Date | Package | Stage | Found by tools or Claude | Found by people | Note |
|---|---|---|---|---|---|
| 2026-12-31 | MM_C8_Math_Ch04_T05_P01_INT | built | 20 | 0 | 11 of the 20 were found only by the second agent. Not yet listened to or approved by a person |
| 2026-12-31 | MM_C8_Math_Ch01_T01_P02_ACC | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch01_T01_P02_CORE | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch01_T01_P02_INT | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch01_T01_P04_ACC | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch01_T01_P04_CORE | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch01_T01_P04_INT | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch1_T1_Square_Numbers_P06_ACC_Video | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch1_T1_Square_Numbers_P06_CORE_Video | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch1_T1_Square_Numbers_P06_INT_Video | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Sci_Ch04_T03_P01_CORE | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Sci_Ch04_T03_P02_CORE | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Sci_Ch04_T03_P01_INT | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Sci_Ch04_T03_P02_INT | reviewed | 0 | 1 | The project owner asked for the progress lock to be removed |
| 2026-12-31 | MM_C8_Math_Ch04_T03_P01_INT | built | 8 | 0 | Draft with the stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C8_Math_Ch04_T03_P02_INT | built | 6 | 0 | Draft with the stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C8_Math_Ch04_T05_P01_CORE | built | 8 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C9_Math_Ch02_T06_P01_ACC | built | 10 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C9_Math_Ch02_T06_P01_CORE | built | 5 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C9_Math_Ch02_T06_P01_INT | built | 2 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C9_Math_Ch02_T06_P02_ACC | built | 5 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C9_Math_Ch02_T06_P02_CORE | built | 4 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2026-12-31 | MM_C9_Math_Ch02_T06_P02_INT | built | 2 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2027-01-01 | MM_C9_Math_Ch02_T06_P03_ACC | built | 7 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2027-01-01 | MM_C9_Math_Ch02_T06_P03_CORE | built | 6 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
| 2027-01-01 | MM_C9_Math_Ch02_T06_P03_INT | built | 2 | 0 | Default stand-in voice. Kajal not recorded, no second agent, not yet listened to or approved by a person |
