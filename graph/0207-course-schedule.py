"""
#207 Course Schedule · Medium · Graph · Technique: topological sort (Kahn's BFS: keep taking courses with in-degree 0)
Problem: https://leetcode.com/problems/course-schedule/
Editorial: https://leetcode.com/problems/course-schedule/editorial/

There are numCourses courses labeled 0 to numCourses - 1. prerequisites[i] = [a, b] means you must
take course b before course a. Return true if you can finish all courses, otherwise false.
  （白話：選課。[a, b] = 要先修 b 才能修 a。問所有課修得完嗎？
    修不完的唯一原因是「繞成一圈」：A 要先修 B、B 又要先修 A → 兩門都永遠修不了。）
Example 1: numCourses = 2, prerequisites = [[1,0]]       → true   (take 0, then 1)
Example 2: numCourses = 2, prerequisites = [[1,0],[0,1]] → false  (0 needs 1, 1 needs 0 → cycle)
Constraints: 1 <= numCourses <= 2000; 0 <= prerequisites.length <= 5000; all pairs are unique

Source: reference solutions written by Claude (not a practice attempt yet)

Graph view: each course is a node; [a, b] is an arrow b → a ("b unlocks a").
  Can finish everything  ⇔  the arrows never form a cycle.
  In-degree of a course = how many prerequisites it still needs (arrows pointing INTO it).

Approach 1 — Brute force: repeatedly pick any course whose prerequisites are all taken
  Each round, scan every course; if all of its prerequisites are already taken, take it.
  Stop when a whole round takes nothing. Finished all → true.
  Complexity: O(V * (V + E)) time — up to V rounds, each scanning all courses and prerequisites;
              O(V + E) space. (V = numCourses, E = len(prerequisites))

Approach 2 — Best: topological sort (Kahn's algorithm, BFS)
  Same idea, but don't rescan everything: keep a queue of courses that are ready RIGHT NOW (in-degree 0).
  1. Build an adjacency list graph[b] = [courses that b unlocks], and indegree[a] = number of prereqs.
  2. Queue every course with in-degree 0 (no prerequisites).
  3. Pop a course → take it (taken += 1) → for each course it unlocks, indegree -= 1;
     if it drops to 0, all its prerequisites are done → push it.
  4. Courses on a cycle never reach in-degree 0, so they're never taken. Answer: taken == numCourses.
  Complexity: O(V + E) time — each course is popped once, each arrow is followed once; O(V + E) space

No try · 2026-12-21 · Roma asked for the answer before attempting (Hint S)
"""
from collections import deque
from typing import List


# ---------- Approach 1: Brute force — repeat rounds of "take whatever is ready" ----------
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        need = [[] for _ in range(numCourses)]  # need[a] = 修 a 之前要先修的課
        for a, b in prerequisites:
            need[a].append(b)

        taken = [False] * numCourses
        count = 0
        progress = True
        while progress:  # 上一輪有修到新的課 → 再掃一輪
            progress = False
            for course in range(numCourses):
                if not taken[course] and all(taken[pre] for pre in need[course]):  # 還沒修、而且先修課全部修完了
                    taken[course] = True
                    count += 1
                    progress = True
        return count == numCourses  # 有課一直修不了 = 卡在循環裡


# ---------- Approach 2: Best — topological sort (Kahn's BFS) ----------
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]  # adjacency list：graph[b] = 修完 b 之後「解鎖」的課
        indegree = [0] * numCourses  # indegree[a] = a 還有幾門先修課沒修
        for a, b in prerequisites:  # [a, b] = 先修 b 才能修 a → 箭頭 b → a
            graph[b].append(a)
            indegree[a] += 1

        queue = deque(i for i in range(numCourses) if indegree[i] == 0)  # 不用先修任何課的，現在就能修 → 全部放進 queue
        taken = 0
        while queue:
            course = queue.popleft()  # 修這門課
            taken += 1
            for nxt in graph[course]:  # 它解鎖的每一門課
                indegree[nxt] -= 1  # 少了一門先修課要等
                if indegree[nxt] == 0:  # 先修課全部修完了 → 可以修了
                    queue.append(nxt)

        return taken == numCourses  # 循環裡的課 indegree 永遠不會變 0 → 永遠修不到 → taken 不夠


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, Kahn's algorithm）。

