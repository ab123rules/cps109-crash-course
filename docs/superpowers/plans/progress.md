# SDD ledger — plan: crash-course-site/docs/superpowers/plans/2026-12-05-presenter-mode.md

Setup: Ruling: no git worktree/commits; ledger lives beside the plan instead of .superpowers/sdd — folder is inside the user's home-dir repo and the plan forbids commits — if wrong, user loses per-task git history (low; build.py re-verifies everything).
Setup: Ruling: per-task test gate is `python build.py` (CPython verification of every solution) plus scripted browser checks — no pytest suite exists — if wrong, a UI regression could slip to the final review.
Pre-flight: T1→T2 `T(label=)`, `hidden` list — consistent. T1→T3 `hidden_labels`/`hidden_tests_enc` — consistent. T3→T4 `renderResult(..., presenter)` — consistent.
Task 1: complete (tests: python build.py → find_max verified incl. 3 hidden; remaining failures are only the intended "NO HIDDEN TESTS" guard for 32 exercises, cleared in Task 2)
Task 1: Ruling: RED step showed exit 0 (hidden ignored) rather than a FAIL — the plan's "Expected: FAIL" described the post-change state; the observed pass before the change is the correct RED — cost if wrong: none.
Task 2: Ruling: hidden tests for existing exercises live in one HIDDEN dict at the end of content.py, merged by id — fewer, safer edits than touching 33 dicts — cost if wrong: hidden tests sit apart from their exercise when editing later.
Task 2: complete (tests: python build.py → "Verified 41 exercises against visible and hidden tests."; freeze-warning guard RED→GREEN; bug probes: aliased create_grid, hard-coded find_max, stop-less Car each pass visible and fail hidden; 6 new quiz answers executed in CPython and match)
Task 3: complete (tests: browser — hard-coded find_max: visible 5/5, hidden 0/3, NOT marked passed (was passed before change = RED); model marked passed; runExercise over all 41 models passes, all 41 stubs fail; hidden inputs absent from index.html text)
Task 3: Ruling: hidden-test failure detail ("Got X, expected Y") is never shown, only the label — the expected value would leak the hidden case — cost if wrong: students get less debugging help on hidden failures (the label names the case).
Task 4: complete (tests: browser — quiz pick-only then reveal; P toggles; presenter hides hidden labels behind Reveal and re-shows on toggle off; J/ArrowDown/K step one outline; real typing "jkpP"+Down in editor typed text, no toggle/step; localStorage throwing → student default, toggle works)
Task 4: Ruling: Overview additions (hidden-test rule, midterm stats, presenter how-to) were planned in Task 2 but landed here — missed in Task 2 — cost if wrong: none, same file and verified in Task 5.
Task 5: design pass — detector [] before/after; contrast of all new states ≥5.8:1 light, ≥5.9:1 dark; no overflow at 1280/400 in either theme or mode; fixed quiz Reveal target (22px link → 32px button) and moved chips/eyebrow below page headings (craft-floor kicker ban).
Task 5: Ruling: removed the "Start here if you're rusty" eyebrow and the mock-exam chip instead of relocating them — their content repeats the lede — cost if wrong: refresher page loses a hint that it's the starting point (nav order still shows it first).
Task 5: humanizer pass — no dashes found; rewrote 2 restating closers and 1 scare-quoted label in content.py.
Task 5: Step 3 verified — fresh load: Python ready, 41/41 models pass visible+hidden in Brython, 41/41 stubs fail, 39 quizzes, 0 overflow across 10 views, 0 console errors.
Task 5: Ruling: final whole-branch review runs BEFORE the republish (plan had publish first) — avoids shipping a version the reviewer may reject to the user's live link — cost if wrong: none beyond a few minutes' delay.
Final review: fresh reviewer (opus) — 0 Critical, 1 Important, 10 Minor; ready with fixes.
Final: fixed presenter type not scaling rem-sized components — browser ratio check RED (opt 1.00, lede 1.00) → GREEN (opt/lede/body 1.25, code 1.44); suite 41/41 models, 41/41 stubs fail, 0 overflow 1280/400.
Final: Ruling: re-graded Minor#1 (arrows swallowed on Overview in presenter mode) to Important — presenter can't scroll the page they open on — fixed: RED defaultPrevented=true → GREEN false; topic-page stepping still works. Cost if wrong: none.
Final: Ruling: re-graded Minor#6 (tally_votes ["bob","Bob"] hidden test) to Important — a correct case-insensitive reading of "first alphabetically" failed a hidden test — replaced with a lowercase tie test; tally_check.py RED (1 failure) → GREEN (0); build 41/41.
Final: Ruling: Minor#8 (set vs dict in Week 7 note) — content.py is right (Week 7b slide: dict 0.000037 s vs list 9.69 s); design.md's "set" was loose wording — cost if wrong: none.
Final: Ruling: Declined-to-judge items checked against notes — Python3.10Doc/3.13Doc (Week 6 L1), redemption max(midterm, final) (Week 8 L1/L2), factorial base n == 1 and ~967 calls (Week 8 L1), Week 9 practice Q2, rooms/times (Week 8 L2) all confirmed.
Final: minor (deferred): uppercase J/K (Caps Lock) don't step.
Final: minor (deferred): stepping resumes from last stop after manual scrolling; sticky rail can cover the stop on phones.
Final: minor (deferred): progress saved by the earlier visible-only version still shows Passed; a later failing run doesn't clear the badge.
Final: minor (deferred): an infinite loop that only triggers on a hidden input freezes before visible results render.
Final: minor (deferred): some hidden labels name the exact input (e.g. "zero divided by zero").
Final: minor (deferred): a11y — picked state lacks aria-pressed, focus drops after Reveal, toggle lacks aria-keyshortcuts, On/Off text duplicated for screen readers.
Final: minor (deferred): count_digits(5), factorial(2)/(3) hidden tests are weak.
Follow-up (user asked to fix the 7 deferred minors), each RED→GREEN:
Minors: fixed Caps Lock J/K — probe capsJ true → false; typing "jkpJKP" in an editor still types.
Minors: fixed stepping after manual scroll — scrolled to stop 7: old logic → 1 (RED), new → 7, ↑ → 6 (GREEN); scroll-margin-top 24px desktop / 88px phone, stop clears sticky rail at 400px.
Minors: fixed legacy progress — visible-only `true` no longer counts (value 2 = visible+hidden); failing run clears badge and progress (probe legacyBadge, badgeStaysAfterFail true → false).
Minors: fixed hidden-only hang feedback — visible results render first with "Running hidden tests…", hidden run after a 30 ms yield; stale runs ignored (probe hiddenRunsBeforeRender true → false; still finishes).
Minors: fixed input-naming labels (4) and weak hidden tests (count_digits(5) → 1010; factorial(2),(3) → 6, 12) — content_probe RED → GREEN; build 41/41.
Minors: fixed a11y — aria-keyshortcuts="p", On/Off ::after given empty alt text, aria-pressed on the room's pick, focus moves to the answer / hidden summary when the focused Reveal control disappears.
Minors: Ruling: progress format bumped (true → 2) instead of a new storage key — keeps valid passes keyed by id per design.md while dropping visible-only ones — cost if wrong: students who passed in version 1 re-run those exercises once.
Minors: suite after fixes — 41/41 models pass, 41/41 stubs fail, mock score updates, 0 overflow 1280/400 in presenter mode, 0 console errors.
Hosting: build.py now also writes public/index.html (full HTML document) for Netlify; verified raw-served: CSS1Compat, Python ready, 41/41 models pass, 0 console errors. Ruling: Netlify publishes public/ only, so content.py/design.md/docs are not served — cost if wrong: none.
Practice-set alignment (professor's 18 practice questions, Downloads/practice_questions):
Ruling: wrote original exam-level questions in the same style instead of copying the professor's 18 — they are the professor's material, the Netlify site is public, and students already have them — cost if wrong: students practise on near-equivalents rather than the exact set (Overview points them to it).
Strictness: runner now requires exact True/False/None (incl. inside tuples/lists), like assertIs/assertIsNone — strict_check RED→GREEN.
Recursion rule now matches the practice questions: no for/while/comprehensions, recursive helper allowed (build.py recursion_ok + template recursionCheck) — RED→GREEN; caught nested_sum's own loop, solution and notes rewritten.
Content: +15 exam-level exercises (loops 3, 2D 3, dicts 2, exceptions 2, recursion 3, classes 2), mock Q1/Q2 replaced (cut_at_stop, fill_gaps); removed 8 easiest exercises; 48 exercises verified.
Brython bug: float("x") raised TypeError (CPython: ValueError) — runner wraps float for student code; average_valid RED in browser → GREEN.
Phone: editor 16px under 860px (stops iOS focus zoom), autocorrect off, mock timer sticks below the top strip (RED overlap → GREEN 62px); 375px: 0 overflow, 0 console errors.
Watch it run (step-by-step player):
Ruling: traces recorded at build time by CPython (tracer.py) and replayed in the page — Brython's sys.settrace loses function line events once f_locals is read (probe: lines 2-4 of f missing) — cost if wrong: students can't step through their own code, only model solutions and note demos.
Player: play/pause, step ←/→, Home/End, slider scrub, speed 0.5–4×; grids drawn as tables with r/c cell marker (inputs only), changed cells highlighted, shared rows labelled; call stack shown for recursion; 2 notes demos (by_index, shared_rows) + all 48 exercise solutions (DEMOS picks non-trivial calls).
Verified: build traces 50 (none truncated); browser — all 783 steps paint, every trace finishes; play/pause/space/arrows/End/Replay; arrows inside the player don't move presenter stops; 375px: 0 overflow across 48 players; 0 new console errors.
Player polish (/impeccable polish): narration line says what the last line did (variable changes, if/while True/False, loop end, calls and returns named with their arguments, shared rows changing together); line that ran vs line that runs next drawn with CSS markers (no glyph); variables aligned in one grid; no nested boxes inside exercises; legend; timeline row + transport row; waiting calls use the muted colour instead of opacity (contrast); phone: 5 buttons on one row. Verified: 50 traces / 783 steps narrate with no empty or undefined text, keys + presenter (1.25×) OK, 375px 0 overflow, detector [], 0 new console errors.
