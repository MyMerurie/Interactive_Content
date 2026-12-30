---
name: make-scorm
description: Build MyMercurie SCORM packages (CORE, ACCELERATE, INTENSIVE) from approved scripts and NCERT pages, check them, and record what was learned so the next package is more accurate. Use whenever someone asks to build, rebuild or fix a lesson package from a script, or gives review or listening notes on a package.
---

Inputs: $ARGUMENTS (approved script files and NCERT pages)

- `CLAUDE.md` holds the rules. This file holds the order of work. `LESSONS.md`, beside this file, holds what earlier packages taught.
- Never invent content. When something is missing or two sources conflict, stop and ask.
- Accuracy comes before speed. Never report a check you did not run, and never call a package finished while a check fails.
- A run is finished only when step 7 (Learn) is done.
- If you were given only review or listening notes, go to step 7.

Run all commands from the folder that holds `tools/`. `<pkg>` is one package folder, for example `heating/p01/core`.

## 1. Start

1. `python tools/learn.py start`. Apply every open lesson it prints. If it says ASK, ask for those review notes now and record them as in step 7. If it says OWED, do step 7 for that package first.
2. `python tools/setup_reference.py`. It makes `Reference_v2/` when it is missing, and checks it.
3. Read `CLAUDE.md` in full. Watch the approved package closest to this topic.
4. Read every script and every NCERT page. CORE, ACCELERATE and INTENSIVE each need their own approved script. Build only the packages that have one.
5. List every gap and conflict: script against NCERT, script against `CLAUDE.md`, and one script against another. Ask about all of them in one message, and wait for the answers.

## 2. Plan on paper, before any code

Create the folders:

`python tools/new_topic.py --dir <name> --class <n> --subject <Name> --chapter <n> --topic <n> --title "<exact NCERT heading>" --part <n> --parts <n> --part-title "<part title>" --paths <those with a script> --reference Reference_v2 --ncert-textbook "<title>" --ncert-edition "<edition>" --ncert-chapter "<exact chapter title>" --ncert-pages "<pages>"`

For each package, save the script unchanged: `python tools/check_script.py --topic <pkg> --script "<file>"`. It reports errors until the lesson is written.

Then write `<pkg>/PLAN.md` with one block per script screen:

| Line | What to write |
|---|---|
| Fact | Each fact the screen states, with the NCERT page or figure that supports it. "Not in NCERT" is a gap: ask |
| Picture | Objects, their states, signs, poles, directions and number of parts, taken from the NCERT figure |
| Movement | Each movement, and the exact spoken word it is tied to |
| Action | What the learner does; the exact correct, wrong, partly correct and unfinished responses; which text answers each |
| Layout | Full picture or workbench; where cards, labels and the mascot go, so nothing overlaps |

Check the plan against the script once more, line by line. A mistake is cheapest to fix here.

## 3. Build one package completely, then the others

Build CORE first (or the first one you have) and take it through step 5. Apply what you learned to the other packages of the part, and reuse the same pictures so that all of them show the same facts.

1. **Narration.** Cut it into clips of one or two sentences, 25 words at most, without changing a word. Check each name, science word, unit and abbreviation against `tools/pronunciation.json`.
2. **Voice.** `python tools/make_voice.py --topic <pkg> --provider polly --no-build`. Record before animating, because movements follow the word times.
3. **Pictures.** Reuse an existing object first. For a new one, write a scene in `tools/render/scenes/`, start the `picture-render` server, render, and look at the result at full size beside the NCERT figure. Correct it until every sign, pole, direction and count is right. Save it with `python tools/render/pack.py`. List it in `ASSET_INVENTORY.md`.
4. **Screens.** Write `lesson/assets/topic<N>.js` from the plan. Start from the helpers already in the file. Copy text from the script; do not retype it.
5. **Activities.** Each needs its own text for every wrong answer the script lists, and must work by mouse, touch and keyboard.

## 4. Check with the tools

