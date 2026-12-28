# SCORM package workflow

The full rules are in [SCORM_DEVELOPMENT_GUIDELINES.md](SCORM_DEVELOPMENT_GUIDELINES.md). Make three packages for every topic: **Core**, **Accelerate** and **Intensive**.

```mermaid
flowchart TD
    A["1 · Get the script, NCERT pages and pictures"] --> B["2 · Create the topic folder"]
    B --> C["3 · Write the lesson"]
    C --> D["4 · Add the voice and build the package"]
    D --> E["5 · Test it"]
    E --> F["6 · Add it to the Claude project"]
    F --> G{"7 · Claude check passed?"}
    G -- No --> C
    G -- Yes --> H["8 · Team review"]
    H --> I["9 · Project owner uploads it to the LMS"]
```

## Steps 6 and 7: the Claude check

Every finished package goes into the team's Claude project, so Claude can compare it with the guidelines and with the earlier packages.

**Set up once:** at [claude.ai/code](https://claude.ai/code), create a project. Add this repository and all earlier packages under **Context**.

**For each new package:**

1. Upload the package `.zip` and its Reference Pack to the project's **Context** tab.
2. Start a thread and paste the text below, with your file name.
3. Fix every **FAIL**, rebuild, and upload again (choose **Replace**).

```text
Check the new package <file name>.zip against SCORM_DEVELOPMENT_GUIDELINES.md
and against the earlier packages in this project. Do not change any files.
Where an earlier package and the guidelines disagree, the guidelines win.

Answer PASS, FAIL or NOT CHECKED for each, with the reason:
1. Package layout and manifest (Sections 5, 6); run python -I tools/scorm_validate.py
2. Same shared core, design and voice as the earlier packages (26.3, 27)
3. Completion, resume and saved data (8, 9)
4. Separate package for one path, 10 minutes at most, exact NCERT names (2.1a, 27.14, 27.15)
5. Concept index (27.13)
6. File names and IDs (16.2, 28.2)

End with the list of fixes.
```

The Claude check does not replace step 5 or step 8.

## Known gaps

- The tools still build the old design (one package with three paths and a practice round).
- The concept index is not built yet, so check 5 will fail until it is.
- The reference lesson (`electricity/`) is not in this repository yet.
- Claude's documentation does not say whether projects accept `.zip` files. Try one upload first.
