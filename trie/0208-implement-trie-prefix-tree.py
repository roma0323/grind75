r"""
#208 Implement Trie (Prefix Tree) · Medium · Trie · Technique: trie (children dict + is_end flag), walk one char per level
Problem: https://leetcode.com/problems/implement-trie-prefix-tree/
Editorial: https://leetcode.com/problems/implement-trie-prefix-tree/editorial/

A trie (prefix tree) stores strings so that keys can be found and prefixes checked fast.
Implement the Trie class:
  Trie()                         initializes the trie object
  insert(word)                   inserts the string word
  search(word) -> bool           True if word was inserted before
  startsWith(prefix) -> bool     True if some inserted word starts with prefix
  （白話：做一個「字典」，可以放字、查某個字有沒有放過、查有沒有任何字是用某個前綴開頭。）
Example:
  insert("apple"); search("apple") → True; search("app") → False;
  startsWith("app") → True; insert("app"); search("app") → True
Constraints: 1 <= word.length, prefix.length <= 2000; lowercase English letters only;
             at most 3 * 10^4 calls in total

The trie after insert("apple"), insert("app"):
    root
     └ a
       └ p
         └ p  (end ✓ "app")
           └ l
             └ e  (end ✓ "apple")

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: a set of words
  insert: add the word to a set. search: `word in words`.
  startsWith: scan every word and check `w.startswith(prefix)`.
  Complexity: insert / search O(L) (hashing the string); startsWith O(N · L) (N = words stored).
  Not enough: with 3 * 10^4 calls, startsWith scanning everything is O(N · L) each time.

Approach 2 — Best: Trie (tree of characters)
  Each node has `children` (char → node) and `is_end` (a word ends here).
  insert: walk from the root one char at a time, creating missing children; mark the last node is_end.
  search: walk the word; fail if a char is missing; at the end the node must have is_end.
  startsWith: same walk, but any node reached is enough (no is_end check).
  Complexity: every operation O(L) time (L = length of word / prefix), independent of how many words.
              Space O(total characters inserted) for the nodes.

No try · 2026-12-12 · Roma asked for the answer before attempting (Hint S)
"""


# ---------- Approach 1: Brute force — a set of words ----------
class Trie:

    def __init__(self):
        self.words = set()                          # 放過的字全部丟進 set

    def insert(self, word: str) -> None:
        self.words.add(word)

    def search(self, word: str) -> bool:
        return word in self.words                   # 整個字有沒有放過

    def startsWith(self, prefix: str) -> bool:
        for w in self.words:                        # 每個字都要看一遍 → O(N·L)，太慢
            if w.startswith(prefix):
                return True
        return False


# ---------- Approach 2: Best — Trie ----------
class TrieNode:
    def __init__(self):
        self.children = {}                          # dict 不是單一指標：一個 node 可能分岔出好幾個小孩（a 下面接 t 和 r），用字母當 key 直接找到那個小孩
        self.is_end = False                         # 預設 False：新開的 node 還不是任何字的結尾


class Trie:

    def __init__(self):
        self.root = TrieNode()                      # root 本身不代表任何字元

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:             # 這條路還沒有 → 開一個新 node
                node.children[ch] = TrieNode()
            node = node.children[ch]                # 往下走一層
        node.is_end = True                          # 自己手動設：Python 不會自動判斷，insert 走完整個字才在最後一個 node 標記「字結束」

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end     # 走得到，而且是某個字的結尾

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None       # 走得到就好，不用是結尾

    def _walk(self, s: str):
        node = self.root
        for ch in s:
            if ch not in node.children:             # 路斷了 → 沒有這個字 / 前綴
                return None
            node = node.children[ch]
        return node                                 # 走完 s 停在的 node


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, Trie）。

# ── 1. Clarify ──
# Restate: "I need a class with insert, search for a whole word, and startsWith for a prefix."
# Ask:
#   "Only lowercase English letters?"                   → Yes.
#   "Can the same word be inserted twice?"              → Yes, it just stays in the trie.
#   "Does search('app') count if only 'apple' was inserted?" → No, search needs the whole word;
#                                                          startsWith('app') is True.
#   "How many calls?"                                   → Up to 3 * 10^4 in total, words up to 2000 chars.

# ── 2. Approach ──
# "The simple way is a set of words: insert and search are easy, but startsWith has to scan every
#  word, O of N times L per call."
# "Better is a trie: a tree where each edge is one character. Words that share a prefix share the
#  path. Each node has a dictionary of children and a flag is_end that marks where a word ends.
#  Every operation walks at most L nodes, so O of L, no matter how many words are stored.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# class TrieNode: self.children = {}; self.is_end = False
#     literal: "self dot children equals an empty dict; self dot is-end equals False"
#     natural: "Each node maps a character to its child, and remembers if a word ends here."
# self.root = TrieNode()
#     literal: "self dot root equals a new TrieNode"
#     natural: "The root is an empty node that stands for the empty prefix."
# insert — node = self.root; for ch in word:
#     literal: "node equals self dot root; for ch in word"
#     natural: "Start at the root and go through the word one character at a time."
# if ch not in node.children: node.children[ch] = TrieNode()
#     literal: "if ch not in node dot children, node dot children at key ch equals a new TrieNode"
#     natural: "If there's no edge for this character yet, create the child."
# node = node.children[ch]
#     literal: "node equals node dot children at key ch"
#     natural: "Move down to that child."
# node.is_end = True
#     literal: "node dot is-end equals True"
#     natural: "After the last character, mark that a word ends here."
# _walk — if ch not in node.children: return None
#     literal: "if ch not in node dot children, return None"
#     natural: "A helper that follows the string; if the path breaks, nothing starts with it."
# search — return node is not None and node.is_end
#     literal: "return node is not None and node dot is-end"
#     natural: "The whole word must be on a path, and a word must end exactly there."
# startsWith — return self._walk(prefix) is not None
#     literal: "return self dot walk of prefix is not None"
#     natural: "For a prefix, reaching the node is enough."

# ── 4. Test ──
# insert("apple"): root → a → p → p → l → e, e.is_end = True
# search("apple"): walk reaches e, is_end True → True  ✓
# search("app"):   walk reaches the 2nd p, is_end False → False  ✓
# startsWith("app"): walk reaches the 2nd p (not None) → True  ✓
# insert("app"):   all nodes exist, just set 2nd p.is_end = True
# search("app"):   → True  ✓
# Edge — search("b"): 'b' not in root.children → None → False  ✓
# Edge — search("applex"): path breaks at 'x' → False  ✓

# ── 5. Complexity ──
# "Each operation is O of L time, L is the length of the input string. Space is O of the total
#  number of characters inserted, in the worst case when no prefixes are shared."

# ── 6. Follow-up ──
# Q: "Why a dict instead of an array of 26?"
#    "Both work. An array of 26 is a bit faster with fixed indexing but wastes space on sparse nodes;
#     a dict only stores the children that exist and handles any alphabet."
# Q: "How would you delete a word?"
#    "Walk to the end and clear is_end; on the way back up, remove nodes that have no children
#     and are not the end of another word."
# Q: "Count how many words start with a prefix?"
#    "Store a counter on each node, increment it along the path on insert; the answer is the counter
#     at the prefix node."
# Q: "Search with '.' wildcards?" (LeetCode 211)
#    "Same trie, but on '.' try every child with DFS."
