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

## History

`built`: problems the tools, you or the second agent found before hand-over. `reviewed`: problems a person found after it; this number should fall. Add a new row for each stage, and never edit an old one.

| Date | Package | Stage | Found by tools or Claude | Found by people | Note |
|---|---|---|---|---|---|
