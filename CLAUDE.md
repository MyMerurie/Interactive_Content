# MyMercurie SCORM Developer Guide

Everything a developer needs to turn an approved script into a SCORM package. It applies to every class, subject, chapter and topic.

**When sources disagree**

| Question | Follow |
|---|---|
| What the lesson says: wording, facts, answers, feedback | The approved script |
| Chapter and topic names, and their order | The NCERT textbook |
| How the lesson looks, sounds and moves | Section 3, and the four approved packages of Class 8 Science, Topic 4.1, CORE (Parts 1 to 4) |
| How the lesson behaves, saves and reports | This guide |

**The approved packages** are in `Class_8/Science/Ch_04_Electricity_Magnetic_and_Heating_Effect/Topic_1/Core/`. Open them before you start, and keep one open beside your work. In this guide, "the approved packages" always means these four.

Copy their **look, pictures, animation and wording style**. Do not copy their player files: they were built before the percentage and the two end screens. Take the player from the newer reference lesson (Section 8).

If the script conflicts with NCERT or this guide, or something is missing, ask the content owner. Never invent content.

---

## 1. The rules that matter most

1. Build **three separate packages** for every topic part: CORE, ACCELERATE and INTENSIVE. No path chooser, branching or package switching inside a package. The platform decides who gets which package.
2. Each package takes **10 minutes or less** in total and works on its own. It never needs another package or part.
3. **No Practice Round**, question bank, practice checkpoint or concluding test. If an older script still has one, leave it out.
4. The completion percentage is **exact and private** to each learner (Section 6).
5. Use **only the approved mascot**, exactly as in the approved packages (Section 5).
6. Use script text **word for word**.
7. Every activity must be clear to a first-time learner without guessing (Section 4).
8. SCORM **1.2 only**. Only `scorm12.js` talks to the LMS.
9. Reuse the shared engine and tools. Never copy and change them for one topic.
10. Never build the zip or the manifest by hand.
11. The voice is **Amazon Polly "Kajal"**, and every word is pronounced correctly. A person listens to every clip before hand-over (Section 3.2).
12. Pictures and animation follow the approved packages (Sections 3.3 and 3.4). A pretty picture that shows the wrong fact is rejected.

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
| `TOPIC.code` | `c<grade>_<subject>_ch<n>_t<n>_p<n>_<package>` | `c8_sci_ch4_t1_p1_core` |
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
| Narration | Voice clips of one or two sentences each. One clip = one caption (Section 3.2) |
| "(The learner's turn…)" | Stop the narration and open the hands-on moment. Continue after the correct response |
| On-screen content | All visible text, word for word |
| Visual placement and description | The picture or animation for that screen, with every state and movement it names (Sections 3.3 and 3.4). `[INSERT IMAGE nn]` belongs to SCREEN nn |
| Interaction, Feedback, Hint | The activity, its correct answer and the exact messages |
| Completion | What finishes the screen |
| FINAL SCREEN | Two screens: the recap, then the end screen. The congratulations message comes from Section 6, not the script |

If a detailed script gives IDs, mascot directions, animation order or timings, use those. If it doesn't, use the defaults in this guide.

---

## 3. Screens, voice, pictures and animation

This section describes how the four approved Topic 4.1 CORE packages are made. Numbers marked *measured* were taken from those packages. Match them.

### 3.1 Screens and design language

The stage is **1920 × 1080**, scaled to fit the window. Layouts must work on every supported screen size.

**The look in one line:** a warm study desk with green, gold, cream and wood, polished 3D objects, white or ivory cards with a gold edge, and one clear idea at a time.

