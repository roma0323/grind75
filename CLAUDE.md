# Working conventions for this repo

- Reply to Roma in 繁體中文, concise; keep technical terms in English.
- Folders are by data structure only, at the repo root: the **tool used to solve** the problem, not the input
  (e.g. Valid Parentheses → `stack/`, Two Sum → `hashmap/`; no special tool → `array/`). No technique folders.
  Each folder `README.md`: the data structure + its common techniques + a problem table with a Technique column; update the table when adding a problem.
- Technique goes in the README table and the docstring's 2nd line: `#N Title · Difficulty · Folder DS · Technique: x`.
- `roadmap.md` is the technique index of all 80 problems (with folder); tick ✅ when a problem file is added.
- Problem files: `NNNN-slug.py`. Docstring starts with the title line + problem + editorial links, then
  Approach 1 (brute force) and Approach 2 (better solution), each with complexity.
- Every problem `.py` ends with an `Interview walkthrough` section (English comments, correct Approach 2 only, never the practice tries),
  following the real interview flow: 1 Clarify (restate + questions with answers) → 2 Approach (brute → better, trade-offs,
  "Does that sound good?") → 3 Code, say it out loud (each line: literal reading, e.g. `count[ch]` → "count at key ch", + natural
  phrasing) → 4 Test (dry-run the example with variable state + edge cases) → 5 Complexity → 6 Follow-ups with short spoken answers.
- Keep Roma's own code as written. Mark solutions Claude wrote as reference (`Source:` line); only log Roma's own attempts in `log.md`.
- **When Roma asks about a line of code, add the explanation as a short end-of-line comment (`# ...`, 繁體中文) on that line in the `.py` file.**
- After changes: commit, push to the working branch, then fast-forward push to `main`.
