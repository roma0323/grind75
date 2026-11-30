"""
#981 Time Based Key-Value Store · Medium · Hashmap · Technique: hashmap of sorted lists + binary search (last timestamp <= t)
Problem: https://leetcode.com/problems/time-based-key-value-store/
Editorial: https://leetcode.com/problems/time-based-key-value-store/editorial/

Design a TimeMap that stores multiple values for the same key at different timestamps:
  - set(key, value, timestamp): store value for key at timestamp.
  - get(key, timestamp): return the value whose set-timestamp is the largest one <= timestamp;
    return "" if there is none.
  （白話：每個 key 有一串「什麼時間存了什麼值」的紀錄；get(key, t) 問「到時間 t 為止，最後一次存的值是什麼」。
    像記錄咖啡價格：時間 1 → "50"、時間 4 → "60"；問時間 3 → "50"（那時還沒漲）、時間 5 → "60"、
    時間 0 → ""（那時還沒有任何紀錄）。LeetCode 的 input 是兩行：第一行 = 依序呼叫哪個 method，
    第二行 = 每次呼叫的參數；set 沒有回傳值，所以 output 那格是 null）
Example: set("foo","bar",1); get("foo",1) → "bar"; get("foo",3) → "bar";
         set("foo","bar2",4); get("foo",4) → "bar2"; get("foo",5) → "bar2"
Constraints: 1 <= key.length, value.length <= 100; lowercase letters and digits;
             1 <= timestamp <= 10^7; timestamps of set are strictly increasing;
             at most 2 * 10^5 calls to set and get.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (hashmap + linear scan from the newest)
  dict: key → list of (timestamp, value). set appends.
  get walks the key's list from the end (newest) and returns the first value with time <= timestamp.
  Complexity: set O(1); get O(m), m = number of values stored for that key; O(total sets) space
  Note: with 2 * 10^5 calls on one key, gets can cost ~10^10 steps in total → too slow.

Approach 2 — Optimal (hashmap + binary search)
  Timestamps of set are strictly increasing, so each key's list is ALREADY sorted by time
  just by appending — no sorting needed. get = find the LAST pair with time <= timestamp:
  #704's template, but when pairs[mid] is a candidate (time <= timestamp), record its value
  and keep looking to the right for a later one.
  Complexity: set O(1); get O(log m); O(total sets) space

No try · 2026-11-30 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-02, redo from blank
"""


# ---------- Approach 1: Brute force (hashmap + linear scan) ----------
class TimeMap:

    def __init__(self):
        self.store = {}                             # key → [(timestamp, value), ...]，時間由小到大

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:                   # 第一次看到這個 key → 先放一個空 list
            self.store[key] = []
        self.store[key].append((timestamp, value))  # 存成 (時間, 值) 的 tuple

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:                   # 從來沒 set 過這個 key
            return ""
        for t, v in reversed(self.store[key]):      # reversed = 從 list 最後一筆（最新）往前走；每筆是 (時間, 值) tuple，拆開成 t = 時間、v = 值
            if t <= timestamp:                      # 這筆沒超過要問的時間；因為從新往舊看，第一個符合的就是最晚的那個
                return v                            # 直接回傳它的值，更舊的不用再看
        return ""                                   # 迴圈跑完都沒 return → 每一筆都比 timestamp 晚 → 那時還沒有紀錄


# ---------- Approach 2: Optimal (hashmap + binary search) ----------
class TimeMap:

    def __init__(self):
        self.store = {}                             # key → [(timestamp, value), ...]

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))  # 題目保證 timestamp 嚴格遞增 → append 完還是排好的，不用 sort

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:                   # 沒有這個 key
            return ""
        pairs = self.store[key]                     # 這個 key 的所有 (時間, 值)，時間由小到大
        left, right = 0, len(pairs) - 1             # 跟 #704 一樣：閉區間 [left, right]
        answer = ""                                 # 目前找到最好的答案；一個都沒有就回 ""
        while left <= right:
            mid = (left + right) // 2
            if pairs[mid][0] <= timestamp:          # pairs[mid][0] = mid 那筆的時間；沒超過 → 是候選人
                answer = pairs[mid][1]              # 先記下它的值（pairs[mid][1]）
                left = mid + 1                      # 再往右找有沒有「更晚但還沒超過」的
            else:                                   # mid 那筆太晚了 → 答案在左邊
                right = mid - 1
        return answer                               # 最後記下的 = 時間 <= timestamp 裡最晚的那筆


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2）。

