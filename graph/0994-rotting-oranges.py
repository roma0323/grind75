"""
#994 Rotting Oranges · Medium · Graph · Technique: multi-source BFS (all rotten oranges start together, one BFS level = one minute)
Problem: https://leetcode.com/problems/rotting-oranges/
Editorial: https://leetcode.com/problems/rotting-oranges/editorial/

You are given an m x n grid where each cell is 0 (empty), 1 (fresh orange) or 2 (rotten orange).
Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.
Return the minimum number of minutes until no cell has a fresh orange. If impossible, return -1.
  （白話：爛橘子每過一分鐘，會把上下左右的新鮮橘子傳染成爛的。問幾分鐘後全部都爛掉？有橘子永遠碰不到爛的 → -1。）
Example 1: grid = [[2,1,1],[1,1,0],[0,1,1]] → 4
Example 2: grid = [[2,1,1],[0,1,1],[1,0,1]] → -1  (bottom-left orange is never reached)
Example 3: grid = [[0,2]] → 0                     (no fresh orange at minute 0)
Constraints: 1 <= m, n <= 10; grid[i][j] is 0, 1 or 2

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: simulate minute by minute
  Each minute, scan the WHOLE grid, collect every fresh orange next to a rotten one, then rot them
  all at once (collect first, so oranges rotted this minute don't spread again in the same minute).
  Stop when nothing changes. Then any fresh left → -1.
  Complexity: O((m*n)^2) time — up to m*n minutes, each scanning m*n cells; O(m*n) space for the list

Approach 2 — Best: multi-source BFS
  Put ALL rotten oranges in the queue at the start (many sources). BFS spreads level by level:
  everything in the queue now = rotten at this minute; their fresh neighbors = rotten next minute.
  So one BFS level = one minute (same as #102 Level Order: `for _ in range(len(queue))`).
  Count fresh oranges first; each time one rots, fresh -= 1. At the end fresh == 0 → minutes, else -1.
  Complexity: O(m*n) time — each cell is enqueued at most once; O(m*n) space for the queue

  vs #200 Number of Islands: that BFS starts from ONE cell and just visits; here BFS starts from
  ALL rotten cells together and COUNTS LEVELS (= time / distance).

No try · 2026-12-21 · Roma asked for the answer before attempting (Hint S)
"""
from collections import deque
from typing import List


# ---------- Approach 1: Brute force — simulate minute by minute ----------
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        minutes = 0
        while True:
            to_rot = []  # 這一分鐘會被傳染的新鮮橘子（先收集，等一下一起變爛）
            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] != 2:
                        continue
                    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                            to_rot.append((nr, nc))
            if not to_rot:  # 這一分鐘沒有任何橘子被傳染 → 停
                break
            for r, c in to_rot:
                grid[r][c] = 2  # 一起變爛（如果邊掃邊改，剛變爛的會在同一分鐘繼續傳染 → 算錯時間）
            minutes += 1
        for row in grid:
            if 1 in row:  # 還有新鮮的 → 永遠碰不到爛的
                return -1
        return minutes


# ---------- Approach 2: Best — multi-source BFS ----------
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))  # 所有爛橘子都是起點，一開始全部放進 queue（multi-source）
                elif grid[r][c] == 1:
                    fresh += 1  # 先數有幾顆新鮮的；用途：① 全部爛完就立刻停，不會多算一分鐘 ② 最後不用再掃一次 grid 就知道要不要回 -1。不數也可以（見最下面 follow-up）

        minutes = 0
        while queue and fresh > 0:  # fresh == 0 就停，不然最後會多算一分鐘
            for _ in range(len(queue)):  # 現在 queue 裡的 = 這一分鐘爛的；先固定數量，迴圈中加進去的屬於下一分鐘
                r, c = queue.popleft()
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2  # 進 queue 時就改成爛的 = 標記走過，不會被重複加入
                        fresh -= 1
                        queue.append((nr, nc))
            minutes += 1  # 一整層處理完 = 過了一分鐘

        return minutes if fresh == 0 else -1  # 還有新鮮的 = 被 0 隔開、永遠碰不到


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, multi-source BFS）。

# ── 1. Clarify ──
# Restate: "Rotten oranges spread to fresh neighbors — up, down, left, right — once per minute.
#  I return how many minutes until no fresh orange is left, or minus one if some can never rot."
# Ask:
#   "Do diagonals count?"                         → No, 4 directions only.
#   "If there are no fresh oranges at the start?" → Return 0.
#   "Do all rotten oranges spread at the same time?" → Yes, simultaneously.
#   "Can I modify the grid?"                      → Yes.

