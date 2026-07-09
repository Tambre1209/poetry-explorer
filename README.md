# Poetry Explorer
### Developer: Joshua Armendariz

A responsive, single page reading interface focused entirely on the typographic layout and structural preservation of classic literature. The application interacts with the public PoetryDB API to provide a clean, enjoyable reading experience.


---

## Core Requirements Implemented

- **Search by Author:** Full text lookup against the PoetryDB `/author` endpoint, returning all matching works.
- **Search by Title:** Full text lookup against the PoetryDB `/title` endpoint, returning all matching works.
- **Results Display:** Alphabetized list view showing title, author, and line count for every match.
- **Poem Detail View:** Full text rendering with title, author, and line count metadata, reachable from any result.

---

## Choosing FastAPI and HTMX over React

The project instructions outline using modern frontend frameworks such as React, Angular, or Vue or other tools with explanations. This application satisfies the SPA requirement through its interaction model rather than by adopting a client side JavaScript framework. Thus a backend driven stack composed of FastAPI, Jinja2 templates, and HTMX are used to achieve a single page app.

### Why this stack was chosen over React:
1. **Structural Immutability:** Poetry requires exact preservation of lineation, stanza structure, and typography. Once retrieved, poem content is effectively immutable. Rendering HTML on the server guarantees consistent presentation without requiring client side reconstruction of the document.
2. **Appropriate Complexity:** Client side frameworks excel when applications require complex client side state and rich component interactions. This application primarily renders server sourced documents, making HTMX's HTML over the wire model a simpler architectural fit with less JavaScript and lower client overhead.
3. **SPA Experience without Bloat:** HTMX intercepts standard browser navigation to perform partial DOM updates using HTML fragment swaps. The user experiences an identical seamless single page transition without the weight of a JavaScript runtime framework.
4. **HTMX is a modern frontend framework:** HTMX was selected because it provides declarative client side behavior through HTML attributes, enabling SPA interactions while keeping rendering on the server. It fulfills the role of the frontend framework in this architecture.
5. **Company Alignment:** FastAPI, Jinja2, and HTMX are fast, simple, and as an alternative approach to SPA, challenge the status quo with relentless simplicity.

---

## AI Collaboration Log

This repository was built using an iterative, AI collaborative workflow to maximize and augment the engineer's efficiency:

- **The Engineer:** Set the design goals, prototyped the UI layout in Figma, established the custom color palette, dictated the typographic guardrails, managed git staging operations, reviewed code from the AI Pair Programmer for correctness and intent, and performed manual end-to-end UX testing.
- **The AI Pair Programmer:** Assisted with rapid route scaffolding, bug fixes, feature development dictated by the Engineer, and helped diagnose a breaking template cache incompatibility between specific versions of Starlette and Jinja2.

---

## Implemented Features

### 1. In Memory Server Caching
During development it was discovered that there are frequent periods of high latency and timeout bottlenecks on the public PoetryDB endpoint. A global cache layer interceptor was built on the backend. Successful payloads are retained in memory. Cached search queries and specific poem views load under 2 milliseconds on subsequent clicks, minimizing external server reliance.

### 2. Typographic Scaling
Poems wrapping text to the following line breaks the structural intent of the author. The rendering engine measures both total line count and the exact character length of the longest verse line at runtime. The layout scales across four discrete inline font-size tiers to ensure wide lines never wrap awkwardly onto new rows on desktop viewports.

### 3. State-Aware Search Pagination
When viewing a poem from a search list, the application calculates index boundaries. It automatically suppresses the previous control on the first entry, suppresses the next control on the final entry, and includes a button that recalls the exact search parameter state directly from cache.

### 4. Random Discovery View
A sidebar link that targets and pulls individual arbitrary works from the archive database. This view completely bypasses standard search index logic and safely hides pagination headers.

### 5. Canvas Design Details
- **Top Panel Progress Indicator:** A minimal loading bar at the top of the canvas that flashes dynamically on asynchronous HTMX calls.
- **Negative-Margin Hover Tracking:** Row highlights expand seamlessly via layout offsets, indicating selection without shifting text alignments.
- **Layered Dimension:** The reading canvas features a left-hand 24px vertical curve combined with a deep drop shadow to lift the text surface above the controller panel.

---

## Installation & Local Execution

1. Ensure Python 3.10 or higher is configured locally.
2. Clone the repository and navigate to the project directory.
3. Install the exact pinned dependencies:
   pip install -r requirements.txt

4. Start the local server process:
   uvicorn app.main:app --reload

5. Open your browser to:
   http://127.0.0.1:8000


