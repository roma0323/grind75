"""
#36 Valid Sudoku · Medium · Hashmap · Technique: seen set (one set per row / column / box)
Problem: https://leetcode.com/problems/valid-sudoku/
Editorial: https://leetcode.com/problems/valid-sudoku/editorial/

Source: Approach 1 & 2 are reference solutions written by Claude

Approach 1 — Brute force (for every filled cell, rescan its row, column and box)
  For each digit at (r, c), look at the other 8 cells in its row, the other 8 in its column
  and the other 8 in its 3x3 box. Same digit found → False.
  Complexity: O(81 * 27) time = O(1) for a fixed 9x9 board (O(n^3) for an n x n board),
              O(1) space

Approach 2 — Optimal (one pass, 27 seen sets: 9 rows + 9 columns + 9 boxes)
  Keep a set of digits already seen for each row, each column and each 3x3 box.
  Box number = (r // 3) * 3 + (c // 3). Visit every cell once: if the digit is already in its
  row, column or box set → False; otherwise add it to all three.
  Complexity: O(81) time = O(1) (O(n^2) for n x n — every cell must be read once),
              O(81) space = O(1)

No try · 2026-11-18 · Roma asked for the answer before attempting (Hint S)

Try 2 · 2026-11-28 · Roma · 11/22 複習，在別處寫完（沒貼 code），自評 AC · Hint N

Next: done
"""


# ---------- Approach 1: Brute force (rescan row / column / box for each cell) ----------
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == ".":
                    continue
                for i in range(9):
                    if i != c and board[r][i] == d:          # 同一列（row）其他格
                        return False
                    if i != r and board[i][c] == d:          # 同一行（column）其他格
                        return False
                br, bc = (r // 3) * 3, (c // 3) * 3          # 這格所在 3x3 box 的左上角
                for i in range(br, br + 3):
                    for j in range(bc, bc + 3):
                        if (i, j) != (r, c) and board[i][j] == d:
                            return False
        return True


# ---------- Approach 2: Optimal (one pass, seen set per row / column / box) ----------
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]                     # 做 9 個空 set 放進 list（_ = 用不到的變數）；rows[r] = 第 r 列已經出現過的數字
        cols = [set() for _ in range(9)]                     # cols[c] = 第 c 行已經出現過的數字
        boxes = [set() for _ in range(9)]                    # boxes[b] = 第 b 個 3x3 box 出現過的數字
        for r in range(9):                                   # r = 第幾列（0~8，由上往下）
            for c in range(9):                               # c = 第幾行（0~8，由左往右）→ 兩層迴圈 = 81 格每格走一次
                d = board[r][c]                              # 先取第 r 列（一個 list），再取它的第 c 個 → 這格的字（"5" 或 "."）
                if d == ".":                                 # 空格不用檢查
                    continue                                 # 跳過這格，直接進下一格
                b = (r // 3) * 3 + (c // 3)                  # box 編號 0~8：r//3 是第幾排 box，c//3 是第幾欄 box
                if d in rows[r] or d in cols[c] or d in boxes[b]:   # 任何一個看過 → 重複
                    return False
                rows[r].add(d)                               # 記下來：第 r 列看過 d 了（cols、boxes 同理）
                cols[c].add(d)
                boxes[b].add(d)
        return True


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "So I check that no digit repeats in any row, any column, or any of the nine 3x3
#           boxes. I only check the filled cells — I don't need to solve the puzzle."
# Ask:
#   "Is the board always 9 by 9?"                  → Yes.
#   "Empty cells are a dot, filled cells are '1' to '9' as strings?" → Yes.
#   "Valid means no repeats, not that it's solvable?" → Yes, only no repeats.

# ── 2. Approach ──
# "The brute force way: for every filled cell, scan its row, its column and its box for the
#  same digit. That's 81 cells times about 27 checks."
# "Better: one pass with seen sets. I keep a set for each row, each column and each box —
#  27 sets. For each digit, if it's already in its row, column or box set, the board is
#  invalid. Otherwise I add it to all three. The trick is the box index:
#  r divided by 3, times 3, plus c divided by 3, which gives a number from 0 to 8.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# rows = [set() for _ in range(9)]
#     literal: "rows equals a list of set, for each of 9"
#     natural: "I make nine empty sets, one per row." (same for cols and boxes)
#     NOTE: not [set()] * 9 — that would be 9 references to the SAME set.
# for r in range(9):
#     for c in range(9):
#     natural: "I go through every cell, row by row."
#         d = board[r][c]
#         literal: "d equals board at r, c"
#         natural: "d is the digit in this cell."
#         if d == ".": continue
#         natural: "If it's empty, I skip it."
#         b = (r // 3) * 3 + (c // 3)
#         literal: "b equals r floor-divided by 3, times 3, plus c floor-divided by 3"
#         natural: "This is the box number. r over 3 tells me which band of boxes, c over 3
#                   which column of boxes, so the boxes are numbered 0 to 8 left to right,
#                   top to bottom."
#         if d in rows[r] or d in cols[c] or d in boxes[b]: return False
#         literal: "if d is in rows at r, or in cols at c, or in boxes at b, return false"
#         natural: "If I've already seen this digit in the same row, column or box, it's a
#                   repeat, so the board is invalid."
#         rows[r].add(d); cols[c].add(d); boxes[b].add(d)
#         natural: "Otherwise I record it in all three sets."
# return True
#     natural: "If I finish without a repeat, the board is valid."

# ── 4. Test ──
# Example 1 (valid board), first row: 5 3 . . 7 . . . .
#   (0,0) d=5, b=0 → rows[0]={5}, cols[0]={5}, boxes[0]={5}
#   (0,1) d=3, b=0 → rows[0]={5,3}, cols[1]={3}, boxes[0]={5,3}
#   (0,4) d=7, b=1 → rows[0]={5,3,7}, cols[4]={7}, boxes[1]={7}
#   ... no repeat anywhere → True  ✓
# Example 2: top-left 5 changed to 8.
#   (0,0) d=8 → boxes[0]={8}
#   ... (2,2) d=8, b=0 → 8 already in boxes[0] → False  ✓
# Box index check: (4,7) → (4//3)*3 + 7//3 = 3 + 2 = 5 → middle-right box  ✓
# Edge case — empty board (all dots) → True  ✓

# ── 5. Complexity ──
# "Time is O of 81, which is constant, because I visit each cell once and set lookups are
#  O of one. For an n by n board it would be O of n squared.
#  Space is also constant: 27 sets with at most 9 digits each."

# ── 6. Follow-up ──
# Q: "Can you do it with less memory?"
#    "Use bitmasks instead of sets: 27 integers, set bit d when I see digit d. Same time,
#     just smaller."
# Q: "Can you use a single set?"
#    "Yes: add strings like '5 in row 0', '5 in col 0', '5 in box 0'. If any is already
#     there, return false. Same complexity, shorter code."
# Q: "What about solving the Sudoku?" (Sudoku Solver, #37)
#    "That's backtracking: try digits in empty cells, use these same checks, undo on failure."
