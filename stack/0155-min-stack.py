"""
#155 Min Stack · Medium · Stack · Technique: design — each stack cell stores (val, min of itself and everything below)
Problem: https://leetcode.com/problems/min-stack/
Editorial: https://leetcode.com/problems/min-stack/editorial/

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time:
  - MinStack(): initialize the stack.
  - push(val): push val onto the stack.
  - pop(): remove the element on the top.
  - top(): get the top element.
  - getMin(): retrieve the minimum element in the stack.
  Every function must be O(1).
  （白話：一般的 stack 再多一個功能 getMin()：隨時問「現在 stack 裡最小的是誰」，而且要 O(1)，
    不能每次都把整疊看一遍。難在 pop 之後：如果最小的那個被拿走了，下一個最小是誰？
    關鍵：stack 只會從頂端變動，壓在下面的永遠不會變 → 每一格可以記住
    「從最底下到我這格為止，最小是多少」，pop 掉上面的，下面那格記的答案還是對的。）
Example: push(-2); push(0); push(-3); getMin() → -3; pop(); top() → 0; getMin() → -2
Constraints: -2^31 <= val <= 2^31 - 1; pop, top and getMin are always called on a non-empty stack;
             at most 3 * 10^4 calls in total.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (plain stack, scan for the min)
  A normal list as the stack. getMin looks at every element with min(self.stack).
  Complexity: push, pop, top O(1); getMin O(n); O(n) space
  Note: breaks the "every function O(1)" requirement.

Approach 2 — Optimal (each cell stores (val, min so far))
  Push the pair (val, current_min), where current_min = min(val, the min stored in the cell below).
  Elements below a cell never change while that cell is in the stack, so the stored min stays correct.
  After a pop, the new top's stored min is exactly the min of what's left.
  getMin = the top cell's stored min; top = the top cell's val.
  Complexity: every operation O(1); O(n) space (two numbers per element)

No try · 2026-12-02 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-04, redo from blank
"""


# ---------- Approach 1: Brute force (scan for the min) ----------
class MinStack:

    def __init__(self):
        self.stack = []                             # 普通的 stack（Python list，只用尾端）

    def push(self, val: int) -> None:
        self.stack.append(val)                      # 放到頂端

    def pop(self) -> None:
        self.stack.pop()                            # 拿走頂端

    def top(self) -> int:
        return self.stack[-1]                       # 看頂端

    def getMin(self) -> int:
        return min(self.stack)                      # 整疊從頭看到尾找最小 → O(n)，不符合題目要求


# ---------- Approach 2: Optimal (store (val, min so far) in each cell) ----------
class MinStack:

    def __init__(self):
        self.stack = []                             # 每一格存 (val, 從最底下到這格為止的最小值)

    def push(self, val: int) -> None:
        if self.stack:                              # 下面有東西
            cur_min = min(val, self.stack[-1][1])   # 新的最小 = 我自己 vs 下面那格記的最小，取小的
        else:                                       # stack 是空的 → 我自己就是最小
            cur_min = val
        self.stack.append((val, cur_min))           # 存成 tuple：(值, 到我為止的最小)

    def pop(self) -> None:
        self.stack.pop()                            # 整格拿走；下面那格記的最小值本來就沒算到我 → 還是對的

    def top(self) -> int:
        return self.stack[-1][0]                    # 頂端那格的 [0] = 值

    def getMin(self) -> int:
        return self.stack[-1][1]                    # 頂端那格的 [1] = 整疊的最小 → O(1)


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2）。

# ── 1. Clarify ──
# Restate: "I need a stack with push, pop, top, and getMin, and every operation must be O of one."
# Ask:
#   "Can pop, top or getMin be called on an empty stack?" → No, always non-empty.
#   "Can there be duplicate values or negatives?"          → Yes, any 32-bit integer.
#   "Does pop need to return the value?"                   → No, pop returns nothing here.

# ── 2. Approach ──
# "The simple way is a normal stack and getMin scans everything — O of n, which breaks the requirement."
# "Key observation: a stack only changes at the top. While an element is in the stack, everything
#  below it never changes. So each cell can remember the minimum of itself and everything below it.
#  When I push, the new min is the smaller of the new value and the min stored in the cell below.
#  getMin just reads the top cell's stored min, and after a pop the new top already has the right
#  answer. Everything is O of one. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# self.stack = []
#     literal: "self dot stack equals an empty list"
#     natural: "Each cell holds a pair: the value and the min up to that cell."
# push: if self.stack:
#     literal: "if self dot stack"
#     natural: "If there's something below —"
#     cur_min = min(val, self.stack[-1][1])
#         literal: "cur-min equals min of val and self dot stack at minus one, at one"
#         natural: "the new min is the smaller of val and the min stored in the top cell."
# else: cur_min = val
#     literal: "else, cur-min equals val"
#     natural: "Empty stack, so val itself is the min."
# self.stack.append((val, cur_min))
#     literal: "self dot stack dot append the tuple val comma cur-min"
#     natural: "Push the pair."
# pop: self.stack.pop()
#     literal: "self dot stack dot pop"
#     natural: "Remove the top pair. The cell below never included it, so its min is still right."
# top: return self.stack[-1][0]
#     literal: "return self dot stack at minus one, at zero"
#     natural: "The value in the top cell."
# getMin: return self.stack[-1][1]
#     literal: "return self dot stack at minus one, at one"
#     natural: "The min stored in the top cell is the min of the whole stack."

# ── 4. Test ──
# call      | stack (bottom → top)               | returns
# push(-2)  | [(-2,-2)]                          | –      ← empty, min = -2
# push(0)   | [(-2,-2), (0,-2)]                  | –      ← min(0, -2) = -2
# push(-3)  | [(-2,-2), (0,-2), (-3,-3)]         | –      ← min(-3, -2) = -3
# getMin()  | same                               | -3     ← top cell's min  ✓
# pop()     | [(-2,-2), (0,-2)]                  | –      ← -3 is gone; cell below still says -2
# top()     | same                               | 0      ✓
# getMin()  | same                               | -2     ✓
# Edge — duplicates of the min: push(1), push(1), pop() → [(1,1)] → getMin 1  ✓
# Edge — increasing pushes: push(1), push(2), push(3) → every cell stores min 1  ✓

# ── 5. Complexity ──
# "push, pop, top and getMin are all O of one — each only touches the top of the list.
#  Space is O of n, two numbers per element."

# ── 6. Follow-up ──
# Q: "Can you use less space?"
#    "Keep a second stack that only stores minimums: push val onto it when val is less than or
#     equal to its top; when popping, also pop it if the popped value equals its top. Use 'less than
#     or equal' so duplicates of the min are counted. Worst case is still O of n, but it's smaller
#     when the minimum rarely changes."
# Q: "Why is the stored min still correct after a pop?"
#    "Each cell's min only depends on the cells below it, and a stack never changes anything below
#     the top. Popping removes the top cell, so nothing the remaining cells depend on has changed."
# Q: "How would you make a Max Stack?"
#    "Same idea, store the max so far instead of the min."
# Q: "What changes in Java or C++?"
#    "Use a stack of int pairs, or two stacks. No overflow issue here since we only compare values."
