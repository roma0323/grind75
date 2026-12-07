"""
#146 LRU Cache · Medium · Linked List · Technique: design — hashmap (key → node) + doubly linked list with dummy head / tail
Problem: https://leetcode.com/problems/lru-cache/
Editorial: https://leetcode.com/problems/lru-cache/editorial/

Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.
  - LRUCache(int capacity): initialize the cache with positive size capacity.
  - int get(int key): return the value of the key if it exists, otherwise -1.
  - void put(int key, int value): update the value if the key exists; otherwise add the pair.
    If the number of keys exceeds capacity, evict the least recently used key.
  get and put must each run in O(1) average time.
  （白話：一個容量有限的 dict。get 或 put 到某個 key → 它變成「最近用過」。
    塞滿了還要放新的 → 把「最久沒被碰過」的那個踢掉。難點是兩個操作都要 O(1)。）
Example: capacity 2
  put(1,1) → {1}      put(2,2) → {1,2}     get(1) → 1（1 變最新，順序 2,1）
  put(3,3) → 踢 2 → {1,3}                   get(2) → -1
  put(4,4) → 踢 1 → {3,4}                   get(1) → -1   get(3) → 3   get(4) → 4
Constraints: 1 <= capacity <= 3000; 0 <= key <= 10^4; 0 <= value <= 10^5; at most 2 * 10^5 calls

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (dict + Python list for the order)
  dict stores key → value. A Python list `order` keeps keys from oldest to newest.
  On every use, order.remove(key) and order.append(key); to evict, order.pop(0).
  Complexity: get / put O(capacity) time (list.remove and pop(0) shift elements), O(capacity) space
  Why not enough: the problem demands O(1); 2 * 10^5 calls × 3000 = 6 * 10^8 → too slow.

Approach 2 — OrderedDict (library)
  collections.OrderedDict remembers insertion order and has move_to_end(key) and popitem(last=False),
  both O(1). get → move_to_end; put → set, move_to_end, popitem(last=False) if too big.
  Complexity: O(1) per op, O(capacity) space
  Note: an interviewer will usually say "now implement it without OrderedDict" — that's Approach 3
  (OrderedDict is itself a hashmap + doubly linked list inside).

Approach 3 — Optimal (hashmap + doubly linked list, built by hand)
  Doubly linked list holds the nodes in use order: right after head = least recent, right before tail = most recent.
  dict maps key → node, so we can jump to any node in O(1).
  Doubly linked (prev + next) so a node can unlink itself in O(1) without walking from head.
  Dummy head and tail → never deal with None at the ends.
  get: not in dict → -1; else remove the node, add it before tail, return its value.
  put: key exists → remove the old node. Make a new node, add before tail, store in dict.
       If len(dict) > capacity → lru = head.next, remove it, del dict[lru.key] (that's why the node stores key).
  Complexity: O(1) per get / put, O(capacity) space

No try · 2026-12-04 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-06, redo from blank
"""
from collections import OrderedDict


# ---------- Approach 1: Brute force (dict + list for the order) ----------
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}                             # key → value
        self.order = []                             # keys，最舊在前、最新在後

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.order.remove(key)                      # O(n)：看不到迴圈，但 Python 內部會從左一格一格找 key，找到後右邊全部往前搬一格
        self.order.append(key)                      # 移到最後 = 最近用過（append 是 O(1)）
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.order.remove(key)                  # 舊位置拿掉，下面再放到最後；一樣是隱藏迴圈 O(n)
        self.cache[key] = value
        self.order.append(key)
        if len(self.cache) > self.capacity:
            oldest = self.order.pop(0)              # O(n)：拿掉第 0 格，list 不能留洞 → 後面 n-1 格全部往前搬（隱藏迴圈）
            del self.cache[oldest]


# ---------- Approach 2: OrderedDict ----------
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()                  # 會記住順序的 dict：最前 = 最舊，最後 = 最新

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)                 # O(1) 移到最後 = 最近用過
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        self.cache[key] = value                     # 新的會加在最後；舊的只改值、位置不動
        self.cache.move_to_end(key)                 # 所以一律再移到最後
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)          # last=False → 拿掉最前面（最舊）的


# ---------- Approach 3: Optimal (hashmap + doubly linked list) ----------
class Node:
    def __init__(self, key=0, val=0):
        self.key = key                              # 存 key：踢掉這個 node 時才知道要從 dict 刪哪個 key
        self.val = val
        self.prev = None                            # 雙向：自己就能把自己拔掉，不用從頭走
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}                             # key → Node，O(1) 直接找到 node
        self.head = Node()                          # dummy head：head.next = 最久沒用的
        self.tail = Node()                          # dummy tail：tail.prev = 最近用過的
        self.head.next = self.tail                  # 一開始空的：head ⇄ tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:          # 把 node 從串列拔掉
        node.prev.next = node.next                  # 前一個直接指向後一個
        node.next.prev = node.prev                  # 後一個直接指回前一個

    def _add_to_end(self, node: Node) -> None:      # 把 node 插在 tail 前面 = 最新
        last = self.tail.prev                       # 目前最新的那個（可能是 head）
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)                          # 從原位置拔掉
        self._add_to_end(node)                      # 放到最後 = 最近用過
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._remove(self.cache[key])           # 舊 node 拔掉（下面用新的取代）
        node = Node(key, value)
        self._add_to_end(node)
        self.cache[key] = node
        if len(self.cache) > self.capacity:
            lru = self.head.next                    # head 後面那個 = 最久沒用
            self._remove(lru)
            del self.cache[lru.key]                 # 用 node 裡存的 key 去刪 dict


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3）。

