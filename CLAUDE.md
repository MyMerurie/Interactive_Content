# MyMercurie SCORM Developer Guide

Everything a developer needs to turn an approved script into a SCORM package. It applies to every class, subject, chapter and topic.

**When sources disagree**

| Question | Follow |
|---|---|
| What the lesson says: wording, facts, answers, feedback | The approved script |
| Chapter and topic names, and their order | The NCERT textbook |
| How the lesson looks | The approved sample package, "The Locker Puzzle" (CORE) |
| How the lesson behaves, saves and reports | This guide |

If the script conflicts with NCERT or this guide, or something is missing, ask the content owner. Never invent content.

---

## 1. The rules that matter most

1. Build **three separate packages** for every topic part: CORE, ACCELERATE and INTENSIVE. No path chooser, branching or package switching inside a package. The platform decides who gets which package.
2. Each package takes **10 minutes or less** in total and works on its own. It never needs another package or part.
3. **No Practice Round**, question bank, practice checkpoint or concluding test. If an older script still has one, leave it out.
4. The completion percentage is **exact and private** to each learner (Section 6).
5. Use **only the approved mascot**, exactly as in the sample package (Section 5).
6. Use script text **word for word**.
7. Every activity must be clear to a first-time learner without guessing (Section 4).
8. SCORM **1.2 only**. Only `scorm12.js` talks to the LMS.
9. Reuse the shared engine and tools. Never copy and change them for one topic.
10. Never build the zip or the manifest by hand.

---

## 2. What to build

### Packages

| Package | Code | For | How it differs |
|---|---|---|---|
| CORE | `CORE` | Expected pace | Clear explanations, balanced pace, standard activities |
| ACCELERATE | `ACC` | Strong mastery | Deeper reasoning, unfamiliar contexts, less prompting. **HOTS activities appear only here** |
| INTENSIVE | `INT` | Needs more support | Smaller steps, worked examples, frequent checks, hints from the start |

- All three cover the same NCERT concepts and learning outcomes.
- A topic too long for 10 minutes is split into parts by the script team. A topic with *n* parts has 3 × *n* packages.
- Every part opens with the context it needs and ends with a short link to the next part. A learner may open any part first.
- Keep exact NCERT chapter and topic headings. Part titles are our own, so never show them as NCERT headings.
- A **Chapter Introduction** is a separate item titled "Chapter Introduction: [Chapter Title]". It comes before Topic 1 and is not Topic 1 or a part of it.
- Do not add a chapter recap, summary or revision section. A short recap of the package's own content is fine.
- Do not mention other parts of the MyMercurie platform in learner-facing text.

### Names and IDs

| Item | Pattern | Example |
|---|---|---|
| Package ID, also the manifest identifier | `MM_C<grade>_<subject>_Ch<nn>_T<nn>_P<nn>_<CORE/ACC/INT>` | `MM_C8_Math_Ch01_T01_P01_CORE` |
| Zip file | `C<grade>_<subject>_Ch<nn>_T<nn>_P<nn>_<Title>_<CORE/ACC/INT>_SCORM12.zip` | `C8_Math_Ch01_T01_P01_The_Locker_Puzzle_CORE_SCORM12.zip` |
| `TOPIC.code` | `c<grade>_ch<n>_t<n>_p<n>_<package>` | `c8_ch1_t1_p1_core` |
| Title screen | `<PACKAGE>-SCR00` | |
| Screen | `<PACKAGE>-SCR<nn>` | `…_CORE-SCR01` |
| Narration | `<PACKAGE>-VO-SCR<nn>-<A, B, C…>` | `…_CORE-VO-SCR01-A` |
| Activity | `<PACKAGE>-ACT-SCR<nn>` | `…_CORE-ACT-SCR04` |
| Asset | `<PACKAGE>-AST-<nnn>` | `…_CORE-AST-001` |

- Never reuse an ID for a different item. When revising, keep the IDs of anything unchanged.
- `TOPIC.code` must be different for every package. It keeps each package's saved progress separate.
- File names: lowercase ASCII, no spaces. Narration clips are `<sceneId>_<n>.mp3`.

### From script to lesson

