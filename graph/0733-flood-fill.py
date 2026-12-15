"""
#733 Flood Fill · Easy · Graph · Technique: DFS / BFS on a grid (4 neighbors, stop at a different color)
Problem: https://leetcode.com/problems/flood-fill/
Editorial: https://leetcode.com/problems/flood-fill/editorial/

You are given an m x n grid of integers `image`, and integers sr, sc, color. Starting from pixel
image[sr][sc], change its color to `color`, then do the same for every pixel connected to it
(up / down / left / right) that has the SAME original color as the start pixel. Return the image.
  （白話：小畫家的油漆桶。從起點開始，把「跟起點同顏色、而且上下左右連在一起」的那一整塊都塗成新顏色。斜角不算相連。）
Example 1: image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2
           → [[2,2,2],[2,2,0],[2,0,1]]   (bottom-right 1 is only diagonally connected → not painted)
Example 2: image = [[0,0,0],[0,0,0]], sr = 0, sc = 0, color = 0 → unchanged (already that color)
Constraints: 1 <= m, n <= 50; 0 <= image[i][j], color < 2^16; 0 <= sr < m; 0 <= sc < n

Source: reference solutions written by Claude (not a practice attempt yet)

Note: like Invert Binary Tree, there is no slower "brute force" — every pixel
in the region must be visited once. The two approaches differ in HOW we visit.

Edge case: if the start pixel already has `color`, return the image as-is.
Otherwise recolored pixels would still match and we would loop forever.

Approach 1 — DFS (recursion)
  Recolor the current pixel, then recurse into the 4 neighbors (up, down,
  left, right) that are inside the grid and still have the original color.
  Complexity: O(m*n) time, O(m*n) space for the call stack in the worst case
  Caveat: Python's default recursion limit is ~1000. A 50x50 snake-shaped
  region is ~1300 deep and raised RecursionError in a local test; whether it
  fails on LeetCode depends on the judge's limit. BFS avoids this entirely.

Approach 2 — Best: BFS (queue)
  Same idea, but process pixels in waves with a queue instead of recursion.
  No recursion-depth limit.
  Complexity: O(m*n) time, O(m*n) space for the queue in the worst case

No try · 2026-12-15 · Roma asked for the answer before attempting (Hint S)
"""
from collections import deque
from typing import List


# ---------- Approach 1: DFS (recursion) ----------
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:  # image: 二維 list（list 裡裝 list，每個是一列）；sr, sc: 起點的 row、column；color: 新顏色；-> 回傳改好的 image。型別只是說明，不寫也能跑
        original = image[sr][sc]
        if original == color:  # ⚠ 邊界案例（我原本沒想到）：新顏色 == 原本顏色時，塗了等於沒塗，「顏色不對就停」永遠擋不住 → 無限遞迴；要直接 return
            return image
        rows, cols = len(image), len(image[0])

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return
            if image[r][c] != original:
                return
            image[r][c] = color
            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)

        dfs(sr, sc)
        return image


# ---------- Approach 2: Best — BFS (queue) ----------
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        original = image[sr][sc]
        if original == color:  # ⚠ 邊界案例（我原本沒想到）：新顏色 == 原本顏色時，塗了等於沒塗，「顏色不對就停」永遠擋不住 → 無限遞迴；要直接 return
            return image
        rows, cols = len(image), len(image[0])

        image[sr][sc] = color
        queue = deque([(sr, sc)])  # (sr, sc) 是 tuple（座標綁成一組）；[ ] 包成 list 交給 deque → 隊伍裡一開始排 1 個座標。等於 queue = deque(); queue.append((sr, sc))
        while queue:
            r, c = queue.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == original:
                    image[nr][nc] = color  # recolor when enqueuing so it isn't added twice
                    queue.append((nr, nc))
        return image


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, BFS）。

# ── 1. Clarify ──
# Restate: "Starting at (sr, sc), I repaint the whole connected region that has the start pixel's
#  original color, where connected means up, down, left or right. Then I return the image."
# Ask:
#   "Do diagonals count as connected?"                 → No, only the 4 directions.
#   "Can I modify the image in place?"                 → Yes, and return it.
#   "What if the new color equals the original color?" → Nothing changes; return the image as-is.
#   "How big is the grid?"                             → Up to 50 x 50.