# ── 1. Clarify ──
# Restate: "Each pair [a, b] means b must be taken before a. I return whether there's an order
#  that finishes all courses."
# Ask:
#   "Can a course have several prerequisites?"   → Yes.
#   "Can there be courses with no prerequisites at all?" → Yes, and courses not in any pair.
#   "Any duplicate pairs or self-loops like [1,1]?" → Pairs are unique; a self-loop would be a cycle → false.
#   "Do you want the order, or just true/false?" → Just true/false. (Returning the order is #210.)

# ── 2. Approach ──
# "I'll model courses as nodes and each pair as an arrow from b to a. I can finish everything
#  exactly when there's no cycle."
# "Brute force: repeatedly scan all courses and take any whose prerequisites are done, until a
#  round takes nothing. That's O of V times (V plus E)."
# "Better: topological sort with Kahn's algorithm. I count each course's in-degree — how many
#  prerequisites it still needs — and start a queue with every course at zero. When I take a
#  course, I decrement the in-degree of the courses it unlocks, and push any that hit zero. Courses
#  in a cycle never reach zero, so if I take fewer than numCourses, there's a cycle.
#  O of V plus E. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# graph = [[] for _ in range(numCourses)]
#     literal: "graph equals an empty list for each course"
#     natural: "Adjacency list: for each course, the courses it unlocks."
# indegree = [0] * numCourses
#     literal: "indegree equals zero times numCourses"
#     natural: "How many prerequisites each course still needs."
# for a, b in prerequisites: graph[b].append(a); indegree[a] += 1
#     literal: "for a, b in prerequisites: graph at b dot append a; indegree at a plus-equals one"
#     natural: "b unlocks a, and a needs one more prerequisite."
# queue = deque(i for i in range(numCourses) if indegree[i] == 0)
#     literal: "queue equals a deque of every i whose indegree is zero"
#     natural: "Start with every course I can take right away."
# taken = 0
#     natural: "Number of courses I've managed to take."
# while queue: course = queue.popleft(); taken += 1
#     literal: "while queue: course equals queue dot pop-left; taken plus-equals one"
#     natural: "Take the next ready course."
# for nxt in graph[course]: indegree[nxt] -= 1
#     literal: "for nxt in graph at course: indegree at nxt minus-equals one"
#     natural: "Every course it unlocks needs one fewer prerequisite."
# if indegree[nxt] == 0: queue.append(nxt)
#     literal: "if indegree at nxt equals zero, queue dot append nxt"
#     natural: "If that was its last prerequisite, it's ready now."
# return taken == numCourses
#     natural: "If I took every course, there's no cycle."

# ── 4. Test ──
# numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
#   arrows: 0→1, 0→2, 1→3, 2→3        indegree = [0, 1, 1, 2]
#   queue = [0]
#   take 0 (taken 1): indegree[1]=0 → push 1; indegree[2]=0 → push 2     queue [1, 2]
#   take 1 (taken 2): indegree[3]=1                                       queue [2]
#   take 2 (taken 3): indegree[3]=0 → push 3                              queue [3]
#   take 3 (taken 4)                                                      queue []
#   taken 4 == 4 → true ✓
# Example 2: [[1,0],[0,1]] → indegree = [1, 1] → queue starts empty → taken 0 → false ✓
# Edge — no prerequisites: every indegree is 0 → take all → true ✓
# Edge — cycle in one part only: [[1,0],[2,1],[1,2]] with 3 courses → take 0, then 1 still needs 2
#        and 2 needs 1 → taken 1 < 3 → false ✓

# ── 5. Complexity ──
# "Building the graph is O of E. Each course is pushed and popped once, and each arrow is followed
#  once when its source is taken — O of V plus E time. The graph and in-degree arrays are O of V plus E space."

# ── 6. Follow-up ──
# Q: "Return a valid order of courses?" (#210 Course Schedule II)
#    "Append each course to a list when I pop it; if the list has all courses, return it, else empty."
# Q: "Can you do it with DFS?"
#    "Yes: three states per node — unvisited, visiting, done. If DFS reaches a node that's still
#     'visiting', I've found a cycle. Same O of V plus E, but recursion depth can reach 2000."
# Q: "Why does a cycle stop Kahn's algorithm?"
#    "Every course in a cycle waits for another course in the same cycle, so none of them ever
#     reaches in-degree zero, and none gets pushed."
# Q: "What if there are many independent groups of courses?"
#    "Kahn's handles it naturally — all in-degree-zero courses from every group start in the queue."
