# CPS109 crash-course site: presenter mode and course-aligned content

Date: 2026-12-05 · Exam: Wed 2026-12-09 · Status: awaiting approval

## Intent
The site already exists (published artifact, built from `content.py` + `template.html` by `build.py`). The user runs a live crash course from it and also brushes up their own Python. After a full read of the course folder, the site should (1) work well projected in a room, with the presenter controlling when answers appear, and (2) match what the lectures actually taught and how the exam is actually marked.

## Goals
1. **Presenter mode** on the same page/URL. Students use the same link without it.
2. **Hidden tests** on every exercise, mirroring the exam (Week 5b: visible tests aren't used for grading; hidden ones are).
3. **Course-aligned content** drawn from the lecture notes, filling the gaps the full read found.

## Non-goals
- No separate slide deck or session-runner view (options B and C were not chosen).
- No shared or live state between devices (no polling backend). Students answer by voice or hands.
- No new topics outside the six exam areas and Big O. Generators, files, modules and sets get at most a one-line mention.

## Anti-goals (failure even if it "works")
- An answer, hint, solution or hidden-test input showing on the projector before the presenter chooses to reveal it.
- Any model solution that hasn't been checked against its visible **and** hidden tests by `build.py`.
- Stating exam facts that the notes don't support.

## Approaches (decided)
- **A. Presenter mode added to the current site (chosen).** It keeps live code next to everything taught and is the fastest to ship before Dec 9.
- B. Separate slide deck plus the practice site. Rejected: slides can't run code, and there would be two artifacts to keep in sync.
- C. A guided session-runner with timers. Rejected: the most work, and it locks the presenter into a fixed timetable.

## Presenter mode (behaviour)
- Toggle in the sidebar labelled "Presenter mode", plus the keyboard shortcut `P`. It is remembered per browser.
- When on:
  - Larger type (about 1.25×) and wider code blocks, for a projector.
  - Quizzes: clicking an option only marks it as the room's pick. A **Reveal** button shows the correct answer and the explanation.
  - Hidden-test results are summarised ("2 of 3 hidden tests passed") and the failing case names stay hidden until **Reveal hidden tests** is clicked.
  - Hints and solutions stay behind their buttons. The solution keeps its two-click guard.
  - Arrow keys (and J/K) step between "stops" (each notes section, quiz and exercise). The current stop scrolls into view and gets a visible outline. The arrow keys are ignored while typing in an editor.
- When off (student mode): quizzes reveal immediately, as they do now. Hidden-test results show the case name for any failure, for example "Hidden test failed: all-negative list", but never the exact input.

## Hidden tests
- Each exercise gets `hidden` tests (2–4), each with a short case label: empty list, one item, all negative, ties, boundary value and so on.
- `build.py` verifies the solutions against both test sets, and checks that the stubs fail.
- The UI runs the visible tests, then the hidden ones. It counts an exercise as passed only when both sets pass.

## Content additions (from the lecture notes)
- **Overview / refresher**
  - Hidden-test rule and the hard-coding story (`return 7` passed 2 of 10 in the Week 5 demo).
  - Exam-day checklist: name and email in the file, keep the filename and function name, run after your final edit, the `Python3.13Doc` app, `help(str)`, no GenAI.
  - An "edge cases to test" list.
  - Quizzes on `-10 // 3`, `round(4.5)` and `int("10.5")`.
  - Midterm median 73%, mode 100%, and the redemption rule.
- **Iteration:** while loops are on the final (Week 6).
  - Notes on the final value of the counter, the off-by-one table, `break`/`continue` and the float `!=` trap.
  - New quizzes, plus one while-loop exercise.
- **2D lists**
  - Shallow vs deep copy (Week 4).
  - A `create_grid` exercise whose hidden test catches the `[[0]*c]*r` aliasing bug.
  - A flatten exercise.
- **Dictionaries**
  - A `word_count` exercise from the Week 7b slide (`lower().strip(".,?!")`).
  - A list-of-dicts exercise.
  - A note that `in` checks keys only.
- **Exceptions**
  - Handler order (`except Exception` first catches everything) and exceptions passing up to the calling function.
  - The `except: pass` anti-pattern and the `if not index` trap from Week 9.
  - A quiz on handler order.
- **Recursion**
  - `factorial` (including 0) and `is_palindrome` exercises, matching the Week 8 lecture.
  - The RecursionError note (about 967 calls in class).
- **Classes:** `__str__` and the Car example (Week 10a), and a Car exercise with `start_engine`/`__str__`.
- **Big O:** tie it to the Week 7 timing demo (1,000 searches of a 1M-item list took about 10 seconds; a set took almost no time) and to Week 8's Fibonacci repeated work.

## Constraints
- Python runs in the browser via Brython 3.12 from the jsDelivr CDN. Infinite loops freeze the tab, so warn about this next to the while-loop exercises.
- Artifact CSP: everything inline except the CDN scripts and Google Fonts.
- Republish to the same artifact URL. Student progress is kept by exercise id (ids stay stable).
- Done well before Dec 9.

## Left to the builder
- Exact new quiz and exercise wording, and the hidden-test cases (all verified by `build.py`).
- Styling of the presenter outline and Reveal buttons, within the existing design tokens, in both light and dark themes.