| Element | Rule |
|---|---|
| Colours | Forest `#084734`, forest 2 `#0d5c44`, night `#04281d`, gold `#ffbd00`, red `#ee1e4a`, ivory `#f6f6f1`, ink `#14231d`, muted `#5d6b64`, line `#e4e6de`, green `#1f9d55`, leaf `#e9f3e4`, blue `#2a6fdb` |
| What colours mean | Gold: look here, or selected. Forest: names, headings and main buttons. Green: correct or ON. Red: a small heading or a wrong answer, always with words. Blue: magnetic field |
| Fonts | Inter for all text, Kalam 700 for handwritten accents. Bundled as WOFF2 |
| Text sizes (*measured*) | Lesson title 104 px, or 88 px if long. Question 42 px. Panel heading 33 px. Card title 31 px. Caption 31 px. Labels 23 to 30 px. Steps 22.5 to 24 px. Weight 700 to 800. Sentences are never under 20 px; only small tags and step numbers are smaller |
| Cards and panels | White or ivory, corners 14 to 26 px, 8 to 12 px gold left edge, soft brown shadow such as `0 14px 40px rgba(40,20,0,.2)` |
| Labels | Rounded pills. A thin forest line runs from the pill to a gold dot on the object |
| Logo | Approved MyMercurie logo, top-right on an ivory pill. It fades while a hands-on moment is open |
| Number index | Top-left, from x = 160. Numbers are 56 px wide. The title of the current screen stands beside them |
| Captions | Bottom centre, at most 1080 px wide, white on dark green, with an on/off button |
| YOUR TURN bar | Gold bar at the top, to the right of the number index. Instructions, hints and feedback appear inside it. It turns green when the learner succeeds |
| Activity panel | Covers the lesson: title, instructions, work area, **Rewatch**, **Check**, **Continue** |
| Title screen | Logo, class and chapter line, title, NCERT heading, **Start the lesson**, **Resume** when there is saved progress, time, mascot. The first screen's picture, enlarged, fills the right and fades into ivory on the left |
| End screen, below 100% | Percentage, links to the unfinished numbers, key takeaways, **Watch again**, **Chapters**. No "complete" heading and no mascot |
| End screen, at 100% | The congratulations screen (Section 6) |
| Player controls | Seek bar, play/pause, back 10 s, chapters, captions, speed, music, mute, full screen |

**Two standard layouts**

| Layout | Use it for | Positions |
|---|---|---|
| Full picture | The opening, a story, a definition, the recap | Picture fills the stage. Cards top-right from y = 112. Mascot lower-right |
| Workbench | Anything the learner builds, tests or records | Picture on the left, about x = 0 to 1270. Column on the right: x = 1290, 590 px wide, from y = 112, with a heading, numbered steps, then the tray or table. Mascot lower-left |

When the YOUR TURN bar opens over a workbench, the picture slides down 78 px in 0.3 s to make room, and slides back afterwards. Make the background taller than the stage, or make sure no gap shows at the top.

**Lesson flow:** hook → a concrete case (predict, then try) → name the concept → apply it → clear a common mistake → worked example or application → recap and link to what comes next. Follow the script's own order where it differs.

**Rhythm of one screen (approved pattern):** the voice explains → a short demonstration → the learner acts → the voice says what it means → a button lets the learner decide when to go on. The button is **Start exploring** with **Replay** on the first screen, **Continue** on the others and **Finish** on the recap. Use the script's own button text if it gives one.

### 3.2 Voice and pronunciation

**One voice for every package and subject: Amazon Polly "Kajal".** Setup is in [KAJAL_VOICE_GUIDE.md](KAJAL_VOICE_GUIDE.md).

| Setting | Value |
|---|---|
| Voice and engine | `Kajal`, `neural`. Not `generative`: it supports phonemes only partly and speech marks not at all |
| Language and region | `en-IN`, `ap-south-1` (Mumbai) |
| Speed and loudness | −19% and +5 dB, set in `tools/voice.json`. One value of each for the whole course. Never change them for one package |
| Pace to match (*measured*) | 149 to 162 words a minute in the CORE packages, pauses inside lines included |
| Pitch, whispering, emphasis tags | Not used. The neural voice does not support them |
| Edge stand-in voice (`edge_calm`) | Drafts only. Never hand over a package recorded with it |

These values match the pace and loudness of the packages as they were approved. They were first recorded with a different voice, the Edge stand-in, and were recorded again with Kajal on 30 December 2026.

**How the lines are cut**
- Split each script paragraph into clips of **one or two sentences that carry one idea**. Keep every word and the order.
- One clip = one caption. Approved CORE clips average 11 to 15 words and never pass 25.
- Start a new clip wherever the picture must change or the learner must act.
- Timing: first line starts at 1.4 s, 0.9 s between lines, 1.0 to 1.2 s at the end of a screen. Leave about 0.4 s of silence after the last word, so no sound is cut. The tool adds it.
- Never play narration during a hands-on moment or activity, and never play two voices at once.

