# **Walkthrough — Car Pooling (LeetCode 1094, Medium)**

I is the interviewer, C is the candidate. The dialogue is condensed; minute marks follow the 45-minute run sheet.

## -----**Interviewer cheat sheet**

**Paste into the doc:**

There is a car with capacity empty seats. The vehicle only drives east (it cannot turn around and drive west).

You are given the integer capacity and an array trips where trips[i] = [numPassengers_i, from_i, to_i] indicates that the i-th trip has numPassengers_i passengers and the locations to pick them up and drop them off are from_i and to_i respectively. The locations are given as the number of kilometers due east from the car's initial location.

Return true if it is possible to pick up and drop off all passengers for all the given trips, or false otherwise.

Example 1: trips = [[2,1,5],[3,3,7]], capacity = 4 → false

Example 2: trips = [[2,1,5],[3,3,7]], capacity = 5 → true

```
km:      1   2   3   4   5   6   7
trip 1:  [===2 people===)
trip 2:          [===3 people===)
in car:  2   2   5   5   3   3   0
```

**Answer only if asked:**

| Candidate asks | You answer |
| :-: | :-: |
| If one group gets off at km 5 and another gets on at km 5, do they overlap? | No. Drop-off happens first; they never sit in the car together. |
| Is from always less than to? | Yes, from is always less than to. |
| Are the trips sorted? | No, any order. |
| How big are the numbers? | Up to 1000 trips, 1 to 100 passengers each, locations 0 to 1000, capacity up to 10^5. |
| Can trips be empty? | At least one trip. |
| Does the car start empty? | Yes. |

**Hint ladder** (only after 2+ minutes stuck, one at a time):

1. "At which points along the road can the number of people in the car change?"
2. "Instead of tracking each trip from start to end, what if you only recorded what changes at each km?"
3. "If you know the change at every km, how do you get the number of people at km x?"
4. "Is a person who gets off at km 5 still in the car at km 5?"
5. "What if the locations went up to 10^9 — can you still use an array?"

**Target:** O(n + R) time with a difference array of size 1001 (R = max location), then a prefix sum that checks capacity at every km. O(n log n) with a sorted min-heap or sorted events is also acceptable if they explain why.

## -----**Clarifying the problem (5–9 min)**

**I:** I've pasted the problem in the doc. Take a moment, and ask me anything.

**C:** Let me restate: the car drives east once. Each trip says how many people get on at from and get off at to. I return true if at no point along the road the car holds more than capacity people. In example 1, from km 3 to km 5 both groups are in the car, 2 + 3 = 5 > 4, so false. Right?

**I:** Yes.

**C:** If one group gets off at km 5 and another gets on at km 5, does that count as overlapping?

**I:** No, drop-off happens first.

**C:** OK, so a trip occupies the half-open range [from, to). Are the trips sorted by from?

**I:** No, any order.

**C:** How big are the locations and the number of trips?

**I:** Up to 1000 trips, locations from 0 to 1000.

**C:** And from is always strictly less than to?

**I:** Yes.

**Notes:**

- The question that matters most: **same-km drop-off and pick-up**. A strong candidate turns the answer into "[from, to) half-open". That one sentence prevents the main off-by-one bug later.
- Locations ≤ 1000 is the hint that an array indexed by km is allowed. A candidate who asks about the range is setting up the optimal solution.
- Unsorted input matters for the heap approach: they must sort first.

**Common mistakes:**

- Not asking what happens at the same km, then guessing.
- Treating it like Merge Intervals ("merge the overlapping trips") — overlapping is fine; the *sum* of passengers is what matters.

## -----**Approach (9–17 min)**

**C:** Brute force: for every km from 0 to 1000, add up the passengers of every trip with from ≤ km < to, and check that against capacity. That's O(n · R), where R = 1001 locations. With 1000 trips that's about 10^6 — it would pass, but it does a lot of repeated work.

**C:** A better way: sort the trips by from and walk east. Keep a min-heap of the drop-off points of the people currently in the car. Before picking up a new group, pop everyone whose to ≤ the current from and subtract them. Then add the new group and check capacity. That's O(n log n).

**C:** But the count only changes at two kinds of points: +num at from and −num at to. So I don't need to track trips at all. I make an array diff of size 1001; for each trip, diff[from] += num and diff[to] −= num. Then I sweep from km 0 to 1000 with a running sum — that running sum is exactly the number of people in the car at each km — and return false as soon as it goes over capacity.

**C:** That's O(n + R) time and O(R) space, R = 1001. Does that sound good?

**I:** Why is it diff[to] and not diff[to + 1]?

**C:** Because the range is [from, to). At km to the group is already out, so the count at km to should not include them. Subtracting at to does that.

**I:** Good. Go ahead.

**Notes:**

