"""
#200 Number of Islands · Medium · Graph · Technique: DFS / BFS on a grid (count connected components, sink each island)
Problem: https://leetcode.com/problems/number-of-islands/
Editorial: https://leetcode.com/problems/number-of-islands/editorial/

Given an m x n 2D binary grid `grid` of '1's (land) and '0's (water), return the number of islands.
An island is surrounded by water and is formed by connecting adjacent lands horizontally or
vertically. All four edges of the grid are surrounded by water.
  （白話：地圖上 '1' 是陸地、'0' 是海。上下左右連在一起的陸地算同一座島，斜角不算。問有幾座島。）
Example 1: grid = [["1","1","1","1","0"],
                   ["1","1","0","1","0"],
                   ["1","1","0","0","0"],
                   ["0","0","0","0","0"]] → 1
Example 2: grid = [["1","1","0","0","0"],
                   ["1","1","0","0","0"],
                   ["0","0","1","0","0"],
                   ["0","0","0","1","1"]] → 3
Constraints: 1 <= m, n <= 300; grid[i][j] is '0' or '1' (strings, not ints)

Source: reference solutions written by Claude (not a practice attempt yet)

Note: like Flood Fill (#733), there is no slower "brute force" — every cell has to be
looked at once, so O(m*n) is the floor. The approaches differ in HOW we explore an island.

Core idea (both approaches): scan every cell. When we hit a '1' that hasn't been visited,
that's a NEW island → count += 1, then flood-fill ("sink") the whole island to '0'
so none of its cells is counted again. = #733 Flood Fill run once per island.

Approach 1 — DFS (recursion)
  On a '1': count it, then recursively sink it and its 4 neighbors.
  Complexity: O(m*n) time, O(m*n) space for the call stack in the worst case
  Caveat: a 300x300 grid that is all land can recurse ~90,000 deep →
  past Python's default recursion limit (~1000) → RecursionError. Fine in Java/C++
  for most inputs, risky in Python.

Approach 2 — Best: BFS (queue)
  Same scan + count, but sink each island with a deque. Mark a cell '0' when it is
  ENQUEUED (not when popped) so it is never added twice. No recursion limit.
  Complexity: O(m*n) time, O(min(m, n)) queue size in practice, O(m*n) as a safe upper bound

No try · 2026-12-21 · Roma asked for the answer before attempting (Hint S)
"""
from collections import deque
from typing import List


# ---------- Approach 1: DFS (recursion) ----------
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def sink(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return
            if grid[r][c] != "1":
                return
            grid[r][c] = "0"  # 標記走過：直接把陸地變成海，之後不會再數到
            sink(r - 1, c)
            sink(r + 1, c)
            sink(r, c - 1)
            sink(r, c + 1)

        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    sink(r, c)
        return count


# ---------- Approach 2: Best — BFS (queue) ----------
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        count = 0

        for r in range(rows):  # r = row（第幾列，往下數）；c = column（第幾行，往右數）；(r, c) 就是一格的座標
            for c in range(cols):
                if grid[r][c] != "1":  # 海，或是已經被沉掉的陸地 → 跳過
                    continue
                count += 1  # 碰到一塊還沒走過的陸地 = 新的一座島
                grid[r][c] = "0"  # 起點先沉掉（變成海），之後不會再被數到
                queue = deque([(r, c)])  # deque = 排隊用的 list（兩頭都能快速進出）；一開始隊伍裡只排了起點這一格 (r, c)
                while queue:  # 隊伍裡還有人在排 → 繼續；空了 = 這座島的格子都處理完了
                    cr, cc = queue.popleft()  # 從隊伍「最前面」叫一格出來；cr, cc = current row, current column（現在處理的這格）
                    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):  # dr, dc = 往哪個方向移：(-1,0) 上、(1,0) 下、(0,-1) 左、(0,1) 右
                        nr, nc = cr + dr, cc + dc  # nr, nc = new row, new column = 鄰居那格的座標
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":  # 鄰居沒有超出地圖（先檢查才能讀 grid）而且是陸地
                            grid[nr][nc] = "0"  # 進 queue 時就沉掉，不然同一格會被不同鄰居重複加入
                            queue.append((nr, nc))  # 把鄰居排到隊伍「最後面」，等一下輪到它時再看它的鄰居
        return count


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, BFS）。