**How words are written and said**

| In the script | Caption | Voice |
|---|---|---|
| Year: "in 1820", "the 1700s" | As written | "eighteen twenty", "seventeen hundreds". The tool does this |
| Large number that looks like a year: 1225 | In words | "one thousand two hundred and twenty-five", never "twelve twenty-five" |
| Other numbers, units, symbols: 35², 5 V, 50% | In words | "thirty-five squared", "five volts", "fifty per cent" |
| Letters: LED | As written | Letter by letter: "L E D" |
| ON, OFF | As written | "on", "off", not letter by letter |
| Names of people and hard words | As written | From the pronunciation list |

**The pronunciation list** is `tools/pronunciation.json`. Every word in it is said the same way in every package. The caption never changes.

| Word | Say it like this |
|---|---|
| coil, coils | koyl, in one smooth syllable. It was wrong in an earlier package and had to be recorded again |
| Oersted | UR-sted |
| Volta, Voltaic | VOL-tuh, vol-TAY-ik |
| Galvani, Galvanic | gal-VAH-nee, gal-VAN-ik |
| Luigi, Alessandro | loo-EE-jee, al-es-SAN-droh |
| electrolyte, electrode | i-LEK-truh-lyt, i-LEK-trohd |
| nichrome | NY-krohm |
| LED | el-ee-DEE |

**Words to listen for.** They are common in this chapter and are not in the list. Add one only if Kajal gets it wrong.

| Word | Say it like this | Word | Say it like this |
|---|---|---|---|
| electromagnet | i-lek-troh-MAG-nit | cadmium | KAD-mee-um |
| deflect, deflection | di-FLEKT, di-FLEK-shun | lithium-ion | LITH-ee-um EYE-on |
| conductor | kun-DUK-ter | cobalt | KOH-bawlt |
| magnetism | MAG-nuh-tiz-um | nickel | NIK-ul |
| polarity | poh-LARR-i-tee | incandescent | in-kan-DESS-unt |
| terminal | TUR-mi-nul | filament | FIL-uh-ment |
| migratory | MY-gruh-tuh-ree | immersion | i-MUR-shun |
| Denmark | DEN-mark | appliance | uh-PLY-uns |
| Christian | KRIS-chun | inverter | in-VUR-ter |
| rechargeable | ree-CHAR-juh-bul | e-waste | EE-wayst |

Two words change their sound with their meaning. Check them in every line: **record** (the learner *ri-KORDS* what they see; a *REK-ord* is a noun) and **close** (someone *klohz-iz* the switch; *klohss* means near).

