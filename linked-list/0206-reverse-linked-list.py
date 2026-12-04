"""
#206 Reverse Linked List · Easy · Linked List · Technique: reverse in place — prev / curr / next_node pointers
Problem: https://leetcode.com/problems/reverse-linked-list/
Editorial: https://leetcode.com/problems/reverse-linked-list/editorial/

Given the head of a singly linked list, reverse the list, and return the reversed list.
  （白話：每個 node 的箭頭本來指向「下一個」，全部改成指向「上一個」。
    原本的最後一個 node 變成新的 head，原本的 head 變成最後一個（指向 None）。）
Example 1: [1,2,3,4,5] → [5,4,3,2,1]
Example 2: [1,2] → [2,1]
Example 3: [] → []
Constraints: number of nodes in [0, 5000]; -5000 <= Node.val <= 5000
Follow up: A linked list can be reversed either iteratively or recursively. Could you implement both?

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (copy the values into a Python list)
  Walk the list and append every val to a Python list. Walk again and overwrite each node's val
  with values.pop() (the last value first).
  Complexity: O(n) time, O(n) extra space
  Note: changes the values, not the links — an interviewer usually wants the links reversed with O(1) space.
  （白話：node = 盒子，裡面有 val（貼紙）和 next（箭頭）。brute 是盒子跟箭頭都不動、只把貼紙重貼：
    盒子 A→B→C 還是 A→B→C，只是貼紙從 1,2,3 換成 3,2,1。最佳解是貼紙不動、把箭頭轉向：C→B→A。
    差別：外面有人拿著盒子 A 的話，brute 之後 A 的值變了；最佳解之後 A 還是 1，只是變成最後一個。）

Approach 2 — Recursive (answers the follow-up)
  reverseList(head.next) reverses everything after head and returns the new head (the old tail).
  Now head.next is the last node of that reversed part, so hook head behind it:
  head.next.next = head, then head.next = None. Base case: empty list or one node → return head.
  Complexity: O(n) time, O(n) space for the call stack (5000 nodes is fine; very long lists could overflow)

Approach 3 — Optimal (iterative, three pointers)
  prev = None, curr = head. At each step: save next_node = curr.next, flip curr.next = prev,
  then move both forward (prev = curr, curr = next_node). When curr is None, prev is the new head.
  Complexity: O(n) time, O(1) extra space

No try · 2026-12-04 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-06, redo from blank
"""
from typing import Optional


# Definition for singly-linked list (LeetCode provides this).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ---------- Approach 1: Brute force (copy the values) ----------
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        values = []                                 # Python list，放每個 node 的值
        node = head
        while node:                                 # 第一趟：把值從頭到尾收集起來
            values.append(node.val)
            node = node.next
        node = head
        while node:                                 # 第二趟：從頭開始，把值換成「最後一個」
            node.val = values.pop()                 # pop() 拿最後一個 → 值的順序就反過來了
            node = node.next
        return head                                 # 箭頭沒動，head 還是同一個 node，只是值換了


# ---------- Approach 2: Recursive ----------
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:       # 空的或只剩一個 → 不用反轉，它自己就是新的 head
            return head
        new_head = self.reverseList(head.next)      # 先把後面整段反轉好，拿到新的 head（原本的最後一個）
        head.next.next = head                       # head.next 現在是反轉後那段的尾巴 → 讓它指回 head
        head.next = None                            # head 變成新的尾巴，指向 None（不然會繞圈）
        return new_head                             # 新 head 一路往上傳


# ---------- Approach 3: Optimal (iterative, three pointers) ----------
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None                                 # 已經反轉好的那段的頭；一開始沒有 → None（也是新尾巴要指的地方）
        curr = head                                 # 正在處理的 node
        while curr:                                 # 還有 node 沒處理
            next_node = curr.next                   # ① 先記住下一個，不然改完箭頭就找不到了
            curr.next = prev                        # ② 箭頭轉向：指回前一個
            prev = curr                             # ③ prev 往前一步
            curr = next_node                        # ④ curr 往前一步
        return prev                                 # curr 走到 None 時，prev 停在原本的最後一個 = 新 head


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3）。

# ── 1. Clarify ──
# Restate: "I'm given the head of a singly linked list. I reverse it and return the new head."
# Ask:
#   "Can the list be empty?"                         → Yes, return None.
#   "Should I reverse the links or can I make a new list?" → Reverse in place, reuse the nodes.
#   "How long can it be?"                            → Up to 5000 nodes.

# ── 2. Approach ──
# "Brute force: copy the values into an array and write them back in reverse. That's O of n time but
#  O of n extra space, and it moves values instead of links."
# "Recursive: reverse the rest of the list, then hook the current node behind it. Clean, but it uses
#  O of n call stack."
# "Best: walk the list once with two pointers, prev and curr. At each node I save the next node,
#  point curr back to prev, then move both forward. When curr runs off the end, prev is the new head.
#  O of n time, O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# prev = None
#     literal: "prev equals None"
#     natural: "prev is the head of the part I've already reversed — nothing yet."
# curr = head
#     literal: "curr equals head"
#     natural: "curr is the node I'm working on."
# while curr:
#     literal: "while curr"
#     natural: "While there are nodes left —"
# next_node = curr.next
#     literal: "next-node equals curr dot next"
#     natural: "save the next node first, because I'm about to overwrite curr's pointer,"
# curr.next = prev
#     literal: "curr dot next equals prev"
#     natural: "flip the arrow so curr points back,"
# prev = curr
#     literal: "prev equals curr"
#     natural: "move prev forward,"
# curr = next_node
#     literal: "curr equals next-node"
#     natural: "and move curr to the node I saved."
# return prev
#     literal: "return prev"
#     natural: "curr is None now, so prev is the old tail — the new head."

# ── 4. Test ──
# Example: 1 → 2 → 3 → None
# step | next_node | after flipping                    | prev | curr
# 0    | –         | –                                 | None | 1
# 1    | 2         | None ← 1                          | 1    | 2
# 2    | 3         | None ← 1 ← 2                      | 2    | 3
# 3    | None      | None ← 1 ← 2 ← 3                  | 3    | None
# return 3 → 3 → 2 → 1 → None  ✓
# Edge — empty list: the loop never runs, return prev = None  ✓
# Edge — one node [5]: next_node = None, 5.next = None, return 5  ✓

# ── 5. Complexity ──
# "O of n time, each node is visited once. O of one extra space, just three pointers."

# ── 6. Follow-up ──
# Q: "Can you do it recursively?"
#    "Yes: if head or head.next is None, return head. Otherwise reverse head.next to get the new head,
#     set head.next.next to head, set head.next to None, and return the new head. O of n call stack."
# Q: "Why do you need next_node?"
#    "After curr.next = prev, the only link to the rest of the list is gone, so I save it first."
# Q: "What if I forget head.next = None in the recursive version?"
#    "The old head still points to the second node, which now points back to it — a cycle."
# Q: "Reverse only positions left to right?" (Reverse Linked List II)
#    "Walk to the node before left, reverse right minus left plus one nodes with the same loop,
#     then reconnect both ends. A dummy node handles left = 1."