# ── 1. Clarify ──
# Restate: "I need a key-value cache with a fixed capacity. get returns the value or minus one.
#  put inserts or updates. When it goes over capacity, I evict the key that was used least recently.
#  Both must be O of one."
# Ask:
#   "Does get count as a use?"                       → Yes, get makes the key most recent.
#   "Does updating an existing key count as a use?"  → Yes, and it doesn't change the size.
#   "Can capacity be zero?"                          → No, at least 1.
#   "Can I use OrderedDict?"                         → Probably they'll ask to build it yourself.

# ── 2. Approach ──
# "Brute force: a dict for values plus a list of keys in use order. Moving a key to the end needs
#  list.remove, which is O of n, so each call is O of capacity."
# "With OrderedDict it's O of one with move_to_end and popitem, but that hides the real structure."
# "Best: a hashmap from key to node, plus a doubly linked list of nodes in use order — least recent
#  right after a dummy head, most recent right before a dummy tail. The hashmap finds the node in O of one;
#  the prev and next pointers let me unlink it and move it to the end in O of one. To evict I take
#  head.next. Each node stores its key so I can delete it from the hashmap. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# class Node: key, val, prev, next
#     natural: "Each node keeps its key and value, and pointers both ways."
# self.cache = {}
#     literal: "self dot cache equals empty dict"
#     natural: "The hashmap from key to node."
# self.head = Node(); self.tail = Node(); self.head.next = self.tail; self.tail.prev = self.head
#     literal: "head equals a new Node, tail equals a new Node, head dot next equals tail, tail dot prev equals head"
#     natural: "Two dummy nodes linked to each other, so the list is never really empty."
# def _remove(node): node.prev.next = node.next; node.next.prev = node.prev
#     literal: "node dot prev dot next equals node dot next; node dot next dot prev equals node dot prev"
#     natural: "Unlink a node: its neighbors point to each other and skip it."
# def _add_to_end(node): last = self.tail.prev; last.next = node; node.prev = last; node.next = self.tail; self.tail.prev = node
#     literal: "last equals tail dot prev; last dot next equals node; node dot prev equals last; node dot next equals tail; tail dot prev equals node"
#     natural: "Insert the node between the current last node and tail — it becomes most recent."
# def get(key): if key not in self.cache: return -1
#     literal: "if key not in self dot cache, return minus one"
#     natural: "Missing key, minus one."
# node = self.cache[key]; self._remove(node); self._add_to_end(node); return node.val
#     literal: "node equals cache at key; remove node; add node to end; return node dot val"
#     natural: "Found it — move it to the most recent spot and return its value."
# def put(key, value): if key in self.cache: self._remove(self.cache[key])
#     literal: "if key in cache, remove cache at key"
#     natural: "If the key exists, unlink the old node first."
# node = Node(key, value); self._add_to_end(node); self.cache[key] = node
#     literal: "node equals Node of key, value; add to end; cache at key equals node"
#     natural: "Create the new node, make it most recent, and point the hashmap at it."
# if len(self.cache) > self.capacity: lru = self.head.next; self._remove(lru); del self.cache[lru.key]
#     literal: "if length of cache is greater than capacity: lru equals head dot next; remove lru; delete cache at lru dot key"
#     natural: "Over capacity — the node after head is least recent; unlink it and delete its key."

# ── 4. Test ──
# capacity 2 (list shown from head to tail, without the dummies)
# op         | list after   | cache keys | returns
# put(1,1)   | 1            | {1}        |
# put(2,2)   | 1, 2         | {1,2}      |
# get(1)     | 2, 1         | {1,2}      | 1
# put(3,3)   | 2, 1, 3 → evict head.next = 2 → 1, 3 | {1,3} |
# get(2)     | 1, 3         | {1,3}      | -1
# put(4,4)   | 1, 3, 4 → evict 1 → 3, 4 | {3,4} |
# get(1) → -1, get(3) → 3 (list 4, 3), get(4) → 4 (list 3, 4)  ✓
# Edge — capacity 1: put(1,1), put(2,2) → 1 evicted; get(1) = -1  ✓
# Edge — update existing key: put(1,1), put(2,2), put(1,10) → size stays 2, list 2, 1; get(1) = 10  ✓

# ── 5. Complexity ──
# "get and put are O of one: one hashmap lookup and a constant number of pointer changes.
#  Space is O of capacity for the hashmap and the nodes."

# ── 6. Follow-up ──
# Q: "Why doubly linked and not singly linked?"
#    "To unlink a node I need its previous node. With only next pointers I'd have to walk from head, O of n."
# Q: "Why store the key in the node?"
#    "When I evict head.next I only have the node; I need its key to delete it from the hashmap."
# Q: "Why dummy head and tail?"
#    "Every real node always has a prev and a next, so remove and add never check for None."
# Q: "How would you make it thread-safe?"
#    "Wrap get and put in a lock, since both modify the list. For high contention, shard the cache by key."
# Q: "What about LFU — evict the least frequently used?" (LeetCode 460)
#    "Keep a hashmap key → node and a hashmap frequency → doubly linked list, plus the current min frequency.
#     Each use moves the node to the list for frequency plus one. Still O of one."