| Script field | What you build |
|---|---|
| Header | Title screen and package details. The opening hook is the one-line text under the title |
| Note for the development team | A build instruction for that package only |
| SCREEN nn – title | One numbered micro-concept. The title is also its name in the index and chapters list |
| Learning objective | Not shown to the learner |
| Narration | One paragraph = one voice clip = one caption |
| "(The learner's turn opens here…)" | Stop the narration and open the hands-on moment. Continue after the correct response |
| On-screen content | All visible text, word for word |
| Visual placement and description | The picture or animation for that screen. `[INSERT IMAGE nn]` belongs to SCREEN nn |
| Interaction, Feedback, Hint | The activity, its correct answer and the exact messages |
| Completion | What finishes the screen |
| FINAL SCREEN | Two screens: the recap, then the end screen. The congratulations message comes from Section 6, not the script |

If a detailed script gives IDs, mascot directions, animation order or timings, use those. If it doesn't, use the defaults in this guide.

---

## 3. Screens and design

The stage is **1920 × 1080**, scaled to fit the window. Layouts must work on every supported screen size.

| Element | Rule |
|---|---|
| Colours | Forest `#084734`, forest 2 `#0d5c44`, night `#04281d`, gold `#ffbd00`, red `#ee1e4a`, ivory `#f6f6f1`, ink `#14231d`, muted `#5d6b64`, line `#e4e6de`, green `#1f9d55`, leaf `#e9f3e4`, blue `#2a6fdb` |
| Fonts | Inter for all text, Kalam 700 for handwritten accents. Bundled as WOFF2 |
| Logo | Approved MyMercurie logo, top-right on an ivory pill. It fades while a hands-on moment is open |
| Number index | Top-left, from x = 160. Numbers are 56 px wide |
| Captions | Bottom centre, at most 1080 px wide, with an on/off button |
| YOUR TURN bar | Gold bar at the top, to the right of the number index. Instructions, hints and feedback appear inside it |
| Activity panel | Covers the lesson: title, instructions, work area, **Rewatch**, **Check**, **Continue** |
| Title screen | Logo, class and chapter line, title, hook, **Start the lesson**, **Resume** when there is saved progress, time, hero picture, mascot |
| End screen, below 100% | Percentage, links to the unfinished numbers, key takeaways, **Watch again**, **Chapters**. No "complete" heading and no mascot |
| End screen, at 100% | The congratulations screen (Section 6) |
| Player controls | Seek bar, play/pause, back 10 s, chapters, captions, speed, music, mute, full screen |

**Lesson flow:** hook → a concrete case (predict, then try) → name the concept → apply it → clear a common mistake → worked example or application → recap and link to what comes next. Follow the script's own order where it differs.

**Visuals**
- Use polished 3D or cinematic visuals that explain the concept. No clip-art, filler or generic stock pictures.
- Diagrams must be accurate and easy to read. Clarity comes before effects.
- One idea per picture. Labels never overlap wires, captions, cards or controls.
- Use approved project images. If none fits, get a new one approved and record its source.
- A shared diagram must show the same facts in all three packages.
- Give every meaningful picture alt text. Never rely on colour alone.
- Animations must be a pure function of time, so seeking always shows the right frame.

**Narration**
- Use one approved Indian English voice, with the same settings, for every package and subject.
- Captions must match the recorded words exactly. Record the voice again after any text change.
- Say numbers and symbols in words: 35² is "thirty-five squared".
- Never play narration during a hands-on moment or activity, and never play two voices at once.
- Timing: first line starts at 1.4 s, 0.9 s between lines, 1.6 s at the end, or 1.0 s if an activity follows.

**Accessibility**
- Give every control an `aria-label`, and make captions an `aria-live` region.
- Keyboard: Space plays or pauses, left and right arrows move 5 s, `c` turns captions on or off.
- When reduced motion is on, show the end state of an animation at once.

**10-minute limit:** count narration, reading, activities, feedback and transitions. Time each package again after every change. Never speed up the voice or cut instructions to fit; raise it with the content owner.

---

## 4. Hands-on moments and activities

A **hands-on moment** pauses the video for one action. An **activity** opens a full panel. Both must teach the concept, not act as a practice test.

**Every instruction tells the learner**
1. what the task is
2. what to tap, drag, type or move, and in what order
3. the rule to use, for example what belongs in each box
4. what to look for, and when they are done

