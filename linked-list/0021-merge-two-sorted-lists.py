"""
#21 Merge Two Sorted Lists · Easy · Linked List · Technique: dummy node + two pointers
Problem: https://leetcode.com/problems/merge-two-sorted-lists/
Editorial: https://leetcode.com/problems/merge-two-sorted-lists/editorial/

Given the heads of two sorted linked lists list1 and list2, merge them into one
sorted list made by splicing together the nodes of the two lists; return its head.
Constraints: 0..50 nodes each, -100 <= val <= 100, both non-decreasing.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Put every node of both lists into a Python list, sort the nodes by val,
  then relink them in order. Ignores the fact that the inputs are sorted.
  Complexity: O((m+n) log(m+n)) time, O(m+n) space

Approach 2 — Optimal (two pointers + dummy node)
  Walk both lists at once; each step, attach the smaller head to the tail of
  the result and advance that list. When one runs out, attach the rest of
  the other. A dummy node avoids special-casing the first node.
  Complexity: O(m+n) time, O(1) extra space (reuses the original nodes)

No try · 2026-11-28 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-30, redo from blank
"""
from typing import Optional


# Definition for singly-linked list (LeetCode provides this).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ---------- Approach 1: Brute force ----------
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        nodes = []  # 這是 Python list（array），不是 linked list；裡面一格一格放的是 node 物件（盒子本身），所以之後能用 nodes[i] 直接拿
        for head in (list1, list2):  # 外層跑兩次：第一次 head = list1，第二次 head = list2，同一段走訪不用寫兩遍
            while head:
                nodes.append(head)  # 放 node 本身，不是 head.val：題目要求用原本的 node 接起來
                head = head.next
        if not nodes:
            return None
        nodes.sort(key=lambda node: node.val)  # lambda = 沒名字的短函式，等於 def f(node): return node.val；sort 用它的回傳值比大小；不能寫 key=node.val：key 要的是函式，node.val 會當場被算成一個值（而且這時 node 還不存在）；sort 會拿每個 node 各呼叫一次這個函式 = 「怎麼從一個 node 算出比較用的值」的食譜；直接 nodes.sort() 會 TypeError（ListNode 不能比大小）
        for i in range(len(nodes) - 1):  # 6 個 node → i = 0..4；最後一個（index 5）沒有下一個，用 range(len(nodes)) 會跑到 nodes[6] → IndexError
            nodes[i].next = nodes[i + 1]  # 把第 i 個的箭頭指向排序後的第 i+1 個；改的是盒子本身的 .next，所以盒子們真的串成 linked list 了；array 只是暫時的「目錄」，回傳 nodes[0]（head）後就丟掉
        nodes[-1].next = None  # old next pointer may still point somewhere
        return nodes[0]


# ---------- Approach 2: Optimal (two pointers + dummy node) ----------
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:  # Optional[ListNode] = type hint：「是 ListNode，或是 None」（空串列 = None）；只是給人看的註記，Python 不會檢查
        dummy = ListNode()  # 假的頭，固定不動，記住開頭在哪；第一個 node 就不用特別處理
        tail = dummy        # 結果目前的最後一個 node，負責接新 node，會一路往後走
        while list1 and list2:  # 兩條都還有 node 才需要比較；有一條變 None 就停
            if list1.val <= list2.val:  # 兩邊都排好序，目前最小的一定是兩個開頭之一；相等時取哪邊都對
                tail.next = list1  # 把 list1 目前的 node 接到結果尾巴
                list1 = list1.next  # list1 這個變數往後移一格（不是刪 node，只是換指的對象）
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next  # tail 移到剛接上的 node，它現在是新的尾巴
        tail.next = list1 or list2  # a or b 回傳第一個不是 None 的；剩下那段本來就排好序，整段接上
        return dummy.next  # dummy 是假的，真正的 head 是它的下一個（tail 已經在尾巴，不能回傳）


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "I get the heads of two linked lists, each already sorted in non-decreasing order.
#           I need to merge them into one sorted list, reusing the existing nodes, and return its head."
# Ask:
#   "Can either list be empty?"               → Yes, 0 to 50 nodes each.
#   "Can values repeat or be negative?"       → Yes, -100 to 100, duplicates allowed.
#   "Should I reuse nodes or create new ones?" → Splice the existing nodes.
#   "Is modifying the input lists OK?"        → Yes.