# ── 2. Approach ──
# "There's no slower brute force here: I have to touch every pixel in the region once, so
#  O of m times n is the floor. The question is how I traverse."
# "DFS with recursion is shortest, but a 50 by 50 snake-shaped region can go ~1300 calls deep,
#  past Python's default recursion limit."
# "So I'll use BFS with a queue: paint the start, then pop a pixel, check its 4 neighbors, and
#  paint and enqueue every neighbor that still has the original color. Painting when I enqueue
#  also marks it as visited. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# original = image[sr][sc]
#     literal: "original equals image at row sr, column sc"
#     natural: "Remember the start pixel's color."
# if original == color: return image
#     literal: "if original equals color, return image"
#     natural: "If it's already the new color, nothing to do — and this also prevents an infinite loop."
# rows, cols = len(image), len(image[0])
#     literal: "rows, cols equals len of image, len of image at zero"
#     natural: "Grid size for bounds checks."
# image[sr][sc] = color; queue = deque([(sr, sc)])
#     literal: "image at sr, sc equals color; queue equals a deque with the tuple sr, sc"
#     natural: "Paint the start and put it in the queue."
# while queue: r, c = queue.popleft()
#     literal: "while queue: r, c equals queue dot pop-left"
#     natural: "While there are pixels to expand, take the oldest one."
# for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
#     literal: "for dr, dc in up, down, left, right"
#     natural: "Look at the four neighbors."
# nr, nc = r + dr, c + dc
#     literal: "nr, nc equals r plus dr, c plus dc"
#     natural: "Neighbor's coordinates."
# if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == original:
#     literal: "if nr is in range and nc is in range and image at nr, nc equals original"
#     natural: "If it's inside the grid and still the original color,"
# image[nr][nc] = color; queue.append((nr, nc))
#     literal: "image at nr, nc equals color; queue dot append nr, nc"
#     natural: "paint it now so it's never added twice, and enqueue it."
# return image
#     natural: "Return the painted image."

# ── 4. Test ──
# Example 1: image = [[1,1,1],[1,1,0],[1,0,1]], start (1,1), color 2, original 1
#   paint (1,1); queue [(1,1)]
#   pop (1,1): up (0,1)=1 paint, down (2,1)=0 no, left (1,0)=1 paint, right (1,2)=0 no
#              queue [(0,1),(1,0)]
#   pop (0,1): up out, down (1,1)=2 no, left (0,0)=1 paint, right (0,2)=1 paint
#              queue [(1,0),(0,0),(0,2)]
#   pop (1,0): down (2,0)=1 paint → queue [(0,0),(0,2),(2,0)]
#   pop (0,0), (0,2), (2,0): no new original-colored neighbors → queue empty
#   result [[2,2,2],[2,2,0],[2,0,1]]; (2,2) stays 1, only diagonal  ✓
# Edge — original == color (Example 2): return immediately, unchanged  ✓
# Edge — 1 x 1 grid: paint the one pixel, no neighbors  ✓
# Edge — whole grid one color: every pixel painted once, O(m·n)  ✓

# ── 5. Complexity ──
# "O of m times n time — each pixel is painted and enqueued at most once, and checks 4 neighbors.
#  O of m times n space for the queue in the worst case."

# ── 6. Follow-up ──
# Q: "Why paint when enqueuing, not when popping?"
#    "Otherwise the same pixel can be added to the queue several times by different neighbors
#     before it's popped. Painting early marks it as visited."
# Q: "What if you can't modify the input?"
#    "Copy the image first, or keep a visited set of (r, c)."
# Q: "Diagonals count too?"
#    "Use 8 directions instead of 4; the rest is the same."
# Q: "Count how many separate regions there are?" (Number of Islands)
#    "Loop over every cell; each time I find an unvisited one, flood-fill it and add one to the count."
