"""
#733 Flood Fill · Easy · Graph · Technique: DFS / BFS
Problem: https://leetcode.com/problems/flood-fill/
Editorial: https://leetcode.com/problems/flood-fill/editorial/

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

Approach 2 — BFS (queue)
  Same idea, but process pixels in waves with a queue instead of recursion.
  No recursion-depth limit.
  Complexity: O(m*n) time, O(m*n) space for the queue in the worst case

Next: try 1 — write both from blank without looking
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


# ---------- Approach 2: BFS (queue) ----------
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
