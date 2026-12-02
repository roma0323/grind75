"""
#232 Implement Queue using Stacks · Easy · Stack · Technique: two stacks (in / out), transfer only when out is empty
Problem: https://leetcode.com/problems/implement-queue-using-stacks/
Editorial: https://leetcode.com/problems/implement-queue-using-stacks/editorial/

Implement a first-in-first-out (FIFO) queue using only two stacks:
  - push(x): push x to the back of the queue.
  - pop(): remove the element at the front and return it.
  - peek(): return the element at the front.
  - empty(): return True if the queue is empty.
  Only standard stack operations are allowed: push to top, peek / pop from top, size, is empty.
  （白話：stack 是「後進先出」（一疊盤子，只能拿最上面），queue 是「先進先出」（排隊，先來的先走）。
    只准用 stack 的操作（append、pop()、[-1]、len / not），做出排隊的效果。
    關鍵：把一疊盤子一個一個搬到另一疊，順序會整個反過來 → 最早放的變成在最上面。）
Example: push(1); push(2); peek() → 1; pop() → 1; empty() → False
Constraints: 1 <= x <= 9; at most 100 calls to push, pop, peek, empty;
             all calls to pop and peek are valid (queue is not empty).
Follow-up: every operation amortized O(1) — n operations take O(n) in total.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (keep the front on top; move everything on every push)
  One main stack s1 whose TOP is the queue's FRONT, plus a helper stack s2.
  push(x): pour s1 into s2, put x into the now-empty s1 (x lands at the bottom = back of the line),
  pour s2 back. pop / peek / empty just use s1's top.
  Complexity: push O(n); pop, peek, empty O(1); O(n) space

Approach 2 — Optimal (in-stack + out-stack, lazy transfer)
  push always goes to in_stack. pop / peek read out_stack's top.
  Only when out_stack is EMPTY, pour all of in_stack into it: the order flips, so the oldest
  element ends up on top. Never pour while out_stack still has items — newer elements would
  land on top of older ones and cut in line.
  Each element is moved at most once (in → out), so n operations cost O(n) total.
  Complexity: push O(1); pop, peek amortized O(1) (one call can be O(n)); empty O(1); O(n) space

No try · 2026-12-02 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-04, redo from blank
"""


# ---------- Approach 1: Brute force (move everything on every push) ----------
class MyQueue:

    def __init__(self):
        self.s1 = []                                # 主 stack：頂端（list 尾端）= queue 最前面
        self.s2 = []                                # 搬家時暫放用的 stack

    def push(self, x: int) -> None:
        while self.s1:                              # 1. s1 整疊搬到 s2（順序反過來）
            self.s2.append(self.s1.pop())
        self.s1.append(x)                           # 2. x 放進空的 s1 → 在最底下 = 排在隊伍最後
        while self.s2:                              # 3. 再搬回來，順序反回去；x 還是在最底
            self.s1.append(self.s2.pop())

    def pop(self) -> int:
        return self.s1.pop()                        # 頂端就是最早進來的

    def peek(self) -> int:
        return self.s1[-1]                          # 看頂端，不拿走

    def empty(self) -> bool:
        return not self.s1                          # s1 空 = queue 空


# ---------- Approach 2: Optimal (in / out stacks, lazy transfer) ----------
class MyQueue:

    def __init__(self):
        self.in_stack = []                          # 新來的都先放這裡（頂端 = 最新的）
        self.out_stack = []                         # 出隊從這裡拿（頂端 = 最舊的）

    def push(self, x: int) -> None:
        self.in_stack.append(x)                     # 直接放進 in，O(1)

    def pop(self) -> int:
        self.peek()                                 # 先呼叫 peek：確保 out 頂端就是最前面那個（需要時會搬家）
        return self.out_stack.pop()                 # 拿走 out 的頂端並回傳

    def peek(self) -> int:
        if not self.out_stack:                      # out 空了才搬；out 還有東西就不能搬，不然新的會壓在舊的上面插隊
            while self.in_stack:                    # in 整疊一個一個搬到 out → 順序反過來，最早進來的到 out 頂端
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack[-1]                   # out 頂端 = queue 最前面

    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack  # 兩個都空才是空


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2）。

