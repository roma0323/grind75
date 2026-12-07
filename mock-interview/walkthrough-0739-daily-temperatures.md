# Walkthrough — Daily Temperatures (LeetCode 739, Medium)

---

## Clarifying the problem (5–9 min)

**I:** I've pasted the problem in the doc. Given an array of integers temperatures representing the daily temperatures, return an array answer such that answer[i] is the number of days you have to wait after the i-th day to get a warmer temperature. If there is no future day for which this is possible, keep answer[i] == 0. Take a moment, and ask me anything.

**C:** Let me restate with the example: for [73, 74, 75, 71, 69, 72, 76, 73], the answer is [1, 1, 4, 2, 1, 1, 0, 0]. For day 2, which is 75, the next warmer day is 76 on day 6, so the wait is 6 − 2 = 4. The last two days never see anything warmer, so they get 0. Right?

**I:** Yes.

**C:** Does an equal temperature count as warmer? For example [50, 50].

**I:** No, it has to be strictly warmer. [50, 50] gives [0, 0].

**C:** So the answer is a distance in days, not the warmer temperature itself?

**I:** Correct, the number of days.

**C:** Can the input be empty?

**I:** No, at least one day.

**C:** How big is the array, and the value range?

**I:** Length 1 to 10⁵. Temperatures from 30 to 100.

**C:** And I return a new list of the same length?

**I:** Yes.

**Notes:**

- The questions that matter: strictly warmer vs. equal, distance vs. value, and size. Size 10⁵ tells you O(n²) ≈ 5 × 10⁹ steps is too slow, so you need O(n) or O(n log n).
- Asking about equal temperatures with a concrete example ([50, 50]) is what later decides `<` vs `<=`. Write that example down: it becomes a test case.
- The small value range (30 to 100) is a hint for one follow-up. Note it, don't chase it yet.

**Common mistakes:**

- Never asking about equal temperatures, then guessing the comparison.
- Returning the warmer temperature, or its index, instead of the distance i − j.

---

## Approach (9–17 min)

**C:** Brute force: for each day i, scan j = i + 1, i + 2, … until temperatures[j] > temperatures[i], and set answer[i] = j − i. If the scan reaches the end, it stays 0. Worst case is a decreasing list, where every scan goes to the end: O(n²) time, O(1) extra space. With 10⁵ days that's about 5 billion steps, too slow.

**C:** Where's the waste? Days that are still waiting get rescanned again and again. So instead, I keep a list of the days that haven't found a warmer day yet, and let each new day answer them. I'll store them in a stack, as indices.

**C:** The key property: the temperatures on the stack go down from bottom to top. If a later day were warmer than an earlier one, it would already have answered it and removed it. So when a new day with temperature t comes, I look at the top: while the top day is colder than t, today is the warmer day it was waiting for. I pop it, j, and set answer[j] = i − j. As soon as the top isn't colder, I stop: everything below it is even warmer, so today can't help them. Then I push today. Anything left on the stack at the end keeps 0.

**C:** Each index is pushed once and popped at most once, so it's O(n) time and O(n) space for the stack in the worst case. Does that sound good?

**I:** Why do you store indices and not temperatures?

**C:** I need the index for two things: to compute the distance i − j, and to know which slot of answer to fill. The temperature I can always read back as temperatures[j].

**I:** Good. Go ahead.

**Notes:**

- Naming the waste ("rescanning days that are still waiting") before naming the data structure is what makes the stack feel derived, not memorized.
- Explaining *why* the stack is decreasing, and *why* you can stop at the first non-colder top, earns a 4 on Communication.
- Saying "each index is pushed once and popped once" up front heads off the "isn't that nested loop O(n²)?" question.

---

## Coding (17–35 min)

**C:** I'll start every answer at 0, so days that never find a warmer day are already correct.

```python
def daily_temperatures(temperatures):
    answer = [0] * len(temperatures)
    stack = []                                   # indices of days still waiting
    for i, t in enumerate(temperatures):
        if stack and temperatures[stack[-1]] <= t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer
```

**I:** Are you done?

**C:** Let me test it first.

**Notes:**

- This version has two bugs. The interviewer does not point them out.

---

## Testing (35–40 min)

**C:** Tracing the example [73, 74, 75, 71, 69, 72, 76, 73]. I'll write the stack as indices with temperatures.

**C:** i = 0, 73: stack empty, push → [0] (73). i = 1, 74: 73 ≤ 74, pop 0, answer[0] = 1; push → [1] (74). i = 2, 75: pop 1, answer[1] = 1; push → [2] (75). i = 3, 71: 75 isn't ≤ 71, push → [2, 3] (75, 71). i = 4, 69: push → [2, 3, 4] (75, 71, 69).

