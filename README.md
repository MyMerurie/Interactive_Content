# SCORM package workflow

## 1. From script to LMS

```mermaid
flowchart TD
    A["Get the script, NCERT pages and pictures"] --> B["Create the topic folder"]
    B --> C["Write the lesson"]
    C --> D["Add the voice and build the package"]
    D --> E["Test it"]
    E --> F["Add it to the Claude project"]
    F --> G{"Claude check passed?"}
    G -- No --> C
    G -- Yes --> H["Team review"]
    H --> I["Project owner uploads it to the LMS"]
```

## 2. Three packages for every topic

```mermaid
flowchart LR
    T["One NCERT topic"] --> C["Core package"]
    T --> A["Accelerate package"]
    T --> I["Intensive package"]
    C --> M["Each one: 10 minutes at most"]
    A --> M
    I --> M
```

## 3. The Claude check

```mermaid
flowchart TD
    R["Rules: CLAUDE.md"] --> P["Claude project"]
    O["Earlier packages"] --> P
    N["New package"] --> P
    P --> K["Type /check-package and the file name"]
    K --> Q{"Any FAIL?"}
    Q -- Yes --> X["Fix, rebuild, add it again"]
    X --> P
    Q -- No --> V["Team review"]
```
