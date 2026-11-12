# 面試官逐字稿（Interviewer Script）

> 給出題的人看。台詞用英文（Google 面試通常是英文），`【 】` 裡是動作提示。
> 範例題：**Two Sum**（`hashmap/0001-two-sum.py`）。換題時照同一個流程，把題目和 hint 換掉就好。
> 全程 45 分鐘，手機開計時器。

---

## 0. 開場（0–2 min）

> "Hi, thanks for joining. I'm ___, and I'll be your interviewer today.
> We'll spend about 35 minutes on one coding problem, then leave a few minutes for your questions.
> Please think out loud — I care about how you think, not just the final answer.
> Feel free to ask me clarifying questions anytime. Ready?"

【等對方說 ready】

---

## 1. 出題（2–5 min）

> "Given an array of integers `nums` and an integer `target`,
> return the indices of the two numbers that add up to `target`."

【只講這樣。**不要**主動說「剛好一組解」「不能用同一個元素兩次」—— 等對方問】

對方問了才回答：

| 對方問 | 你答 |
|---|---|
| Is there always exactly one solution? | "Yes, you can assume exactly one solution." |
| Can I use the same element twice? | "No." |
| Can the array have negatives / duplicates? | "Yes, both." |
| Is the array sorted? | "No." |
| What should I return — indices or values? | "Indices, in any order." |
| How big can the array be? | "Up to 10^4 elements." |

【記下：對方有沒有問 clarifying questions？問了幾個？】

---

## 2. 討論解法（5–15 min）

【對方開始講 brute force 時，聽完再問】

> "What's the time and space complexity of that?"

【對方答 O(n²) / O(1) 之後】

> "Can we do better?"

### Hint 階梯（卡住超過 2 分鐘才給，一次給一層）

1. > "For each number, what other number are you looking for?"
2. > "Is there a data structure that lets you look something up in O(1)?"
3. > "What if you stored the numbers you've already seen?"

【每給一個 hint 就記下來，最後 log.md 的 Hint 欄要填 H】

對方講出 hashmap 解法後：

> "Sounds good. Before you code it, what's the complexity?"

【期待：O(n) time, O(n) space】

> "Great, go ahead and code it."

【如果對方**還沒講完解法就開始寫**，打斷他：】
> "Before you start coding, could you walk me through the approach first?"

---

## 3. 寫 code（15–35 min）

【保持安靜，不要幫忙。只在以下情況開口：】

- 對方沉默超過 1 分鐘：
  > "What are you thinking right now?"
- 對方寫錯但沒發現：**先不要講**，等他寫完 dry run 時看他會不會自己發現
- 對方問「can I use a built-in function?」：
  > "Sure, as long as you know its complexity."

【觀察並記下：】
- [ ] 有沒有邊寫邊講
- [ ] 變數名稱清不清楚
- [ ] syntax 卡住幾次
- [ ] 有沒有搞混 index 和 value

---

## 4. 測試（35–40 min）

寫完後：

> "Can you walk me through your code with an example?"

【如果對方沒自己提 edge case，丟這幾個：】

> "What happens with `nums = [3, 3], target = 6`?"

【檢查：有沒有用同一個元素兩次？duplicate 有沒有處理對？】

> "What about negative numbers, like `nums = [-1, -2, -3, -4, -5], target = -8`?"

---

## 5. Follow-up（有時間才問）

> "What if the array were sorted? Could you do it in O(1) space?"

【期待：two pointers】

> "What if there could be multiple valid pairs and I want all of them?"

---

## 6. 收尾（40–42 min）

> "Okay, we're about out of time. Do you have any questions for me?"

【隨便回答，練習用】

> "Thanks, that's all for today."

---

## 7. 打分數 + Feedback（42–45 min）

| 項目 | 1 | 2 | 3 | 4 | 筆記 |
|---|---|---|---|---|---|
| Communication（有沒有一直講出思路） | | | | | |
| Problem solving（brute force → optimal 順不順） | | | | | |
| Coding（乾淨、syntax 熟練） | | | | | |
| Testing（自己 dry run、找 edge cases） | | | | | |

- Hint 給了幾個：___
- 總時間：___ 分鐘
- 做得好的一件事：___
- 最該改進的一件事：___

【feedback 時**先講好的，再講一個最重要的改進點**，不要列一大串】