**Behaviour**
- Keep instructions visible while the learner works. For multi-step tasks, number the steps.
- Show a short demonstration, or guide the first try, when the action is new.
- A wrong answer never ends the turn. Say what went wrong and what to do next. Never show only "Wrong" or "Try again".
- Handle correct, wrong, partly correct and unfinished answers separately, using the script's text.
- Every hands-on moment needs its own `miss` text. Otherwise the engine shows a generic message.
- After a correct answer, show the feedback, then continue automatically. Offer **Rewatch** in every activity panel.
- When a learner returns to a screen, keep their finished work. Unfinished tasks open again.
- Every drag task must also work by keyboard: Tab to a card, Space to pick up, arrows or Tab to a target, Space to drop.

| | CORE | ACCELERATE | INTENSIVE |
|---|---|---|---|
| Hint appears | After the 2nd wrong try, or 7 s | After the 2nd wrong try, or 12 s | From the start |
| Reminder if the learner stops | 7 s | 12 s | 7 s |

Ready-made tools: `K.sort`, `K.pick`, `K.order`, `K.label`, `K.choice`, `K.numeric`, `A.reflect`, and hands-on types `tap`, `drag`, `scrub` and `custom`. Do not use `A.checkpoint`; it opens the old Practice Round.

---

## 5. Mascot

Use the mascot exactly as in the sample package. Copy `assets/mascot.js` and the five `g_*.webp` images unchanged.

- Show **only the face and purple pointed hat** inside the round green-and-gold badge. The hat rises above the circle.
- Never show the image files without the badge. Uncropped, they also contain shoulders and a hand.
- Never redesign or replace the mascot, use the boy character instead, or give the mascot a name or backstory.

| Image | Use |
|---|---|
| `g_rest` | Not speaking |
| `g_half`, `g_open` | Mouth movement, following the loudness of the voice |
| `g_blink` | Quick blink every 2 to 5 s. It contains only the eyes and is laid over the face |
| `g_joy` | Happy face for about 1.7 s after a success sound, never while speaking |

| Where | Rule |
|---|---|
| Title screen | Shown, not speaking. 330 px wide, 40 px from the right, 30 px from the bottom |
| During narration, including the recap | Shown lower-right. 320 px wide, 26 px from the right, 8 px from the bottom (104 px while controls show) |
| If it would cover content | Move it lower-left, 30 px from the edge |
| Congratulations screen at 100% | Shown, larger than usual (Section 6) |
| Hands-on moments, activities and the end screen below 100% | Hidden |

It must never cover content, labels, captions or controls. For each screen, record whether it is shown, its states, position, entry and exit, and the lines it speaks.

---

## 6. Number index and completion percentage

### Number index (1, 2, 3 … n)
- Number every main screen and the recap. Do not number the title and end screens.
- Build the numbers from the scene list (`concept` titles). Never type them by hand.
- Clicking a number opens that micro-concept at once. Stop the current voice, sound or activity first, and keep finished work.
- Current number: forest fill with a gold ring. Completed: leaf fill with a tick. Show the title on hover and focus.
- Use real buttons inside `<nav aria-label="Concepts">`, with labels such as "Concept 3 of 8: Count the toggles, completed". Touch area at least 44 px.

### Exact percentage

`percentage = completed micro-concepts × 100 ÷ n, rounded down`

```js
function percent(){
  var list = E.concepts(), done = 0;
  list.forEach(function(c){ if (E.S.seen[c.id]) done++; });
  return list.length ? Math.floor(done * 100 / list.length) : 0;
}
```

- A micro-concept is completed only when **all of it has been played** and **all its tasks are finished**.
- Clicking a number adds nothing, including the last one. Skipping with the seek bar or chapters list adds nothing.
- Never calculate it from the current time, `maxT`, the highest number opened or `S.complete`.
- It never goes down when a learner goes back, repeats or resumes.

| With 8 micro-concepts, the learner… | Shows |
|---|---|
| clicked 8 only | 0% |
| completed only 8 | 12% |
| completed 1 to 7 and opened 8 | 87% |
| completed all 8, in any order | 100% |

### Finish topic
- **At 100%:** calls `SCORM.complete()` and sends `mm:topic-complete`.
- **Below 100%:** not available. Show the percentage and links to the unfinished numbers. The status stays `incomplete`.

### Congratulations screen at 100%
The mascot congratulates the learner. The message depends on the package:

| Package | Message (shown and spoken, word for word) |
|---|---|
| CORE | "Well done! You explored every idea in this lesson and put it to work. Keep that curiosity going!" |
| ACCELERATE | "Brilliant thinking! You took on every challenge in this lesson and reasoned your way through. What will you work out next?" |
| INTENSIVE | "You did it! You worked through this lesson step by step and finished every part. Be proud of your effort!" |