# ── 1. Clarify ──
# Restate: "I need a first-in-first-out queue with push, pop, peek and empty, built only from
#           stack operations: push to the top, pop or peek the top, size, and is-empty."
# Ask:
#   "Can pop or peek be called on an empty queue?" → No, all calls are valid.
#   "Can I use a Python list as a stack?"           → Yes, with only append, pop(), [-1] and len.
#   "Is there a target complexity?"                 → Follow-up: amortized O(1) per operation.

# ── 2. Approach ──
# "A stack reverses order. If I pour one stack into another, the oldest element ends up on top —
#  which is exactly the queue's front."
# "The simple way keeps the front on top all the time: on every push I pour everything out,
#  put the new element at the bottom, and pour it back. That makes push O of n."
# "Better: two stacks, in and out. push goes to in. pop and peek read from out. Only when out
#  is empty do I pour all of in into out. Each element moves at most once, so every operation
#  is amortized O of one. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# self.in_stack = []
#     literal: "self dot in-stack equals an empty list"
#     natural: "New elements go here."
# self.out_stack = []
#     literal: "self dot out-stack equals an empty list"
#     natural: "Elements leave from here; its top is the front of the queue."
# push: self.in_stack.append(x)
#     literal: "self dot in-stack dot append x"
#     natural: "Push is just a push onto the in stack."
# pop: self.peek()
#     literal: "self dot peek"
#     natural: "Reuse peek to make sure the front is on top of out —"
# return self.out_stack.pop()
#     literal: "return self dot out-stack dot pop"
#     natural: "— then pop it."
# peek: if not self.out_stack:
#     literal: "if not self dot out-stack"
#     natural: "Only when out is empty —"
#     while self.in_stack:
#         literal: "while self dot in-stack"
#         natural: "while in still has elements —"
#         self.out_stack.append(self.in_stack.pop())
#             literal: "self dot out-stack dot append, self dot in-stack dot pop"
#             natural: "move the top of in onto out. This reverses the order, so the oldest ends up on top."
# return self.out_stack[-1]
#     literal: "return self dot out-stack at minus one"
#     natural: "The top of out is the front of the queue."
# empty: return not self.in_stack and not self.out_stack
#     literal: "return not self dot in-stack and not self dot out-stack"
#     natural: "The queue is empty only when both stacks are empty."

# ── 4. Test ──
# call      | in_stack | out_stack | returns
# push(1)   | [1]      | []        | –
# push(2)   | [1, 2]   | []        | –
# peek()    | []       | [2, 1]    | 1   ← out was empty → poured: pop 2, then pop 1; top = 1  ✓
# pop()     | []       | [2]       | 1   ← out not empty → no pour; pop top  ✓
# empty()   | []       | [2]       | False  ✓
# Edge — push between pops (why we only pour when out is empty):
# push(3)   | [3]      | [2]       | –
# pop()     | [3]      | []        | 2   ← out not empty → 2 leaves before 3  ✓
# pop()     | []       | []        | 3   ← out empty → pour [3] → pop 3  ✓
# Edge — empty() after everything is popped → both empty → True  ✓

# ── 5. Complexity ──
# "push and empty are O of one. A single pop or peek can be O of n when it pours, but each
#  element is pushed onto in once, moved to out once, and popped from out once — at most
#  three stack operations per element. So n operations cost O of n total: amortized O of one.
#  Space is O of n for the elements stored."

# ── 6. Follow-up ──
# Q: "What does amortized O(1) mean here?"
#    "Some single calls are slow, but averaged over any sequence of n operations the total is
#     O of n, because no element is ever moved more than once."
# Q: "Why not pour in into out on every pop?"
#    "If out still has older elements, pouring puts newer ones on top of them, and they'd
#     leave first — that breaks FIFO."
# Q: "In real Python code, how would you write a queue?"
#    "collections.deque — append and popleft are both O of one. list.pop(0) is O of n."
# Q: "Can you do the reverse — a stack using queues (#225)?"
#    "Yes, with one queue: after pushing x, rotate the other n minus one elements to the back,
#     so x is at the front. push is O of n, pop and top are O of one."
