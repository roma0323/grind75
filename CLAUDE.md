# Working conventions for this repo

- Reply to Roma in 繁體中文, concise; keep technical terms in English.
- Folders are by data structure / topic at the repo root (e.g. `hashmap/`, `stack/`, `linked-list/`).
  Each folder has a `README.md` explaining the data structure + a problem table; update the table when adding a problem.
- Problem files: `NNNN-slug.py`. Docstring starts with problem + editorial links, then
  Approach 1 (brute force) and Approach 2 (better solution), each with complexity.
- Keep Roma's own code as written. Mark solutions Claude wrote as reference (`Source:` line); only log Roma's own attempts in `log.md`.
- **When Roma asks about a line of code, add the explanation as a short end-of-line comment (`# ...`, 繁體中文) on that line in the `.py` file.**
- After changes: commit, push to the working branch, then fast-forward push to `main`.
