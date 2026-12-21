# Heap（Python `heapq`）

## 這是什麼

一個「**隨時都能 O(1) 拿到最小值**」的容器。放進去、拿出來都是 O(log n)。

長得像一棵完全二元樹，規則只有一條：**爸爸 ≤ 小孩**（min-heap）。所以最小的一定在最上面（root）。兄弟之間沒有大小關係，所以它**不是排好序的**。

```
        1            ← heap[0] 永遠是最小的
      /   \
     3     2
    / \   /
   7   4 5

Python 實際存成 list：[1, 3, 2, 7, 4, 5]
index i 的小孩在 2i+1、2i+2，爸爸在 (i-1)//2
```

```python
import heapq

h = []
heapq.heappush(h, 5)      # 放進去
heapq.heappush(h, 1)
heapq.heappush(h, 3)
h[0]                      # 1，看最小的（不拿走）
heapq.heappop(h)          # 1，拿走最小的並回傳
heapq.heapify(arr)        # 把現成的 list 原地變成 heap，O(n)
len(h)
```

### Python 只有 min-heap → 要 max-heap 就存負數

```python
heapq.heappush(h, -x)     # 存 -x
-h[0]                     # 拿回最大的
```

### 存 tuple → 照第一個欄位比大小

```python
heapq.heappush(h, (dist, x, y))   # 照 dist 排；dist 一樣才比 x，再比 y
```

## 複雜度

| 操作 | 複雜度 |
|---|---|
| `h[0]` 看最小 | O(1) |
| `heappush` / `heappop` | O(log n) |
| `heapify` | O(n) |
| 找任意值 / 刪中間的值 | O(n)（不支援） |
| 全部 pop 出來（= heap sort） | O(n log n) |

## 什麼時候想到它

- **Top K / 第 K 大、第 K 小**：只要前 K 個，不用整個 sort
- **一直要拿「目前最小 / 最大」**，而且中間還會一直加新東西進來（排程、合併 K 條 sorted list、Dijkstra）
- 看到「**k closest、k largest、k most frequent**」→ 先想 heap

## 常用 technique

| Technique | 怎麼做 | 為什麼 | 例題 |
|---|---|---|---|
| Top K：size-K heap | 要「最小的 K 個」→ 用 **max-heap** 只留 K 個；多了就 pop 掉最大的 | 最後留下來的就是最小的 K 個；O(n log k)，比 sort 的 O(n log n) 好 | K Closest Points to Origin |
| 每次拿最大的來用 | max-heap 存剩下的數量，每輪 pop 最大的、用完再 push 回去 | greedy：先處理最多的才不會卡住 | Task Scheduler |
| 合併 K 個排好的東西 | 每條的開頭放進 heap，pop 最小的後補那條的下一個 | heap 裡永遠只有 K 個 | （Merge K Sorted Lists，不在這 80 題） |

### Top K 模板（要最小的 K 個 → max-heap 存負數）

```python
heap = []
for x in nums:
    heapq.heappush(heap, -x)       # 存負數 = max-heap
    if len(heap) > k:
        heapq.heappop(heap)        # 踢掉目前最大的那個
return [-v for v in heap]          # 剩下的 K 個就是最小的 K 個
```

> 要「最大的 K 個」就反過來：用 min-heap（直接存正數），多了就 pop 最小的。
> 記法：**要小的留下來 → 把大的踢掉 → 頂端要是最大的 → max-heap**。

## 常見陷阱

- Python **沒有** max-heap，忘了加負號 → 拿到的是最小不是最大
- `heap[0]` 是最小，但 `heap[1]` **不一定**是第二小（heap 不是排好序的）
- tuple 第一個欄位一樣時會比第二個欄位；如果第二個欄位是不能比較的東西（例如 node 物件）會報錯 → 中間塞一個 index 或 counter
- 只要排一次、不會再加東西 → 直接 `sort()` 通常比較簡單，面試時可以先講 sort 當 brute force
- Top K 用 size-K heap 是 O(n log k)；把全部 push 進去再 pop K 次是 O(n + k log n)（heapify 版）— 兩個都要會講

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | top K：size-K max-heap（存 `-dist²`） | 還沒做 |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | greedy + max-heap（或直接用公式算） | 還沒做 |