- Show it as soon as the percentage reaches 100%, whichever micro-concept was finished last. Never show it below 100%.
- Show the mascot badge, larger than usual, beside the message. It speaks the message with its normal mouth movement, then changes to `g_joy`. Use the face-and-hat badge only.
- Also show "100%", the key takeaways, the next part or topic, and the **Finish topic**, **Watch again** and **Chapters** buttons.
- Each package contains only its own message. Never show the package name or compare learners, for example "You finished the Intensive lesson".
- Record the message in the approved voice and show it as a caption. Play it once. If the learner opens the finished lesson again, show the screen without replaying the voice.
- Play the success sound and confetti when this screen first opens, never on the end screen below 100%. Skip the confetti when reduced motion is on.
- This screen does not mark the lesson completed. The learner still presses **Finish topic**.

### Private to each learner
- Show the percentage only inside that learner's own lesson. No learner can see anyone else's.
- Never put it in the package files, a URL, a log, a SCORM score or a message to the platform.
- Calculate it from the learner's saved `seen` marks. Do not save the percentage itself.
- The platform must give every learner a separate record. Without an LMS, progress is saved in the browser, so people sharing a browser share progress. Use that mode only for development and demos.

> **Fix these in the sample package before reusing its engine.** Tested on 29 December 2026:
> 1. No percentage is shown. Add it.
> 2. `markSeen()` in `engine.js` ticks a number after only its last few seconds are played. Require the whole micro-concept to be played, and keep that record when the learner resumes.
> 3. **Finish topic** in `boot.js` marks the lesson completed at any percentage. Allow it only at 100%.
> 4. The end screen says "Part complete" and plays confetti at any percentage, and has no mascot. Replace it with the two end screens in Section 3.

---

## 7. SCORM 1.2

### Package
```
imsmanifest.xml      at the root of the zip
index.html           the only launch page
assets/              css, js, audio (mp3), fonts (woff2), img (webp or png)
```
- One package = one SCO. `adlcp:scormtype="sco"`, `schemaversion` `1.2`, `masteryscore` `0`.
- List every shipped file in the manifest, including `index.html`. Escape `&` and `<` in titles.
- Use relative paths only, with matching upper and lower case. No CDN or internet files.
- Do not ship development files. Aim for 5 MB or less.

### Script order in `index.html`
`TOPIC` code → `scorm12.js` → `audio/narration.js` → `engine.js` → `mascot.js` → drawing files, if any → `kit.js` → `kitx.js` → `topic<N>.js` → `boot.js`

### What is sent to the LMS

| When | Calls |
|---|---|
| Launch | `LMSInitialize`, set `lesson_status` to `incomplete` if it is new, commit, then read `suspend_data` |
| During the lesson | Save `suspend_data` and `lesson_location` through `E.save()`, then commit |
| Finish topic at 100% | `lesson_status = completed`, `exit = ""`, commit |
| Page closes | `session_time` (`HHHH:MM:SS`), commit, `LMSFinish` once |

- `cmi.core.lesson_status` is the only official completion record. `completed` never goes back to `incomplete`.
- Do not write a score, `passed` or `failed`.
- `cmi.interactions` types must be valid in SCORM 1.2, for example `choice`, `matching`, `sequencing`, `numeric` or `performance`. Never use `other`.
- Never use SCORM 2004 names such as `API_1484_11` or `cmi.completion_status`.

### Saved progress (`suspend_data`)
- Holds `tier, t, maxT, done, hands, data, seen, complete` and older keys. Add keys if needed, but never rename or remove them.
- Keep it under **4,000 characters**. The bridge cuts longer data, which breaks resume. Measure the largest case.
- The lesson must still open if saved data is missing or damaged.
- Show **Resume** when the learner has passed 5 seconds and is below 100%. It restores the position, finished tasks, answers and ticks.
- Keep `E.LOCK=false`, so learners can move freely between numbers.

### Message to the platform
Only at **Finish topic**, sent with `postMessage` and as a window event: `{type: "mm:topic-complete", id: TOPIC.code, tier: "I", "C" or "A"}`. Never add learner details or the percentage. Use the platform's exact address as the target once it is known, not `*`.

