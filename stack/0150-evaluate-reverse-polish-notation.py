"""
#150 Evaluate Reverse Polish Notation · Medium · Stack · Technique: evaluate — push numbers; on an operator pop two, push the result
Problem: https://leetcode.com/problems/evaluate-reverse-polish-notation/
Editorial: https://leetcode.com/problems/evaluate-reverse-polish-notation/editorial/

You are given an array of strings tokens that represents an arithmetic expression in Reverse Polish Notation.
Evaluate the expression and return an integer that represents its value.
  - The valid operators are '+', '-', '*' and '/'.
  - Each operand may be an integer or another expression.
  - Division between two integers always truncates toward zero.
  - There is no division by zero, and the input is always a valid RPN expression.
  - The answer and all intermediate results fit in a 32-bit integer.
  （白話：RPN = 運算子寫在兩個數字的「後面」，["2","1","+"] 就是 2 + 1。
    從左往右讀，遇到運算子時，它要用的就是「最近出現、還沒被用掉的兩個數字」→ 最近的先用 = stack。
    算出來的結果又變成一個新的數字，留給後面的運算子用。）
Example 1: ["2","1","+","3","*"] → 9          ((2 + 1) * 3)
Example 2: ["4","13","5","/","+"] → 6         (4 + (13 / 5))
Example 3: ["10","6","9","3","+","-11","*","/","*","17","+","5","+"] → 22
           ((10 * (6 / ((9 + 3) * -11))) + 17) + 5 = ((10 * 0) + 17) + 5 = 22
Constraints: 1 <= tokens.length <= 10^4; tokens[i] is "+", "-", "*", "/" or an integer in [-200, 200].

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (reduce the list in place)
  Scan from the left for the first operator, at index i. Its operands are tokens[i-2] and tokens[i-1].
  Compute the result, replace those three tokens with it, and scan again from the start.
  Stop when only one token is left.
  Complexity: O(n^2) time (up to n/2 reductions, each scans and rebuilds the list in O(n)); O(n) space for the copy

Approach 2 — Optimal (stack)
  Read the tokens left to right. Number → push it. Operator → pop b (the right operand) first,
  then a (the left operand), and push a op b back: it is an operand for a later operator.
  At the end the stack holds exactly one number: the answer.
  Division: int(a / b) truncates toward zero. Python's a // b floors instead (-6 // 132 = -1, we need 0).
  Complexity: O(n) time (each token is pushed / popped at most once); O(n) space (up to about n/2 numbers waiting)

No try · 2026-12-02 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-04, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force (reduce the list in place) ----------
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        tokens = tokens[:]                                  # 複製一份，不要改到原本的 input
        while len(tokens) > 1:                              # 還沒縮成一個數字就繼續
            i = 0
            while tokens[i] not in {"+", "-", "*", "/"}:    # 從左邊找第一個運算子
                i += 1
            a = int(tokens[i - 2])                          # 運算子前面第二個 = 左邊的數
            b = int(tokens[i - 1])                          # 運算子前面第一個 = 右邊的數
            op = tokens[i]
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            else:
                result = int(a / b)                         # 往 0 截斷（不能用 //）
            tokens[i - 2 : i + 1] = [str(result)]           # 三個 token 換成一個結果 → 整個 list 重建，O(n)
        return int(tokens[0])                               # 剩下的唯一一個就是答案


# ---------- Approach 2: Optimal (stack) ----------
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []                                          # 放「還在等運算子來用」的數字
        for token in tokens:
            if token in {"+", "-", "*", "/"}:               # 運算子（整個 token 去比，所以 "-11" 不會被當成 "-"）
                b = stack.pop()                             # 先 pop 出來的是「右邊」的數
                a = stack.pop()                             # 再 pop 出來的是「左邊」的數
                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)                     # 順序是 a - b，不是 b - a
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))                # 往 0 截斷：int(-6 / 132) = 0；-6 // 132 = -1 是錯的
            else:                                           # 數字（可能是負的，例如 "-11"）
                stack.append(int(token))                    # 字串轉成 int 再放進去
        return stack[0]                                     # 合法的 RPN 最後只剩一個數 = 答案


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2）。

# ── 1. Clarify ──
# Restate: "I get a list of string tokens in Reverse Polish Notation, where each operator comes after
#  its two operands. I need to evaluate the expression and return an integer."
# Ask:
#   "Is the expression always valid?"                   → Yes, and there's no division by zero.
#   "How should division round?"                        → Truncate toward zero, so -7 / 2 is -3.
#   "Can numbers be negative or have several digits?"  → Yes, like "-11"; the range is -200 to 200.
#   "Can intermediate results overflow?"                → No, everything fits in 32 bits.

# ── 2. Approach ──
# "Brute force: find the first operator; its two operands are the two tokens right before it.
#  Compute, replace those three tokens with the result, and repeat until one token is left.
#  That's O of n squared, because every reduction rescans and rebuilds the list."
# "Better: when I see an operator, the operands it needs are the two most recent numbers that
#  haven't been used yet. Most recent first — that's a stack. I push numbers; on an operator I pop
#  two, compute, and push the result back, because it's an operand for a later operator.
#  At the end exactly one number is left. One pass, O of n. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# stack = []
#     literal: "stack equals an empty list"
#     natural: "The stack holds numbers that are waiting for an operator."
# for token in tokens:
#     literal: "for token in tokens"
#     natural: "Go through the tokens left to right."
# if token in {"+", "-", "*", "/"}:
#     literal: "if token is in the set plus, minus, times, divide"
#     natural: "If it's an operator — I compare the whole token, so minus eleven still counts as a number —"
# b = stack.pop()
#     literal: "b equals stack dot pop"
#     natural: "the first pop is the right operand,"
# a = stack.pop()
#     literal: "a equals stack dot pop"
#     natural: "the second pop is the left operand."
# if token == "+": stack.append(a + b)
#     literal: "if token equals plus, stack dot append a plus b"
#     natural: "For plus, push a plus b."
# elif token == "-": stack.append(a - b)
#     literal: "else if token equals minus, stack dot append a minus b"
#     natural: "For minus, it's a minus b — the order matters."
# elif token == "*": stack.append(a * b)
#     literal: "else if token equals times, stack dot append a times b"
#     natural: "For times, push the product."
# else: stack.append(int(a / b))
#     literal: "else, stack dot append int of a divided by b"
#     natural: "For divide, I need truncation toward zero. Python's floor division rounds down for
#               negatives, so I divide normally and cast with int, which truncates."
# else: stack.append(int(token))
#     literal: "else, stack dot append int of token"
#     natural: "Otherwise it's a number, so I convert it and push it."
# return stack[0]
#     literal: "return stack at zero"
#     natural: "A valid expression leaves exactly one number, and that's the answer."

# ── 4. Test ──
# Example 2: ["4","13","5","/","+"]
# token | action                       | stack
# "4"   | push 4                       | [4]
# "13"  | push 13                      | [4, 13]
# "5"   | push 5                       | [4, 13, 5]
# "/"   | b=5, a=13, int(13 / 5) = 2   | [4, 2]
# "+"   | b=2, a=4, 4 + 2 = 6          | [6]
# return 6  ✓
# Edge — a single number ["7"]: push 7 → return 7  ✓
# Edge — operand order ["4","2","-"]: b=2, a=4 → 4 - 2 = 2  ✓ (b - a would give -2)
# Edge — negative division ["6","-132","/"]: int(6 / -132) = 0  ✓ (6 // -132 would give -1)
# Edge — a negative number token "-11": not equal to "-", so it's pushed as a number  ✓

# ── 5. Complexity ──
# "O of n time: every token is pushed or popped a constant number of times.
#  O of n space: in the worst case all the numbers come first, so about n over two sit on the stack."

# ── 6. Follow-up ──
# Q: "Why int(a / b) and not a // b?"
#    "In Python, double-slash floors toward negative infinity, so minus six over a hundred thirty-two
#     gives minus one. The problem wants truncation toward zero, and int() truncates. For 32-bit values
#     the float is precise enough. A pure-integer version: divide the absolute values, then put the sign back."
# Q: "Can you make the operator handling cleaner?"
#    "Use a dict from the operator string to a function, for example lambdas or the operator module,
#     so the loop does one lookup instead of an if-else chain."
# Q: "Can you do it with O of one extra space?"
#    "Reuse the tokens array as the stack with a write pointer: write each number at the pointer, and on
#     an operator combine the two slots below it. O of one extra space, but it overwrites the input."
# Q: "What if the input might be invalid?"
#    "Before popping, check the stack has at least two numbers; at the end, check exactly one is left.
#     Otherwise raise an error."
# Q: "How would you evaluate a normal infix expression like (2 + 1) * 3?"
#    "Convert it to RPN first with the shunting-yard algorithm, which uses an operator stack and
#     operator precedence, then evaluate it with this same stack solution."