- The best candidates explain *why* the difference array works: it turns "add num to every km in [from, to)" (O(R) per trip) into two O(1) updates plus one prefix sum at the end.
- If the candidate goes straight to the difference array, ask "What's the simpler version, and why isn't it enough?"
- If they only give the heap solution, ask hint 2. The heap is a fine answer, but the array is the one we want here because the locations are small.
- Connection worth hearing: this is the same idea as Meeting Rooms II (max overlap), with weights.

## -----**Coding (17–35 min)**

**C:** I'll build the difference array, then sweep it.

```python
def carPooling(trips, capacity):
    diff = [0] * 1000
    for num, start, end in trips:
        diff[start] += num
        diff[end + 1] -= num

    cur = 0
    for change in diff:
        cur += change
        if cur > capacity:
            return False
    return True
```

**I:** Are you done?

**C:** Let me test it first.

**Notes:**

- This version has two bugs. The interviewer does not point them out.

## -----**Testing (35–40 min)**

**C:** Tracing example 1. Trip [2,1,5]: diff[1] += 2, diff[6] −= 2. Wait — at km 5 the first group is already out, but with end + 1 they still count at km 5. I said [from, to) myself. It must be diff[end] −= num.

**C:** With that fixed: diff[1] = +2, diff[5] = −2, diff[3] = +3, diff[7] = −3. Sweep: km 1 → cur 2, km 3 → cur 5 > 4 → return false. Correct.

**I:** What about trips = [[2,1,5],[3,5,7]], capacity = 3?

**C:** diff[1] = +2, diff[5] = −2 + 3 = +1, diff[7] = −3. Sweep: km 1 → 2, km 5 → 3, km 7 → 0. Never above 3 → true. Correct — and with the old end + 1 version, km 5 would have been 5 and returned false. That's exactly the same-km case.

**I:** Any other edge case?

**C:** The largest location: to can be 1000. diff has size 1000, so indexes go 0 to 999, and diff[1000] is an IndexError. It must be size 1001.

```python
def carPooling(trips, capacity):
    diff = [0] * 1001                 # locations 0..1000
    for num, start, end in trips:
        diff[start] += num            # get on at start
        diff[end] -= num              # get off at end: [start, end) half-open

    cur = 0                           # people in the car right now
    for change in diff:
        cur += change
        if cur > capacity:
            return False
    return True
```

**C:** One more: a single trip with more passengers than capacity, [[6,0,1]], capacity 5. km 0 → 6 > 5 → false. Correct.

**C:** Final complexity: O(n + R) time, one pass over the trips and one pass over 1001 locations. O(R) extra space for diff.

**Notes:**

- The candidate found both bugs by tracing and by testing the boundary value (to = 1000). That earns a 4 on Testing.
- The interviewer's test [[2,1,5],[3,5,7]] is the one that separates [from, to) from [from, to]. Use it if the candidate doesn't catch the off-by-one alone.

**Common mistakes:**

- diff[end + 1] instead of diff[end] (treats the trip as [from, to]).
- Array size 1000 instead of 1001.
- Checking capacity only after the loop, instead of at every km.
- In the heap version: forgetting to sort by from, or popping with < instead of ≤ (same-km drop-off).
- In the events version: sorting so that pick-up comes before drop-off at the same km.

## -----**Follow-up (40–45 min)**

**I:** What if the locations could go up to 10^9?

**C:** An array of size 10^9 is too big. Instead I make 2n events, (from, +num) and (to, −num), sort them, and sweep with a running sum. At the same km the drop-off must come first; sorting tuples does that for free, because −num < +num. O(n log n) time, O(n) space.

**I:** What if I asked for the minimum capacity that makes all trips possible?

**C:** Same sweep without the early return; the answer is the maximum value cur ever reaches.

**I:** What if trips arrive one by one, sorted by pick-up location, and you must answer as you go?

**C:** Then the heap version fits: keep a min-heap of (to, num) for people in the car; before each pick-up, pop everyone with to ≤ from. Each trip is pushed and popped once, so O(log n) per trip.

**I:** How does this relate to Meeting Rooms II?

**C:** Meeting Rooms II asks for the max number of overlapping intervals. That's this problem with every num = 1 — the answer is the peak of the same running sum.

**I:** Good. We're at time. Thanks!

## -----**Scoring example**

| Dimension | Score | Observation |
| :-: | :-: | :-: |
| Clarification | 4 | 6 min: asked about drop-off and pick-up at the same km and turned it into a half-open range; asked for the location range |
| Communication | 4 | 14 min: brute → heap → difference array, explained why two updates replace the whole range |
| Correctness | 3 | 36 min: first version used end + 1 and size 1000; fixed both |
| Complexity | 4 | 15 min: brute O(n·R), heap O(n log n), optimal O(n + R) time, O(R) space |
| Code quality | 4 | 25 min: short, clear names, comments on the half-open range |
| Testing | 4 | 37 min: found both bugs by tracing and by testing to = 1000 |
| Time | 4 | 28 min: code done; reached four follow-ups |