### Code and safety
- Use plain ES5 JavaScript: `var` and normal functions. No framework or bundler.
- Check whether LMS calls succeed in new code, and log a warning if they fail. The lesson must keep running.
- Never put learner text, URL values or LMS values into `innerHTML`. Use `textContent`.
- Never log or send learner names, answers or reflection text.
- The lesson must also run without an LMS.

---

## 8. Build steps

### What you need besides this guide
- [ ] Approved script for each package
- [ ] Approved sample package, "The Locker Puzzle" (CORE)
- [ ] The `poc/` folder, with the shared `tools/` and the reference lesson source `electricity/`
- [ ] Approved project images and logo
- [ ] NCERT textbook pages for the topic
- [ ] Python 3, Node and `pip install mutagen edge-tts`
- [ ] Access to the approved voice

### Once, before the first package
`new_topic.py` copies the shared files from `electricity/`, which has the older mascot and no number index. Bring the sample package's shared files into the reference lesson, make the four fixes in Section 6, and get the technical owner's approval. Keep the lesson's own files (`topic1.js`, `topic1.css`) out of the shared set.

### For each package
Run commands from the `poc/` folder.

1. **Set up:** `python tools/new_topic.py --dir <folder> --class <n> --subject <Name> --chapter <n> --topic <n> --title "<title>"`. Use one folder per package.
2. **Name it:** put the package's own ID, title and zip name in `topic.json`, and its own `TOPIC.code` in the lesson.
3. **Fix the pathway:** set the tier in the lesson (`I`, `C` or `A`), so no path chooser appears.
4. **Write the lesson** in `topic<N>.js` and add its pictures.
5. **Voice and build:** `python tools/make_voice.py --topic <folder> --provider <polly or edge>`
6. **Build again when needed:** `python tools/build_zip.py --topic <folder>`. This also runs the package validator. The build stops if `TODO-TOPIC` text or a missing voice clip remains.
7. **Check shared files:** `python tools/check_core.py --topic <folder>`
8. **Test** with Section 9, then hand over.

Changes to shared files, completion rules, saved data, the manifest or platform messages need approval from the technical owner, and every existing package must be rebuilt and tested again.

---

## 9. Test before hand-over

Test each of the three packages separately.

**Content**
- [ ] Text, narration and feedback match the script, and captions match the voice
- [ ] NCERT names and order are exact
- [ ] Total time is 10 minutes or less
- [ ] No Practice Round, path chooser or reliance on another package
- [ ] HOTS activities appear only in ACCELERATE

**Activities**
- [ ] A first-time learner can do every activity without help
- [ ] Correct, wrong, partly correct and unfinished answers all give useful feedback
- [ ] Every activity works by mouse, touch and keyboard

**Completion**
- [ ] Clicking the last number first shows 0%
- [ ] Playing only the end of a micro-concept does not tick it
- [ ] 100% appears only when everything is done, in any order
- [ ] The congratulations screen appears only at 100%, with the right message for the package, whichever number was finished last
- [ ] **Finish topic** is not available below 100%, and the status stays `incomplete`; at 100% it becomes `completed`
- [ ] Resume brings back the same place, ticks and percentage
- [ ] Two learners never see each other's progress, and the three packages keep separate progress

**Mascot and design**
- [ ] Mascot matches the sample, moves with the voice, and is hidden during tasks and on the end screen below 100%
- [ ] Nothing overlaps on any supported screen size

**Technical**
- [ ] Validator shows no errors, and `check_core.py` is clean
- [ ] LMS calls run in the order shown in Section 7
- [ ] Works with an LMS, without one, and with damaged saved data
- [ ] No console errors, and no `undefined` or `NaN` on screen
- [ ] Largest `suspend_data` is under 4,000 characters

**Hand over with:** the zip, validator result, test notes, timing, image sources, mascot notes for each screen, and the NCERT edition and pages used.

---

## 10. Still to be confirmed

| Question | Who decides |
|---|---|
| Exact platform address for messages from the lesson | Platform team |
| Final production voice: Amazon Polly "Kajal" or the Edge stand-in (`en-IN-NeerjaExpressiveNeural`), both at +12% speed | Project owner |
| Which LMS or player will run the packages, and its upload limit | Platform team |
| Supported browsers and devices | Product and QA |
| Who approves changes to shared code | Engineering lead |
| How the Chapter Introduction is packaged, named and timed | Content owner |