# ── 1. Clarify ──
# Restate: "I need a key-value store where each key can have many values at different times.
#           get returns the value set at the latest timestamp that is less than or equal to
#           the given timestamp, or an empty string if there isn't one."
# Ask:
#   "Are the timestamps passed to set always increasing?"   → Yes, strictly increasing.
#   "What if the key was never set?"                         → Return "".
#   "What if every stored timestamp is later than the query?" → Return "".
#   "How many calls?"                                        → Up to 2 * 10^5, so get must be fast.

# ── 2. Approach ──
# "I'll use a hashmap from each key to a list of (timestamp, value) pairs. set just appends."
# "The simple get scans that list from the newest pair backwards — O of m per call, which is too
#  slow if one key gets many values."
# "Since set timestamps are strictly increasing, each list is already sorted by time.
#  So get can binary search for the last pair whose time is at most the query timestamp:
#  when mid's time fits, I record its value and search right for a later one; otherwise I search left.
#  set is O of one, get is O of log m. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# self.store = {}
#     literal: "self dot store equals an empty dict"
#     natural: "A hashmap from key to its list of timestamp-value pairs."
# set: if key not in self.store: self.store[key] = []
#     literal: "if key not in self dot store, self dot store at key equals an empty list"
#     natural: "First time I see this key, give it an empty list."
# self.store[key].append((timestamp, value))
#     literal: "self dot store at key dot append the tuple timestamp comma value"
#     natural: "Append the pair. Timestamps only increase, so the list stays sorted."
# get: if key not in self.store: return ""
#     literal: "if key not in self dot store, return empty string"
#     natural: "Unknown key, nothing to return."
# pairs = self.store[key]
#     literal: "pairs equals self dot store at key"
#     natural: "Grab this key's sorted list."
# left, right = 0, len(pairs) - 1
#     literal: "left comma right equals zero comma length of pairs minus one"
#     natural: "Search the whole list."
# answer = ""
#     literal: "answer equals empty string"
#     natural: "Best answer so far — empty if nothing fits."
# while left <= right:
#     literal: "while left is less than or equal to right"
#     natural: "While the range isn't empty —"
#     mid = (left + right) // 2
#         literal: "mid equals left plus right, floor-divided by two"
#         natural: "take the middle pair."
#     if pairs[mid][0] <= timestamp:
#         literal: "if pairs at mid, at zero, is less than or equal to timestamp"
#         natural: "If the middle pair's time isn't after the query time —"
#         answer = pairs[mid][1]
#             literal: "answer equals pairs at mid, at one"
#             natural: "it's a valid answer, so I record its value —"
#         left = mid + 1
#             literal: "left equals mid plus one"
#             natural: "and look right for a later one that still fits."
#     else: right = mid - 1
#         literal: "else, right equals mid minus one"
#         natural: "Too late, so look left."
# return answer
#     literal: "return answer"
#     natural: "The last value I recorded is the latest one at or before the timestamp."

# ── 4. Test ──
# set("foo","bar",1)   → store = {"foo": [(1,"bar")]}
# get("foo",1): left 0 right 0 | mid 0, time 1 <= 1 → answer "bar", left 1 | stop → "bar"  ✓
# get("foo",3): same, 1 <= 3 → "bar"  ✓
# set("foo","bar2",4) → store = {"foo": [(1,"bar"), (4,"bar2")]}
# get("foo",4):
#   left right | mid time | action
#   0    1     | 0   1    | 1 <= 4 → answer "bar",  left = 1
#   1    1     | 1   4    | 4 <= 4 → answer "bar2", left = 2
#   2    1     | stop → "bar2"  ✓
# get("foo",5) → same path → "bar2"  ✓
# Edge — query before every timestamp: get("foo",0) → mid 0, 1 > 0 → right = -1 → ""  ✓
# Edge — key never set: get("baz",1) → ""  ✓

# ── 5. Complexity ──
# "set is O of one — a hashmap lookup and an append. get is O of log m, where m is the number of
#  values stored for that key. Space is O of the total number of set calls."

# ── 6. Follow-up ──
# Q: "What if set timestamps were NOT increasing?"
#    "The lists wouldn't stay sorted by appending. I could insert in order with bisect.insort,
#     which is O of m per set because of shifting, or use a sorted structure — a balanced BST like
#     Java's TreeMap with floorEntry, or Python's SortedList — for O of log m on both."
# Q: "Can you use a library instead of writing the binary search?"
#    "Keep times and values in two lists per key. Then i = bisect.bisect_right(times, timestamp);
#     if i is zero return "", else return values[i - 1]."
# Q: "Why record the answer instead of returning when the time matches exactly?"
#    "An exact match can return right away, since timestamps are unique. But usually there's no
#     exact match, so I need the last time that's still at or before the query — recording
#     handles both cases with one rule."
# Q: "How would you do it in Java?"
#    "HashMap<String, TreeMap<Integer, String>>; get uses treeMap.floorEntry(timestamp)."