Repeat until all are clean. Explain each remaining WARNING in your report; do not skip any.

1. `python tools/check_script.py --topic <pkg>`: narration and titles match the script word for word. Look up each "not found" text on the screen itself.
2. `python tools/build_zip.py --topic <pkg>`: rules, script, time, voice, manifest and validator.
3. `python tools/check_core.py --topic <pkg>`: the shared player is unchanged.
4. Start the `scorm-test` server and open `http://localhost:8770/tools/mock_lms.html?lesson=<pkg>/lesson`. Press **Run all tests** and keep the tab visible. Every line must say PASS.
5. For a whole topic: `python tools/check_topic.py --topic <name>`.
6. Open `http://localhost:8770/tools/look_test.html?lesson=<pkg>/lesson` and press **Run**. It finds labels that cover each other and pictures that differ after seeking back.
7. After any change to an activity, run 2, 4 and 6 again.

Never weaken a check, add an exception or edit a shared file to get a pass. If a check is wrong, prove it and ask.

## 5. Check with your own eyes

The tools cannot see. In the browser, for every screen:

1. Take a screenshot at the start, at each word a movement is tied to, and at the end. Compare it with the plan and the NCERT figure: signs, poles, directions, counts, labels, spelling.
2. Drag the seek bar back to an earlier moment. The picture must be the same as when it was played.
3. Do every activity with real mouse clicks, then with the keyboard only. Try each wrong answer the script lists and read the feedback.
4. Look for anything covered, cut off or overlapping, at full size and in a small window.
5. Put it beside the approved package: colours, objects, text sizes and pace must look like one course.

## 6. A second opinion

Start one fresh agent that has not seen your work. Give it only the script, the NCERT pages, `CLAUDE.md`, the built package and `PLAN.md`. Ask it to find mistakes, not to approve: wrong facts, words that differ from the script, pictures that contradict NCERT, unclear instructions, and items that fail Section 9 of `CLAUDE.md`. Check each finding yourself, fix the real ones, and repeat steps 4 and 5 for whatever changed.

Then report what passed, what failed, what you could not check, and what a person must still do: listen to every clip, confirm the facts, and approve the pictures.

## 7. Learn (required)

Do this after every package, after every review, and after every correction the user makes, however small.

**Collect** each problem: a failed check, a fault you saw, a finding of the second agent, a correction by a person. A mistake a person found matters most, because every check missed it.

**Fix the cause**, in the strongest form that fits:

1. A check in `tools/` that fails if the mistake comes back. Show that it catches the mistake and passes the corrected package.
2. A tool or template fix, so the mistake cannot be made.
3. A shared asset: a pronunciation entry, or a picture object in `tools/render/`.
4. A step in this file.
5. Only when none of these fits, a lesson to remember.

**Write it down** in `LESSONS.md`: one lesson per cause, and one History row for each package and stage.

**Update every file the next package will use**: this skill, `LESSONS.md`, `tools/` and its README, the templates, the pronunciation list with its table in `CLAUDE.md`, the picture code, and the `check-package` skill.

**Only add; never remove.**
- Add a correction below the old line, or add a line that says when the old one applies. Do not delete or shorten rules, lessons, checks, words, tools or pictures.
- If an old line is wrong and must be replaced, show the user the old and the new text and wait for a yes. Then make the change and run `python tools/learn.py archive --why "<reason>" --approved-by "<name>"`, which keeps the old text.
- Ask before any change to a rule in `CLAUDE.md`, `tools/voice.json`, the shared player, saved data, the manifest or platform messages, even when it only adds. New pronunciation rows need no question.
- A new line must be true, tested and specific. A wrong lesson makes the next package worse, so do not write guesses.

**Prove it:** `python tools/learn.py check` must be clean. It fails if anything was removed or a package was not recorded, and `new_topic.py` refuses to start another package until it is.

**Finish:** tell the user in a few lines what the next package will do better, and ask them to commit. Until it is committed, other computers and new worktrees do not have it.
