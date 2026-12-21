# Working conventions for this repo

- Reply to Roma in 繁體中文, concise; keep technical terms in English.
- Folders are by data structure only, at the repo root: the **tool used to solve** the problem, not the input
  (e.g. Valid Parentheses → `stack/`, Two Sum → `hashmap/`; no special tool → `array/`). No technique folders,
  except `dp/` and `backtracking/` (Roma, 2026-12-21: DP / backtracking problems go there, not `array/`).
  Each folder `README.md`: the data structure + its common techniques + a problem table with a Technique column; update the table when adding a problem.
- Technique goes in the README table and the docstring's 2nd line: `#N Title · Difficulty · Folder DS · Technique: x`.
- `roadmap.md` is the technique index of all 80 problems (with folder); tick ✅ when a problem file is added.
- Problem files: `NNNN-slug.py`. Docstring starts with the title line + problem + editorial links, then
  Approach 1 (brute force) → optional Approach 2 (middle / better) → last Approach = best (optimal) solution, each with complexity.
  Usually 2 approaches (brute + best); add a middle one only when the problem has a meaningful intermediate step
  (e.g. sort O(n log n) between brute O(n²) and hashmap O(n)).
- Every problem `.py` ends with an `Interview walkthrough` section (English comments, the final/best approach only, never the practice tries),
  following the real interview flow: 1 Clarify (restate + questions with answers) → 2 Approach (brute → optional middle → best, trade-offs,
  "Does that sound good?") → 3 Code, say it out loud (each line: literal reading, e.g. `count[ch]` → "count at key ch", + natural
  phrasing) → 4 Test (dry-run the example with variable state + edge cases) → 5 Complexity → 6 Follow-ups with short spoken answers.
- Keep Roma's own code as written. Mark solutions Claude wrote as reference (`Source:` line); only log Roma's own attempts in `log.md`.
- **When Roma asks about a line of code, add the explanation as a short end-of-line comment (`# ...`, 繁體中文) on that line in the `.py` file.**
- After changes: commit, push to the working branch, then fast-forward push to `main`.

## Context

- Roma: Google Taiwan SWE Intern interview on **2026-12-23** (2 coding rounds × 45 min, shared doc, no running code, English or Chinese).
- Day-by-day schedule: `plan.md`. Technique index: `roadmap.md`. Attempt history + spaced repetition: `log.md`.
- Every Thursday 14:00–16:10: pair mock interview with a classmate (dates/topics in `plan.md`). Never guess or predict
  the mock problems, and never look at the classmate's material unless Roma pastes it.

## Daily session workflow

1. **Roma starts the day** ("開始" / "今天做啥"):
   - Today's problems = today's row in `plan.md` only. No spaced-repetition reviews (Roma, 2026-12-08: 之後都不用複習) —
     don't list `log.md` rows and don't add a review section to the doc.
   - Reply with the list (links, difficulty, time estimate, one hint-free nudge on the shared technique).
   - Create one Claude Docs doc per day, title `Grind75 練習 · <MM/DD>`: per problem a heading, a link line
     `題目 · 時間： · Hint： · 結果：`, the full problem statement (English, examples, constraints, follow-up) in a
     blockquote (toggles are not supported), then an empty ```python code block with the LeetCode signature.
     End with a `筆記 / 卡住的地方` heading. Open it with the Artifact tool.
2. **Roma finishes a problem** (pastes code or says it's in the doc → read the doc):
   - Create the problem file if missing (folder = solving data structure; docstring per conventions above; approaches
     (brute → optional middle → best) as Claude's reference, `Source:` line), or update it.
   - Add Roma's attempt after the approaches, just above `Interview walkthrough` (which stays last), as `# ---------- Try N · YYYY-MM-DD · Roma ... ----------`, code exactly as
     written; mark each mistake with an end-of-line `# ❌ ...` (繁體中文) and good parts with `# ✅`. If it isn't valid
     Python, put it in a raw string (`TRY_N = r"""..."""`) so the file still parses. Add a `Try N` line to the docstring.
   - Make sure the file ends with the `Interview walkthrough` section.
   - `log.md`: new row on top (Date, #, Problem, Topic = folder DS, Try, Time, Hint N/H/S, Result AC/Fail/Fail→AC,
     Mistake, Next). Grade by logic + flow, not syntax: typos / indentation / small Python slips → still AC (note them in Mistake);
     Fail only for wrong logic, wrong complexity, or a missing case. Reviews may be done verbally (Roma walks through the logic
     without writing code) → log as `AC（口頭順過）`, Hint N. Next: `–` (reviews are off since 2026-12-08).
   - Tick the problem in `plan.md` (`[ ]` → `[x]`) and ✅ in `roadmap.md`; add the row to the folder README table.
   - Reply: what was right, each bug in one line, then offer to fix it now before the next problem.
3. **Roma asks Claude to write a problem directly**（「寫 X」= answer-first, no attempt）:
   - Create the problem file as in step 2, with no Try; docstring line `No try · YYYY-MM-DD · Roma asked for the answer before attempting (Hint S)`.
   - `log.md`: Try 0 · Hint S · Gave up, the key points in Mistake, Next `–`; tick `plan.md` / `roadmap.md`, add the README row.
   - Reply in this order: **1 解釋題目**（白話 + example）→ **2 暴力解**（idea, code, complexity, why it isn't enough）→
     **3 最佳解**（idea, code, short dry run, complexity, pitfalls）.
4. Commit + push + fast-forward `main` after each problem.
