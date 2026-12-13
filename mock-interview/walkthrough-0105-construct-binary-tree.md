# Walkthrough — Construct Binary Tree from Preorder and Inorder Traversal (LeetCode 105, Medium)

I is the interviewer, C is the candidate. The dialogue is condensed; minute marks follow the 45-minute run sheet.

---

## Interviewer cheat sheet

**Paste into the doc:**

> Given two integer arrays `preorder` and `inorder` where `preorder` is the preorder traversal of a binary tree and `inorder` is the inorder traversal of the same tree, construct and return the binary tree.
>
> Example 1: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7] → [3,9,20,null,null,15,7]
>
> Example 2: preorder = [-1], inorder = [-1] → [-1]

```
    3
   / \
  9   20
     /  \
    15   7
```

**Answer only if asked:**

| Candidate asks | You answer |
| :-- | :-- |
| Are the values unique? | Yes, all unique. |
| Are both arrays valid and the same length? | Yes, guaranteed. |
| Can they be empty? | At least 1 node. |
| How big? | Up to 3000 nodes, values from −3000 to 3000. |
| Is TreeNode given? | Yes: `val`, `left`, `right`. |
| What do I return? | The root node. |

**Hint ladder** (only after 2+ minutes stuck, one at a time):

1. "In preorder, which element is always the root?"
2. "Once you know the root, what does inorder tell you about the left and right subtrees?"
3. "Finding the root in inorder costs O(n) each time. Can you precompute something?"
4. "Instead of slicing the arrays, what could you pass to the recursive call?"
5. "Preorder is root, left, right. If you read it with one pointer, which subtree must you build first?"

**Target:** O(n) time with a value → inorder-index hashmap, one preorder pointer, and (left, right) bounds.

---

## Clarifying the problem (5–9 min)

**I:** I've pasted the problem in the doc. Take a moment, and ask me anything.

**C:** Let me restate: I get two traversals of the same binary tree, preorder and inorder, and I have to rebuild the tree and return its root. In the example, preorder starts with 3, so 3 is the root; in inorder, 9 is left of 3 and 15, 20, 7 are right of it. Right?

**I:** Yes.

**C:** Are the values unique?

**I:** Yes, all unique.

**C:** Good, because if there were duplicates I couldn't tell which 3 in inorder is the root. Can the arrays be empty, and are they always valid?

**I:** At least one node, and both are valid traversals of the same tree.

**C:** How many nodes?

**I:** Up to 3000.

**C:** And TreeNode is given with val, left, right?

**I:** Yes.

**Notes:**

