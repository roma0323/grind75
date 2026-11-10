"""
#21 Merge Two Sorted Lists · Easy · Linked List
Problem: https://leetcode.com/problems/merge-two-sorted-lists/
Editorial: https://leetcode.com/problems/merge-two-sorted-lists/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Put every node of both lists into a Python list, sort the nodes by val,
  then relink them in order. Ignores the fact that the inputs are sorted.
  Complexity: O((m+n) log(m+n)) time, O(m+n) space

Approach 2 — Better solution (two pointers + dummy node)
  Walk both lists at once; each step, attach the smaller head to the tail of
  the result and advance that list. When one runs out, attach the rest of
  the other. A dummy node avoids special-casing the first node.
  Complexity: O(m+n) time, O(1) extra space (reuses the original nodes)

Next: try 1 — write both from blank without looking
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
        nodes = []
        for head in (list1, list2):  # 外層跑兩次：第一次 head = list1，第二次 head = list2，同一段走訪不用寫兩遍
            while head:
                nodes.append(head)  # 放 node 本身，不是 head.val：題目要求用原本的 node 接起來
                head = head.next
        if not nodes:
            return None
        nodes.sort(key=lambda node: node.val)  # lambda = 沒名字的短函式，等於 def f(node): return node.val；sort 用它的回傳值比大小；不能寫 key=node.val：key 要的是函式，node.val 會當場被算成一個值（而且這時 node 還不存在）
        for i in range(len(nodes) - 1):  # 6 個 node → i = 0..4；最後一個（index 5）沒有下一個，用 range(len(nodes)) 會跑到 nodes[6] → IndexError
            nodes[i].next = nodes[i + 1]  # 把第 i 個的箭頭指向排序後的第 i+1 個
        nodes[-1].next = None  # old next pointer may still point somewhere
        return nodes[0]


# ---------- Approach 2: Better solution (two pointers + dummy node) ----------
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()  # placeholder before the real head
        tail = dummy        # last node of the merged list so far
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 or list2  # attach whatever is left (already sorted)
        return dummy.next
