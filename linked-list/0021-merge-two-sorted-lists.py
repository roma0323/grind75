"""
#21 Merge Two Sorted Lists · Easy · Linked List · Technique: dummy node + two pointers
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
