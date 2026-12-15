r"""
#211 Design Add and Search Words Data Structure · Medium · Trie · Technique: trie + DFS (on '.', try every child)
Problem: https://leetcode.com/problems/design-add-and-search-words-data-structure/
Editorial: https://leetcode.com/problems/design-add-and-search-words-data-structure/editorial/

Design a data structure that supports adding new words and finding if a string matches any
previously added string. Implement WordDictionary:
  WordDictionary()      initializes the object
  addWord(word)         adds word to the data structure
  search(word) -> bool  True if any stored string matches word; word may contain dots '.'
                        and a dot matches any one letter
  （白話：跟 #208 一樣存字、查字，但查的時候 '.' 可以代表任何一個字母。沒有 startsWith。）
Example:
  addWord("bad"), addWord("dad"), addWord("mad")
  search("pad") → False; search("bad") → True; search(".ad") → True; search("b..") → True
Constraints: 1 <= word.length <= 25; addWord: lowercase letters; search: '.' or lowercase letters;
             at most 2 dots per search; at most 10^4 calls

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: list of words, compare one by one
  addWord: append to a list. search: for every stored word of the same length, compare char by char
  ('.' matches anything).
  Complexity: addWord O(1); search O(N · L) (N = words stored, L = word length).
  Not enough: every search looks at every word, even when most share nothing with the query.

Approach 2 — Best: Trie + DFS
  Same trie as #208 (children dict + is_end). addWord is exactly #208's insert.
  search walks the trie with a recursive helper dfs(i, node):
    - i == len(word): matched every char → return node.is_end
    - word[i] is a letter: go to that child only (missing → False)
    - word[i] is '.': try EVERY child with dfs(i + 1, child); any True → True
  Complexity: addWord O(L). search O(L) with no dots; with dots it may branch — worst case
              O(26^d · L) (d = number of dots, at most 2 here), bounded by the number of nodes.
              Space: O(total chars added) for the trie, O(L) recursion depth.

No try · 2026-12-15 · Roma asked for the answer before attempting (Hint S)
"""


# ---------- Approach 1: Brute force — list of words ----------
class WordDictionary:

    def __init__(self):
        self.words = []                             # 放過的字全部存成 list

    def addWord(self, word: str) -> None:
        self.words.append(word)

    def search(self, word: str) -> bool:
        for w in self.words:                        # 每個字都要比一次 → O(N·L)
            if len(w) != len(word):                 # 長度不同一定不符合
                continue
            if all(c == '.' or c == x for c, x in zip(word, w)):   # 每個位置：'.' 或一樣的字母
                return True
        return False


# ---------- Approach 2: Best — Trie + DFS ----------
class TrieNode:
    def __init__(self):
        self.children = {}                          # 字母 → 下一層 node
        self.is_end = False                         # 有沒有字在這裡結束


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:           # 跟 #208 的 insert 一模一樣
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(i, node):                           # 從 word[i] 開始，在 node 底下找得到嗎
            if i == len(word):                      # 每個字元都對上了
                return node.is_end                  # 還要剛好是一個字的結尾
            ch = word[i]
            if ch == '.':                           # 萬用字元：每個小孩都試試看
                for child in node.children.values():
                    if dfs(i + 1, child):           # 有一條路成功就成功
                        return True
                return False                        # 全部試過都不行
            if ch not in node.children:             # 一般字母：路斷了
                return False
            return dfs(i + 1, node.children[ch])    # 只走那一個小孩

        return dfs(0, self.root)


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, Trie + DFS）。

# ── 1. Clarify ──
# Restate: "I store words, and search returns True if any stored word matches the pattern,
#  where a dot matches exactly one letter."
# Ask:
#   "Does a dot match exactly one character, not zero or many?"  → Exactly one.
#   "Must the match be the whole word, or a prefix?"             → Whole word, same length.
#   "Only lowercase letters and dots?"                           → Yes, and at most 2 dots per search.
#   "How many calls?"                                            → Up to 10^4, words up to 25 chars.

# ── 2. Approach ──
# "Brute force: keep a list and compare the pattern to every word of the same length. That's
#  O of N times L for every search."
# "Better: a trie, like Implement Trie. addWord is the normal insert. For search, I walk the trie
#  with DFS: a letter goes to that one child; a dot tries every child. At the end of the pattern
#  the node must be the end of a word. Without dots it's O of L; dots can branch, but there are
#  at most two. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# addWord — same as insert in Implement Trie
#     natural: "addWord is the standard trie insert: walk down, create missing children,
#               mark is_end at the last node."
# def dfs(i, node):
#     literal: "define dfs of i, node"
#     natural: "A helper: can word from index i be matched starting at this node?"
# if i == len(word): return node.is_end
#     literal: "if i equals len of word, return node dot is-end"
#     natural: "If I've matched every character, it counts only if a word ends here."
# ch = word[i]
#     literal: "ch equals word at index i"
#     natural: "Look at the current character."
# if ch == '.':
#     literal: "if ch equals dot"
#     natural: "If it's a wildcard,"
# for child in node.children.values(): if dfs(i + 1, child): return True
#     literal: "for child in node dot children dot values, if dfs of i plus one, child, return True"
#     natural: "try every child; if any path matches the rest, return True."
# return False
#     natural: "No child worked, so this path fails."
# if ch not in node.children: return False
#     literal: "if ch not in node dot children, return False"
#     natural: "For a normal letter, if there's no edge, it fails."
# return dfs(i + 1, node.children[ch])
#     literal: "return dfs of i plus one, node dot children at key ch"
#     natural: "Otherwise follow that one child and match the rest."
# return dfs(0, self.root)
#     natural: "Start from index zero at the root."

# ── 4. Test ──
# Trie after "bad", "dad", "mad":  root → {b, d, m}, each → a → d (is_end)
# search("pad"): 'p' not in root.children → False  ✓
# search("bad"): b → a → d, i == 3, d.is_end True → True  ✓
# search(".ad"): '.' tries b: a → d → True (stops early)  ✓
# search("b.."): b → '.' tries a → '.' tries d → i == 3, is_end True → True  ✓
# Edge — search("ba"): reaches a, i == 2, a.is_end False → False  ✓
# Edge — search("bad."): reaches d, '.' has no children → False  ✓

# ── 5. Complexity ──
# "addWord is O of L. search is O of L without dots. Each dot can branch into up to 26 children,
#  so the worst case is O of 26 to the d times L, with d at most 2 here — and never more than the
#  number of nodes in the trie. Space is the trie, O of total characters, plus O of L for recursion."

# ── 6. Follow-up ──
# Q: "What if '*' could match any number of characters?"
#    "At a star, either skip it (dfs(i + 1, node)) or consume one character and stay on the star
#     (dfs(i, child) for every child). Memoize on (i, node) to avoid repeats."
# Q: "Could you avoid recursion?"
#    "Yes, BFS level by level: keep a list of current nodes; for each char, the next list is that child
#     of each node, or all children on a dot. At the end, check if any node is_end."
# Q: "What if searches are much more common than adds and have many dots?"
#    "Group words by length first so the DFS only runs on the right length, or cache results until
#     the next addWord."
