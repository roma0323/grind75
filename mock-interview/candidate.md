# 面試者逐字稿（Candidate Script）

> 給寫題的人看。台詞用英文，`【 】` 裡是動作提示。
> 每一段都有**固定句型**，背熟之後換任何題目都能套。
> 範例題：**Two Sum**。

---

## 0. 開場（0–2 min）

> "Hi, nice to meet you. Yes, I'm ready."

---

## 1. 聽題 + 複述（2–3 min）

【聽完題目，**先用自己的話講一遍**，確認理解沒錯】

> "So just to make sure I understand: I'm given an array of integers and a target,
> and I need to return the indices of two numbers that sum to the target. Is that right?"

---

## 2. Clarifying Questions（3–5 min）

【至少問 3 個。萬用清單：】

> "Can I assume there's always exactly one solution?"
> "Can I use the same element twice?"
> "Can the array contain negative numbers or duplicates?"
> "Is the array sorted?"
> "What should I return if there's no solution?"
> "Roughly how large can the input be?"

【萬用分類，換題時從這裡想：**input 範圍 / 空的 / 重複 / 負數 / 排序 / 回傳格式**】

---

## 3. 舉例子（5–6 min）

> "Let me write down an example to make sure:
> `nums = [2, 7, 11, 15]`, `target = 9` — the answer is `[0, 1]`, because 2 + 7 = 9."

---

## 4. Brute Force（6–9 min）

> "The straightforward approach is to check every pair.
> I'd use two nested loops, and for each pair `i, j` check if `nums[i] + nums[j] == target`.
> That's O(n²) time and O(1) space."

> "That works, but I think we can do better."

【**不用寫 brute force 的 code**，講出來就好，除非面試官要你寫】

---

## 5. Optimal 解法（9–15 min）

> "Notice that for each number `x`, I'm really looking for `target - x`.
> If I store the numbers I've already seen in a hash map — value to index —
> then I can check in O(1) whether the complement exists.
> So I go through the array once: for each number, check if its complement is in the map;
> if yes, return both indices; if not, add the current number to the map."

> "That's O(n) time and O(n) space for the hash map."

> "Does that sound good? Should I go ahead and code it?"

【**等面試官說 OK 才開始寫**】

### 卡住時可以說的話

> "Let me think about this for a moment."
> "I'm thinking about whether sorting would help here…"
> "Could you give me a hint on which direction to look?"

【沉默最多 30 秒，之後一定要講話，講你正在想什麼都好】

---

## 6. 寫 code（15–35 min）

【**邊寫邊講**，每寫一個區塊就說它在做什麼】

```python
def twoSum(nums, target):
    seen = {}                          # "I'll use a dict to map each value to its index."
    for i, num in enumerate(nums):     # "Loop through with enumerate so I get both index and value."
        complement = target - num      # "Compute the number I need."
        if complement in seen:         # "If I've seen it before, I'm done."
            return [seen[complement], i]
        seen[num] = i                  # "Otherwise, record the current number."
    return []                          # "Problem says there's always a solution, but just in case."
```

> "Notice I check the map **before** adding the current number — that way I never use the same element twice."

---

## 7. 測試（35–40 min）

【寫完**不要說 "I'm done"**，自己主動測】

> "Let me walk through it with the example."
> "`i=0`, `num=2`, complement is 7, not in seen, add `{2: 0}`.
> `i=1`, `num=7`, complement is 2, it's in seen at index 0 — return `[0, 1]`. Correct."

> "Let me also check some edge cases:"
> "Duplicates — `[3, 3]`, target 6: at `i=0` add `{3: 0}`; at `i=1` complement 3 is found, return `[0, 1]`. Good."
> "Negative numbers work the same way, since subtraction handles them."

> "So the final complexity is O(n) time and O(n) space."

---

## 8. Follow-up 句型

> "If the array were sorted, I could use two pointers — one at each end —
> and move them inward based on whether the sum is too big or too small. That'd be O(1) space."

---

## 9. 收尾（40–42 min）

> "Yes, I have a question: what does a typical day look like for an intern on your team?"

【其他可以問的：】
> "What's something you enjoy about working at ___?"
> "How do interns usually get feedback during the internship?"

---

## 每題都適用的流程（背這個）

1. **複述**題目
2. 問 **3 個以上** clarifying questions
3. **舉例子**
4. 講 **brute force** + complexity
5. 講 **optimal** + complexity → 問「Should I code it?」
6. **邊寫邊講**
7. 自己 **dry run** + **edge cases**
8. 最後再講一次 complexity
