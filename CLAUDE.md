# SCORM Development Guidelines — MyMercurie Interactive Video Lessons

| | |
|---|---|
| **Status** | Version 1.7 — learners cannot skip ahead with the seek bar or the chapters list, but can go back to anything they have watched (9.7, 27.11). 1.6: the concept index shows progress only and cannot be clicked (27.13), and every package opens with an animated introduction of 20 seconds at most (27.16). 1.5 added Section 28: how to build packages from short scripts (field mapping, ID derivation, frames, logo and mascot, interaction timing by package, concept index, timing and re-timing). 1.4 added mandatory NCERT naming and a 10-minute maximum per independent package. 1.3 added the concept index, 1 to n. |
| **Written** | 2026-12-22 (v1.4); updated 2026-12-26 (v1.5) and 2026-12-28 (v1.6, v1.7) |
| **Applies to** | **Every** SCORM lesson, tool and integration produced for MyMercurie, now and in future: every class, subject, chapter and topic, and any platform-side code that launches or tracks them |
| **Based on** | Direct inspection of the files named in this document (paths are relative to `poc/` unless stated) |
| **Reference implementation** | `electricity/` (Class 10 Science Ch 11 Topic 1), package `C10_Science_Ch11_T1_Electric_Current_and_Circuit_SCORM12.zip` (84 files, 2.7 MB). It is the **worked example** that every rule is illustrated with. It is not the scope of the rules |
| **Compulsory references** | Every change must attach a **Reference Pack** (Section 1.6). A change without one is not reviewed |

> **Read this first — what this document is and is not.**
> This workspace contains **one SCORM implementation: the lesson-side (client) SCORM 1.2 bridge and the package builder** for the Class 10 Science Ch 11 Topic 1 lesson. It does **not** contain a SCORM upload service, a package extractor, a database, a tracking/reporting API, or an LMS. The sibling repositories `MyMercurie/` (Java backend, React frontend, Python AI) and `Athleet/` were searched for any SCORM code and none was found. Every section that would normally describe those layers says so plainly and marks the open points **TBC**. Nothing in this document describes functionality that was not found.


## Change log for version 1.7

Requested by the project owner on 2026-12-28. Changes are marked **[AMENDED v1.7]**.

| Where | Change |
|---|---|
| 9.7, 27.11 | The progress lock is on in every release (`E.LOCK=true`). The seek bar, the arrow keys and the chapters list cannot go past the furthest point watched. Going back is always allowed. This replaces the POC default of free movement |
| 15.2, 17.2, 18 (rule 22), 20, 25.1, 27.13 | Wording and tests brought in line with the lock |

---

## Change log for version 1.6

Requested by the project owner on 2026-12-28. Changes are marked **[AMENDED v1.6]** or **[ADDED v1.6]**.

| Where | Change |
|---|---|
| 27.13 | The numbers show completion progress only. A learner cannot click, tap or select them to move through the lesson. This replaces the version 1.3 rule that a number opens its concept |
| 27.16 (new) | Every package opens with an animated introduction: the topic name, then the learning objectives. 20 seconds at most |
| 27.3, 27.8, 28.1, 28.2, 28.3, 28.6 | The introduction added to the screen pattern, script fields, IDs, frames and numbering |
| 9.2, 11.3, 17.2, 17.6, 18 (rule 29), 20, 23 (TD-21), 25.1, 26.5, 27.2, 27.11 | Wording brought in line with the two changes above |

---

## Change log for version 1.5

All additions are marked **[ADDED v1.5]** and amendments **[AMENDED v1.5]**. Nothing from version 1.4 was removed, except the rules that put a practice question-bank round in new packages.

| Where | Change |
|---|---|
| Section 28 (new) | How to build a package from a short script: 28.1 script fields, 28.2 ID derivation, 28.3 screen frames, 28.4 logo and mascot, 28.5 interaction timing and support by package, 28.6 concept index, 28.7 timing and re-timing, 28.8 narration written with digits |
| 27.2 Narrator row | Amendment note: new packages use the approved mascot as a face-and-head badge (28.4) |
| 27.8 End screen | Amendment note: when a topic is split into parts, "next topic" shows the next part |
| 27.10 Mascot | Amendment note: pointer to 28.4 |
| Table of contents | Section 28 added |
| 7.1, 7.4, 17.1, 24, 26.2, 26.4 | Tool descriptions updated on 2026-12-28 to match the tools, which now enforce the version 1.5 rules. No rule changed |


---

## Quick start: a new topic from this document and a reference package

1. Give the author or assistant **this document**, the **reference topic as a source folder** (`electricity/`), the shared `tools/`, the new topic's **script and curriculum**, and the **project images**. The package zip alone is not enough (Section 26.1).
2. Scaffold: `python tools/new_topic.py --dir <folder> --class <n> --subject <Name> --chapter <n> --topic <n> --title "<exact NCERT heading>"`. This creates three packages: `<folder>/p01/core`, `accelerate` and `intensive`.
3. Write the lesson to the **design and methodology in Section 27**, then voice and build each package: `python tools/make_voice.py --topic <package folder> --provider edge`.
4. Check: `python tools/check_topic.py --topic <folder>` for all packages together, then the browser test `tools/mock_lms.html` for each package (Section 17).
5. Fill the **Reference Pack** (Section 1.6) and the PR checklist (Section 20).

What you get: the **same engine, look, voice approach, SCORM bridge and package standard, in three independent packages**, with the new topic's own content. What you still do by hand: the content, the picture choices and the review (Section 26.7).

---

## Labels used in this document

| Label | Meaning |
|---|---|
| **[EXISTING]** | Verified in the code or package as it stands today |
| **[MANDATORY]** | Rule every contributor must follow. Deviating needs written approval (Section 21) |
| **[RECOMMENDED]** | Strong default. Deviate only with a stated reason in the pull request |
| **[OPTIONAL]** | Allowed, not required |
| **[PROPOSED]** | A future improvement. **Not implemented.** Never describe it as existing |
| **[TBC]** | To Be Confirmed. Could not be verified from this workspace |
| **[DEBT]** | A known weakness in the existing implementation (catalogued in Section 23) |

---

## Table of contents