# ── 1. Clarify ──
# Restate: "The grid has '1' for land and '0' for water. Land cells connected up, down, left or
#  right form one island. I return how many islands there are."
# Ask:
#   "Do diagonals count as connected?"          → No, only the 4 directions.
#   "Are the cells strings or ints?"            → Strings, '1' and '0'.
#   "Can I modify the grid in place?"           → Yes. (If not: use a visited set.)
#   "How big can it be? Can it be empty?"       → Up to 300 x 300, at least 1 x 1.

# ── 2. Approach ──
# "I have to look at every cell at least once, so O of m times n is the best possible."
# "The idea: scan the grid cell by cell. Each time I hit a land cell I haven't visited yet, that's
#  a new island, so I add one to the count. Then I flood-fill that whole island and turn it into
#  water, so none of its cells gets counted again."
# "For the flood fill, DFS recursion is shortest, but an all-land 300 by 300 grid can go 90,000
#  calls deep, which breaks Python's recursion limit. So I'll use BFS with a queue, and sink each
#  cell when I enqueue it. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# rows, cols = len(grid), len(grid[0])
#     literal: "rows, cols equals len of grid, len of grid at zero"
#     natural: "Grid size for the bounds checks."
# count = 0
#     natural: "Number of islands found so far."
# for r in range(rows): for c in range(cols):
#     literal: "for r in range rows, for c in range cols"
#     natural: "Scan every cell."
# if grid[r][c] != "1": continue
#     literal: "if grid at r, c is not one, continue"
#     natural: "Skip water and land I've already sunk."
# count += 1
#     literal: "count plus-equals one"
#     natural: "Unvisited land means a new island."
# grid[r][c] = "0"; queue = deque([(r, c)])
#     literal: "grid at r, c equals zero; queue equals a deque with r, c"
#     natural: "Sink the start cell and put it in the queue."
# while queue: cr, cc = queue.popleft()
#     literal: "while queue: cr, cc equals queue dot pop-left"
#     natural: "Expand the island one cell at a time."
# for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
#     literal: "for dr, dc in up, down, left, right"
#     natural: "Look at the four neighbors."
# nr, nc = cr + dr, cc + dc
#     literal: "nr, nc equals cr plus dr, cc plus dc"
#     natural: "Neighbor's coordinates."
# if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
#     literal: "if nr is in range and nc is in range and grid at nr, nc equals one"
#     natural: "If the neighbor is inside the grid and still land,"
# grid[nr][nc] = "0"; queue.append((nr, nc))
#     literal: "grid at nr, nc equals zero; queue dot append nr, nc"
#     natural: "sink it now so it's never added twice, and enqueue it."
# return count
#     natural: "After the scan, count is the number of islands."

# ── 4. Test ──
# Example 2:
#   1 1 0 0 0
#   1 1 0 0 0
#   0 0 1 0 0
#   0 0 0 1 1
#   (0,0)='1' → count 1, BFS sinks (0,0),(0,1),(1,0),(1,1)
#   (0,1),(1,0),(1,1) now '0' → skipped
#   (2,2)='1' → count 2, BFS: no land neighbors ((3,3) is diagonal, not connected)
#   (3,3)='1' → count 3, BFS sinks (3,3),(3,4)
#   (3,4) now '0' → skipped. Return 3  ✓
# Example 1: one connected shape → (0,0) sinks everything → 1  ✓
# Edge — all water: never enter the if → 0  ✓
# Edge — all land 300 x 300: one BFS sinks all, count 1, no recursion issue  ✓
# Edge — checkerboard (land only diagonal): every '1' is its own island  ✓

# ── 5. Complexity ──
# "O of m times n time: the scan visits each cell once, and each land cell is enqueued and
#  popped at most once, checking 4 neighbors. O of m times n space in the worst case for the
#  queue; in practice BFS's frontier is about min of m and n."

# ── 6. Follow-up ──
# Q: "What if you can't modify the grid?"
#    "Keep a visited set of (r, c) instead of writing '0'; same complexity, O(m·n) extra space."
# Q: "Why not DFS?"
#    "Same complexity, but recursion depth can reach m times n, which overflows Python's stack.
#     An iterative DFS with an explicit stack also works."
# Q: "What if land is added one cell at a time and you report the count after each?" (#305)
#    "Union Find: each new land cell starts as its own island, count plus one; union it with
#     each land neighbor, and every successful union means count minus one. Nearly O(1) per add."
# Q: "Return the size of the largest island?" (#695)
#    "Same scan, but the BFS counts the cells it sinks; keep the max."
# Q: "Diagonals count too?"
#    "Use 8 directions instead of 4."