# ── 2. Approach ──
# "Brute force: simulate. Each minute, scan the whole grid, find fresh oranges next to rotten
#  ones, rot them together, and repeat until nothing changes. That's up to m·n minutes times
#  an m·n scan — O of (m·n) squared."
# "Better: this is a shortest-distance problem from many starting points, so multi-source BFS.
#  I put every rotten orange in the queue at once. Each BFS level is one minute. I also count
#  fresh oranges and decrement when one rots; if any are left at the end, return minus one.
#  That's O of m·n. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# queue = deque(); fresh = 0
#     natural: "A queue for the BFS, and a counter for fresh oranges."
# for r ... for c ...: if grid[r][c] == 2: queue.append((r, c)) elif grid[r][c] == 1: fresh += 1
#     literal: "if grid at r, c equals two, queue dot append r, c; else if it equals one, fresh plus-equals one"
#     natural: "Every rotten orange is a starting point; count the fresh ones."
# minutes = 0
#     natural: "Time elapsed."
# while queue and fresh > 0:
#     literal: "while queue and fresh is greater than zero"
#     natural: "Keep spreading while there's something rotten to spread from and something fresh to rot.
#              Stopping at fresh equals zero avoids counting one extra minute."
# for _ in range(len(queue)):
#     literal: "for underscore in range len of queue"
#     natural: "Process exactly the oranges that are rotten at this minute — one level."
# r, c = queue.popleft()
#     literal: "r, c equals queue dot pop-left"
# for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)): nr, nc = r + dr, c + dc
#     natural: "Check the four neighbors."
# if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
#     literal: "if nr and nc are in range and grid at nr, nc equals one"
#     natural: "If the neighbor is a fresh orange inside the grid,"
# grid[nr][nc] = 2; fresh -= 1; queue.append((nr, nc))
#     natural: "rot it now so it's never added twice, decrease fresh, and enqueue it for the next minute."
# minutes += 1
#     natural: "One full level done means one minute passed."
# return minutes if fresh == 0 else -1
#     natural: "If every fresh orange rotted, return the minutes; otherwise some were unreachable."

# ── 4. Test ──
# Example 1: [[2,1,1],
#             [1,1,0],
#             [0,1,1]]       fresh = 6, queue = [(0,0)]
#   minute 1: pop (0,0) → rot (1,0), (0,1)            fresh 4, queue [(1,0),(0,1)]
#   minute 2: pop (1,0) → rot (1,1); pop (0,1) → rot (0,2)   fresh 2, queue [(1,1),(0,2)]
#   minute 3: pop (1,1) → rot (2,1); pop (0,2) → nothing     fresh 1, queue [(2,1)]
#   minute 4: pop (2,1) → rot (2,2)                    fresh 0, queue [(2,2)]
#   loop stops (fresh == 0) → return 4 ✓
# Example 2: bottom-left (2,0) is surrounded by 0s → never rotted → fresh 1 at the end → -1 ✓
# Example 3: [[0,2]] → fresh = 0 → loop never runs → 0 ✓
# Edge — no rotten at all but some fresh: queue empty → loop never runs → fresh > 0 → -1 ✓
# Edge — all empty: fresh = 0 → 0 ✓

# ── 5. Complexity ──
# "O of m·n time — the first scan is m·n, and each cell enters the queue at most once and checks
#  four neighbors. O of m·n space for the queue in the worst case."

# ── 6. Follow-up ──
# Q: "Why BFS and not DFS?"
#    "BFS expands in rings, so the level number is exactly the time. DFS goes deep along one path
#     first and would give wrong times without extra work."
# Q: "Why put all rotten oranges in the queue at the start instead of running BFS from each?"
#    "They all spread at the same time. Running a BFS per rotten orange would be O of (m·n) squared
#     and I'd have to take the minimum time per cell. Multi-source does it in one pass."
# Q: "What if you can't modify the grid?"
#    "Keep a visited set of (r, c) for rotted cells."
# Q: "Do you need the fresh counter?"
#    "No. I could run BFS until the queue is empty, only add a minute when a level actually rots
#     something, then scan the grid once more for any 1 to decide minus one. Same O of m·n.
#     The counter just lets me stop exactly when the last orange rots and skip the final scan."
#    （不數 fresh 的寫法：每層用 rotted = False 記這一分鐘有沒有傳染到；有才 minutes += 1；
#      queue 空了再掃一次 grid，還有 1 → -1。）
# Q: "Return the time each orange rots?"
#    "Store the level in a separate dist grid when I enqueue each cell." (same idea as #542 01 Matrix)
