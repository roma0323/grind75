# Graph（圖）與 Grid（格子）

## 這是什麼

一堆**點**，和點之間的**連線**。Tree 其實是一種特別的 graph（沒有環、每個點只有一個爸爸）。

很多題目的 graph 不會直接給你點和線，而是藏在一個**二維格子（grid / matrix）**裡：

```
       c=0 c=1 c=2
r=0  [  1,  1,  1 ]
r=1  [  1,  1,  0 ]
r=2  [  1,  0,  1 ]
```

- 每一格是一個點，用 `(r, c)` 表示：第 r 列（row）、第 c 行（column）
- 上下左右相鄰的格子之間有連線

```python
image[r][c]          # 第 r 列、第 c 行那一格
rows = len(image)    # 有幾列
cols = len(image[0]) # 有幾行
```

## 上下左右四個鄰居

```
          (r-1, c)
(r, c-1)   (r, c)   (r, c+1)
          (r+1, c)
```

```python
for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):   # 上、下、左、右
    nr, nc = r + dr, c + dc
    if 0 <= nr < rows and 0 <= nc < cols:            # 還在格子裡面
        ...
```

## 走訪方式（和 tree 一樣）

| 方式 | 怎麼走 | 工具 |
|---|---|---|
| DFS | 一路往某個方向走到底，再回頭 | 遞迴，或自己用 stack |
| BFS | 像水波一樣一圈一圈往外擴 | `collections.deque` |

## 最重要：避免重複走

Tree 只會往下走，不會繞回來；**graph 會繞回來**（A 的鄰居是 B，B 的鄰居也是 A）。如果不記錄「走過了」，會無限來回。

常見做法：
- **直接改掉格子的值**當作標記（例：Flood Fill 把顏色改掉，就不會再符合條件）
- 用一個 `visited = set()` 記錄走過的 `(r, c)`

## 複雜度

每一格最多處理一次 → **O(m × n) time**；遞迴深度或 queue 大小最壞也是 O(m × n)。

## 常見陷阱

- **出界**：先檢查 `0 <= r < rows and 0 <= c < cols`，再讀 `image[r][c]`
- **沒標記走過** → 無窮遞迴（Flood Fill：新顏色 == 原本顏色時，改了等於沒改，一定要先 return）
- `image[r][c]` 是先列後行，別寫反
- Python 預設遞迴深度約 1000 層，格子很大時 DFS 可能 `RecursionError` → 改用 BFS

## 常用 technique

| Technique | 什麼時候想到 | 例題 |
|---|---|---|
| DFS / BFS 走訪 | 找連通的一塊、數有幾塊 | Flood Fill、Number of Islands、Clone Graph、Pacific Atlantic |
| Multi-source BFS | 從很多起點同時往外擴，算最短距離 / 時間 | Rotting Oranges、01 Matrix、Shortest Path to Get Food |
| Union Find | 一直把東西合併成群，問誰跟誰同一群 | Accounts Merge |
| Topological sort | 有先後依賴（先修課）→ 不斷拿掉 in-degree = 0 的點 | Course Schedule、Minimum Height Trees |

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 733 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy | DFS / BFS | [0733-flood-fill.py](0733-flood-fill.py) |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | DFS / BFS（數連通塊，碰到就沉掉整座島） | [0200-number-of-islands.py](0200-number-of-islands.py) |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | multi-source BFS（所有爛橘子一起當起點，一層 = 一分鐘） | [0994-rotting-oranges.py](0994-rotting-oranges.py) |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | topological sort（Kahn's BFS：indegree 0 的先修，修完把解鎖的課 indegree − 1） | [0207-course-schedule.py](0207-course-schedule.py) |
