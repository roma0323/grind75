"""
#49 Group Anagrams · Medium · Hashmap · Technique: grouping (letter-count tuple as key)
Problem: https://leetcode.com/problems/group-anagrams/
Editorial: https://leetcode.com/problems/group-anagrams/editorial/

Source: Approach 1 & 2 (and the sorted-key alternative) are reference solutions written by Claude

Approach 1 — Brute force (compare each word against every existing group)
  Keep a list of groups. For each word, compare it with the first word of every group
  (two words are anagrams if sorted(a) == sorted(b)). Found → append; not found → new group.
  Complexity: O(n * g * k log k) time — worst case g = n groups → O(n^2 * k log k);
              O(n * k) space. (n = number of words, k = max word length)

Middle step — Hashmap with sorted word as key (easiest to code, very common in interviews)
  All anagrams become the same string after sorting ("eat", "tea", "ate" → "aet").
  Sorted string → list of words. One pass.
  Complexity: O(n * k log k) time, O(n * k) space

Approach 2 — Optimal (hashmap: 26 letter counts → list of words)
  Anagrams have exactly the same count of each letter. Count the 26 letters of each word
  (O(k), no sort), turn the count list into a tuple (lists can't be dict keys), use it as the key.
  Complexity: O(n * k) time, O(n * k) space — the best possible, since we must read every letter.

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


# ---------- Middle step: Hashmap, sorted word as key ----------
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)                   # 這就是 hashmap（dict 的子類別）：key=排序後的字, value=同組的字；key 不存在時自動給 []
        for word in strs:
            key = "".join(sorted(word))              # "eat" → ['a','e','t'] → "aet"；排序 O(k log k)
            groups[key].append(word)
        return list(groups.values())


# ---------- Approach 2: Optimal (letter-count tuple as key) ----------
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)                   # hashmap：key=26 個字母的次數, value=同組的字
        for word in strs:
            count = [0] * 26                         # count[0]=a 的次數, count[1]=b 的次數 ... count[25]=z
            for ch in word:
                count[ord(ch) - ord("a")] += 1       # ord('c') - ord('a') = 2 → 'c' 放在第 2 格
            groups[tuple(count)].append(word)        # list 不能當 dict key（不是 hashable）→ 轉 tuple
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
                same = False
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
#   "Are the letters only lowercase English?"   → Yes. (This is what makes a 26-slot count possible.)
#   "Can a word be an empty string?"            → Yes, length 0 to 100. Empty strings group together.
#   "Does the order of groups or words matter?" → No, any order.
#   "How many words?"                           → Up to 10^4.

# ── 2. Approach ──
# "The brute force way: for each word, compare it with every group I've built so far, and
#  check if they're anagrams. In the worst case every word is its own group, so that's
#  O of n squared comparisons."
# "Better: anagrams share something identical, so I can use that as a hashmap key.
#  One option is the sorted word — eat, tea and ate all become a-e-t. That's O of n times k log k."
# "Even better: anagrams have the same count of each letter. Since there are only 26 lowercase
#  letters, I count them in an array of 26, turn it into a tuple, and use that as the key.
#  That's O of n times k, which is optimal because I have to read every letter anyway.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# groups = defaultdict(list)
#     literal: "groups equals defaultdict of list"
#     natural: "I'll use a hashmap from the letter count to a list of words. A defaultdict
#               gives me an empty list for a new key, so I don't need to check first."
# for word in strs:
#     literal: "for word in strs"
#     natural: "I go through each word."
#     count = [0] * 26
#     literal: "count equals a list of zero, times 26"
#     natural: "I make an array of 26 zeros, one slot per letter."
#     for ch in word:
#     literal: "for ch in word"
#     natural: "For each character in the word,"
#         count[ord(ch) - ord("a")] += 1
#         literal: "count at ord of ch minus ord of a, plus-equals one"
#         natural: "I find its slot — a is zero, b is one, and so on — and add one."
#     groups[tuple(count)].append(word)
#     literal: "groups at tuple of count dot append word"
#     natural: "Then I add the word to its group. I convert the count to a tuple, because a
#               list isn't hashable and can't be a dictionary key."
# return list(groups.values())
#     literal: "return list of groups dot values"
#     natural: "Finally I return all the groups."

# ── 4. Test ──
# Example 1: strs = ["eat","tea","tan","ate","nat","bat"]
#   (write a key as its letters for short: (a1,e1,t1) means a=1, e=1, t=1, rest 0)
#   "eat" → (a1,e1,t1) → {(a1,e1,t1): [eat]}
#   "tea" → (a1,e1,t1) → {(a1,e1,t1): [eat, tea]}
#   "tan" → (a1,n1,t1) → {..., (a1,n1,t1): [tan]}
#   "ate" → (a1,e1,t1) → {(a1,e1,t1): [eat, tea, ate], ...}
#   "nat" → (a1,n1,t1) → {..., (a1,n1,t1): [tan, nat]}
#   "bat" → (a1,b1,t1) → {..., (a1,b1,t1): [bat]}
#   return [[eat, tea, ate], [tan, nat], [bat]]  ✓ (any order)
# Edge case — empty string: [""] → key is 26 zeros → [[""]]  ✓
# Edge case — single word: ["a"] → [["a"]]  ✓
# Edge case — same letters, different counts: ["aab", "abb"] → different keys → [["aab"], ["abb"]]  ✓

# ── 5. Complexity ──
# "n is the number of words and k is the max length of a word.
#  Time is O of n times k: for each word I count its letters once, and building the tuple
#  of 26 is constant.
#  Space is O of n times k, because the hashmap stores every word, plus a 26-slot key per group."

# ── 6. Follow-up ──
# Q: "Is there a simpler version?"
#    "Sort each word and use the sorted string as the key: "".join(sorted(word)).
#     It's shorter, but O of n times k log k. With k at most 100 they're close in practice."
# Q: "What if the input has Unicode characters?"
#    "The 26-slot array breaks. I'd go back to the sorted-string key, or use a Counter and turn
#     it into a frozenset of its items as the key."
# Q: "Why not a plain dict?"
#    "I could: groups.setdefault(key, []).append(word), or check if key not in groups first.
#     defaultdict is just shorter."
