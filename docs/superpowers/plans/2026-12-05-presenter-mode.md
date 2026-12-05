# Presenter Mode, Hidden Tests and Course Content Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn the existing CPS109 crash-course page into a projector-friendly teaching tool, with hidden tests and lecture-aligned content.

**Architecture:** Content and model solutions live in `content.py`. `build.py` verifies every solution with CPython through the shared `runner.py`, then puts the data into `template.html` to produce `index.html`, a single-file Artifact. In the browser, Brython runs the same `runner.py`. Presenter mode is pure front-end state in `template.html`.

**Tech Stack:** Python 3.12 (build/verify), Brython 3.12.4 (jsDelivr), vanilla JS/CSS, Claude Artifact (republished to https://claude.ai/artifact/1uqttw1yVnyXYUZ9URdvw6).

**Spec:** `crash-course-site/design.md`

## Global Constraints
- Republish to the same artifact URL. Keep every existing exercise `id` unchanged, because progress is stored by id.
- Every model solution must pass its visible **and** hidden tests in `build.py`. Every stub must fail at least one test.
- In presenter mode, no answer, hint, solution or hidden-test case label is visible until the presenter clicks to reveal it.
- Hidden-test **inputs** never reach the DOM in either mode. Only their `label` does.
- Exam facts are only those stated in the course notes (see `design.md`).
- Inline everything except the Brython CDN scripts and Google Fonts (artifact CSP).
- No git commits: this folder sits inside the user's home-directory repo and they haven't asked for commits.

## Review Focus
- Arrow keys / J / K / P typed **inside an editor textarea** must type normally and not step or toggle. Test: Task 4, Step 3.
- Toggling presenter mode with an exercise result already on screen must not reveal hidden labels that were hidden. Re-render the result area on toggle. Test: Task 4, Step 3.
- `localStorage` throwing (private mode) must leave both modes working, with student mode as the default. Test: Task 4, Step 3.
- A student solution that passes visible tests but fails hidden ones must **not** be marked passed or counted in nav progress. Test: Task 3, Step 2.
- An infinite `while` loop freezes the tab (Brython has no timeout). The while-loop exercise must carry a visible warning. Test: Task 2, Step 4 (content assertion).

---

### Task 1: Hidden tests in the build pipeline

**Files:**
- Modify: `crash-course-site/content.py`: `T()` gains an optional `label`. Exercises gain a `"hidden": [...]` list.
- Modify: `crash-course-site/build.py`: `verify()`, plus a JSON export that strips hidden inputs.

**Interfaces:**
- Produces: `T(code, expect=None, setup=None, raises=None, label=None) -> dict`. Each exercise dict has a `hidden` list of `T(...)` with `label` set.
- Produces in page data: each exercise carries `hidden_labels: [str]` and `hidden_tests_enc: str` (base64 of the JSON of the hidden tests, decoded only when the runner is called). This keeps the inputs out of rendered HTML and view-source skimming.

- [ ] **Step 1: Add one hidden test to `find_max` whose expectation is wrong (expect `"0"` for `find_max([-5, -2])`) and run `python build.py`.** Expected: `FAIL find_max ... hidden` and a non-zero exit.
- [ ] **Step 2: Make `verify()` run `ex["tests"] + ex["hidden"]` for the solution, and require that the stub fails at least one of the combined tests.** Fail the build when any exercise has an empty `hidden` list.
- [ ] **Step 3: Fix the deliberate wrong expectation (`"-2"`, label "all-negative list") and rerun.** Expected: the build fails only because the other exercises have no hidden tests yet. This confirms the empty-hidden guard works.

### Task 2: Course-aligned content

**Files:**
- Modify: `crash-course-site/content.py`

**Interfaces:**
- Consumes: `T(..., label=)` from Task 1.
- Produces: new exercise ids, which must be unique across `TOPICS` and `MOCK`: `count_digits`, `create_grid`, `flatten`, `word_count`, `names_by_major`, `factorial`, `is_palindrome`, `car`. Quizzes may carry `ask`.

- [ ] **Step 1: Add 2–4 labelled hidden tests to every existing exercise (33).** Cover the case each one most plausibly gets wrong: empty input, single item, all-negative values, ties, boundaries (0 / 150 in `check_age`) and aliasing.
- [ ] **Step 2: Add the notes and quizzes listed in `design.md` › Content additions.**
  - Refresher: hidden-test rule, the `return 7` story, the exam-day checklist, an edge-case list, and quizzes on `-10 // 3` (→ -4), `round(4.5)` (→ 4) and `int("10.5")` (→ ValueError).
  - Overview (`renderHome` in `template.html`): midterm median 73% and mode 100%, the hidden-test rule in "Rules that cost marks", and the exam-day checklist.
  - Loops: while-loop notes plus quizzes (`count` ends at 4; break/continue output).
  - 2D: shallow vs deep copy.
  - Dicts: `in` checks keys only.
  - Exceptions: handler order quiz, propagation, the `except: pass` and `if not index` traps.
  - Recursion: RecursionError at about 967 calls in class.
  - Classes: `__str__` and the Car example.
  - Big O: the Week 7 timing demo and Fibonacci's repeated work.
- [ ] **Step 3: Add the new exercises with visible and hidden tests.**
  - `count_digits(n)`: while loop, n ≥ 0, `count_digits(0) == 1`.
  - `create_grid(rows, cols, fill)`: hidden test that `g[0][0] = 9` leaves `g[1][0] == fill` (label "rows are independent").
  - `flatten(grid)`.
  - `word_count(text)`: lowercase, strip `".,?!"`, split on whitespace.
  - `names_by_major(students)`: list of dicts → `{major: [names in order]}`.
  - `factorial(n)`: recursive, `factorial(0) == 1`, `mustRecurse`.
  - `is_palindrome(s)`: recursive, exact characters, `mustRecurse`.
  - `Car(make, model, year)`: `is_engine_on` starts False; `start_engine()` and `stop_engine()`; `__str__` returns `"Car: {year} {make} {model}"`.
- [ ] **Step 4: Assert in `build.py` that the `count_digits` prompt contains the word "freeze" (infinite-loop warning).** Run `python build.py`. Expected: `Verified 41 exercises against visible and hidden tests.`

### Task 3: Hidden tests in the page (student mode)

**Files:**
- Modify: `crash-course-site/template.html` (the exercise run handler `wireExercise`, plus a new results section)

**Interfaces:**
- Consumes: `hidden_labels`, `hidden_tests_enc` from Task 1. The existing `window.pyRun(src, testsJson) -> json` is unchanged.
- Produces: `runExercise(ex, src) -> {visible: Result, hidden: Result, recursionOk: bool, passed: bool}`, and `renderResult(el, ex, outcome, presenter: bool)`.

- [ ] **Step 1: In the browser, run the model solution for `find_max` and a hard-coded `return 7`.** Expected before the change: both are reported as passed on the visible tests only.
- [ ] **Step 2: Implement `runExercise` (visible run, then hidden run) and `renderResult`.** The student view shows "Hidden tests: x of y passed" and, for each failure, "Hidden test failed: <label>". `passed` requires visible, hidden and recursion to all pass. Verify in the browser that `return 7` shows hidden failures and is **not** marked passed, and that the model solution is marked passed.

### Task 4: Presenter mode

**Files:**
- Modify: `crash-course-site/template.html` (CSS for `:root[data-presenter]`, the sidebar toggle, the keyboard handler, quiz and result rendering)

**Interfaces:**
- Consumes: `renderResult(..., presenter)` from Task 3.
- Produces: `setPresenter(on: bool)` (stored under the localStorage key `cps109cc:presenter`; sets `data-presenter` on `<html>` and re-renders result areas), `stops()` returning the ordered list of `.notes h3` sections, `.quiz` and `.exercise` elements, and `step(dir: 1|-1)`.

- [ ] **Step 1: Implement the toggle button in the rail and the `P` shortcut.** Presenter CSS: base font about 1.25× and a `.stop.current` outline from `--accent`.
- [ ] **Step 2: Presenter behaviour:**
  - Quiz option click → `.picked` only. A **Reveal** button marks right/wrong and shows `why`.
  - Result area shows the hidden pass count only, plus a **Reveal hidden tests** button that shows the labels.
  - ArrowDown/ArrowRight/J → `step(1)`; ArrowUp/ArrowLeft/K → `step(-1)`. These scroll the current stop into view.
- [ ] **Step 3: Browser checks (one scripted pass via the browser pane):**
  - Typing `j`, `k`, `p` and the arrow keys inside an editor changes the editor text and not the mode or stop.
  - Toggling presenter mode with a failing result on screen hides the labels, and toggling back shows them.
  - With `localStorage.setItem` patched to throw, the page loads in student mode and the toggle still works for the session.

### Task 5: Design and copy pass, verify, republish

**Files:**
- Modify: `crash-course-site/template.html`, `crash-course-site/content.py` (copy only)

- [ ] **Step 1: Run the impeccable skill's polish/audit on the presenter states, in light and dark at 1280 px and 400 px.** Fix contrast or overflow issues using the existing tokens only.
- [ ] **Step 2: Run the humanizer pass on the new notes and UI copy.** Rebuild.
- [ ] **Step 3: Run `python build.py`, serve locally and run all model solutions through `pyRun` in Brython (visible and hidden).** Expected: 0 failures, no console errors, no horizontal overflow at 400 px.
- [ ] **Step 4: Republish `index.html` to the same artifact.** Expected: the same URL and a new version.
