## Reference Pack
**Change / topic:** Class 8 Mathematics, Chapter 1 (A Square and A Cube), 1.1 Square Numbers, Part 3 of 8: Patterns in Perfect Squares. Three packages: INT, CORE, ACC
**Type:** new lesson · Written against SCORM Development Guidelines v1.5

### R-SPEC
- SCORM 1.2 RTE: cmi.core.lesson_status, lesson_location, exit, session_time, cmi.suspend_data, cmi.launch_data
- SCORM 1.2 CAM / IMS CP 1.1.2: same manifest structure as P05; every shipped file declared

### R-LESSON
- C8_Mathematics_Ch1_T1_Square_Numbers_P05_INT_SCORM12.zip. Copied byte for byte: engine.js, boot.js, scorm12.js, mascot.js, kit.js, kitx.js, video.css, lesson.css, fonts, images (the unused tile.webp is left out)
- New: figs.js (figures and interactions, the same file in all three), topic1.js (one per package), topic1.css (P05 styles plus this part)

### R-DOC
- Sections 2.1a, 5, 6, 8, 9, 16, 17, 27, 28. E.LOCK = false (free seeking). No path chooser

### R-SRC
- Scripts: P03_INT, P03_CORE, P03_ACC (docx). NCERT Class 8, 1.1 Square Numbers, "Patterns and Properties of Perfect Squares", pages 4 to 5 as cited by the scripts (textbook itself not supplied, so not checked against it)
- Images: only those already in P05. No new pictures
- Voice: Edge en-IN-NeerjaExpressiveNeural, +12 % (same as P05; a P05 line re-recorded to the same length and timing)

### Baseline
| | INT | CORE | ACC |
|---|---|---|---|
| Hands-on moments / activities | 6 / 2 | 5 / 2 | 4 / 2 |
| Concepts in the index | 9 | 9 | 7 |
| Narration clips | 24 | 22 | 14 |
| Timeline (voice and gaps) | 3:27 | 3:35 | 2:25 |
| Estimated learner time (script's estimate) | 9:45 (9:49) | 8:18 (8:37) | 6:15 (6:34) |
| suspend_data after a full run | 341 | 329 | 288 |

Learner time is calculated (timeline + response allowances of 28.5 + feedback), not timed with learners.

### Wording added where the script lists none
- Feedback that "names the number" is written out for each number in the pattern of the script's example
- ACC Screen 06 task 1, any answer other than 6 or 9: "One zero at the end gives two in the square; two zeros give four." (the narration's words)
- ACC Screen 04, after one right tap: "Tap the next two numbers."
- Pressing Check with an empty box repeats the instruction
- Small captions on pictures: "26: not a square", "Last digits of squares", "Zeros in the square:", "3000² ends in"

### Evidence (Chromium, on the unzipped packages)
- Package check: 0 errors on all three (own validator to Section 7.4; the shared tools/ folder was not supplied)
- Real clicks, typing, drag and keyboard for the scripted right and wrong answers; hint timing; index both ways; resume; mock LMS (init, incomplete, completed, one finish); API returning false; bad suspend data; blocked storage: all pass
- Every clip loads, plays and matches its caption
- Not done: a run in a production LMS or SCORM Cloud, a touch device, Safari/Firefox, a timed run with learners
