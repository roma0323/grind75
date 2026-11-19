"""
#49 Group Anagrams · Medium · Hashmap · Technique: grouping (sorted word as key)
Problem: https://leetcode.com/problems/group-anagrams/
Editorial: https://leetcode.com/problems/group-anagrams/editorial/

Source: Approach 1 & 2 are reference solutions written by Claude

Approach 1 — Brute force (compare each word against every existing group)
  Keep a list of groups. For each word, compare it with the first word of every group
  (two words are anagrams if sorted(a) == sorted(b)). Found → append; not found → new group.
  Complexity: O(n * g * k log k) time — worst case g = n groups → O(n^2 * k log k);
              O(n * k) space. (n = number of words, k = max word length)

Approach 2 — Better solution (hashmap: sorted word → list of words)
  All anagrams become the same string after sorting ("eat", "tea", "ate" → "aet").
  Use that sorted string as the key; the value is the list of words in the group.
  One pass over strs, then return all the lists.
  Complexity: O(n * k log k) time, O(n * k) space

Try 1 · 2026-11-18 · Roma · Stuck → asked for the answer (Hint S). Idea was to compare each
  word with each group by letter counts; code shared one hashmap across all words and
  `hashmap[ch] < 2` can't tell anagrams apart (see "Try 1" below)

Next: try 2 — 2026-11-20, redo from blank
"""

from collections import defaultdict


# ---------- Approach 1: Brute force (compare against every group) ----------
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = []                                  # 每個元素是一組 anagram（list of words）
        for word in strs:
            for group in groups:
                if sorted(group[0]) == sorted(word):  # 跟這組的第一個字比
                    group.append(word)
                    break
            else:                                    # for-else：沒有 break（找不到組）才會跑
                groups.append([word])
        return groups


# ---------- Approach 2: Better solution (sorted word as key) ----------
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)                   # 這就是 hashmap（dict 的子類別）：key=排序後的字, value=同組的字；key 不存在時自動給 []
        for word in strs:
            key = "".join(sorted(word))              # "eat" → ['a','e','t'] → "aet"；排序 O(k log k)，想更快可改用 26 格計數當 key（O(k)）
            groups[key].append(word)
        return list(groups.values())


# ---------- Try 1 · 2026-11-18 · Roma 從空白寫，卡住（原樣保留，# ❌ 是要改的地方） ----------
# 這段不是合法 Python，放在字串裡讓檔案還能執行。
TRY_1 = r"""
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}# for saving ch in string           # ❌ 只有一個 hashmap，所有 word 共用 → 不同字的字母數混在一起
        output = [hashmap] # for saving each group of anagrams   # ❌ output 應該是 list of lists（每組是一串字），不是放 hashmap
        same=True
        for word in strs:#1st loop for each string      # ✅ 外層掃每個字是對的
           for ch in word#2nd loop for ch in string      # ❌ 少了冒號 `:`；縮排 3 格（又不是 4 的倍數）
              hashmap[ch] = hashmap.get(ch,0) +1         # ✅ 計數寫法對（但要「每個字一個」counter）
              if hashmap[ch] < 2:                        # ❌ 次數 < 2 判斷不出兩個字是不是 anagram；要比的是「整個 counter 相等」
                s ame = False
           return                                        # ❌ return 在 for 裡面，第一個字就結束；而且沒回傳東西
"""
# 思路方向：「跟每一組比字母」其實是 Approach 1（brute force），寫得出來但慢。
# ❌ 卡住的關鍵：沒想到「同組 anagram 共享同一個 key」→ 排序後的字串（或 26 格計數）。
#    → 換問法：不是「這個字屬於哪組？」，而是「這組的字有什麼完全一樣？」→ 那個就是 hashmap 的 key。
# ❌ 縮排又出現 3 格（第 4 題了）。每一層固定 +4。


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "So I need to put words that are anagrams of each other into the same group,
#           and return the list of groups, in any order."
# Ask:
#   "Are the letters only lowercase English?"   → Yes.
#   "Can a word be an empty string?"            → Yes, length 0 to 100. Empty strings group together.
#   "Does the order of groups or words matter?" → No, any order.
#   "How many words?"                           → Up to 10^4.

# ── 2. Approach ──
# "The brute force way: for each word, compare it with every group I've built so far, and
#  check if they're anagrams. In the worst case every word is its own group, so that's
#  O of n squared comparisons."
# "Better: anagrams have the same letters, so if I sort each word, all anagrams become the
#  same string. For example, eat, tea and ate all become a-e-t. I use the sorted word as a
#  key in a hashmap, and the value is the list of words in that group. That's one pass,
#  O of n times k log k. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# groups = defaultdict(list)
#     literal: "groups equals defaultdict of list"
#     natural: "I'll use a hashmap from the sorted word to a list of words. A defaultdict
#               gives me an empty list for a new key, so I don't need to check first."
# for word in strs:
#     literal: "for word in strs"
#     natural: "I go through each word."
#     key = "".join(sorted(word))
#     literal: "key equals empty string dot join of sorted word"
#     natural: "I sort the letters and join them back into a string. Every anagram gets the
#               same key. I need a string, not a list, because a list can't be a dict key."
#     groups[key].append(word)
#     literal: "groups at key dot append word"
#     natural: "Then I add the word to its group."
# return list(groups.values())
#     literal: "return list of groups dot values"
#     natural: "Finally I return all the groups."

# ── 4. Test ──
# Example 1: strs = ["eat","tea","tan","ate","nat","bat"]
#   "eat" → key "aet" → {aet: [eat]}
#   "tea" → key "aet" → {aet: [eat, tea]}
#   "tan" → key "ant" → {aet: [eat, tea], ant: [tan]}
#   "ate" → key "aet" → {aet: [eat, tea, ate], ant: [tan]}
#   "nat" → key "ant" → {..., ant: [tan, nat]}
#   "bat" → key "abt" → {..., abt: [bat]}
#   return [[eat, tea, ate], [tan, nat], [bat]]  ✓ (any order)
# Edge case — empty string: [""] → key "" → [[""]]  ✓
# Edge case — single word: ["a"] → [["a"]]  ✓
# Edge case — no anagrams at all: ["ab", "cd"] → [["ab"], ["cd"]]  ✓

# ── 5. Complexity ──
# "n is the number of words and k is the max length of a word.
#  Time is O of n times k log k, because I sort each word once.
#  Space is O of n times k, because the hashmap stores every word plus its key."

# ── 6. Follow-up ──
# Q: "Can you avoid the sort?"
#    "Yes. Count the letters instead: a tuple of 26 counts is the key. Building it is O of k,
#     so total time is O of n times k. I use a tuple because a list isn't hashable."
#       count = [0] * 26
#       for ch in word: count[ord(ch) - ord("a")] += 1
#       groups[tuple(count)].append(word)
# Q: "What if the input has Unicode characters?"
#    "The sorted-string key still works. The 26-count array doesn't, so I'd use a Counter and
#     turn it into a frozenset of its items, or just stick with sorting."
# Q: "Why not a plain dict?"
#    "I could: groups.setdefault(key, []).append(word), or check if key not in groups first.
#     defaultdict is just shorter."