1. [Purpose and scope](#1-purpose-and-scope)
2. [Project SCORM overview](#2-project-scorm-overview)
3. [Existing SCORM architecture](#3-existing-scorm-architecture)
4. [Supported SCORM versions](#4-supported-scorm-versions)
5. [Package structure standards](#5-package-structure-standards)
6. [Manifest standards](#6-manifest-standards)
7. [Package processing and validation](#7-package-processing-and-validation)
8. [Runtime communication standards](#8-runtime-communication-standards)
9. [Progress and completion rules](#9-progress-and-completion-rules)
10. [Assessment and scoring standards](#10-assessment-and-scoring-standards)
11. [Frontend development standards](#11-frontend-development-standards)
12. [Backend development standards](#12-backend-development-standards)
13. [Database and data integrity standards](#13-database-and-data-integrity-standards)
14. [Security requirements](#14-security-requirements)
15. [Error handling and logging](#15-error-handling-and-logging)
16. [Coding and naming conventions](#16-coding-and-naming-conventions)
17. [Testing and QA standards](#17-testing-and-qa-standards)
18. [NON-NEGOTIABLE SCORM DEVELOPMENT RULES](#18-non-negotiable-scorm-development-rules)
19. [Developer workflow](#19-developer-workflow)
20. [Pull request checklist](#20-pull-request-checklist)
21. [Architectural change management](#21-architectural-change-management)
22. [Troubleshooting guide](#22-troubleshooting-guide)
23. [Existing technical debt and improvement areas](#23-existing-technical-debt-and-improvement-areas)
24. [Enforcement: making the standards actionable](#24-enforcement-making-the-standards-actionable)
25. [Glossary, references and the TBC register](#25-glossary-references-and-the-tbc-register)
26. [New-topic recipe: from this document and a reference package to a new SCORM package](#26-new-topic-recipe-from-this-document-and-a-reference-package-to-a-new-scorm-package)
27. [Design and methodology specification](#27-design-and-methodology-specification)
28. [Short scripts and the three-package build](#28-short-scripts-and-the-three-package-build-added-v15) **[ADDED v1.5]**

---

## 1. Purpose and scope

### 1.1 Purpose
Give every current and future developer one place that says how SCORM functionality is built, packaged, tested, reviewed and maintained here, so nobody invents a second way of doing the same thing.

### 1.2 In scope
- The lesson source under `electricity/lesson/` and its SCORM bridge `electricity/lesson/assets/scorm12.js`.
- The shared build tooling under `tools/` (`new_topic.py`, `build_zip.py`, `make_voice.py`, `extract_lines.js`, `scorm_validate.py`, `check_core.py`, `check_lesson.py`, `check_time.py`, `check_topic.py`, `mock_lms.html`, `core.json`, `voice.json`, `timing.json`; details in `tools/README.md`) and each package's `topic.json`.
- The package format (`imsmanifest.xml`, zip layout) and the lesson ↔ host messages (`mm:*`).
- Every future lesson that reuses this engine (for example Topic 2 of Chapter 11).

### 1.3 Out of scope here (not found in this workspace)
Upload service, extraction service, LMS/player, tracking database, reporting. Where these matter, the document states what the **package** requires of them, labelled **[PROPOSED]** or **[TBC]**.

### 1.3a This is a general standard **[MANDATORY]**
- The rules apply to every future lesson, whatever its class, subject, chapter or topic, and to any new SCORM-related code, including platform-side code.
- Topic-specific values in this document (for example `ch11_t1`, `CH11-T01-PC`, the 9/5, 7/7 and 11/7 counts, the `why`/`torch`/`flow` scene ids, file names containing `Electric_Current`) are **examples** taken from the reference implementation. They show the *pattern*. Each new topic follows the pattern with its own values and records its own baseline (Section 17.1).
- A new topic **reuses** the engine, bridge, kit and build tooling. It does not copy and fork them. If the shared code must change to serve the new topic, that is a shared-code change (Section 21), not a topic-local edit.
- If a new topic needs something these rules do not cover, the rule is added here first (Section 21), then used.

### 1.4 Who must read what

| Role | Must read |
|---|---|
| Lesson author / content developer | 2, 5, 6, 9, 10, 16, 17, 20 |
| Runtime / engine developer | 3, 4, 8, 9, 11, 14, 15, 17, 18 |
| Platform / backend developer integrating the package | 3, 7, 8, 12, 13, 14, 25 |
| Reviewer | 18, 20, 21, 23 |

### 1.5 Reference types **[MANDATORY]**
Every SCORM-related piece of work rests on references. There are four kinds, and each has a fixed place in the register (Section 25.2):

| Type | Code | What it is | Examples |
|---|---|---|---|
| Normative specification | **R-SPEC** | The published standard the work must conform to | ADL SCORM 1.2 RTE and CAM; IMS Content Packaging 1.1.2 |
| Project reference lesson | **R-LESSON** | A built, approved lesson the new work copies its design, voice, structure and engine from | `electricity/` (Ch 11 T1). The earlier Class 9 Ch 3 lesson is TBC (Section 2.4) |
| Project standard | **R-DOC** | A section of this document, or an approved architecture decision (ADR) | Sections 8, 9, 16; `docs/adr/…` |
| Source material | **R-SRC** | The content the lesson teaches and the assets it uses | The curriculum text/PDF and script for the topic, the project image library, the narration script |

### 1.6 The Reference Pack — compulsory attachment **[MANDATORY]**
**Every** pull request, new lesson, new package and new architecture proposal attaches a Reference Pack. It is the first thing a reviewer reads. A change with a missing or incomplete pack is returned without review.

Template (copy into the pull request description or `references/<topic>.md`):

```markdown
## Reference Pack
**Change / topic:**  <e.g. Class 10 Science Ch 11 Topic 2: Potential Difference>
**Type:**  new lesson | engine change | bridge change | build/tooling change | manifest change | host integration

### R-SPEC — specifications relied on (name + section/element)
- SCORM 1.2 RTE: <elements used, e.g. cmi.core.lesson_status, cmi.suspend_data>
- SCORM 1.2 CAM / IMS CP 1.1.2: <manifest elements touched>

### R-LESSON — reference lesson(s) followed
- <path or package of the approved lesson this follows, and WHAT is copied: engine / voice / layout / activity types>
- Deviations from it and why: <none | list>

### R-DOC — project standards applied
- This document, sections: <e.g. 8, 9.4, 13.2, 16.2>
- ADR(s): <none | docs/adr/NNNN>

### R-SRC — source material used
- Curriculum: <book, section, pages> · Script: <file> · Images: <library path, files used>
- Anything NOT from the approved library: <none | list and approval>

### Evidence attached
- [ ] Validator output (7.4)       - [ ] Mock-LMS call log (17.4)
- [ ] Path crawl result (17.1)      - [ ] suspend_data worst-case size
- [ ] Compatibility run (17.5)      - [ ] Rebuilt-package list (existing packages re-checked)
```

Rules for the pack:
1. **Every claim is traceable.** A rule applied, a data-model element used, or a design copied must name its reference. "As usual" is not a reference.
2. **References must be reachable.** A reference that is a file in the repository is committed or linked by exact path; a reference outside the repository (a specification, a source PDF) is named with title, edition and section and stored or linked where the team can open it. A reference nobody can open counts as missing.
3. **A new lesson names its reference lesson.** A new topic is built from an approved reference lesson, and the pack lists what was reused and where it deviates. Starting from scratch is an architecture change (Section 21).
4. **Normative references win.** Where this document, a reference lesson and a specification disagree, the specification wins, then this document, then the reference lesson. A reference lesson is never a licence to repeat a known defect (Section 23).
5. **References are versioned.** The pack states the version of this document it was written against (see the header). When this document changes, an open change is re-checked against the new version.

---

## 2. Project SCORM overview

### 2.1 What is delivered **[EXISTING]**
One **SCORM 1.2** package per lesson topic. It contains a **single SCO** (one launchable page, `index.html`) that plays an interactive video lesson: a timeline of scenes with narration, captions, "hands-on" pauses and activities. Three learning paths (called *tiers* in code) exist: `I` Intensive (Seedling), `C` Core (Sapling), `A` Accelerate (Canopy).

### 2.1a Required target delivery model: three independent packages **[MANDATORY TARGET]**

The current reference implementation described in 2.1 is a single topic package with three internal tiers. The required target for newly authored topic content is different:

- Produce **three separate, independently launchable SCORM packages for every topic**: CORE, ACCELERATE and INTENSIVE.
- Each package contains the complete topic learning experience for its pathway. Do not combine the three experiences into one package with an internal pathway chooser, branching or conditional pathway screens.
- Each package must have its own opening, concept sequence, activities, narration, completion state and package-specific assets/metadata.
- The three packages cover the same prescribed topic and essential curriculum outcomes, with differentiated explanations, scaffolding, pacing, examples and challenge.
- **Package assignment and launch selection belong to the MyMercurie backend/platform team.** The lesson author and SCORM package must not decide which learner receives which package, implement learner classification, or implement package-switching logic.
- The backend may select and launch the appropriate package. This document does not claim that this backend functionality already exists; its implementation and integration remain the technology team's responsibility.

Because this target differs from the existing single-package/three-tier reference architecture, implementation changes to the shared engine, package builder or launch integration must follow the architecture-change process in Section 21. Do not silently describe the target architecture as already implemented.

### 2.2 What the SCO reports to an LMS **[EXISTING]**

| Item | Reported? | Where |
|---|---|---|
| Launch / incomplete status | Yes | `SCORM.init()` in `scorm12.js` |
| Completed status | Yes, only when the learner presses **Finish topic** | `SCORM.complete()`, called from `boot.js` |
| Resume data (path, position, finished moments, answers) | Yes | `SCORM.save()` → `cmi.suspend_data` |
| Session time | Yes, on unload | `SCORM.finish()` |
| Interaction record for the practice checkpoint | Yes (one record, when opened) | `SCORM.interaction()` in `kit.js` |
| Score, pass/fail | **No** (`SCORM.score()` exists but nothing calls it) | [DEBT] TD-10 |

### 2.3 What was searched **[EXISTING]**

| Location | Result |
|---|---|
| `poc/electricity/**` | The complete lesson, bridge, tools, narration script, built zip |
| `MyMercurie/` (backend `MyMercurieBackend`, `MyMercurieFrontend`, `MyMercurieAI`, `.github/workflows`, `tests/`) | Text search for "scorm": only an unrelated SVG badge file. No SCORM code, tables or endpoints |
| `Athleet/` | No SCORM content |
| `poc/` itself | **Not a git repository** (`git rev-parse` fails); no CI, no `package.json`, no automated tests |

### 2.4 Files named in earlier project notes but not found
`reference_ch3/` (the Class 9 Ch 3 reference lesson) and `electricity/PLAN_T1.md` are referred to in earlier project notes but **do not exist in the workspace at the time of writing**. This document therefore makes **no** claim about the reference lesson's code. **[TBC]**

---

## 3. Existing SCORM architecture

### 3.1 Layers and responsibilities **[EXISTING]**

```
 ┌──────────────────────────── LMS / player (external — TBC) ────────────────────────────┐
 │  provides window.API (SCORM 1.2 RTE) · hosts the package in a frame/window            │
 │  may listen for postMessage "mm:topic-complete" / "mm:practice-checkpoint"            │
 └───────────────▲──────────────────────────────────────────────▲────────────────────────┘
                 │ LMSInitialize/GetValue/SetValue/Commit/Finish │ postMessage (outgoing only)
 ┌───────────────┴──────────────┐                                │
 │ assets/scorm12.js  (SCORM)   │  the ONLY file that talks to the LMS API
 └───────────────▲──────────────┘                                │
                 │ SCORM.init/load/save/launchTier/interaction/complete/finish
 ┌───────────────┴───────────────────────────────────────────────┴────────────────────────┐
 │ assets/boot.js   shell: title, path choice, resume, "Finish topic", host messages      │
 │ assets/engine.js timeline engine E: state S, playback, hands-on, persistence (E.save)  │
 │ assets/kit.js, kitx.js  activity templates (K.*) · assets/topic1.js  the lesson content │
 │ assets/figs.js, circuit.js, art.js, mascot.js   visuals · assets/audio/*  narration     │
 └────────────────────────────────────────────────────────────────────────────────────────┘
 Build time (not shipped logic): tools/new_topic.py · build_zip.py · make_voice.py · extract_lines.js · scorm_validate.py · check_*.py · mock_lms.html
```

| Layer | Owns | Must not |
|---|---|---|
| **LMS / host** (TBC) | The `API` object, the learner record, attempts, reporting | Be assumed to exist; the SCO must work without it |
| **`scorm12.js`** | Finding the API, every `LMS*` call, localStorage fallback, time formatting | Contain lesson or UI logic |
| **`boot.js`** | When to call `init`, `load`, `complete`; resume UI; host messages | Call `window.API` directly |
| **`engine.js`** | Lesson state `E.S`, what is saved and when (`E.save`) | Call `window.API` directly; decide LMS statuses |
| **`kit.js` / `topic1.js`** | Activities and content; may call `SCORM.interaction` | Read or write `cmi.*` directly |
| **`tools/build_zip.py`** (+ each topic's `topic.json`) | Manifest generation, zip layout, gates, validation | Be bypassed by hand-edited manifests |

### 3.2 Workflow traced end to end **[EXISTING]**

| # | Step | Where | Notes |
|---|---|---|---|
| 1 | Author edits lesson source | `electricity/lesson/` | `contact.html` is a dev-only figure sheet |
| 2 | Narration lines extracted from the lesson file | `tools/extract_lines.js` → `narration/narration_script.json` | Keeps voice and captions identical |
| 3 | Clips generated, durations measured | `tools/make_voice.py` → `assets/audio/*.mp3`, `assets/audio/narration.js` | Edge TTS stand-in today; Amazon Polly "Kajal" when AWS credentials exist |
| 4 | Package built | `tools/build_zip.py --topic <dir>` | Writes `imsmanifest.xml` from `topic.json` + all lesson files; blocks on placeholders and missing narration; checks the lesson rules and the 10-minute limit; runs `scorm_validate.py`; a failed build leaves the last good zip in place |
| 5 | **Upload / extraction / registration** | **Outside this workspace** | Done by hand by the project owner in an external SCORM player/uploader. **[TBC]** which LMS or viewer the platform will use in production |
| 6 | Launch | LMS opens `index.html` | `index.html` sets `window.TOPIC={code:…}`, loads `scorm12.js` first, then the engine |
| 7 | Runtime init | `boot.js` → `SCORM.init()` | Finds `window.API`, `LMSInitialize`, sets `incomplete` if blank |
| 8 | Resume read | `SCORM.load()` → `cmi.suspend_data` | Shows "Resume from m:ss" if `saved.t > 5` and not complete |
| 9 | Learner interaction | `engine.js`, `kit.js` | Progress held in `E.S` |
| 10 | Persistence | `E.save()` → `SCORM.save()` | At most once per 1.5 s while playing, plus every 5 s timer, plus on each finished moment |
| 11 | Completion | **Finish topic** button → `SCORM.complete()` | Sets `cmi.core.lesson_status = completed` |
| 12 | Termination | `pagehide` / `beforeunload` → `SCORM.finish()` | Writes `session_time`, commits, `LMSFinish` (once) |
| 13 | Reporting | **Outside this workspace** | **[TBC]** |

### 3.3 Approved communication patterns **[MANDATORY]**
1. **Lesson → LMS:** only through the global `SCORM` object (`scorm12.js`).
2. **Lesson → host application:** only through the two existing events (Section 8.7). New event types follow Section 21.
3. **Host → lesson:** no inbound channel exists today. A launch parameter (`cmi.launch_data` or `?tier=`) is the only input. Do not add ad-hoc globals the host must set.
4. **Business rules live in one place** (Section 9.4). The same rule must never be coded in both `engine.js` and `boot.js`, nor in the host.

---

## 4. Supported SCORM versions

### 4.1 Current support **[EXISTING]**

| Version | Supported | Evidence |
|---|---|---|
| SCORM 1.2 | **Yes — the only version** | Manifest `<schemaversion>1.2</schemaversion>`, namespace `adlcp_rootv1p2`, wrapper uses `LMSInitialize` etc. and `cmi.core.*` |
| SCORM 2004 (any edition) | **No** | No `Initialize`/`API_1484_11`/`cmi.completion_status` anywhere in the code |

### 4.2 The two versions are **not** interchangeable **[MANDATORY awareness]**

| Aspect | SCORM 1.2 (used here) | SCORM 2004 (not used here) |
|---|---|---|
| API object found on | `window.API` | `window.API_1484_11` |
| Lifecycle calls | `LMSInitialize("")`, `LMSFinish("")` | `Initialize("")`, `Terminate("")` |
| Data calls | `LMSGetValue`, `LMSSetValue`, `LMSCommit("")` | `GetValue`, `SetValue`, `Commit("")` |
| Errors | `LMSGetLastError`, `LMSGetErrorString`, `LMSGetDiagnostic` | `GetLastError`, `GetErrorString`, `GetDiagnostic` |
| Status | One element: `cmi.core.lesson_status` (`passed`, `completed`, `failed`, `incomplete`, `browsed`, `not attempted`) | Two elements: `cmi.completion_status` and `cmi.success_status` |
| Bookmark | `cmi.core.lesson_location` | `cmi.location` |
| Score | `cmi.core.score.raw/min/max` | `cmi.score.raw/min/max/scaled` |
| Exit | `cmi.core.exit` (`time-out`, `suspend`, `logout`, `""`) | `cmi.exit` (`time-out`, `suspend`, `logout`, `normal`, `""`) |
| Session time | `cmi.core.session_time` as `HHHH:MM:SS.SS` | `cmi.session_time` as ISO 8601 duration (`PT1H2M3S`) |
| Suspend data | `cmi.suspend_data`, 4096 chars max | `cmi.suspend_data`, 64000 chars (SPM) |
| Mastery threshold | `adlcp:masteryscore` in manifest | `imsss:minNormalizedMeasure` in sequencing |
| Manifest namespaces | `imscp_rootv1p1p2`, `adlcp_rootv1p2` | `imscp_v1p1`, `adlcp_v1p3`, `imsss`, etc. |
| Sequencing | None | Optional (IMS Simple Sequencing) |

### 4.3 Rules **[MANDATORY]**
1. Never mix elements across versions in one file or one package (for example never write `cmi.completion_status` from the 1.2 bridge).
2. A SCORM 2004 deliverable is a **separate bridge** (`scorm2004.js`, same public methods as `SCORM`) and a **separate manifest generator path**. It requires an architecture decision (Section 21).
3. The version a package targets must be visible in its zip file name (`…_SCORM12.zip`) and manifest.

---

## 5. Package structure standards

### 5.1 Required layout **[EXISTING → MANDATORY]**

```
C10_Science_Ch11_T1_Electric_Current_and_Circuit_SCORM12.zip
├── imsmanifest.xml                 ← at the zip root (mandatory)
├── index.html                      ← the single launch page (the SCO)
└── assets/
    ├── video.css, lesson.css
    ├── scorm12.js                  ← LMS bridge, loaded FIRST
    ├── engine.js, kit.js, kitx.js, topic1.js, boot.js
    ├── figs.js, circuit.js, art.js, mascot.js
    ├── audio/   why_1.mp3 … narration.js      (47 clips + timing table)
    ├── fonts/   inter-*.woff2, kalam-700.woff2 (self-hosted, no CDN)
    └── img/     *.webp, logo_*.png
```

### 5.2 Rules

| # | Rule | Level |
|---|---|---|
| P1 | `imsmanifest.xml` is at the zip root, never inside a folder | **[MANDATORY]** |
| P2 | One launch page, `index.html`, at the root | **[MANDATORY]** (this engine) |
| P3 | All references are **relative** (`assets/...`), never absolute or `http(s)://` | **[MANDATORY]** — the package must run offline and from any LMS path |
| P4 | No external CDN, web-font or API dependencies; fonts and media are bundled | **[MANDATORY]** (already true) |
| P5 | File names: lowercase, ASCII, `snake_case` or `kebab-case`, no spaces or accents | **[MANDATORY]** |
| P6 | Case in a reference must match the file exactly (LMS servers are often case-sensitive; Windows is not) | **[MANDATORY]** |
| P7 | Only the build script writes the zip. Never zip by hand | **[MANDATORY]** |
| P8 | Dev/build artefacts must not ship (`contact.html`, `.cache.json`, `*.py`, `*.md`, `*.map`) | **[MANDATORY]** — enforced by `build_zip.py` (dot-files, dev extensions and `topic.json` `skip`) and reported by the validator |
| P9 | Images as WebP/PNG, narration as MP3, fonts as WOFF2 | **[RECOMMENDED]** (what is used today) |
| P10 | Keep a package ≤ ~5 MB; current size 2.7 MB | **[RECOMMENDED]** (no limit is enforced anywhere — **[TBC]** the platform's upload limit) |

### 5.3 Special characters and encoding **[MANDATORY]**
- Manifest `href` values are URL references. A name with a space or non-ASCII character must be percent-encoded in the manifest, so avoid such names entirely (P5). Today `build_zip.py` writes `href` verbatim and does not escape; a conforming name set makes this safe.
- Zip entry names use `/`, never `\`. `build_zip.py` normalises with `.replace('\\', '/')`.

---

## 6. Manifest standards

### 6.1 The manifest as generated today **[EXISTING]**
(`file` list shortened; the real one lists 82 entries.)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="MM_C10_Sci_Ch11_T1_Electric_Current_and_Circuit_Video" version="1.0"
  xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2"
  xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:schemaLocation="http://www.imsproject.org/xsd/imscp_rootv1p1p2 imscp_rootv1p1p2.xsd http://www.imsglobal.org/xsd/imsmd_rootv1p2p1 imsmd_rootv1p2p1.xsd http://www.adlnet.org/xsd/adlcp_rootv1p2 adlcp_rootv1p2.xsd">
  <metadata><schema>ADL SCORM</schema><schemaversion>1.2</schemaversion></metadata>
  <organizations default="org1">
    <organization identifier="org1">
      <title>Class 10 Science: Electric Current and Circuit (video lesson) - Chapter 11, Topic 1</title>
      <item identifier="item1" identifierref="res1" isvisible="true">
        <title>Class 10 Science: Electric Current and Circuit (video lesson) - Chapter 11, Topic 1</title>
        <adlcp:masteryscore>0</adlcp:masteryscore>
      </item>
    </organization>
  </organizations>
  <resources>
    <resource identifier="res1" type="webcontent" adlcp:scormtype="sco" href="index.html">
      <file href="assets/art.js"/> … <file href="assets/video.css"/>
    </resource>
  </resources>
</manifest>
```

### 6.2 Field standards

| Element | Rule | Level |
|---|---|---|
| `manifest@identifier` | Pattern `MM_C{class}_{Subj}_Ch{n}_T{n}_{Title}_Video`; unique per topic; never reused for different content | **[MANDATORY]** (pattern is observed from one example; confirm with platform **[TBC]**) |
| `manifest@version` | `1.0` today. Increase when a republished package should be treated as new content | **[RECOMMENDED]** |
| `metadata/schema` + `schemaversion` | Exactly `ADL SCORM` and `1.2` | **[MANDATORY]** |
| `organizations@default` | Must equal an existing `organization@identifier` | **[MANDATORY]** |
| `item@identifierref` | Must equal a `resource@identifier` | **[MANDATORY]** |
| `item` count | One item = one SCO per topic | **[MANDATORY]** (this engine) |
| `resource@adlcp:scormtype` | `sco` for the launch resource | **[MANDATORY]** |
| `resource@href` | `index.html`, the launch file | **[MANDATORY]** |
| `<file>` list | Every shipped file declared; the launch file included | **[MANDATORY]** — generated that way since v1.2 (TD-03 resolved) |
| `adlcp:masteryscore` | `0` today, and nothing reports a score. Set a real value (0–100) only together with a scoring change (Section 10) | **[MANDATORY]** link |
| Titles | Must be XML-escaped (`&`, `<`) | **[MANDATORY]** — the generator escapes them (TD-15 resolved) |

### 6.3 Never **[MANDATORY]**
- Hand-edit `imsmanifest.xml` inside a built zip or commit a hand-written manifest. Change the generator, then rebuild.
- Declare a file that is not in the zip, or ship an undeclared file.
- Use a SCORM 2004 namespace or element in this manifest.

### 6.4 Manifest deviations found in v1.0, and their status
- TD-03 **resolved in v1.2:** `index.html` is now declared as a `<file>` (the old generator skipped it).
- TD-04 **resolved in v1.2:** the build cache `assets/audio/.cache.json` (and any dot-file) is no longer shipped.
- TD-17 **reclassified:** `xsi:schemaLocation` names the `imsmd_rootv1p2p1` namespace without declaring it and no `.xsd` files ship. This follows the commonly used ADL sample manifest and every LMS tested by the project owner so far accepts it, so it is kept for compatibility. **[TBC]** confirm against the ADL sample (REF-S2) and revisit only if a strict validator rejects it.

---

## 7. Package processing and validation

### 7.1 Build-time processing **[EXISTING]** — `tools/build_zip.py --topic <package folder>`
1. Read `<package>/topic.json` (identifiers, path, NCERT record, titles, zip name, `package_version`, `mastery_score`, `skip`). Stop if `lms_version` is not `1.2`.
2. Walk `<package>/lesson/`; skip dot-files and dot-folders, dev files (`*.py *.md *.map *.bak` and similar), operating-system files, and the names in `topic.json` `skip` (reference topic: `contact.html`).
3. **Gate — placeholders:** stop if the text `TODO-TOPIC` remains in any lesson file or in `topic.json`.
4. **Gate — content:** stop on any error from `check_lesson.py` (IDs, NCERT record, screen pattern, instructions, feedback, picture inventory) or `check_time.py` (10 minutes).
5. **Gate — narration:** stop unless every line in the lesson file has a clip, no line changed after it was voiced, and no clip belongs to a deleted line.
6. Generate `imsmanifest.xml` from `topic.json` (values XML-escaped, every shipped file declared including `index.html`), write it first, then every file, `ZIP_DEFLATED`.
7. Run `tools/scorm_validate.py` on the result. Any **error** fails the build; warnings are printed. The new zip replaces the old one only after it passes, so a failed build never destroys the last good package.

`--allow-placeholders` and `--allow-silent` are for work in progress only. They write `<name>_WIP.zip`, which must not be uploaded. The reference lesson predates version 1.5: gate 4 and the `topic.json` part of gate 3 do not apply to it, and it still builds the same package.

Never zip by hand and never edit a manifest: change `topic.json` or the tool, then rebuild. The tools are shared by every topic; a topic must not carry its own copy (rule 25, 27).

### 7.2 Upload, extraction and launch-URL resolution
**No upload or extraction code exists in this workspace. [TBC]**
Owner to confirm: which player/LMS is the production target, who extracts the zip, where it is stored, how the launch URL is built, and the upload size limit. Until then the **package-side obligations** below are what a consumer can rely on.

| Obligation | Package guarantees today |
|---|---|
| Manifest at root | Yes |
| Single launch resource named by `resource@href` | Yes (`index.html`) |
| Only relative references | Yes |
| No entry names with `..`, absolute paths, drive letters or `\` | Yes — verified on the shipped zip (84 entries) |
| No case-only duplicates | Yes — verified |

### 7.3 Consumer-side rules for whoever builds extraction **[PROPOSED]**
Treat every uploaded zip as untrusted: extract into a new empty directory; reject any entry whose resolved path leaves that directory (ZIP-slip); reject absolute paths, `..`, drive letters, symlinks; cap file count, per-file and total uncompressed size (zip-bomb protection); parse the manifest with DTD and external entities disabled (XXE); allow-list extensions; serve extracted content from a **separate origin** from the main application.

### 7.4 Package validator **[EXISTING since v1.2]** — `tools/scorm_validate.py <zip>`
Exit code 1 on errors. Run it with `python -I` when the zip is untrusted. It is called automatically by `build_zip.py`.

| Level | Check |
|---|---|
| Error: zip | damaged or unreadable; unsafe entry names (`..`, absolute, drive letter, backslash); links; more than 2000 files or 200 MB unpacked (safety limits set in the tool); duplicate names or names differing only by case; file names that break P5 |
| Error: manifest | not at the root, not well-formed or containing a DOCTYPE; schema or version not ADL SCORM 1.2; SCORM 2004 namespaces; default organization, item count, SCO count, titles, `masteryscore` or identifiers not as in Section 6; launch file not `index.html`, missing or undeclared; files declared but missing, or shipped but undeclared |
| Error: content | external or absolute references, or references that do not match a file exactly (P3, P4, P6); SCORM 2004 names; LMS calls outside `scorm12.js`; `eval`, `new Function`, `document.write`; wrong first or last script (16.4) |
| Warning | dev/build artefacts shipped; more than 5 MB uncompressed; zip name without `_SCORM12`; external addresses in scripts |

Verified on 2026-12-22: the rebuilt reference package gives `0 error(s), 0 warning(s)`; the v1.0 package gave warnings for `index.html` undeclared and `.cache.json` shipped.

---

## 8. Runtime communication standards

All of Section 8 describes `electricity/lesson/assets/scorm12.js` (34 lines) and its callers. **[EXISTING]**

### 8.1 API discovery **[EXISTING → MANDATORY]**
```js
function find(w){var n=0;while(w&&!w.API&&w.parent&&w.parent!==w&&n<12){w=w.parent;n++}return w&&w.API?w.API:null}
try{api=find(window)||(window.opener?find(window.opener):null)}catch(e){api=null}
```
- Look for `window.API` in the current window, then up to **12** parent frames, then in `window.opener` and its parents.
- A cross-origin parent throws on property access; the outer `try/catch` turns that into "no API", and the lesson runs standalone.
- **Rule:** discovery stays in `scorm12.js`. No other file may search for or hold the API object. Keep the 12-hop cap.

### 8.2 Initialisation **[EXISTING → MANDATORY]**
`SCORM.init()` (called once, first, from `boot.js`):
1. `LMSInitialize('')`; live only if it returns the string `'true'`.
2. If live: read `cmi.core.lesson_status`; if empty or `not attempted`, write `incomplete`; `LMSCommit('')`.
3. Returns `live`. Everything after that is a no-op when `live` is false.

**Rule:** `init` runs exactly once per launch and before any `get`/`set`.

### 8.3 Reads and writes **[EXISTING]**
Wrappers `g(key)` and `s(key, value)` convert to strings and swallow every exception. `commit()` calls `LMSCommit('')`.
**Known weakness:** return values (`'true'`/`'false'`) and `LMSGetLastError` are never checked (TD-06). **[MANDATORY for new code]:** any new write path must check the return value and record failures through the logging approach in Section 15.

### 8.4 Commit cadence **[EXISTING]**
`SCORM.save()` commits on each call. `E.save()` (engine) skips a call that comes less than 1.5 s after the previous one **while playing** (the throttle does not apply while paused), runs every 5 s from a timer while playing, and is also called when a hands-on moment or activity finishes. **Rule:** do not add commit loops elsewhere; call `E.save()`.

### 8.5 Termination **[EXISTING → MANDATORY]**
`SCORM.finish()` is bound to both `pagehide` and `beforeunload` and is idempotent (`finished` flag). It writes `cmi.core.session_time`, commits, then `LMSFinish('')`. After `finish`, `complete()` and a second `finish()` become no-ops (both check the `finished` flag), so **never call `complete()` after `finish()`**. Note that `save()` does **not** check the flag and would still write to a terminated session; do not call it after `finish()`.

### 8.6 Data model elements actually used (SCORM 1.2)

| Element | Used how | Read? | Notes |
|---|---|---|---|
| `cmi.core.lesson_status` | Read at init; written `incomplete` (init) and `completed` (Finish) | Yes | Never `passed`/`failed`/`browsed` |
| `cmi.core.lesson_location` | Written on every save as the rounded playback second | **No** | Resume uses `suspend_data` instead — TD-08 |
| `cmi.core.exit` | `suspend` while unfinished, `""` after complete | No | Correct values for 1.2 |
| `cmi.core.session_time` | Written once at finish, `HHHH:MM:SS` (e.g. `0000:00:10`) | No | Format verified (Section 17.4) |
| `cmi.core.score.raw/min/max` | **Defined but never called** | — | TD-10 |
| `cmi.suspend_data` | JSON, truncated to 4000 chars | Yes | See 8.9, 13.2 |
| `cmi.launch_data` | Read to choose the learning path (`tier=…`) | Yes | Also accepts `?tier=` in the URL |
| `cmi.interactions.n.id/type/student_response/result` and `…objectives.0.id` | One record when the practice checkpoint is opened | No | `type` is `'other'`, which is **not** in the SCORM 1.2 vocabulary — TD-05 |

SCORM 1.2 allowed `cmi.interactions.n.type` values: `true-false`, `choice`, `fill-in`, `matching`, `performance`, `sequencing`, `likert`, `numeric`.

### 8.7 Host messages (not SCORM) **[EXISTING]**
| Event | When | Payload | Sent via |
|---|---|---|---|
| `mm:topic-complete` | **Finish topic** pressed (`boot.js`) | `{type, id: TOPIC.code, tier}` | `window.parent.postMessage(msg,'*')` (if framed) and `window.dispatchEvent(new CustomEvent(...))` |
| `mm:practice-checkpoint` | **Start practice** pressed (`kit.js`) | `{type, id, maxQuestions:5, tier, topics[], difficultyMix, hots}` | same two channels |

**[MANDATORY]** payloads carry **no learner identity and no free text**. **Known weakness:** target origin is `'*'`, and no inbound listener or origin check exists (TD-12). The consumer of these events is **[TBC]**.

### 8.8 Standalone mode **[EXISTING]**
Without an LMS (`live === false`) the lesson still runs; `save`/`load` use `localStorage['mm_c10_' + TOPIC.code]`. **Rule:** standalone mode must keep working. It is how the lesson is developed and demoed.

### 8.9 Suspend data **[EXISTING]**
`SCORM.save` serialises the state object to JSON and slices it to 4000 characters. SCORM 1.2 allows 4096. A worst-case state (every moment and activity finished, 400-character reflection) measured **949** characters, so the cap is not reached today. If it were, the slice would produce **invalid JSON** and `load()` would silently return `null`, losing the resume point (TD-07). **[MANDATORY]** Any addition to the saved state must be measured against this budget (Section 13.2).

### 8.10 SCORM 1.2 versus 2004 in this layer **[MANDATORY]**
Use only the 1.2 names in Section 8.6 in `scorm12.js`. If a 2004 bridge is ever added, use the 2004 names only in that file (Section 4.2).

---

## 9. Progress and completion rules

### 9.1 States and what the code does **[EXISTING]**

| Business state | LMS value (`cmi.core.lesson_status`) | Trigger today |
|---|---|---|
| Not started | `not attempted` | Only before launch. `init()` immediately changes it |
| In progress / Incomplete | `incomplete` | Set at launch, if the stored value is empty or `not attempted` |
| Completed | `completed` | Learner presses **Finish topic** on the end screen |
| Attempted (viewed, not finished) | `incomplete` | Same as in progress; no separate state |
| Passed / Failed | **not produced** | No pass mark, no score (TD-10) |
| Browsed | **not produced** | — |

A learner who watches to the end but closes the page **without** pressing **Finish topic** stays `incomplete` in the LMS, even though the lesson's own state is complete (see 9.4).

### 9.2 Internal progress tracking **[EXISTING]** — `engine.js` `E.S`
```js
E.S = { tier:null, t:0, maxT:0, done:{}, hands:{}, data:{}, quiz:null, fixed:{}, complete:false, returnTo:null }
```
| Key | Meaning | Saved? |
|---|---|---|
| `tier` | `I`, `C` or `A` | Yes |
| `t` | Current playback second | Yes |
| `maxT` | Furthest second reached (the grey buffer on the bar) | Yes |
| `done` | Finished activities `{id:{r:1|0}}` | Yes |
| `hands` | Finished hands-on moments `{ 'sceneId:index': 1 }` | Yes |
| `data` | Learner answers, simulator state, reflection text | Yes |
| `complete` | The timeline reached its end (`E.onEnd`) | Yes |
| `quiz`, `fixed` | Saved but **not used anywhere else** — vestigial (TD-13) | Yes |
| `returnTo` | Transient "rewatch then return" marker | No |

**Key used by the concept index (Section 27.13), in the core of `Reference/` and not yet in `electricity/`:** `seen`, an object `{ 'firstSceneId': 1 }` with one entry per concept played to its end. Saved: yes. It is keyed by scene id, not by number, so it survives renumbering.

No percentage progress is reported to the LMS. The progress bar is a UI element only.

### 9.3 Resume and bookmarking **[EXISTING]**
- `boot.js` shows **↻ Resume from m:ss** if `saved.tier` exists, `saved.t > 5`, and `!saved.complete`.
- Resume restores `tier`, `maxT`, `done`, `hands`, `data`, then seeks to `saved.t`.
- `cmi.core.lesson_location` is written but never read.
- If the LMS has no suspend data, the lesson starts at 0 and asks the learner to choose a path.

### 9.4 Single source of truth **[MANDATORY]**
Two completion signals exist today, and they can disagree:

| Signal | Set when | Consumed by |
|---|---|---|
| `E.S.complete` (inside `suspend_data`) | Timeline ends (`E.onEnd`) | Hides the Resume button |
| `cmi.core.lesson_status = completed` | **Finish topic** pressed | The LMS and any report (**[TBC]**) |

**Rules**
1. For anything **outside** the lesson (LMS, reports, the host), `cmi.core.lesson_status` is the single source of truth.
2. `E.S.complete` is a **UI flag only**. Nothing outside the lesson may read it from `suspend_data`.
3. Only `SCORM.complete()` may write `completed`. Frontend components must not set statuses through other paths; the host must not overwrite the status on the strength of `mm:topic-complete` alone.
4. Any change to when `complete()` fires is a behaviour change for every existing learner and needs Section 21 approval. **[PROPOSED]** (TD-09): decide whether reaching the end of the timeline (rather than the button) should call `SCORM.complete()`, and document the decision.

### 9.5 Allowed status transitions **[MANDATORY]**
```
 (launch) not attempted ──init──► incomplete ──Finish topic──► completed
                                      ▲                             │
                                      └──── never moves back ───────┘
```
- `completed` is final for the attempt. The wrapper never writes `incomplete` after `completed`: `init()` only writes `incomplete` when the stored value is empty or `not attempted`, so a re-launch leaves an existing `completed` untouched. **[MANDATORY]** keep it that way.
- Never write `passed` or `failed` unless a scoring rule is approved (Section 10).

### 9.6 Version-specific rules
| | SCORM 1.2 (this project) | SCORM 2004 (not implemented) |
|---|---|---|
| Completion and success | One combined status | Separate `cmi.completion_status` and `cmi.success_status`; a 2004 bridge would have to decide both independently |

### 9.7 The progress lock **[MANDATORY] [AMENDED v1.7]**
Every release ships with `E.LOCK=true` in `engine.js`. `false` allows free movement and is for authoring only.

| With the lock on | Rule |
|---|---|
| Going ahead | Not possible by the seek bar, the arrow keys or the chapters list. The furthest point reached is `E.S.maxT` |
| Going back | Always possible, to any point already watched, by the seek bar, back 10 s, the arrow keys, the chapters list and **Rewatch**. From there the learner may return to the furthest point |
| Hands-on moments and activities | Playback stops at each one until it is finished, so none can be skipped the first time |
| Chapters list | A chapter opens when playback has entered it. Later ones are disabled and show a padlock. An unfinished activity keeps the next chapter shut |
| Closing and reopening | Both **Resume** and **Start the lesson** keep the watched part open, also after the lesson was completed |

The lock controls movement only. Completion still depends on **Finish topic** (Section 9.4).

---

## 10. Assessment and scoring standards

### 10.1 What exists **[EXISTING]**
- **Formative activities** inside the lesson (`K.sort`, `K.pick`, `K.numeric`, hands-on tap/drag/scrub/custom, reflection). Results are stored locally as `E.S.done[id] = {r: 1|0}` and `E.S.data[id] = {wrong: n}`. They are never sent to the LMS as a score.
- **Practice checkpoint** (`A.checkpoint` in `kit.js`): a hand-over to the platform. Pressing **Start practice** (a) posts `mm:practice-checkpoint` to the host (id `CH11-T01-PC`, up to 5 questions, topics, difficulty mix per path), (b) writes one `cmi.interactions` record with result `neutral`, (c) marks the activity done. **The questions and their marking live outside this package. [TBC]**
- Difficulty mix per path (`TOPIC.checkpoint.mix`, `[easy, moderate, difficult]` percent): `I` 70/20/10, `C` 50/30/20, `A` 30/40/30.

### 10.2 What does not exist
No in-package score, no pass mark, no `passed`/`failed`, `SCORM.score()` unused, `adlcp:masteryscore` = 0.

### 10.3 Rules if scoring is ever added **[MANDATORY]**
1. Compute the score in **one** function in the engine; report it only through `SCORM.score(raw)` (0–100, rounded; min 0, max 100 are already written by it).
2. Decide the pass mark once, put the same number in `adlcp:masteryscore` (manifest generator) and in the code, from one constant.
3. `passed`/`failed` are written by the bridge, never by an activity.
4. A scoring change is an architecture change (Section 21): it alters completion semantics for existing learners.
5. SCORM 1.2 cannot report `completed` and `failed` together; decide which wins and document it.

### 10.4 Interaction records **[MANDATORY]**
Use only values from the SCORM 1.2 vocabulary (Section 8.6). The existing `'other'` must be replaced when the area is next touched (TD-05). The interaction counter `nInt` starts at 0 every launch, so a resumed attempt reuses indexes 0, 1, … (TD-11); do not write more than one record per launch until that is fixed or the LMS's `cmi.interactions._count` is read first.

---

## 11. Frontend development standards

### 11.1 Technology and structure **[EXISTING]**
- Plain HTML, CSS and ES5-style JavaScript (`var`, function expressions, IIFEs). No framework, bundler or module system. Scripts are loaded by `<script>` in a fixed order in `index.html` (Section 16.4).
- The stage is a fixed 1920×1080 design scaled to the window (`fit()` in `engine.js`). Lesson scenes draw into an SVG viewBox of `0 0 1200 800`.
- Global namespaces: `SCORM`, `E` (engine), `K` (activity kit), `F` (figures), `C` (circuit drawing), `A` (art), `MASCOT`, `TOPIC`, `NARRATION`, `MMTopic`.

### 11.2 Boundaries **[MANDATORY]**
| Concern | Lives in | Frontend presentation code may |
|---|---|---|
| LMS calls | `scorm12.js` only | Call `SCORM.*` |
| Lesson state and saving | `engine.js` (`E.S`, `E.save`) | Read `E.S`; change it only through engine/activity APIs; call `E.save()` |
| Completion | `boot.js` → `SCORM.complete()` | Not decide it elsewhere |
| Lesson content, wording, scene timing | `topic1.js` (per topic) | Edit freely within conventions |
| Visuals | `figs.js`, `circuit.js`, `art.js`, `assets/img/` | Use only images from the project image library (project rule) |

### 11.3 Player and launch **[EXISTING]**
Title screen (`boot.js`) → optional path choice → timeline playback, which starts with the introduction (27.16). Controls: play/pause, back 10 s, chapters, captions (CC), speed, music, mute, full screen; keyboard Space, ←/→ (±5 s), `c`. Hands-on moments pause the video until solved; activities auto-continue after feedback (the practice checkpoint waits for the learner).

**[MANDATORY, AMENDED v1.6]** The player also shows the concept index, 1 to n. It shows which concepts are finished and which one is playing. It is not a control: clicking a number does nothing (Section 27.13).

### 11.4 Resume, loading and error states **[EXISTING / DEBT]**
- Resume: see 9.3.
- Audio clips load lazily; load and play failures are swallowed (`.catch(function(){})`). There is no visible loading or error state for audio. **[RECOMMENDED]** add one before production.
- A failing scene `update()` is caught and logged with `console.error(sceneId, e)` so one scene cannot stop the player.

### 11.5 Accessibility and compatibility **[EXISTING / TBC]**
- Present: `aria-label` on controls, `aria-live="polite"` captions, the big spoken-word text is `aria-hidden` (captions carry the same text), keyboard shortcuts, a CC toggle, a `prefers-reduced-motion` rule for panel animations only (`video.css`).
- Not verified: screen-reader behaviour of hands-on moments and drag interactions, keyboard-only completion of every activity, colour contrast audit. **[TBC]**
- Supported browsers are not stated anywhere. **[TBC]** (tested in the desktop-app browser pane during development). Audio needs a user gesture to start; the **Start the lesson** click provides it.

### 11.6 Rules **[MANDATORY]**
1. New UI must work with `SCORM.live() === false` and `=== true`.
2. Do not add a framework or dependency without Section 21 approval.
3. Keep every asset local (Section 5.2 P4).
4. Hint, error and feedback text for the learner is authored content in the lesson file, not generated from runtime values that can be `undefined`.

---

## 12. Backend development standards

**No SCORM backend exists in this workspace. [TBC]** The sibling `MyMercurie/MyMercurieBackend` is a Java service (it has a `pom.xml`) with no SCORM controllers, services or repositories. Nothing here may be presented as existing.

**What a backend/host that launches these packages must do — [PROPOSED], derived from what the package needs:**

| Area | Requirement |
|---|---|
| Upload and storage | Authenticated upload; size and type validation; store original zip and extracted copy; per-package version record |
| Extraction | Section 7.3 |
| Launch | Serve `index.html` from a dedicated origin or path; provide `window.API` (SCORM 1.2 RTE) in a parent frame or opener, same-origin with the content so discovery (8.1) works |
| API adapter | Implements `LMSInitialize/Finish/GetValue/SetValue/Commit/GetLastError/GetErrorString/GetDiagnostic`; stores `suspend_data`, `lesson_status`, `lesson_location`, `session_time`, `score.*`, `interactions.*` per learner per attempt |
| Completion | Treat `cmi.core.lesson_status` as authoritative (9.4). Do not derive completion from `mm:topic-complete` alone |
| Messages | If `mm:*` events are consumed, verify `event.origin`, validate the payload shape, ignore unknown types |
| Logging | Section 15 |
| Transactions | Commit all `cmi.*` changes of one `LMSCommit` atomically |

**Existing conventions to reuse when this is built [TBC — not inspected for SCORM relevance]:** the `MyMercurie` repositories contain their own backend, frontend and CI conventions; a SCORM host must follow them and must not introduce a parallel stack.

---

## 13. Database and data integrity standards

### 13.1 Existing persistence **[EXISTING]**
There is **no database** in this workspace for SCORM. The only persistence is:
1. LMS-side `cmi.suspend_data` and the other `cmi.*` elements (owned by the LMS — **[TBC]** how and where it stores them).
2. Browser `localStorage['mm_c10_<code>']` in standalone mode.

No tables, entities, constraints, indexes or migrations were found. **[TBC]** The platform's attempt, progress and score storage.

### 13.2 `suspend_data` is a data contract **[MANDATORY]**
Current JSON keys: `tier, t, maxT, done, hands, data, quiz, fixed, complete`. The concept index adds `seen` (Sections 9.2, 27.13); re-measure the worst case when it is added.
1. **Add keys; do not rename or remove keys** without a migration path: learners already have suspended attempts in this shape.
2. Reading code must tolerate missing keys (as `boot.js` does with `if(saved[k]!=null)`).
3. Budget: ≤ 4000 characters total; measure the worst case before adding state (current worst case 949).
4. Free text (the reflection, ≤ 400 characters) is student data (Section 14.5).
5. **[PROPOSED]** add a `v` (schema version) key before the first incompatible change, and replace truncation with a failure that keeps the previous valid value (TD-07).

### 13.3 Rules for any future SCORM database **[PROPOSED]**
- One row per learner × package version × attempt; a unique constraint on that triple prevents duplicate attempts.
- Store the raw `cmi.*` set per commit and a derived status; derive status in one place.
- Allowed status transitions per Section 9.5 enforced in the service layer **and** by a check constraint.
- Never recommend destructive schema changes without a written migration, a rollback path and a backward-compatibility note (Section 21).

---

## 14. Security requirements

### 14.1 Existing protections **[EXISTING]**
| Area | Finding |
|---|---|
| Dangerous APIs | A search of the lesson source found no `eval`, `new Function` or `document.write` |
| Inbound messages | No `message` listener exists, so no inbound message handling to attack |
| Third parties | No CDN, analytics or remote font; everything bundled |
| Personal data in messages | `mm:*` payloads and `cmi.interactions` contain ids, tier and topic names only |
| Package path hygiene | The shipped zip has no `..`, absolute, drive-letter or backslash names |
| Reflection text | Stored through `.value` and capped at 400 characters (`maxlength`) |

### 14.2 Weaknesses and recommended mitigations **[DEBT / PROPOSED]**
| # | Weakness | Mitigation |
|---|---|---|
| S1 | `postMessage(msg,'*')` sends to any parent origin (TD-12) | Use an explicit target origin supplied by the host (for example from `cmi.launch_data`) and fall back to no send |
| S2 | Heavy use of `innerHTML` with authored strings throughout `engine.js`, `kit.js`, `boot.js` | Keep every string authored/static. **[MANDATORY]** never put learner-typed text, query-string values or LMS values into `innerHTML`. Use `textContent`. The `?tier=` value is regex-validated to `I/C/A` before use, which is the pattern to follow |
| S3 | A learner's reflection could contain personal data and travels in `suspend_data` | Treat as student data; do not log; consider whether it must be stored at all **[TBC]** |
| S4 | No Content-Security-Policy is shipped | The host sets CSP and iframe `sandbox` (`allow-scripts allow-same-origin` is needed for API discovery and `localStorage`); **[TBC]** host policy |
| S5 | Extraction, upload, XXE: no implementation to review | Section 7.3 |

### 14.3 Iframe, cross-origin and authentication **[TBC]**
The package depends on the host exposing `window.API` to a same-origin parent. How the host authenticates learners and scopes the API to the right attempt is not in this workspace.

### 14.4 Logging **[MANDATORY]**
Never log `cmi.suspend_data`, `cmi.interactions.*.student_response`, the reflection text, or any learner identifier.

### 14.5 Student data **[MANDATORY]**
Anything a learner types or any identifier is student data: minimise it, never put it in URLs, never send it to a third party.

---

## 15. Error handling and logging

### 15.1 What happens today **[EXISTING]**
Every `scorm12.js` call is wrapped in an empty `catch`; there is no logging in the bridge. This keeps the lesson alive but makes failures invisible (TD-06). The engine logs only scene-update exceptions (`console.error`).

### 15.2 Standard responses

| Situation | Current behaviour | Required standard |
|---|---|---|
| No LMS API found | Standalone mode (localStorage) | **[MANDATORY]** keep; add one `console.info` line so support can tell |
| `LMSInitialize` fails | Standalone mode | Add `console.warn` with the error code from `LMSGetLastError` |
| `LMSSetValue` / `LMSCommit` returns `'false'` | Ignored | **[MANDATORY for new code]** check, count consecutive failures, warn once |
| `suspend_data` unreadable or invalid JSON | `load()` returns `null` → fresh start | Keep, add `console.warn`; never throw |
| Unsupported SCORM version / missing manifest / invalid launch resource | Not detectable in this layer | Caught at build time by `scorm_validate.py` (7.4); the host's own handling is **[TBC]** (7.3) |
| Learner closes the page mid-lesson | `pagehide` → `finish()`; `exit=suspend` | **[MANDATORY]** keep both listeners |
| Learner tries to skip ahead **[AMENDED v1.7]** | Not possible (`E.LOCK=true`): the lesson stays at the furthest point watched | Moments behind the playhead are not asked for again (`gate()`); a learner who goes back is never forced forward |
| Invalid assessment data | Not applicable (no score) | Reject values outside 0–100 in any future `SCORM.score` |

### 15.3 Log levels **[RECOMMENDED]**
`console.error` for failures that break a feature; `console.warn` for LMS refusals and recoverable data problems; `console.info` once per launch for mode (`live`/standalone). No `console.log` of runtime payloads in shipped code.

### 15.4 Troubleshooting practice
Section 22. Always capture the LMS error code via `LMSGetLastError` before guessing.

---

## 16. Coding and naming conventions

### 16.1 Languages and style **[EXISTING → MANDATORY for this engine]**
- ES5-compatible JavaScript: `var`, function expressions, and no arrow functions, `let`/`const`, template literals, classes or modules in `assets/*.js` (verified: none in executable code; the only `=>` and backtick matches are inside comments). (The build tooling is Python 3 and one Node script and may use modern syntax.)
- Each file is wrapped in an IIFE; globals are explicit and listed in 11.1.
- `'use strict'` is used in `engine.js`; new files should include it.
- Existing code is written in a compact style; new code should be readable (one statement per line) — **[RECOMMENDED]**.

### 16.2 Naming (all observed)

| Thing | Convention | Example |
|---|---|---|
| Package zip | `C{class}_{Subject}_Ch{n}_T{n}_{Title}_SCORM{12}.zip` | `C10_Science_Ch11_T1_Electric_Current_and_Circuit_SCORM12.zip` |
| Manifest identifier | `MM_C{class}_{Subj}_Ch{n}_T{n}_{Title}_Video` | `MM_C10_Sci_Ch11_T1_Electric_Current_and_Circuit_Video` |
| Topic code | `ch{n}_t{n}` | `ch11_t1` |
| Checkpoint id | `CH{n}-T{nn}-PC` | `CH11-T01-PC` |
| Scene id | short lowercase word | `why`, `torch`, `flow`, `ammeter`, `ex` |
| Narration clip key / file | `{sceneId}_{lineNumber}`. Path-specific extra scenes use the scene id suffix `_i` (Intensive), `_a` (Accelerate) or `_x` | `torch_3.mp3`, `flow_i_1.mp3` (scene `flow_i`) |
| Hands-on key | `{sceneId}:{index}` | `ammeter:1` |
| Images | `{group}_{name}.webp`; groups `why_`, `kit_`, `wire_`, `torch_`, `logo_` | `kit_bulb.webp` |
| localStorage key | `mm_c10_{code}` | `mm_c10_ch11_t1` |
| Host event type | `mm:{noun}-{verb}` | `mm:topic-complete` |
| Public globals | short, capitalised | `E`, `K`, `F`, `SCORM`, `MASCOT` |

### 16.3 Approved and prohibited patterns

```js
// APPROVED — through the bridge
SCORM.save(state, String(Math.round(S.t)));
SCORM.complete();

// PROHIBITED — talking to the LMS from lesson code
window.parent.API.LMSSetValue('cmi.core.lesson_status', 'completed');

// PROHIBITED — a SCORM 2004 element in this 1.2 bridge
s('cmi.completion_status', 'completed');

// PROHIBITED — hard-coded status strings outside scorm12.js
if (status === 'completed') { ... }          // ask SCORM; do not re-implement the rule

// PROHIBITED — learner/URL data in innerHTML
el.innerHTML = location.search;               // use textContent after validation
```

### 16.4 Script load order **[MANDATORY]** (`index.html`)
`window.TOPIC={code:…}` (inline) → `scorm12.js` → `audio/narration.js` → `engine.js` → `mascot.js` → `art.js` → `circuit.js` → `figs.js` → `kit.js` → `kitx.js` → `topic1.js` → `boot.js`. `scorm12.js` must be first; `boot.js` must be last (it calls `SCORM.init()` and starts the player).

### 16.5 Documentation and comments **[RECOMMENDED]**
Each file opens with a one-line purpose comment (existing practice). Explain *why*, not *what*. Record decisions in the architecture log (Section 21).

---

## 17. Testing and QA standards

### 17.1 What exists **[EXISTING]**
- **No automated tests and no CI in `poc/`.** The folder is not under version control.
- **Baselines are per topic.** The counts below belong to the reference implementation (Ch 11 T1). Every new topic records its own counts in its Reference Pack and uses them as its regression baseline.
- Test hooks built into the engine: `E._solve()` (completes the current hands-on moment), `E._solveAct()` (completes the current activity), `MMTopic.timeline()`, `MMTopic.getState()`, `MMTopic.begin(tier)`, `MMTopic.seek(t)`.
- During development the lesson was crawled in the browser by scripts that seek to every hands-on moment and activity and solve it. Last verified counts: **Core 9 moments / 5 activities, Intensive 7 / 7, Accelerate 11 / 7**, no console errors, no `undefined`/`NaN` text, narrator never visible during interactions. Those scripts were not saved; since 2026-12-28 `tools/mock_lms.html` repeats the crawl and the mock-LMS run for one package and reports the counts. It is started by hand, so TD-02 (automated tests) stays open.
- Manifest/zip validation (`tools/scorm_validate.py`, run by every build) the placeholder, content, time and narration gates (`build_zip.py`), and the core and whole-topic checks (`check_core.py`, `check_topic.py`).

### 17.2 Mandatory tests for any SCORM-related change **[MANDATORY]**

| Area | Test |
|---|---|
| Package | Build with `tools/build_zip.py`; validator clean (7.4); `python tools/check_core.py --topic <dir>` clean; warnings explained |
| Standalone | Open `index.html` with no LMS: lesson runs, resume works via localStorage |
| Mock LMS | Run under a fake `window.API` (17.4); assert the call sequence |
| Progress | Moment/activity completion persists and is restored |
| Completion | **Finish topic** → `completed`, `exit=""`, `session_time` written, `LMSFinish` once |
| Resume | Suspend mid-lesson, relaunch, **Resume** returns to the same second with the same finished moments |
| Termination | Close the page: `session_time`, commit and `LMSFinish` occur once |
| Paths | Run all three paths (`I`, `C`, `A`) end to end |
| Regression | Existing counts in 17.1 unchanged unless the change intentionally alters content |
| Errors | API absent, API returns `'false'`, invalid `suspend_data`, `localStorage` blocked: lesson keeps running |
| Data size | Worst-case `suspend_data` < 4000 characters |
| Concept index | Clicking, tapping or tabbing to any number does nothing, also during a hands-on moment and an activity; the current number and the completed ticks follow the lesson; marks are restored on resume |
| Progress lock | The seek bar, arrow keys and chapters list cannot go ahead of the furthest point watched, also while an activity is open; going back works; the watched part stays open after reopening (9.7) |
| Introduction | Topic name and learning objectives are shown and spoken, no longer than 20 seconds, no number, and the index is hidden while it plays (27.16) |

### 17.3 Version expectations
| Test | SCORM 1.2 (this project) | SCORM 2004 (if added) |
|---|---|---|
| Launch | `LMSInitialize('')` → `'true'`; status `incomplete` | `Initialize('')`; `completion_status=incomplete` |
| Finish | `lesson_status=completed` | `completion_status=completed` (+ `success_status` rule) |
| Time | `0000:00:10` style | `PT10S` style |
| Suspend | `exit=suspend` | `exit=suspend` |

### 17.4 Mock-LMS procedure **[EXISTING practice, verified 2026-12-22]**
Open a wrapper page (same origin as the lesson) that defines `window.API` with a call log and a data map, load `index.html` in an iframe. Verified sequence on a fresh launch with `cmi.launch_data = "tier=accelerate"`:

```
Init → Get cmi.core.lesson_status → Set cmi.core.lesson_status=incomplete → Commit
→ Get cmi.suspend_data → Get cmi.launch_data          (path preset to A)
… Finish topic …
Set cmi.core.lesson_status=completed → Set cmi.core.exit= → Commit
→ Set cmi.core.session_time=0000:00:10 → Commit → Finish
```

### 17.5 LMS compatibility **[TBC]**
No compatibility matrix exists. **[PROPOSED]** run the package in SCORM Cloud and in the production player before every release and record the results in the pull request.

### 17.6 Reviewer test checklist
- [ ] Zip rebuilt by `build_zip.py`, validator clean
- [ ] Mock-LMS sequence matches 17.4
- [ ] All three paths completed; counts in 17.1 match or the change explains the difference
- [ ] Resume tested
- [ ] Concept index and introduction tested on all three paths (17.2)
- [ ] No new `console.error`; no `undefined`/`NaN` text on screen
- [ ] Worst-case `suspend_data` measured
- [ ] Standalone mode still works

---

## 18. NON-NEGOTIABLE SCORM DEVELOPMENT RULES

1. **Always inspect the existing SCORM implementation** (`scorm12.js`, `boot.js`, `engine.js` persistence, `tools/build_zip.py`) before adding or changing functionality.
2. **Never create a duplicate implementation** when `SCORM.*`, `E.save`, `K.*` or the build script already does the job.
3. **Never bypass the architecture.** Only `scorm12.js` touches the LMS API; only `tools/build_zip.py` writes the zip and manifest.
4. **Never mix SCORM 1.2 and SCORM 2004** data models, namespaces or API names in one file or package.
5. **Never hard-code launch paths, status strings or business rules** outside their one defined place (Sections 8, 9, 16).
6. **Never change completion or progress logic** (`complete()`, `E.onEnd`, `E.S`, resume rules) without tracing every consumer and getting approval (Section 21).
7. **Never change manifest generation** without rebuilding existing packages and re-validating them.
8. **Never introduce database changes** without a migration, rollback path and compatibility note.
9. **Never remove or rename existing behaviour or `suspend_data` keys** without a backward-compatibility review (learners have suspended attempts).
10. **Always validate and handle errors** at every LMS boundary (Section 15).
11. **Always add or update tests** for changed behaviour (Section 17).
12. **Always follow the naming and coding conventions** in Section 16.
13. **Always document architectural decisions** (Section 21).
14. **Always verify previously built packages still work** after a change (rebuild and run the Section 17 checks).
15. **Never introduce a breaking change without explicit technical approval.**

**Additional rules from findings in this repository**

16. **Standalone mode must keep working.** The lesson must run with and without an LMS.
17. **`suspend_data` is a contract:** add keys only, tolerate missing keys, stay under 4000 characters, measure the worst case.
18. **No learner data in logs, URLs, `innerHTML` or `postMessage` payloads.**
19. **Package contents are exactly what the manifest declares.** No dev or build artefacts ship; the launch file is declared.
20. **Visuals use approved project assets.** Reuse suitable images from `Images/`, optimised into `lesson/assets/img/`; where the library is insufficient, create or commission new assets through the approved workflow under Section 27.9 and record approval. The previously rejected image library must not be used. Circuits are assembled from accurate approved component visuals and plain lines; do not use unsuitable imagery merely to avoid creating a needed asset.
21. **Narration always comes from the lesson file.** Re-extract the script (`tools/extract_lines.js`) and regenerate clips (`tools/make_voice.py`) after any wording change; captions and voice must never diverge.
22. **A release ships with the progress lock on (`E.LOCK=true`, Section 9.7)** and states its path-mix settings in the pull request.
23. **Do not put the work under a new tool or stack** (bundler, framework, TypeScript) without Section 21 approval.
24. **A Reference Pack is compulsory** (Section 1.6) for every pull request, new lesson and architecture proposal. No pack, no review.
25. **Every new topic is built from a named reference lesson** and reuses the shared engine, bridge, kit and build tooling. Never copy-and-fork them. Never start a topic from scratch without a Section 21 decision.
26. **Every rule and design choice cites its reference** (specification section, this document's section, reference lesson path, or source material). Uncited choices are treated as undocumented assumptions.
27. **Topic-specific values are never baked into shared code.** Titles, ids, file names, counts and thresholds come from the topic's own configuration (`topic.json` and the `TOPIC` block), not from edits to shared files. `tools/check_core.py` detects a forked core.
28. **Each new topic records its own baseline** (hands-on moment and activity counts per path, narration clip count, package size, worst-case `suspend_data`) in its Reference Pack.
29. **Every topic has the concept index, 1 to n, and it only shows progress** (Section 27.13). Learners must not be able to click a number to skip. It is built once in the shared core and generated from the topic's scene list. Never build it inside a single topic and never type the numbers by hand.

---

## 19. Developer workflow

0. **Open the Reference Pack** (Section 1.6) before writing code: name the reference lesson, the specification sections, the source material and the sections of this document that apply. Keep it updated as you work.
1. **Understand** the existing implementation: read `scorm12.js`, `boot.js`, and the part of `engine.js` you will touch.
2. **Read** the relevant sections of this document.
3. **Identify impact:** which of `E.S` keys, `suspend_data`, the manifest, the host events, or narration does the change touch?
4. **Reuse** existing components (`K.*` activity kit, `F.*` figures, `E.save`).
5. **Implement** to Section 16. Keep LMS access in `scorm12.js`.
6. **Test:** add or update checks (Section 17) — mock-LMS sequence, three paths, resume.
7. **If narration text changed:** `python tools/make_voice.py --topic <dir>` (it re-extracts the script, voices only changed lines, and rebuilds the zip).
8. **Rebuild** with `python tools/build_zip.py --topic <dir>` (the validator runs inside it), then `python tools/check_core.py --topic <dir>`.
9. **Regression:** repeat the Section 17.1 crawl for all paths; refresh the cache in the browser before testing (Section 22, issue 4).
10. **Update documentation** in this file and the architecture log if a rule or contract changed.
11. **Submit** for review with the Section 20 checklist.

---

## 20. Pull request checklist

Copy into every SCORM-related pull request. Unchecked boxes need a written reason.

**References (compulsory — a missing item stops the review)**
- [ ] Reference Pack attached (Section 1.6), written against the current version of this document
- [ ] R-SPEC: every SCORM element and manifest element used is cited with its specification section
- [ ] R-LESSON: the reference lesson is named; what was reused and every deviation is listed
- [ ] R-DOC: the sections of this document applied are listed; any ADR is linked
- [ ] R-SRC: curriculum, script and image sources are named; nothing comes from outside the approved library without approval
- [ ] Every reference can be opened by the reviewer (committed path, or title + edition + section for outside documents)
- [ ] Evidence listed in the pack is attached (validator output, mock-LMS log, path crawl, suspend-data size)

**Architecture**
- [ ] Only `scorm12.js` talks to the LMS; no duplicate of an existing helper
- [ ] No SCORM 2004 element or namespace in 1.2 files
- [ ] Single source of truth for completion unchanged (or the change is approved, Section 21)
- [ ] Script load order unchanged (or justified)

**Runtime behaviour**
- [ ] `init`, commit, `finish` sequence unchanged; verified against the mock LMS (17.4)
- [ ] Only SCORM 1.2 data-model names and vocabularies used (incl. `interactions.type`)
- [ ] Standalone mode verified
- [ ] `E.LOCK` is `true`: no skipping ahead, going back works (9.7)

**Persistence and compatibility**
- [ ] `suspend_data`: keys only added; worst case measured (< 4000 chars)
- [ ] Old suspended attempts still resume
- [ ] Existing packages rebuilt and still pass the validator

**Manifest and package**
- [ ] Built by `tools/build_zip.py`; validator shows no errors and no new warnings; `check_core.py` clean
- [ ] Launch file declared; no dev artefacts shipped; names follow Section 16.2
- [ ] Package size noted
- [ ] Exact NCERT class, subject, chapter and topic names and sequence verified against the specified textbook edition (27.14)
- [ ] Each of CORE, ACCELERATE and INTENSIVE is independently timed and is no longer than 10 minutes end to end, including learner interactions (27.15)

**Testing**
- [ ] All three paths run end to end; counts match the topic's recorded baseline (17.1), or the change explains why not
- [ ] Error scenarios tried (no API, API returns false, bad suspend data)
- [ ] No new console errors, no `undefined`/`NaN` on screen
- [ ] Concept index shows 1 to n and the completed ticks, and no number can be clicked, on all three paths (27.13)
- [ ] The package opens with the introduction: topic name and learning objectives, 20 seconds at most (27.16)

**Security and privacy**
- [ ] No learner data in logs, URLs, `innerHTML`, `postMessage`
- [ ] Any new host event has a documented payload and (when the host is known) an explicit target origin

**Database / host (when applicable)**
- [ ] Migration, rollback and backward-compatibility note attached

**Documentation**
- [ ] This document and the architecture log updated for any new rule, key or event
- [ ] New debt recorded in Section 23

---

## 21. Architectural change management

### 21.1 When a change counts as architectural
Anything that: changes who talks to the LMS; adds a SCORM version; changes when `completed`/`passed`/`failed` is written; adds scoring; changes `suspend_data` shape incompatibly; changes the manifest structure (items/SCOs/identifiers); adds or changes a host event; adds a dependency, framework or build step; changes `E.LOCK` semantics.

### 21.2 Proposal contents **[MANDATORY]**
1. Problem and why the current design cannot solve it.
2. Proposed design and the alternatives considered.
3. **Impact analysis:** files, `E.S` keys, `suspend_data`, manifest, host events, narration.
4. **Backward compatibility:** what happens to learners with suspended or completed attempts; to packages already uploaded.
5. **Database/host migration:** schema or API changes, rollback.
6. **LMS compatibility:** which players were tested.
7. **Test plan** (Section 17) and results.
8. **Documentation updates** to this file.
9. **A Reference Pack** (Section 1.6): the specification sections, reference lessons, source material and prior decisions the proposal rests on, each cited from the register in 25.2.

### 21.3 Approval **[MANDATORY]**
Written approval from the technical owner of SCORM before merge **[TBC: name the role/person]**. A change merged without it is reverted. Developers must not silently change an established convention, rename a contract key, or alter a status rule.

### 21.4 Architecture decision records **[PROPOSED]**
Create `docs/adr/NNNN-title.md` with: *Status, Context, Decision, Consequences, Compatibility, Approver, Date*. Number sequentially; never delete, supersede.

---

## 22. Troubleshooting guide

### Issue 1 — Learner finished the video but the LMS shows "incomplete"
- **Symptoms:** report shows `incomplete`; the lesson's own end screen was reached.
- **Causes:** the learner did not press **Finish topic**; only that button writes `completed` (9.1, 9.4). `E.S.complete` is not an LMS status.
- **Investigate:** mock-LMS log; look for `Set cmi.core.lesson_status=completed`.
- **Correct approach:** keep one rule; if the behaviour must change, follow Section 21 (TD-09).
- **Prevention:** document the rule in the LMS-facing help text.

### Issue 2 — "Resume" never appears, or resumes from the beginning
- **Causes:** (a) `saved.t ≤ 5`; (b) `saved.complete` is true; (c) `suspend_data` invalid because it exceeded the cap and was truncated (TD-07); (d) LMS dropped `suspend_data` because `cmi.core.exit` was not `suspend`; (e) running standalone in a browser with `localStorage` cleared.
- **Investigate:** read `cmi.suspend_data` from the LMS record; `JSON.parse` it; check its length.
- **Correct approach:** keep state small; never rename keys.
- **Prevention:** measure worst-case size on every state change.

### Issue 3 — Works standalone, no LMS data is recorded
- **Causes:** `window.API` not found: the player did not expose it, or it sits in a cross-origin frame (discovery silently fails), or the 12-hop limit.
- **Investigate:** in the console, check `window.parent.API`, `window.top.API`; confirm same origin; confirm `SCORM.live()`.
- **Correct approach:** host provides a same-origin `API` (1.2 name, not `API_1484_11`).
- **Prevention:** run the mock-LMS test before each release.

### Issue 4 — Edits do not appear when testing
- **Cause:** the browser cached an old script (seen repeatedly during development).
- **Investigate:** compare file contents in the network panel.
- **Correct approach:** hard reload; or `fetch('assets/x.js',{cache:'reload'})` then reload.
- **Prevention:** always test a freshly built zip, not a cached page.

### Issue 5 — LMS rejects or mis-reads an interaction record
- **Cause:** `cmi.interactions.n.type='other'` is not a 1.2 value (TD-05).
- **Investigate:** `LMSGetLastError` after the set (code 405, "incorrect data type", on strict players).
- **Correct approach:** use `performance` or another 1.2 value; keep records write-only.
- **Prevention:** validate vocabularies in review (Section 20).

### Issue 6 — Package fails validation or an LMS says a file is missing
- **Causes:** file declared but absent; a file renamed with different case; a dev file deleted but still listed; undeclared launch file (TD-03).
- **Investigate:** run the validator (7.4).
- **Correct approach:** change the source, rebuild; never edit the zip.
- **Prevention:** P6 and P7; validator in the release step.

### Issue 7 — Captions and voice differ, or a clip is missing
- **Cause:** lesson text was edited without regenerating narration.
- **Investigate:** compare `narration/narration_script.json` to the lesson; check `assets/audio/narration.js` has a key per line.
- **Correct approach:** Section 19 step 7.
- **Prevention:** rule 21.

### Issue 8 — Audio does not start
- **Cause:** browsers block audio without a user gesture; play errors are swallowed (11.4).
- **Correct approach:** start only after the **Start the lesson** click; test in a fresh tab.

### Issue 9 — Build tooling fails on a locked-down Windows machine
- **Cause (environment-specific, seen here):** Windows Application Control blocked some compiled Python extension DLLs.
- **Correct approach:** prefer pure-Python dependencies for tooling; check Python/`pip` packages load before the release day.

### Issue 10 — A learner's answers or reflection are missing after resume
- **Causes:** `data` key absent from the stored JSON; older attempt saved before the key existed (tolerated by design); `suspend_data` truncation.
- **Prevention:** Section 13.2.

---

## 23. Existing technical debt and improvement areas

These are findings, **not rules**. They describe the code as inspected on 2026-12-22.

| ID | Finding | Evidence | Impact | Suggested fix **[PROPOSED]** |
|---|---|---|---|---|
| TD-01 | `poc/` is not under version control | `git rev-parse` fails; the unpacked folder `electricity/C10_…_SCORM12/` duplicates the zip | No history, no review, no CI | `git init`; remove the duplicate folder; ignore built zips or keep them in releases |
| TD-02 | No automated tests in CI; the crawl is started by hand | `tools/mock_lms.html` | Regressions found by hand | Save the crawl as a Playwright test (the `MyMercurie/tests/activities` project already uses Playwright) |
| TD-03 | ~~Launch file `index.html` not listed as a `<file>`~~ | **Resolved v1.2** in `tools/build_zip.py` | — | — |
| TD-04 | ~~Build cache `.cache.json` shipped~~ | **Resolved v1.2** (dot-files never ship) | — | — |
| TD-05 | `cmi.interactions.n.type='other'` is not a 1.2 value | `scorm12.js`, `kit.js` | Possible LMS rejection | Use a valid 1.2 type |
| TD-06 | All LMS errors swallowed; `LMSGetLastError` unused; return values unchecked | `scorm12.js` | Silent data loss | Check returns; warn once per failure |
| TD-07 | `suspend_data` is sliced to 4000 chars, which would corrupt the JSON | `scorm12.js` `save` | Silent loss of resume if the state grows | Fail safe: keep the last valid value; add a version key |
| TD-08 | `cmi.core.lesson_location` written, never read | `scorm12.js` | Two bookmarks | Pick one source; document |
| TD-09 | `S.complete` and `lesson_status` can disagree | `boot.js` | Completion depends on one button | Decide and document (Section 9.4) |
| TD-10 | No score, no `passed`/`failed`; `SCORM.score()` unused; `masteryscore` 0 | `scorm12.js`, manifest | No performance reporting from the package | Define scoring only if the platform needs it |
| TD-11 | `nInt` restarts at 0 each launch | `scorm12.js` | Interaction indexes may be overwritten on resume | Read `cmi.interactions._count` first |
| TD-12 | `postMessage(..., '*')`; no inbound validation | `boot.js`, `kit.js` | Cross-origin leakage of a non-sensitive payload; no host contract | Explicit origin; documented message schema |
| TD-13 | `quiz`, `fixed` keys saved but unused | `engine.js` | Dead state in `suspend_data` | Remove after a compatibility check (tolerate old values) |
| TD-14 | ~~`SKIP` listed a non-existent `mtest.html`~~ | **Resolved v1.2** (skip list is per topic in `topic.json`) | — | — |
| TD-15 | ~~Title not XML-escaped~~ | **Resolved v1.2** | — | — |
| TD-16 | ~~Hard-coded title and file names in the build script~~ | **Resolved v1.2**: `topic.json` + shared `tools/` | — | — |
| TD-17 | `schemaLocation` names an undeclared `imsmd` namespace; no `.xsd` shipped | Manifest | Matches the common ADL sample; low risk | **[TBC]** confirm against REF-S2; change only if a validator rejects it |
| TD-18 | No audio loading/error state in the UI | `engine.js` | Silent failure on slow networks | Visible state |
| TD-19 | Reference lesson and plan document named in project notes are absent | Section 2.4 | Unverifiable lineage | Restore or remove the references |
| TD-20 | Narration is a stand-in voice; the intended voice (Amazon Polly "Kajal") needs AWS credentials | `tools/make_voice.py` | Production voice not yet in the package | `aws configure`, then `python tools/make_voice.py --topic <dir> --provider polly --force` |
| TD-21 | The concept index (1 to n) is built in the core of `Reference/`, progress only since v1.6, but not in the older `electricity/` core | Section 27.13; the `electricity/` player has only the chapters list | Lessons based on `electricity/` show no progress numbers | Copy it into the `electricity/` core (Section 21), then `check_core.py --sync` each topic and rebuild |

---

## 24. Enforcement: making the standards actionable

A document does not enforce anything. Items marked **[EXISTING]** are built (the package validator, the core-drift check, the build gates, the whole-topic check and the browser test page in `tools/`); everything else is a recommendation, sized to the repository, and is not implemented until requested.

### 24.1 Today's reality
`poc/` has no git, no CI, no tests. The nearby `MyMercurie/.github/workflows/` holds deployment workflows only (`deploy-backend|frontend|ai-{qe,uat,prod}.yml`, start/stop services) — conventions to mirror, not SCORM checks. `MyMercurie/tests/activities` is a Playwright + TypeScript project that can host a lesson smoke test.

### 24.2 Recommended mechanisms

| # | Mechanism | Tool | Validation condition | Acceptance criterion |
|---|---|---|---|---|
| E1 | Version control | `git init` for `poc/` (or move into a repo) | Every change reviewed | Protected main branch |
| E2 | PR template | `.github/pull_request_template.md` containing Section 20 **and the Reference Pack template (1.6)** | Template present | PR cannot be opened without the checklist and the pack |
| E2a | Reference Pack check | CI step that fails when the PR body has no filled `## Reference Pack` section, or cites a `REF-` id missing from 25.2, or lists no reference lesson for a new topic | Pack present, ids valid | Zero failures; reviewers see the pack first |
| E3 **[EXISTING]** | Package validator | `tools/scorm_validate.py` (run by `build_zip.py`) | Run on every build and in CI | Zero errors; warnings = a reviewed list |
| E3a **[EXISTING]** | Core-drift check | `tools/check_core.py --topic <dir>` | Every shared core file identical to the reference, or an approved ADR override | Exit code 0; add as a required CI step |
| E3b **[EXISTING]** | Whole-topic check | `tools/check_topic.py --topic <topic folder>` | Three packages per part, content rules, 10 minutes, one voice, unique IDs, complete Reference Pack | Exit code 0 |
| E4 | Mock-LMS contract test | `tools/mock_lms.html` by hand today **[EXISTING]**; in CI **[PROPOSED]**: Playwright (reuse `MyMercurie/tests/activities` setup) | Call sequence equals 17.4; `suspend_data` valid JSON < 4000 | Passes for paths I, C, A |
| E5 | Lesson crawl | As E4: by hand today **[EXISTING]**; in CI **[PROPOSED]**: same Playwright project, using `E._solve` / `E._solveAct` | Counts per path 9/5, 7/7, 11/7; zero console errors; no `undefined`/`NaN` | Green on every PR |
| E6 | Lint | ESLint with `ecmaVersion: 5` for `lesson/assets/*.js` | No `eval`, no `let/const`/arrows, no direct `window.API` outside `scorm12.js`, no `cmi.completion_status` | Zero errors |
| E7 | Forbidden-string guard | A CI grep step | `API_1484_11`, `Initialize(` in 1.2 files; `cmi.` outside `scorm12.js` | Zero hits |
| E8 | Compatibility run | SCORM Cloud test import (or the production player) | Launch, complete, resume, exit | Result attached to the release PR |
| E9 | CI | GitHub Actions workflow (style of `MyMercurie/.github/workflows`) running E3–E7 on every PR | Required status check | Merge blocked on failure |
| E10 | Architecture decisions | `docs/adr/` (Section 21.4) | Section 21 PRs link an ADR | No contract change without an ADR |
| E11 | CODEOWNERS | Require the SCORM owner for `scorm12.js`, `build_zip.py`, manifest-related files | Reviewer is the owner **[TBC]** | Enforced by branch protection |
| E12 | Onboarding | Read this document, run a mock-LMS session, build and validate a package | Checklist signed in the first week | Onboarding checklist complete |

---

## 25. Glossary, references and the TBC register

### 25.1 Glossary
| Term | Meaning |
|---|---|
| **SCO** | Sharable Content Object: the launchable unit. Here one `index.html` per topic |
| **LMS** | Learning Management System that launches the package and stores the learner record |
| **RTE / API** | SCORM Run-Time Environment; in 1.2 the `window.API` object the LMS provides |
| **CAM** | Content Aggregation Model: the manifest and package rules |
| **`cmi.*`** | The SCORM data model elements read and written at runtime |
| **Suspend data** | A text blob the SCO stores so a later launch can resume |
| **Tier / path** | `I` Intensive, `C` Core, `A` Accelerate |
| **Hands-on moment** | A pause in the video that the learner must solve (tap, drag, scrub, custom) |
| **Activity** | A full-panel exercise after a scene |
| **Concept** | One numbered part of a topic: a main screen (27.3) plus any path-specific extra scenes that belong to it |
| **Concept index** | The row of numbers, 1 to n, that shows the learner's progress. It cannot be clicked (27.13) |
| **Introduction** | The unnumbered animated opening of a package: topic name and learning objectives (27.16) |
| **Checkpoint** | The practice-question hand-over to the platform |
| **POC** | Proof of concept: the first builds, made with the progress lock off |
| **Progress lock** | `E.LOCK=true`: the learner cannot go past the furthest point watched, but can go back (9.7) |

### 25.2 Reference register **[MANDATORY]**
The canonical list a Reference Pack (Section 1.6) draws from. **A pack may cite only entries that are in this register, or must add the new entry here in the same pull request.** Entries are never deleted; a replaced one is marked *superseded by*.

| ID | Type | Reference | Used for | Access |
|---|---|---|---|---|
| REF-S1 | R-SPEC | ADL, *SCORM 1.2 Run-Time Environment* (data model, API, error codes, vocabularies) | Sections 8, 9, 10 | Public ADL document **[TBC: store a copy or fixed link in the repository]** |
| REF-S2 | R-SPEC | ADL, *SCORM 1.2 Content Aggregation Model* (manifest, packaging, `adlcp:masteryscore`) | Sections 5, 6 | as above |
| REF-S3 | R-SPEC | IMS Content Packaging 1.1.2 (namespace `imscp_rootv1p1p2`) | Section 6 | as above |
| REF-S4 | R-SPEC | ADL, *SCORM 2004 4th Edition* documentation | Comparison in Section 4 only; **not** a build target today | as above |
| REF-L1 | R-LESSON | **Reference implementation:** `electricity/` — Class 10 Science Ch 11 Topic 1 (lesson source `electricity/lesson/`, config `electricity/topic.json`, shared tools `tools/`, package `electricity/C10_Science_Ch11_T1_Electric_Current_and_Circuit_SCORM12.zip`) | Engine, bridge, kit, voice approach, design, build | In the workspace |
| REF-L2 | R-LESSON | Class 9 Science Ch 3 SCORM lesson (`reference_ch3`) — the original look, voice and engine reference | Design and voice lineage | **Not in the workspace — TBC (2.4)** |
| REF-D1 | R-DOC | This document, with its version | All | `CLAUDE.md` |
| REF-D2 | R-DOC | Architecture decision records | Section 21 | `docs/adr/` (proposed, not yet created) |
| REF-C1 | R-SRC | Project image library (`Images/`) — the only source of lesson visuals; the previously rejected library must not be used | Rule 20 | In the workspace |
| REF-C2 | R-SRC | The topic's curriculum text and approved script (for Ch 11 T1: the NCERT Class 10 Science "Electricity" chapter and the supplied Topic 1 script) | Content | Per topic; the source file is named in the pack **[TBC: where source PDFs are kept]** |
| REF-C3 | R-SRC | The topic narration script (`narration/narration_script.json`, generated from the lesson file) | Voice | Per topic |
| REF-P1 | Implementation | `electricity/lesson/assets/scorm12.js`, `boot.js`, `engine.js` (persistence block), `kit.js` (`A.checkpoint`) | Bridge, resume, checkpoint | In the workspace |
| REF-P2 | Implementation | `tools/`: the files listed in Section 26.4 (shared; `electricity/tools/*` are thin shims) | New-topic scaffold, package and voice build, validation | In the workspace |

**Precedence when references disagree:** REF-S* (specification) → REF-D1 (this document) → REF-L* (reference lessons) → everything else. Disagreement is recorded in the pack and, if it exposes a defect, in Section 23.

### 25.3 TBC register — things this document could not verify

| # | Open point | Where it matters | Owner to confirm |
|---|---|---|---|
| T1 | Production LMS / player and how it launches packages | 3.2, 7.2, 12 | Platform owner |
| T2 | Upload and extraction service, storage, size limit | 7.2, 7.3 | Platform owner |
| T3 | Where learner attempts, progress and scores are stored; reporting | 13, 9.4 | Platform owner |
| T4 | Who consumes `mm:topic-complete` and `mm:practice-checkpoint`, and the host origin | 8.7, 14.2 | Platform owner |
| T5 | Practice-checkpoint question bank and marking | 10.1 | Platform owner |
| T6 | Whether reaching the end (not the button) should complete the lesson | 9.4, TD-09 | Product owner |
| T7 | Whether a score / pass mark is required | 10 | Product owner |
| T8 | Supported browsers and devices; accessibility audit | 11.5 | Product / QA |
| T9 | Whether the reflection text must be stored at all; data-protection policy | 14.2 S3 | Product / legal |
| T10 | Host CSP and iframe sandbox policy | 14.2 S4 | Platform owner |
| T11 | Approver role for architecture changes | 21.3 | Engineering lead |
| T12 | Manifest identifier pattern confirmed with the platform | 6.2 | Platform owner |
| T13 | Current location of the Class 9 Ch 3 reference lesson | 2.4, TD-19 | Project owner |
| T14 | LMS compatibility matrix | 17.5 | QA |
| T15 | Repository copy or fixed link for the ADL/IMS specifications (REF-S1 to S3) | 1.5, 25.2 | Engineering lead |
| T16 | Where curriculum source PDFs and scripts are kept (REF-C2) | 1.6, 25.2 | Content owner |
| T17 | Restore the Class 9 Ch 3 reference lesson (REF-L2) | 1.5, 25.2 | Project owner |

---

## 26. New-topic recipe: from this document and a reference package to a new SCORM package

This is the procedure that turns **this document + the reference lesson + a new topic's source material** into a new package with the same design, voice and methodology. Every command is run from `poc/`. The pipeline was proven on 2026-12-22: a scaffolded topic was built, voiced, validated, crawled on all three paths and run under a mock LMS, and behaved exactly like the reference (same call sequence, `completed`, own resume key `mm_c9_ch5_t1`). The throwaway topic was then deleted.

### 26.1 What you must provide **[MANDATORY]**

| # | Input | Why it cannot be skipped |
|---|---|---|
| 1 | **The reference lesson as a source folder** (`electricity/` with `lesson/` and `topic.json`) and the shared `tools/` folder. The zip alone is not enough: it holds the compiled lesson but not the tools or the narration script | The tools copy the shared core from it (`tools/core.json`) |
| 2 | **This document** (the rules, Section 27 is the design spec) | Standards and design |
| 3 | **The topic's source material:** the relevant NCERT textbook/edition, exact chapter and topic headings, page references, and the approved script | Names and curriculum scope must match NCERT exactly; invented or renamed headings are not acceptable (27.14) |
| 4 | **Approved project images** (`Images/`) and any approved new visual assets needed for the topic | Follow the 3D/cinematic visual standard in 27.9. If the library has no suitable asset, use the approved workflow to create or commission one and record its source and approval; do not use the rejected library |
| 5 | **Voice access:** AWS credentials for Polly "Kajal", or the free stand-in (`--provider edge`) | Same voice, rate and provider as the other topics |
| 6 | Python 3, Node, `pip install mutagen edge-tts`, a browser for testing | Build and test |

If only the reference **zip** is available: unpack it into a new empty folder (check names first; run Python with `-I`), take everything except `imsmanifest.xml` as `lesson/`, recreate `topic.json` (copy the fields from Section 6), and put the shared `tools/` beside it. Do this once, then keep the source folder.

### 26.2 Steps

| # | Step | Command / action | Done when |
|---|---|---|---|
| 1 | **Read** | Sections 1.6, 8, 9, 16, 17 and 27 of this document | You can say what the three paths and the hands-on kinds are |
| 2 | **Scaffold** | `python tools/new_topic.py --dir <folder> --class <n> --subject <Name> --chapter <n> --topic <n> --title "<Topic title>"` (add `--with circuit` only for a circuit-drawing topic, and `--part`/`--parts` for a split topic) | Three package folders exist: `<folder>/p01/core`, `accelerate`, `intensive`. Steps 3 to 9 are done in each one; `<package>` below means one of them |
| 3 | **Open the Reference Pack** | Fill `<package>/REFERENCE_PACK.md` as you work (Section 1.6) | Every reference named |
| 4 | **Plan the screens** | Fill `<package>/SCRIPT.md` (28.1), then map it to screens using the pattern in 27.3, and decide, per screen, the picture, the hands-on and the activity | A list: screen id, chapter name, lines, picture, hands-on, activity |
| 5 | **Write the lesson** | Edit `<package>/lesson/assets/topic<N>.js` (starts as a working skeleton): `TOPIC` config, then scenes in order | No `TODO-TOPIC` left |
| 6 | **Add pictures and figures** | Put optimised WebP/PNG from `Images/` into `lesson/assets/img/`; write figures in `lesson/assets/figs.js` that place those pictures (27.9); list each picture in `<package>/ASSET_INVENTORY.md` | Every visual is approved and listed |
| 7 | **Voice and build** | `python tools/make_voice.py --topic <package> --provider edge` (or `--provider polly` once AWS is set up). It extracts the script, voices changed lines, and builds the zip | `Built …zip … validator clean` |
| 8 | **Check everything** | `python tools/check_topic.py --topic <folder>` (includes the core check) | `0 error(s)`; any core drift must be fixed in the reference first, then `check_core.py --sync` |
| 9 | **Test** | Section 17: open each package in `tools/mock_lms.html`: crawl, mock-LMS run, resume, no console errors, no `undefined`/`NaN` text | Baseline recorded in the pack |
| 10 | **Close** | Fill the pack's baseline and evidence, tick the Section 20 checklist, open the pull request | Review |

### 26.3 What stays identical and what changes

| Stays identical (shared core, never edited per topic) | Changes per topic |
|---|---|
| `engine.js`, `kit.js`, `kitx.js`, `scorm12.js`, `mascot.js`, `boot.js`, `art.js`, `video.css`, `lesson.css`, fonts, logos | `topic<N>.js` (content and scene list) and its `TOPIC` block |
| Look and feel, controls, karaoke text, mascot, shell screens, resume and Finish topic; the path-choice screen remains part of the legacy reference only | `figs.js`, optional `circuit.js`-style libraries, `assets/img/*` |
| SCORM bridge, suspend-data shape, manifest generator, validator | `topic.json` (ids, titles, zip name) and `index.html` (generated) |
| Voice provider, voice and rate | Narration text and the generated clips |
| Activity and hands-on mechanics | Which ones each topic uses, and their content |

`kitx.js` also contains builders written for electricity (`K.slidersHand`, `K.switchHand`, `K.viewsHand`, `K.thinkHand`, `K.numericHand`). They are part of the core and may be used; a new subject that needs a new interaction **adds it to the reference core first** (Section 21), so every topic gets it, rather than editing a copy.

### 26.4 Tool reference
Every option, check and message is explained in `tools/README.md`.

| Tool | Purpose | Key options |
|---|---|---|
| `tools/new_topic.py` | Create the three packages of a topic (or of one part) from the reference | `--dir --class --subject --chapter --topic --title [--ncert-textbook --ncert-edition --ncert-chapter --ncert-pages] [--part --parts] [--paths] [--subject-short] [--with circuit]` |
| `tools/make_voice.py --topic <package>` | Voice every changed line, write `narration.js`, build the zip | `--provider polly\|edge` (required until the canonical voice is approved), `--force`, `--no-build` |
| `tools/build_zip.py --topic <package>` | Check, build and validate the package | `--allow-silent`, `--allow-placeholders` (work in progress only) |
| `tools/check_lesson.py --topic <package>` | Authoring rules: IDs, NCERT record, screens, narration, instructions, feedback, pictures | run by the build |
| `tools/check_time.py --topic <package>` | Estimate the learner's time and apply the 10-minute limit | `--detail`; run by the build |
| `tools/check_core.py --topic <package>` | Detect a forked core | `--sync` restores drifted files |
| `tools/check_topic.py --topic <folder>` | Release check: every package of the topic, then all of them against each other | `--draft` |
| `tools/scorm_validate.py <zip>` | Validate a package | exit 1 on errors |
| `tools/mock_lms.html` | Browser test: strict mock LMS, crawl, resume, finish, refused saves, no LMS | open through a local server |
| `tools/extract_lines.js <package>` | Print the narration lines as JSON | `--full` also prints scenes and activities |
| `tools/voice.json` | The one voice profile and whether it is approved (27.5) | edit only through Section 21 |
| `tools/timing.json` | Reading and response allowances for the time estimate (assumed values; correct them after timed runs) | — |
| `tools/core.json` | Which files are the shared core, and which topic is the reference | edit only through Section 21 |
| `<package>/topic.json` | All per-package values | see Section 6 |

### 26.5 Definition of done for a new topic
1. `build_zip.py` produced a release zip (not `_WIP`) for each package with **validator clean**.
2. `check_topic.py` reports **0 errors** (each core override has an approved ADR).
3. Each of the three independent packages (CORE, ACCELERATE and INTENSIVE) runs end to end and is tested separately; record the relevant counts as the topic's baseline; no console errors; no `undefined`/`NaN`; the narrator is never visible during a hands-on moment or activity.
4. Mock-LMS run shows the standard sequence (17.4) and `completed` after **Finish topic**; resume works; worst-case `suspend_data` measured.
5. The concept index shows progress and cannot be clicked in all three independent packages (27.13; numbering across packages: 28.6), and each package opens with its introduction (27.16).
6. Reference Pack complete; Section 20 checklist ticked.
7. Nothing was uploaded or published by the author; upload is the project owner's step.

### 26.6 Instructions for an AI assistant given this document and a reference package **[MANDATORY]**
Before authoring, apply the following additional non-negotiable requirements:
- Create three separate topic packages/scripts—CORE, ACCELERATE and INTENSIVE—according to Section 2.1a. Do not build one new package with three internal tiers. Do not decide learner assignment; backend/platform selection is outside the lesson author's scope.
- Apply the professional 3D/cinematic visual direction in Section 27.9 to every package, while preserving instructional accuracy, legibility and the approved project visual identity.
- Follow the complete hands-on and activity instruction standards in Sections 27.6 and 27.7. A student must never have to guess what an interaction asks them to do.
- Use the one globally approved Indian English voice profile in Section 27.5 for all narration. Do not independently choose or vary voices by package, grade or topic. If the canonical production voice has not been confirmed, flag this as a required project-owner decision before bulk voice generation.
- Use the exact NCERT chapter and topic names and sequence required by Section 27.14. Do not paraphrase, rename, reorder or invent official chapter/topic headings.
- Keep each independent SCORM package at or below 10 minutes of estimated learner completion time, including narration, on-screen reading, interactions, feedback and transitions, as defined in Section 27.15.
1. **Do not modify shared core files.** Work only in the new topic's `topic<N>.js`, `figs.js`, `img/`, `topic.json`, Reference Pack. If the core must change, stop and propose it (Section 21). The concept index (27.13) is core work: if the supplied reference lesson does not have it yet, say so and propose the core change first. Do not leave it out silently and do not build a topic-local copy.
2. **Use only the supplied script and curriculum.** Split narration into sentences; do not add facts. If the script is missing or ambiguous, ask.
3. **Use approved visuals and the visual workflow in Section 27.9.** Reuse suitable project-library assets; where they are insufficient, create or commission topic-appropriate 3D/cinematic assets through the approved workflow and record approval. Do not use the rejected library.
4. **Follow the design and methodology in Section 27 exactly**: use the approved screen pattern, create three independent packages (CORE, ACCELERATE and INTENSIVE), apply the appropriate package-specific pedagogy, use the same hands-on and activity standards, and use the one globally approved voice profile. Do not add an in-package path chooser to a new standalone package.
5. **Run the commands in 26.2 yourself and report real output**: validator, core check, path crawl, mock-LMS log. Never claim a check passed without running it.
6. **Do not upload, publish or share the package.**
7. **Treat unknowns as TBC** and list them in your report; do not invent identifiers, source pages or platform behaviour.
8. **Finish with the definition of done (26.5)**, item by item, with evidence.

### 26.7 Honest limits
The tools scaffold, build, voice and validate. They do **not** write the lesson, choose pictures, draw figures, invent interactions or decide pedagogy. Those are authoring steps, done to Section 27 and reviewed by a person. A new topic is a first draft until the path crawl and a human review have passed. Topics in other subjects (biology, maths) may need new figures and, occasionally, a new interaction type added to the core.

---

## 27. Design and methodology specification

What makes a package "the same" as the reference. These values are **[MANDATORY]** for every topic unless a decision (Section 21) changes them. They describe the reference lesson as built and verified.

### 27.1 Visual identity
| Item | Value |
|---|---|
| Colour tokens (`video.css` `:root`) | forest `#084734` (primary and text), forest-2 `#0d5c44`, night `#04281d`, gold `#ffbd00` (highlights, "YOUR TURN"), star/red `#ee1e4a` (wrong, emphasis), ivory `#f6f6f1`, ink `#14231d`, muted `#5d6b64`, line `#e4e6de`, ok `#1f9d55`, leaf `#e9f3e4`, sky `#2a6fdb` |
| Fonts | Inter 400/600/700/800 (all text), Kalam 700 (handwritten accents). Self-hosted WOFF2 in `assets/fonts/` |
| Stage | 1920 × 1080, scaled to the window like a video; background soft white-to-ivory radial |
| Brand | MyMercurie logo bug top-right (`logo_green.png`; white on dark backgrounds) |
| Style | Clean educational look, rounded cards, pill labels (`A.tag`), arrows in forest or gold |

### 27.2 Screen regions (stage coordinates)
| Region | Position and rule |
|---|---|
| Art area | SVG `viewBox 0 0 1200 800`, drawn at stage offset (160, 100). Everything pictorial stays inside it |
| Cards | On the right; art that must stay visible has x < 1160 |
| Captions | Bottom centre, max width 1080 px, always the exact narration text (CC toggle) |
| Spoken-text screen | Big centred words (68 px) on the opening scene, at most **two lines** at a time; each word turns forest-green with a small pop as it is spoken; the picture is hidden while it shows |
| Hands-on bar | Yellow "✋ YOUR TURN" bar at the bottom (`left 360, bottom 96, width 1200`); hints and feedback appear **inside the bar**, never as a floating bubble |
| Activity panel | Full panel with a kind label ("Activity n · Sort and classify"), title, body, foot with message, **Rewatch**, **Check**, **Continue** |
| Narrator | Female cartoon mascot bottom-right with lip-sync; hops to bottom-left if a card would cover her; waves on the title screen. **[AMENDED v1.5]** New packages use the approved mascot as a face-and-head badge with the hat, no body (28.4) |
| Controls | Seek bar with hands-on and activity markers, play/pause, back 10 s, chapters, captions, speed, music, mute, full screen |
| Concept index | Horizontal row of numbers, 1 to n, in the top strip above the art area (y 24 to 80, starting at x 160), clear of the logo. Stays visible above activity panels. Shows progress, not clickable (27.13) |

### 27.3 Lesson methodology: the screen pattern **[MANDATORY]**
A topic is 6 to 10 screens plus the end screen, in this order of intent. Reference lesson (Ch 11 T1) shown as the example.

| # | Intent | What it does | Reference example |
|---|---|---|---|
| – | **Introduction [ADDED v1.6]** | The topic name, then the learning objectives, animated. Not numbered, 20 seconds at most (27.16) | – |
| 1 | **Hook: why it matters** | Real-life links; opens with the big spoken-text screen; a tap-to-explore hands-on | Why electricity matters (four tap panels) |
| 2 | **Observe a concrete case** | A familiar object/phenomenon; a **predict** hands-on, then the learner tries it | The torch and its switch |
| 3 | **Name the concept** | Definition shown as a card while the voice states it | "Electric circuit" |
| 4 | **Classify / apply** | A sort, pick or label activity on the concept | Open or closed circuit (sort 4 cards) |
| 5 | **Clear a misconception** | A comparison that corrects the usual error | What is actually flowing (conventional vs electron flow) |
| 6 | **Quantity and formula** | Build the idea, then explore the relationship with sliders or scrubbing; unit conversions | Current as rate of flow, I = Q/t |
| 7 | **Worked example** | Solve a textbook example step by step, then the learner solves a similar one | Worked Example 11.1 |
| 8 | **Real-world tool/application** | Hands-on with the apparatus or application | The ammeter in series |
| 9 | **Recap and bridge** | Key-takeaway card, then a question that leads to the next topic | Topic complete |

Not every subject needs every row, but the order, the hook, the predict-then-try step and the recap-and-bridge are mandatory. Each screen has a chapter name (shown in the chapters list). Each screen is also one numbered concept in the concept index (27.13). Target length: about 8 to 12 minutes including interactions (`TOPIC.minutes`).

### 27.4 The three paths
Every path covers the **full** topic and the same learning outcomes; they differ in help and challenge.

| Path | Code | Name | What differs |
|---|---|---|---|
| Intensive | `I` | Seedling | Extra guided scenes (`<id>_i`), hints visible from the start, activities split into smaller steps (for example sort in two halves), guided fill-in-the-blank |
| Core | `C` | Sapling | The baseline: watch, explore and practise |
| Accelerate | `A` | Canopy | Everything in Core plus extra challenge scenes (`<id>_a`): "where could it break?", deeper reasoning, harder numeric tasks, HOTS questions |

Mechanics: a scene is limited to paths with `tiers:['I']` etc.; a hands-on with `tiers:[…]`; activity text per path as `{I:…, C:…, A:…}`; an activity per path as `activity:{I:'a',C:'b',A:'c'}`. The learner picks the path on a "Choose your path" screen, or the host presets it with `cmi.launch_data = "tier=intensive|core|accelerate"` (or `?tier=`).

**Target for new content:** the three learning experiences are authored and delivered as three independent packages (Section 2.1a), not as three selectable tiers inside one new package. The mechanics above describe the existing reference implementation only. Do not add a path-choice screen to a new standalone pathway package unless the platform team explicitly requires it for a documented compatibility reason. The platform/backend team owns learner-to-package assignment and launch selection.

### 27.5 Narration and caption style

**Global voice standard — one approved voice across MyMercurie [MANDATORY]**
- Select one high-quality, natural Indian English voice that is clear, warm, confident and easy for school learners across India to understand. It should sound like an engaging, professional educator—not an exaggerated character, a newsreader or a synthetic/robotic announcer.
- The selected voice is a **global MyMercurie standard**: the same provider, voice ID/name, language/locale, speaking rate, pitch/style settings and pronunciation conventions must be used for every package, every pathway, every grade, every subject, every chapter and every topic.
- Do not select a different voice for CORE, ACCELERATE or INTENSIVE. Do not change voices to make one pathway sound younger, more advanced or more remedial. Differentiate the instructional writing, not the speaker identity.
- Choose and approve the canonical voice once using a representative sample containing explanations, questions, Indian names, subject terminology, numbers, units, symbols and abbreviations. Record the exact provider, voice ID/name, locale, rate and any pronunciation dictionary in the global project configuration and Reference Pack.
- Once approved, lock the voice profile. Any proposed provider/voice/rate change is a global change and requires review under Section 21; do not make topic-local voice changes.
- If the preferred provider is temporarily unavailable, do not silently substitute another voice. Use only an explicitly approved fallback, and record the exception. Restore the canonical voice when available. Existing reference settings (Amazon Polly “Kajal”, en-IN, +12%; Edge `en-IN-NeerjaExpressiveNeural`, +12% as a stand-in) are reference facts, not permission to mix voices across lessons. The project owner must confirm which profile is the canonical production voice. The profile and its approval are recorded in `tools/voice.json`.

| Rule | Detail |
|---|---|
| One caption = one narration clip | `lines[]` of a scene; clip key `<sceneId>_<n>` |
| Spoken, sentence-split | Written to be heard, one to three short sentences per line (about 35 words at most); no abbreviations the voice cannot read |
| Say numbers and symbols in words | "zero point five ampere", "I equals Q by t", "ten multiplied by sixty" |
| Teacher voice | Warm, direct, "you"; asks the question before giving the answer; closes with a link to what comes next |
| Same voice everywhere | Provider, voice and rate recorded in the Reference Pack (reference: Amazon Polly "Kajal", en-IN, +12 %; stand-in until AWS exists: Edge `en-IN-NeerjaExpressiveNeural`, +12 %). Never mix voices within a course |
| Captions equal narration | Never edit captions without regenerating the voice (rule 21) |
| Timing | A scene's timing follows the clip lengths (line start 1.4 s after scene start, 0.9 s gap between lines, 1.6 s tail, 1.0 s if an activity follows). Without clips, 2.15 words per second is estimated |

### 27.6 Hands-on moments (inside the video)
The video pauses until the learner acts, then plays on.

| Kind | Use | Defined in the scene as |
|---|---|---|
| `tap` | Tap the right spot(s) on the picture | `{tap:<lineIndex>, prompt, spots:[[x,y,r,ok,msg,label],…], win, miss, onTap}` |
| `drag` | Drag an item onto a target | `{drag:<lineIndex>, item:[x,y,html,tag], spots:[…]}` |
| `scrub` | Drag a slider that drives the animation forward | `{scrub:<lineIndex>, prompt, labels}` |
| `custom` | Anything else: predict (`K.choiceHand`), switch (`K.switchHand`), sliders (`K.slidersHand`), views (`K.viewsHand`), think (`K.thinkHand`), numeric (`K.numericHand`) | `{custom:<lineIndex>, …}` or the `K.*Hand` helper |

Rules: opens 0.45 s before its line; prompt is one short imperative sentence; **a wrong answer never ends the moment** (hint in the bar, retry); a right answer shows a short confirmation then the video continues automatically; the **narrator is hidden**; on tap moments the target highlights appear after the second miss or after 7 s (12 s on Accelerate), and from the start on Intensive; every hands-on has a `miss` message so the bar never shows an empty or `undefined` text. A hands-on may be limited to some paths.

**Mandatory learner guidance for every hands-on moment**
- Every hands-on moment must be self-explanatory to a student encountering it for the first time. Never assume the learner will infer the task from an icon, highlighted object or control.
- Write the complete learner-facing instruction in clear, age-appropriate language. State the action, the object/control to act on, the intended target and, where relevant, the order of actions.
- For multi-step or unfamiliar interactions, break the task into numbered or sequential steps. Keep the relevant instructions visible while the learner acts; do not rely on a brief pop-up that disappears before the task is completed.
- Where the mechanic is new, provide a short visual demonstration or guided first attempt before independent interaction.
- Make the interactive affordances obvious: show what can be tapped, dragged, moved, selected, typed into or adjusted. Use clear labels and visual cues; do not rely on colour alone.
- Specify the exact response for correct, incorrect, partial and incomplete actions. A wrong action must give a useful, specific hint that tells the learner what to try next; do not use only “Wrong”, “Try again” or unexplained error symbols.
- Provide progressive support appropriate to the package: more explicit step-by-step scaffolding in INTENSIVE, concise prompts and balanced support in CORE, and clear task framing with greater independence in ACCELERATE.
- The narrator must not speak over an active hands-on moment or activity. If an instruction needs narration, deliver it before the interaction begins and keep the essential instruction available on screen during the task.

### 27.7 Activities (after a scene)
| Helper | Activity |
|---|---|
| `K.sort(id,{bins,items,…})` | Drag cards into boxes |
| `K.pick(id,{items,…})` | Tap every statement that belongs |
| `K.order(id,{items,…})` | Put steps in order |
| `K.label(id,{points,…})` | Drag labels onto a picture |
| `K.choice(id,{options,…})` | Single answer |
| `K.numeric(id,{rows,…})` | Typed numbers, with `seq:true` to reveal rows one by one, unit and tolerance checks |
| `A.reflect` | Ungraded free-text reflection (≤ 400 characters) |

Rules: feedback is specific to the mistake (`why`, `hint`, `bad`); after success the lesson **carries on by itself** after a short read time ("Carrying on in Ns…" with a **Continue now** button); every activity has **Rewatch**; the narrator is hidden.

**Mandatory activity instruction standard:** Every activity panel must tell the learner, in complete and explicit language, (1) what the task is, (2) exactly what to do, (3) which objects or controls to use, (4) where or in what order to act, and (5) what counts as completion. A short label such as “Sort the cards” is insufficient if the learner needs to know the sorting rule. State the actual rule. For example, name the categories and explain what makes an item belong in each category. For sequencing, state what is being ordered and the basis for the order. For labelling, identify what each label represents or where it should be placed. For numeric tasks, state what value to calculate or enter and the expected unit. Demonstrate unfamiliar mechanics before asking the learner to perform them. All instructions and feedback must be authored verbatim in the script.

### 27.8 Title, path choice and end screens
**[ADDED v1.6]** **Start the lesson** opens the introduction (27.16). Title: kicker, big title, one-sentence hook, **Start the lesson**, **↻ Resume from m:ss** (when suspended), meta chips (minutes, hands-on moments, activities, captions), the approved guide character if used, and a hero picture. In the legacy reference, this is followed by "Choose your path" if no path was preset. For the target three-package model, each package is already a specific pathway and must not show an in-package pathway chooser; the platform/backend selects which package to launch. End: "Topic complete" badge, key takeaways, next topic (**[AMENDED v1.5]** the next part when a topic is split into parts), **Finish topic** (the only action that writes `completed`), **Watch again**, **Chapters**.

### 27.9 Visual rules **[MANDATORY]**
**Professional 3D and cinematic visual direction for every package**
- Every new CORE, ACCELERATE and INTENSIVE package must use a consistent, premium visual direction built around professional, high-quality 3D imagery and cinematic composition. Use this treatment for the topic's key scenes and concept-bearing visuals; do not rely on generic stock-photo collages, flat clip-art or decorative filler.
- Visuals should have purposeful composition, realistic materials and proportions, considered lighting, depth, clean backgrounds and clear focal hierarchy. The result should feel polished and engaging for school learners while remaining academically credible.
- Use 3D renders, cinematic illustrations or carefully art-directed visual assets where they genuinely help explain the concept. Do not force cinematic effects onto diagrams, equations, labels or interfaces where clarity is more important.
- Scientific, mathematical and technical diagrams must remain accurate, legible and unambiguous. Labels, arrows, scale, direction and component relationships must never be sacrificed for visual drama.
- Maintain a coherent MyMercurie visual identity across CORE, ACCELERATE and INTENSIVE, and across all grades, subjects, chapters and topics. Package-specific differences may change the instructional scene or level of detail, but must not make the three packages look like unrelated products.
- Reuse approved project-library assets where suitable. If the library does not contain an asset that meets the topic's instructional and visual needs, create or commission a new 3D/cinematic asset through the approved workflow and record its source and approval. Do not silently substitute an unsuitable image or invent a technical diagram.
- Each package must include a package-specific visual/asset inventory with asset IDs, intended screen use, composition, labels, variants and accessibility descriptions.

1. Reuse suitable approved pictures from the project image library (`Images/`), optimised to WebP/PNG in `assets/img/`). Where the library is insufficient, create or commission new assets through the approved workflow in this section. The previously rejected library must not be used.
2. Diagrams that need parts (for example circuits) are **assembled from the library's part pictures** plus plain drawn lines (the library has no straight-wire image). No redrawn replacements for pictures that exist.
3. Pictures are placed by a figure function in `figs.js` returning an SVG string on 1200 × 800; animated parts are a pure function of time, so seeking always shows the right frame; static pictures are separated from the animated layer with `<!--dyn-->` (`K.put`).
4. Open diagrams with room to breathe: one idea per picture, big parts, labels short and never on top of wires, captions, cards or the hands-on bar. A student must understand a diagram at one glance.
5. Orientation follows the learner's expectation (for example a torch is shown horizontally in interactive moments).
6. Hands-on and activity visuals sit inside the art area; cards use x ≥ 1160.

### 27.10 Mascot and sound
**[AMENDED v1.5]** For the approved mascot's crop, badge and visibility in new packages, see 28.4.

Narrator visible only during narration on content screens; hidden during hands-on moments, activities and the front screens. Sound effects (`E.sfx`: pop, ding, no, tada) and soft background music with a toggle.

### 27.11 Progress policy
**[AMENDED v1.7]** The progress lock is on (`E.LOCK=true`). A learner cannot skip ahead with the seek bar, the arrow keys or the chapters list, and can go back at any time to what they have watched (Section 9.7). The concept index numbers never move the lesson (27.13).

### 27.12 Accessibility baseline
Every control has an `aria-label`; captions are an `aria-live` region; keyboard: Space, ←/→, `c`; captions toggle; reduced-motion is respected for panel animations; the spoken-text screen is `aria-hidden` because captions carry the same text. Wider audits are **[TBC]** (Section 11.5).

### 27.13 Concept index, 1 to n: progress only **[MANDATORY] [AMENDED v1.6]**
**Status: built in the shared core of `Reference/`; not yet in the older `electricity/` core (TD-21).** The numbers show learners how far they have come. **They are not a way to move through the lesson: a learner must not be able to skip by clicking, tapping or selecting a number.**

**What is numbered**
1. Each main screen of the topic (27.3) is one concept, numbered from 1 in lesson order. The recap is included. The title, path-choice, introduction (27.16) and end screens are not numbered.
2. The first scene of each concept carries its short title, for example `concept:'Electric circuit'`. Following scenes without a `concept` title, including `_i` and `_a` extras, belong to the same concept. The numbers therefore mean the same thing on all three paths.
3. The number *n* is counted from the scene list. Never type it by hand.
4. The chapters list stays, and shows the same numbers and titles from the same data. It opens only chapters the learner has reached (9.7) **[AMENDED v1.7]**.

**What the learner sees**

| Item | Rule |
|---|---|
| Visibility | Always on screen during the lesson, including hands-on moments, activities and the end screen. Hidden on the title and path-choice screens and during the introduction |
| Label | The number; the concept title appears when the pointer rests on it, and in the chapters list |
| Behaviour | None. No click, tap, keyboard focus, hand cursor or hover effect that suggests a button |
| Current | Forest `#084734` fill, white number, gold `#ffbd00` ring |
| Completed | Leaf `#e9f3e4` fill, forest number, small tick |
| Not completed | White fill, forest number, line `#e4e6de` border |
| Size | 56 px on the stage. If the row does not fit, it keeps the current number in view |

A concept is **completed** when it has played to its end and all its hands-on moments and activities on the chosen path are finished. Jumping past a concept does not complete it.

**How it follows the lesson**
1. The current number moves by itself as the video plays. It also follows the seek bar, the chapters list, **Rewatch** and **Resume**.
2. A number gets its tick only when its concept is completed, as defined above.
3. The index never changes the lesson position, the learner's answers or the LMS status. Only **Finish topic** writes `completed` (Section 9.4).
4. Completed marks are saved in the `seen` key (Section 9.2). An older attempt without `seen` still resumes; its marks start empty.

**Accessibility:** the index is a list labelled "Concepts", not a set of buttons. Each item is labelled for example "Concept 3 of 10: Electric circuit, completed", with `aria-current="step"` on the current one. Items cannot take keyboard focus. State is never shown by colour alone.

**Where it is built:** once, in the shared core of the reference lesson (`engine.js`, `video.css` and, where needed, `boot.js`), then synced to every topic. A topic supplies only its `concept` titles. Packages already uploaded get the index only after they are rebuilt and uploaded again.

### 27.14 NCERT chapter and topic naming **[MANDATORY]**
- Every class, subject, chapter and topic name displayed in the SCORM package, its title screen, concept index, navigation, metadata and package naming must align strictly with the relevant NCERT textbook and the edition specified for the project.
- Preserve the official NCERT chapter number, chapter title, topic/subtopic heading and their sequence exactly. Do not paraphrase, shorten, modernise, embellish, reorder or invent chapter or topic names.
- Use the NCERT textbook as the source of truth. Record the textbook title, class, subject, edition/reprint year, chapter, exact heading and page range in the Reference Pack.
- If a lesson needs smaller internal concepts that are not named as headings in NCERT, retain the exact NCERT chapter/topic title as the parent label. Internal screen/concept labels may be concise and learner-friendly, but must not be presented as official NCERT topic names or alter the prescribed sequence.
- If the supplied script, source material or reference lesson conflicts with NCERT naming or sequence, do not silently reconcile it. Flag the discrepancy for the content owner and wait for confirmation before authoring.

### 27.15 Maximum package duration: 10 minutes **[MANDATORY]**
- **Each independent SCORM package must have an estimated total learner completion time of no more than 10 minutes.** This limit applies separately to CORE, ACCELERATE and INTENSIVE. No package may exceed 10 minutes.
- Estimate the complete learner experience, not just the narration/audio runtime. Include narration, on-screen reading, demonstrations, learner response time for hands-on moments and activities, feedback, transitions and the recap when included.
- Record the estimated total duration for each package in its title-screen metadata and Reference Pack. Validate the estimate by timing a representative end-to-end learner run for each package, including completion of its interactions.
- Design each pathway to fit the limit through concise explanations, purposeful visuals and focused activities. Do not simply accelerate the narration, remove essential NCERT learning outcomes, omit necessary instructions or reduce feedback quality to meet the limit.
- The three packages may use different pacing and activity counts, but each must independently remain within the 10-minute cap while covering the same essential prescribed topic outcomes.
- If the complete essential topic cannot be taught responsibly within 10 minutes, stop and raise the scope decision with the content owner. Do not silently exceed the limit or split/relabel the NCERT topic without approval.

### 27.16 Introduction: topic name and learning objectives **[MANDATORY] [ADDED v1.6]**
Every package opens with a short animated introduction. It plays when the learner presses **Start the lesson**, before SCREEN 01.

| Item | Rule |
|---|---|
| Content | First the topic name: the exact NCERT heading (27.14) and, in a split topic, the part number and part title. Then two or three learning objectives |
| Length | **20 seconds at most**, from its first frame to the start of SCREEN 01, measured with the recorded voice. Aim for 18 or less, so that a change of voice does not take it over the limit. It counts towards the 10 minutes (27.15) |
| Animation | One clear movement at a time: a picture of the topic arrives, the title builds, then each objective appears as the voice names it, with its own picture. Follow 27.9. With reduced motion set, everything appears without movement (27.12) |
| Wording | From the script. If the script has no introduction, write the objectives from its "Learning objective" fields in short learner language, one line each, and list them in the Reference Pack as added wording |
| Voice and captions | Narrated in the MyMercurie voice, with captions (27.5) |
| Numbering | None. It is not a concept, so the concept index is hidden until SCREEN 01 (27.13) |
| Interaction | None: no hands-on moment and no activity |

In the lesson file it is the first scene, marked `intro:true`, with no `concept` title. `check_lesson.py` stops a build without it and `check_time.py` stops one that is longer than 20 seconds.

---

## 28. Short scripts and the three-package build **[ADDED v1.5]**

Everything in this section was added in version 1.5. It applies to every new CORE, ACCELERATE and INTENSIVE package for every class, subject, chapter and topic. It explains how to turn a short script into a package, so that scripts can stay short and readable and every technical rule lives here, in this one master document. Apart from the practice question-bank rules, nothing in Sections 1 to 27 is removed or weakened; where this section changes a rule for the three-package model, the original rule is kept and marked **[AMENDED v1.5]** with a pointer here.

### 28.1 What a short script contains **[MANDATORY]**
Each package has its own short, editable script (one file per package). A topic that is longer than the 10-minute cap (27.15) is split into parts, as the Master Prompt allows, and each part has three scripts: CORE, ACCELERATE and INTENSIVE.

| Script field | What the developer builds from it |
|---|---|
| Header (grade, subject, chapter, topic, part, package ID, NCERT reference, estimated time, opening hook) | The title screen (`SCR00`) and the package metadata. The opening hook is the title screen's one-sentence hook. The estimated time goes on the title-screen chip and into the Reference Pack (27.15) |
| Note for the development team (optional, in the header) | A package-specific build instruction. It overrides a default in this section only for that package |
| SCREEN nn – title | One main screen. The title is the chapter name in the chapters list and the concept title in the concept index (28.6) |
| INTRODUCTION (optional) **[ADDED v1.6]** | The introduction's narration and on-screen text (27.16). Without it, the developer writes the introduction from the header and the learning objectives |
| Learning objective | **[AMENDED v1.6]** The full text is not shown to the learner. It is the source for the short objectives in the introduction (27.16), and is used for review and the Reference Pack |
| Narration | Each paragraph is one narration clip and one caption entry, in order. Record exactly these words, with numbers and symbols spoken as words (27.5) |
| "(The learner's turn opens here…)" | The hands-on moment opens at this point; narration stops and continues only after the correct response (27.6) |
| On-screen content | All on-screen text, verbatim. A label before the colon (Heading, Instruction, Rules card, Task 1, Options and so on) names the element; the text after it is what the learner reads |
| Visual placement and Visual description | The asset brief for that screen's picture or animation. `[INSERT IMAGE nn]` belongs to SCREEN nn |
| Interaction (type, learner action, expected response) | The hands-on moment or activity, its controls and its correct answer |
| Feedback | The exact text for each response, verbatim. A label without quoted text describes what the screen does (for example "returns to its place") |
| Hint | The exact hint text. When it appears is set by 28.5 |
| Completion | The rule that completes the screen |
| FINAL SCREEN – Part Complete (or Topic Complete) | Two screens: the recap screen (narration and recap cards), then the end screen (key takeaways, next part or topic, **Finish topic**) (27.8) |

Scripts do not contain frame codes, coordinates, animation timings, hint timers or keyboard rules. Those come from this section and Section 27. If a script and this document disagree, follow the script for content and wording, follow this document for technical behaviour, and flag the conflict to the content owner.

### 28.2 Deriving IDs from a short script **[MANDATORY]**
Package, screen, narration, activity and asset IDs follow the Master Prompt (Section 13) on top of Section 16.2. From a short script they are derived like this:

| Item | Rule |
|---|---|
| Package | As in the script header, for example `MM_C<grade>_<subject>_Ch<nn>_T<nn>_P<nn>_<CORE|ACC|INT>` |
| Title screen | `<PACKAGE>-SCR00` |
| Introduction **[ADDED v1.6]** | `<PACKAGE>-SCR00-INTRO`, narration `<PACKAGE>-VO-INTRO-A`, `-B` |
| Main screens | SCREEN 01, 02 … are `<PACKAGE>-SCR01`, `-SCR02` … |
| Final screen | Recap is `-SCRnn` and the end screen is `-SCRnn+1` |
| Narration | Each narration paragraph of a screen is `<PACKAGE>-VO-SCRnn-A`, `-B`, `-C` … in order |
| Activities | Each screen with an interaction is `<PACKAGE>-ACT-SCRnn` |
| Assets | `<PACKAGE>-AST-001` … in screen order. Assets shared by every package of a topic are topic masters `MM_C<grade>_<subject>_Ch<nn>_T<nn>-MST-nn`; assets shared by the three packages of one part are part masters `…_T<nn>_P<nn>-MST-nn` |
| Zip and manifest | Section 16.2 naming with the part and package added, for example `C<grade>_<Subject>_Ch<n>_T<n>_<Topic_Title>_P<nn>_<CORE|ACC|INT>_SCORM12.zip`, manifest identifier `MM_C<grade>_<Subj>_Ch<n>_T<n>_<Topic_Title>_P<nn>_<CORE|ACC|INT>_Video` **[PROPOSED until confirmed by the platform team]** |

Never reuse an ID for a different item. Check uniqueness across all packages of a topic before build.

### 28.3 Screen frames **[RECOMMENDED]**
Build every screen on one of these frames. They use the regions in 27.2 and the colours in 27.1.

| Frame | Use | Layout |
|---|---|---|
| F1 Lesson | Teaching screens | Art area 1200 × 800 at (160, 100); cards on the right (x ≥ 1160) and above the captions; captions bottom centre; concept index strip at the top |
| F2 Hands-on | Teaching screens with a learner's turn | F1 plus the yellow "✋ YOUR TURN" bar with the instruction, hint and feedback inside it; captions hidden while the bar is open |
| F3 Activity | Activities | Centred panel over the dimmed art area: kind label, title, instruction block, work area, **Rewatch**, **Check**, **Continue**; concept index stays visible |
| F4 Spoken text | An "Opening line" in the script | Picture hidden; the line shown large and centred (27.2); captions hidden (27.12) |
| F5 Title | Title screen | Forest-green top band, ivory body, hero picture, **Start the lesson**, **↻ Resume**, meta chips (27.8) |
| F5a Introduction **[ADDED v1.6]** | Introduction (27.16) | Full-screen topic picture; topic name large and centred, then moved to the top; two or three objective cards in a row; captions, mascot and logo as in F1; no concept index |
| F6 End | End screen | Forest-green "Topic complete" band, key takeaways card, next part or topic card, buttons (27.8) |

Animation words in a visual description ("appears", "builds", "glows") mean a short, clear animation. Use a 0.3 s fade or slide for cards and a 0.4 s fade between screens, keep animated parts a pure function of time (27.9, rule 3), and show end states at once when reduced motion is set (27.12).

### 28.4 Logo and mascot **[MANDATORY]**
**Logo.** Use only the approved MyMercurie logo file. A logo is visible on every screen, including hands-on moments and activities, and never overlaps the concept index.

| Background | Variant |
|---|---|
| Forest-green band (title and end screens) | Full logo, white wordmark with M mark, in the band |
| Ivory or light screens | M mark alone, forest green with red star, top-right |
| Dark screens | M mark alone, yellow with red star, top-right |
| Golden-yellow band | Full logo, forest-green wordmark |

**Mascot.** Use only the approved mascot file, cropped to the **face and head with the hat**: no body, neck, hands or props. The mascot has no name; scripts call it "Mascot". Show it as a round badge (about 220 px, forest-green ring, ivory fill) in the bottom-right corner, moving to bottom-left if a card would cover it. Expressions: smiling at rest, talking during narration, delighted on success. It is visible on the title screen, during narration and on the end screen, and hidden during hands-on moments and activities (27.6, 27.7, 27.10). Lip-sync to the narration voice is **[TBC]** until the project owner confirms it.

### 28.5 Interaction timing and support by package **[MANDATORY]**
These defaults apply to every hands-on moment and activity in the three-package model. They extend the tap-moment rule in 27.6.

| Item | CORE | ACCELERATE | INTENSIVE |
|---|---|---|---|
| When the hint appears | After the second wrong try, or after 7 s without a correct action | After the second wrong try, or after 12 s | From the start |
| Prompt when the learner stops mid-task | The script's "stopped" or "no answer yet" feedback, after 7 s | The same, after 12 s | The same, after 7 s |
| Response-time allowance used in time estimates | Standard | About 15 % shorter | About 25 % longer |

Other rules:
- A wrong answer never ends a turn. The hint shows and the learner tries again (27.6).
- Every drag activity (sort, order, match, pair) must also work by keyboard: Tab to a card, Space to pick it up, arrow keys or Tab to a target, Space to drop. Scripts do not repeat this.
- Feedback and hint text are used exactly as written in the script. Do not add generic "Wrong" or "Try again" messages (27.6).

### 28.6 Concept index in a short-script package **[MANDATORY]**
The concept index (27.13) numbers SCREEN 01 to the last main screen, then the recap, in script order. The title, introduction and end screens are not numbered. The numbers show progress and cannot be clicked. Each number's title is the screen title in the script. In the three-package model each package has its own index; the numbers do not have to match across CORE, ACCELERATE and INTENSIVE, because each package is launched on its own.

### 28.7 Timing and re-timing **[MANDATORY]**
- Estimate each package's time as: narration time (from clip lengths, or 2.15 words per second with the gaps in 27.5) + reading time for on-screen text + response-time allowances for each hands-on moment and activity (28.5) + feedback and transitions.
- Show the estimate in the script header and on the title-screen chip. Re-time the package whenever narration, an interaction or the screen list changes, and after the voice is recorded. Every package must stay at or under 10 minutes (27.15). If a change would take it over, raise it with the content owner; do not speed up the voice or cut instructions to fit.

### 28.8 Narration written with digits **[MANDATORY]**
Scripts write numbers and symbols as digits so reviewers can check the maths (for example 35², √81, 2 × 3). The recorded narration and the captions say them in words (27.5): "thirty-five squared", "the square root of eighty-one", "two times three". Keep captions equal to the recorded narration.

---
*End of document. Change this file only through a reviewed pull request that follows Section 20.*