# ── 2. Approach ──
# "Brute force: put every node into an array, sort by value, and relink them.
#  That's O of (m+n) log (m+n) and ignores that the inputs are already sorted."
# "Better: two pointers. The smallest remaining value is always at one of the two heads,
#  so I compare the heads, attach the smaller one to the tail of the result, and advance
#  that list. When one list runs out, I attach the rest of the other. I'll use a dummy node
#  so I don't need a special case for the first node. O of m plus n time, O of one extra space.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# dummy = ListNode()
#     literal: "dummy equals a new ListNode"
#     natural: "A fake head so the first real node isn't a special case."
# tail = dummy
#     literal: "tail equals dummy"
#     natural: "tail is the last node of the merged list; I attach new nodes after it."
# while list1 and list2:
#     literal: "while list1 and list2"
#     natural: "While both lists still have nodes, I need to compare."
#     if list1.val <= list2.val:
#     literal: "if list1 dot val is less than or equal to list2 dot val"
#     natural: "If list1's head is smaller — on a tie either side is fine —"
#         tail.next = list1
#         literal: "tail dot next equals list1"
#         natural: "attach list1's head to the result,"
#         list1 = list1.next
#         literal: "list1 equals list1 dot next"
#         natural: "and move list1 forward one node."
#     else:
#         tail.next = list2; list2 = list2.next
#         natural: "Otherwise do the same with list2."
#     tail = tail.next
#     literal: "tail equals tail dot next"
#     natural: "Move tail to the node I just attached."
# tail.next = list1 or list2
#     literal: "tail dot next equals list1 or list2"
#     natural: "One list is empty now; the other's remainder is already sorted, so attach it whole."
# return dummy.next
#     literal: "return dummy dot next"
#     natural: "The real head is right after the dummy."

# ── 4. Test ──
# Example 1: list1 = 1→2→4, list2 = 1→3→4
#   l1=1 l2=1: 1<=1 → attach l1(1), l1=2      result: 1
#   l1=2 l2=1: 2>1  → attach l2(1), l2=3      result: 1→1
#   l1=2 l2=3: 2<=3 → attach l1(2), l1=4      result: 1→1→2
#   l1=4 l2=3: 4>3  → attach l2(3), l2=4      result: 1→1→2→3
#   l1=4 l2=4: 4<=4 → attach l1(4), l1=None   result: 1→1→2→3→4
#   loop ends; tail.next = l2 (4)             result: 1→1→2→3→4→4  ✓
# Edge case — both empty: loop skipped, tail.next = None, return None  ✓
# Edge case — list1 empty, list2 = 0: loop skipped, tail.next = list2 → returns 0  ✓
# Edge case — all of list1 smaller (1→2, 5→6): list1 runs out, attach 5→6 whole  ✓

# ── 5. Complexity ──
# "Each loop iteration attaches one node, so at most m plus n iterations: O of m plus n time.
#  I only relink existing nodes and use two pointers plus a dummy: O of one extra space."

# ── 6. Follow-up ──
# Q: "Can you do it recursively?"
#    "Yes: if either list is empty return the other; otherwise the smaller head's next becomes
#     merge of its next and the other list, and I return that head. Same O of m plus n time,
#     but O of m plus n stack space."
# Q: "Why the dummy node?"
#    "Without it I'd have to pick the head before the loop and handle empty inputs separately.
#     The dummy gives tail something to attach to from the start."
# Q: "Why <= instead of <?"
#    "Either works for correctness; <= takes from list1 first on ties, which keeps the merge stable."
# Q: "What about merging k sorted lists?"
#    "Use a min-heap of the k heads: pop the smallest, attach it, push its next.
#     O of N log k for N total nodes."