- The question that matters most: **unique values**. A strong candidate also says *why* it matters (finding the root's position in inorder).
- 3000 nodes: O(n²) ≈ 9 × 10⁶ would actually pass, so the push to O(n) is about showing you can do better, not about time limits.
- 3000 nodes in a straight line is also deep recursion. Note it; it comes back as a follow-up.

**Common mistakes:**

- Not asking about duplicates.
- Jumping into code without restating the two key facts: preorder's first element is the root, and inorder splits left / right around it.

---

## Approach (9–17 min)

**C:** Two facts. Preorder is root, left, right, so `preorder[0]` is the root. Inorder is left, root, right, so everything before the root in inorder is the left subtree and everything after is the right subtree. And the left subtree's size, call it `mid`, tells me how to split preorder too: after the root, the next `mid` elements are the left subtree, the rest are the right.

**C:** Brute force: take `preorder[0]`, find it with `inorder.index()`, slice both arrays into left and right parts, and recurse. `index()` and slicing are O(n) per call, and for a tree that's a straight line there are n calls, so O(n²) time and O(n²) space for all the slices.

**C:** Two wastes there. First, searching inorder every time: I can build a hashmap from value to inorder index once, so the lookup is O(1). Second, copying slices: instead I pass the inorder range `(left, right)` that the current subtree covers.

**C:** For preorder I don't even need a range. Preorder lists the root, then the whole left subtree, then the whole right subtree. So if I read it with one shared pointer, each call takes the next value as its root, as long as I build the **left subtree before the right**.

**C:** Empty range, `left > right`, returns None. That's O(n) time, each node created once with O(1) work, and O(n) space for the hashmap plus O(h) recursion. Does that sound good?

**I:** Why does the left subtree have to come first?

**C:** Because the pointer is shared. After the root, the next values in preorder belong to the left subtree. If I built the right first, it would take left-subtree values as its roots.

**I:** Good. Go ahead.

**Notes:**

- The best candidates explain the brute force, then name the two wastes (search + slicing) and fix each one. That makes the optimal solution feel derived.
- If the candidate goes straight to the optimal solution, ask "What's the simpler version, and why isn't it enough?"
- If they slice with a hashmap (O(n) lookup fixed, slicing still O(n)), ask "What does slicing cost?" — that's hint 4.

---

## Coding (17–35 min)

**C:** I'll write a helper `build(left, right)` that builds the subtree covering `inorder[left..right]`, inclusive.

```python
def buildTree(preorder, inorder):
    index_of = {val: i for i, val in enumerate(inorder)}
    pre_i = 0

    def build(left, right):
        if left >= right:
            return None
        root = TreeNode(preorder[pre_i])
        pre_i += 1
        mid = index_of[root.val]
        root.left = build(left, mid - 1)
        root.right = build(mid + 1, right)
        return root

    return build(0, len(inorder) - 1)
```

**I:** Are you done?

**C:** Let me test it first.

**Notes:**

- This version has two bugs. The interviewer does not point them out.

---

## Testing (35–40 min)

**C:** Tracing the example. `index_of = {9: 0, 3: 1, 15: 2, 20: 3, 7: 4}`. `build(0, 4)`: 0 ≥ 4 is false. Then `preorder[pre_i]`… wait. `pre_i += 1` inside `build` assigns to `pre_i`, so Python treats it as a local variable of `build`, and reading it on the line before raises UnboundLocalError. I need `nonlocal pre_i`.

**C:** Continuing with that fixed. `build(0, 4)`: root 3, `pre_i` → 1, mid 1. Left: `build(0, 0)`: 0 ≥ 0 is true, returns None. But 9 should be there: a range with one element is not empty. The base case must be `left > right`.

```python
def buildTree(preorder, inorder):
    index_of = {val: i for i, val in enumerate(inorder)}   # value -> position in inorder
    pre_i = 0                                              # next root in preorder

    def build(left, right):                                # subtree = inorder[left..right], inclusive
        nonlocal pre_i
        if left > right:
            return None
        root = TreeNode(preorder[pre_i])
        pre_i += 1
        mid = index_of[root.val]
        root.left = build(left, mid - 1)                   # left first: preorder is root, left, right
        root.right = build(mid + 1, right)
        return root

    return build(0, len(inorder) - 1)
```

**C:** Re-trace. `build(0, 4)`: root 3, `pre_i` → 1, mid 1.
Left `build(0, 0)`: root 9, `pre_i` → 2, mid 0; `build(0, −1)` None, `build(1, 0)` None → 9.
Right `build(2, 4)`: root 20, `pre_i` → 3, mid 3.
  Left `build(2, 2)`: root 15, `pre_i` → 4 → 15.
  Right `build(4, 4)`: root 7, `pre_i` → 5 → 7.
Result [3, 9, 20, null, null, 15, 7]. Correct, and `pre_i` ends at 5 = n, so every value was used once.

**I:** What about preorder [1, 2, 3], inorder [3, 2, 1]?

**C:** That's a line going left. `build(0, 2)`: root 1, mid 2; left `build(0, 1)`: root 2, mid 1; left `build(0, 0)`: root 3. Every right range is empty. So 1 → 2 → 3 down the left side. Correct.

**I:** And a single node, [−1]?

**C:** `build(0, 0)`: root −1, both children `build(0, −1)` and `build(1, 0)` are None. Correct.

**C:** Final complexity: O(n) time, each value becomes a node exactly once and each call is O(1) thanks to the hashmap. O(n) space for the hashmap, plus O(h) recursion, which is O(n) for a line.

**Notes:**

- The candidate found both bugs by tracing the actual code: that's what earns a 4 on Testing.
- The `>=` bug shows up on the very first leaf. Watching `pre_i` at the end (= n) is a nice sanity check.
- The interviewer's tests are the two classic edge cases: a skewed tree and a single node.

**Common mistakes:**

- Shared pointer as a plain local int without `nonlocal` (or `self.pre_i`, or a one-element list).
- `left >= right` instead of `left > right` (drops every leaf).
- Building the right subtree first.
- Slicing preorder with the wrong bounds in the brute force: left is `preorder[1:mid + 1]`, not `preorder[1:mid]`.
- Using `inorder.index()` and calling it O(n).

---

## Follow-up (40–45 min)

**I:** What if the values could repeat?

**C:** Then the root's position in inorder is ambiguous, and different trees can have the same two traversals. For example, [1, 1] and [1, 1] could be a left child or a right child. The tree isn't uniquely determined.

**I:** What if you got postorder and inorder instead?

**C:** Same idea, but postorder is left, right, root, so the root is the **last** element. I walk postorder from the end with the pointer, and I must build the **right** subtree first, because reading backwards gives root, right, left. That's LeetCode 106.

**I:** And preorder plus postorder?

**C:** Not unique in general: if a node has only one child, both traversals look the same whether it's on the left or the right. It works only with an extra assumption, like a full binary tree, which is LeetCode 889.

**I:** 3000 nodes in a straight line — any problem in Python?

**C:** Recursion depth 3000 is over Python's default limit of about 1000. I can raise it with `sys.setrecursionlimit`, or do it iteratively with a stack: push nodes while going left, and when the top's value equals the current inorder value, pop and attach the next node as a right child.

**I:** Good. We're at time. Thanks!

---

## Scoring example

| Dimension | Score | Observation |
| :-- | :-: | :-- |
| Clarification | 4 | 7 min: asked about unique values and said why; restated with the example |
| Communication | 4 | 13 min: named the two wastes (search, slicing) and fixed each; explained why left comes first |
| Correctness | 3 | 36 min: first version missed `nonlocal` and used `>=`; fixed both |
| Complexity | 4 | 12 min: brute O(n²) time and space, optimal O(n) time, O(n) + O(h) space |
| Code quality | 4 | 26 min: short helper, clear names, comments on the range and the order |
| Testing | 4 | 37 min: found both bugs by tracing; handled skewed and single-node trees |
| Time | 4 | 30 min: code done; reached four follow-ups |