**Before recording a new package**
1. List every name, scientific word, unit and abbreviation in the script.
2. For each one not covered above, look up the Indian English pronunciation in a dictionary. For a person's name, ask the subject reviewer if sources differ.
3. If Kajal says it wrongly, add a row to `tools/pronunciation.json`. Use only symbols from the [Amazon Polly table for English (Indian)](https://docs.aws.amazon.com/polly/latest/dg/ph-table-english-in.html). List plurals and possessives as separate rows.
4. Add the word to the table above in the same commit.

**Never** respell a word in the narration to make it sound right. The caption would show the wrong spelling.

**Listening check, for every package:** one person listens to every clip at normal speed with captions on. Check each listed word, each name, each number, the stress, the pauses at commas, and that no last sound is cut. Correct the list and record again. Captions must match the voice exactly.

### 3.3 Pictures

**Style**
- Polished 3D renders with real materials: varnished wood, brushed metal, glossy plastic, cardboard. No clip-art, flat icons, photographs, filler or generic stock pictures.
- Warm light from the upper left, soft shadows to the lower right. Every picture in a package uses the same light.
- People are friendly 3D characters with simple faces and correct period or work clothing. They are never the mascot.
- Diagrams must be accurate and easy to read. Clarity comes before effects.
- One idea per picture. Leave empty space where cards, captions and the mascot will go.

**The same object always looks the same**

| Object | Look |
|---|---|
| Electric cell | Red body, gold band and metal cap at +, white + and − signs, black holder |
| Bar magnet and needle | North red, south blue. The red tip of the needle is its north pole |
| Magnetic compass | Steel rim, cream dial with degrees and directions, red N |
| Connecting wire | Blue, with visible thickness. Yellow when the script says so, as in the coil wound on a nail |
| Coil | Every turn is visible. It sits on an orange paper cylinder or on the nail |
| Iron nail, paper clips, pins | Grey steel. Gold drawing pins on the switch |
| Study desk, seen at an angle | Brown wood, green mat with a gold edge, books in green, blue, red and gold |
| Work surface, seen from above | Cream mat with a gold frame on brown wood |
| Current | Yellow dots with a brown edge, moving from + to − outside the cell |
| Magnetic field | Clear blue region with a dashed blue edge |

**How a scene is put together:** build it from separate parts, never as one flat picture.
1. **Background:** the empty desk, mat, shelf or yard. No text and no part that has to move.
2. **Cut-outs:** each object is its own transparent picture, taken from the same camera and light, so it can move, glow or be dragged.
3. **Live drawing (SVG):** wires that join, current dots, field, arrows, dashed outlines.
4. **Live text:** labels, names, values and captions. Never draw words into a picture, except marks that belong to the object, such as + and − or the letters on a compass.

If an object overlaps another, split it into a back and a front part. For example, the nail heads lie above the wire, and the wire lies above the compass.

**Files (*measured*)**

| Kind | Size in pixels | Format |
|---|---|---|
| Full background | 1920 × 1080, or 1920 × 1180 if it slides | WebP, about 15 to 100 KB |
| Object cut-out | About twice the size shown. For example, a compass shown at 420 is 840 × 840 | WebP with transparency, about 3 to 55 KB |
| Step picture | 1344 × 640 | WebP, about 20 to 40 KB |
| Frame strip | All frames in one tall picture, with equal heights | WebP |
| Whole package | 2.3 to 3.7 MB with the voice | zip |

**Accuracy**
- Compare each picture with the NCERT figure and the script's visual description before animating it. Check + and −, N and S, the direction of the current, the way the needle turns, how the wires join, and the number of parts.
- Show every state the script names, such as open and closed, or ON and OFF, and only those.
- If a picture shows "more" or "less" and not real values, say so on the screen: "Picture shows less or more, not exact numbers".
- The three packages of a part share the same pictures, so they show the same facts.

**Record:** use approved project images. If none fits, make a new one and get it approved. List each picture in `ASSET_INVENTORY.md` with its ID, file, screen, what it shows, labels, source, approval and alt text. Every meaningful picture has alt text. Never rely on colour alone.

### 3.4 Animation

There are no video files in a package. Each "video" is pictures, live drawing and voice, moved by code. This keeps it sharp, small and correct when the learner seeks.

**Rules**
- A picture is a **pure function of time**. `update(t, L, c)` sets every position, opacity and angle from `t`. Never add a little on each frame, and never use a CSS animation or a timer to teach something.
- **Tie each movement to a spoken word**, not to a number of seconds. `word(L, id, line, 'closes')` returns the moment the word is said. It uses the word times in `narration.js`, so everything still fits after the voice is recorded again.
- A label or object appears 0.1 to 0.2 s before its word and is fully visible within 0.4 to 0.6 s.
- One thing moves at a time. While the voice explains an object, that object glows and the others stay still.
- Movement must be physically right. A switch closes first, then the current flows, then the needle turns.

**Approved movements (*measured*)**

| Movement | How it is done |
|---|---|
| Camera | Slow push in over the whole screen, scale 1 to 1.03 or 1.045. No fast zoom, shake or spin |
| Labels | One after another, 0.35 s apart, each drawn in 0.9 s: line first, then the pill |
| Fade in or out | `tw(t, a, b)` over 0.4 to 0.7 s |
| Glow on the object being named | Gold `#ffbd00` shadow of 10 to 24 px that pulses gently |
| Compass needle | Swings, passes the end a little and settles in about 1.5 s: `1 − e^(−3.4d) × cos(6.2d)`. 45° turn in Topic 4.1 Part 1 |
| Switch | Closes in 0.2 to 0.45 s. ON or OFF is also written on a pill |
| Wires | Drawn along their path with a mask, in about 1 s |
| Current | Dots 64 to 70 px apart, moving at 105 px a second. They fade out when the current stops |
| Turning object in a 3D view | A strip of 5 to 24 rendered frames, chosen from `t`, with soft edges laid over the background |
| Two states of one scene | Two renders from the same camera, OFF and ON, cross-faded |
| How to do it, in steps | 3 or 4 step pictures that cross-fade. The last one stays |
| Demonstration before a drag | A pale copy of the object moves to its place in 1.5 s, waits, and returns |
| Recap | Objects light up one by one as they are named |

- When the video waits for the learner, movements they cause use real time through `glide()`, so the scene still reacts.
- After a correct answer the picture shows the result, for example the needle turning or the field disappearing.
- When reduced motion is on, show the end state of an animation at once.

**Check each screen:** play it once, then drag the seek bar backwards and forwards. The picture at any moment must be the same as when played.

### 3.5 Accessibility and time

- Give every control an `aria-label`, and make captions an `aria-live` region.
- Keyboard: Space plays or pauses, left and right arrows move 5 s, `c` turns captions on or off.
- **10-minute limit:** count narration, reading, activities, feedback and transitions. Time each package again after every change. Never speed up the voice or cut instructions to fit; raise it with the content owner.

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
- After a correct answer, show the feedback, then continue the narration automatically. The button at the end of the screen waits for the learner (Section 3.1). Offer **Rewatch** in every activity panel.
- When a learner returns to a screen, keep their finished work. Unfinished tasks open again.
- A drag must also work by tapping: choose the card, then tap its place.
- Test with a real mouse and a real touch screen, not only with code. A clear picture layer above a button blocks real clicks, and a scripted test does not notice. Give drawing layers `pointer-events: none`.
- Every drag task must also work by keyboard: Tab to a card, Space to pick up, arrows or Tab to a target, Space to drop.

| | CORE | ACCELERATE | INTENSIVE |
|---|---|---|---|
| Hint appears | After the 2nd wrong try, or 7 s | After the 2nd wrong try, or 12 s | From the start |
| Reminder if the learner stops | 7 s | 12 s | 7 s |

Ready-made tools: `K.sort`, `K.pick`, `K.order`, `K.label`, `K.choice`, `K.numeric`, `A.reflect`, and hands-on types `tap`, `drag`, `scrub` and `custom`. Do not use `A.checkpoint`; it opens the old Practice Round.

---

## 5. Mascot

Use the mascot exactly as in the approved packages. Copy `assets/mascot.js` and the five `g_*.webp` images unchanged.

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

> **Which player does this?** The shared player of Class 8 Science, Topic 4.1, Part 2, INTENSIVE and of the Topic 4.3 packages already follows this section. The four approved CORE packages and "The Locker Puzzle" have older players: no percentage, "Part complete" at any percentage, and **Finish topic** open to everyone. Never start from those player files.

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
`TOPIC` code → `scorm12.js` → `audio/narration.js` → `engine.js` → `mascot.js` → drawing files, if any → `kit.js` → `kitx.js` → `draw.js`, if the package has one → `topic<N>.js` → `boot.js`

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
- [ ] The four approved packages (see the top of this guide)
- [ ] This repository, with the shared `tools/`, and the reference lesson folder `Reference_v2/` beside it
- [ ] Approved project images and logo
- [ ] NCERT textbook pages for the topic
- [ ] Python 3, Node and `pip install mutagen edge-tts`
- [ ] The AWS CLI, signed in, for the voice Kajal ([setup](KAJAL_VOICE_GUIDE.md))

### Once, before the first package
1. Get `Reference_v2/` from the technical owner. It holds the player of Topic 4.1, Part 2, INTENSIVE, and it is not in this repository.
   Or run `python tools/setup_reference.py`, which rebuilds it from that finished package and compares every shared file.
2. Set up Kajal, run `python tools/make_voice.py --sample`, and listen.

### For each package
Run commands from the folder that holds `tools/`.

1. **Study:** read the script and the NCERT pages, then watch the approved package closest to it. For each screen, write one line each for the picture, its states, the movements and the learner's action.
2. **Set up:** `python tools/new_topic.py --dir <folder> --class <n> --subject <Name> --chapter <n> --topic <n> --title "<title>" --part <n> --parts <n> --part-title "<part title>" --reference Reference_v2`. It makes one folder for each of the three packages. The title is the exact NCERT heading.
3. **Name it:** put the package's own ID, title and zip name in `topic.json`, and its own `TOPIC.code` in the lesson. `new_topic.py` still writes the older names: set `guidelines_version` to `2.0`, and `build_zip.py` then lists each name that must change and the right one.
   With `--reference Reference_v2`, it now writes the names, version, tier and congratulations message of this guide by itself.
4. **Fix the pathway:** set the tier in the lesson (`I`, `C` or `A`), so no path chooser appears.
5. **Cut the narration** into lines, and check every hard word against the pronunciation list (Section 3.2).
6. **Record the voice first:** `python tools/make_voice.py --topic <folder> --provider polly --no-build`. Then do the listening check. The animation follows the word times, so record before animating.
7. **Make the pictures:** background, cut-outs, states (Section 3.3). Check them against NCERT, and fill in `ASSET_INVENTORY.md`.
8. **Build the screens** in `topic<N>.js`, with each movement tied to its word (Section 3.4). Then add the hands-on moments and feedback.
9. **Build the zip:** `python tools/build_zip.py --topic <folder>`. This also runs the package validator. The build stops if `TODO-TOPIC` text or a missing voice clip remains.
10. **Check shared files:** `python tools/check_core.py --topic <folder>`
11. **Compare:** play it side by side with the approved package. Colours, objects, text sizes, pace and movement must look like one course.
12. **Test** with Section 9, then hand over.

Changes to shared files, completion rules, saved data, the manifest or platform messages need approval from the technical owner, and every existing package must be rebuilt and tested again.

---

## 9. Test before hand-over

Test each of the three packages separately.

**Content**
- [ ] Text, narration and feedback match the script, and captions match the voice
- [ ] The voice is Kajal, at the course speed, in every clip
- [ ] A person has listened to every clip. Names, science words, years and abbreviations are pronounced as in Section 3.2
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
- [ ] Every picture matches NCERT and the script: signs, poles, directions, number of parts
- [ ] Objects look the same as in the approved packages (Section 3.3)
- [ ] Each movement happens on its word, and seeking back and forth shows the right picture

**Technical**
- [ ] Validator shows no errors, and `check_core.py` is clean
- [ ] LMS calls run in the order shown in Section 7
- [ ] Works with an LMS, without one, and with damaged saved data
- [ ] No console errors, and no `undefined` or `NaN` on screen
- [ ] Largest `suspend_data` is under 4,000 characters

**Hand over with:** the zip, validator result, test notes, timing, image sources, mascot notes for each screen, any words added to the pronunciation list, who did the listening check, and the NCERT edition and pages used.

---

## 9A. Learn from every package

This applies to every session and every person that builds, fixes or reviews a package, with or without the `make-scorm` skill.

1. **Before you start,** run `python tools/learn.py start` and apply every open lesson.
2. **To build a package,** follow the skill `.claude/skills/make-scorm/SKILL.md`.
3. **After a package, a review or any correction,** do step 7 of that skill: fix the cause, then update every file the next package will use.
4. **Only add; never remove.** Rules, lessons, checks, pronunciations, tools and picture sources stay. A wrong line may be replaced only when a person approves it, and its old text is kept in `ARCHIVE.md`.
5. **Before you finish,** `python tools/learn.py check` must be clean. Then commit, so that other sessions and computers have it.

---

## 10. Still to be confirmed

| Question | Who decides |
|---|---|
| Exact platform address for messages from the lesson | Platform team |
| Approval of Kajal's speed, loudness and pronunciation, after listening to the packages | Project owner |
| Which LMS or player will run the packages, and its upload limit | Platform team |
| Supported browsers and devices | Product and QA |
| Who approves changes to shared code | Engineering lead |
| How the Chapter Introduction is packaged, named and timed | Content owner |