**C:** i = 5, 72: top is 69 ≤ 72, pop 4, answer[4] = 1… and then I push 5. But 71 is also colder than 72, and it's still sitting on the stack. Day 3 should get 2, and now it never will: day 6 would answer it with 3. The `if` only pops one day. It has to be a `while`, so one warm day can answer several waiting days.

**C:** Second, the clarifying example: [50, 50]. i = 0, push. i = 1: 50 ≤ 50 is true, so answer[0] = 1. But you said equal doesn't count, so it should be 0. The comparison must be strict: `<`.

```python
def daily_temperatures(temperatures):
    answer = [0] * len(temperatures)
    stack = []                                   # indices of days still waiting; temps decreasing
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer
```

**C:** Re-trace from i = 5 with the fix. Stack [2, 3, 4] (75, 71, 69). i = 5, 72: pop 4, answer[4] = 1; pop 3, answer[3] = 2; 75 isn't < 72, stop; push → [2, 5] (75, 72). i = 6, 76: pop 5, answer[5] = 1; pop 2, answer[2] = 4; push → [6] (76). i = 7, 73: push → [6, 7]. Days 6 and 7 stay 0. Output [1, 1, 4, 2, 1, 1, 0, 0]. Correct.

**C:** And [50, 50]: 50 < 50 is false, nothing pops, output [0, 0]. Correct.

**I:** What does it return for [90, 80, 70]?

**C:** Nothing is ever warmer than the top, so nothing pops. The stack ends as [0, 1, 2] and every answer stays 0: [0, 0, 0]. That's also the worst case for space: the stack holds all n indices.

**I:** And a single day, [30]?

**C:** Push 0, loop ends, return [0]. Correct.

**C:** Final complexity: O(n) time. The `while` is inside the `for`, but every pop removes an index for good, and there are only n indices, so all the `while` loops together do at most n pops. O(n) extra space for the stack.

**Notes:**

- The candidate found both bugs by tracing the actual code with the stack state written out: that's what earns a 4 on Testing.
- The `<=` bug was caught by reusing the example from the clarifying step. Clarify → test is the loop interviewers want to see.
- The interviewer's tests check the two classic edge cases: strictly decreasing (nothing pops, max stack) and a single day.

**Common mistakes:**

- `if` instead of `while` (one warm day can answer many waiting days).
- `<=` instead of `<` (equal temperatures counted as warmer).
- Pushing the temperature instead of the index, then having no way to compute i − j.
- Writing `answer[j] = i` instead of `i - j`.
- Calling it O(n²) because of the nested loop, or saying O(n) without the "each index popped at most once" argument.

---

## Follow-up (40–45 min)

**I:** Can you do it without the stack, with O(1) extra space besides the output?

**C:** Go from right to left and keep the hottest temperature seen so far. If today is at least that hot, answer[i] = 0, nothing to the right is warmer. Otherwise start at j = i + 1, and while temperatures[j] isn't warmer than today, jump j forward by answer[j]: every day between j and j + answer[j] is no warmer than temperatures[j], so it can't be warmer than today either. When I land on a warmer day, answer[i] = j − i. Each jump skips days that will never be visited again for this chain, so it's O(n) amortized.

**I:** You mentioned the range 30 to 100. Does that help?

**C:** Yes, another way: go right to left and keep next[temp] = the nearest index to the right with exactly that temperature. For day i, check every temperature from t + 1 to 100 and take the smallest index. That's O(n · 71) = O(n · W) where W is the range: fine here, but the stack is better if the range were large.

**I:** What if equal temperatures counted as warmer?

**C:** Change `<` to `<=`, so equal days also pop.

**I:** Where else does this pattern show up?

**C:** Any "next greater element" question. Next Greater Element II is circular: loop twice, using i % n, and only push during the first pass. Online Stock Span uses the same decreasing stack but looks backward. Largest Rectangle in Histogram uses an increasing stack to find the next smaller bar on each side.

**I:** Good. We're at time. Thanks!

---

## Scoring example

| Dimension | Score | Observation |
| :-- | :-: | :-- |
| Clarification | 4 | 7 min: asked strictly warmer with [50, 50], distance vs value, size; restated with day 2 → 4 |
| Communication | 4 | 14 min: named the wasted rescans, explained why the stack is decreasing and why stopping is safe |
| Correctness | 3 | 37 min: first version used `if` and `<=`; fixed both |
| Complexity | 4 | 12 min: brute O(n²) with the 5 × 10⁹ estimate, stack O(n) with the amortized argument |
| Code quality | 4 | 25 min: short, clear names, comment on what the stack holds |
| Testing | 4 | 36 min: found both bugs by tracing; handled decreasing and single-day cases |
| Time | 4 | 30 min: code done; reached four follow-ups |
