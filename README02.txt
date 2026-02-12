

1. What is this program about?

This Python program helps answer **scheduling questions** when:

There are **multiple assignments**
Each assignment has a **cost** (workload)
assignments depend on others.
There are N students
Each student can do at most K prompts per day

Using this information, the program can answer:

1. What is the earliest day all assignments can be finished?
2. What is the minimum number of prompts per student per day needed to finish within a given number of days?

This is done while respecting dependencies and daily workload limits.



2. Input: Assignments

python
assignments = {
    1: {"cost": 2, "deps": []},
    2: {"cost": 4, "deps": [1]},
    3: {"cost": 2, "deps": [4]},
    4: {"cost": 3, "deps": [7, 2]},
    5: {"cost": 5, "deps": [2]},
    6: {"cost": 5, "deps": [5, 1]},
    7: {"cost": 4, "deps": []},
    8: {"cost": 1, "deps": [6, 4]},
}


How to read this

Each key (1, 2, 3, …) is an assignment ID
 `cost` → number of prompts needed for that assignment
`deps` → list of assignments that **must be finished before** this one

Example:

Assignment 2 costs `4` prompts and depends on assignment `1`
Assignment 1 has no dependencies, so it can be done immediately



3. Imports 


import argparse
from collections import defaultdict, deque


What these mean

`argparse` → allows passing inputs from the command line
`defaultdict` → dictionary with automatic default values
`deque` → efficient queue (used for topological sorting)



4. Topological Sort (Dependency Ordering)


def topo_sort():


This function finds a valid order to perform assignments so that dependencies are never violated.

Step-by-step explanation


indeg = defaultdict(int)
graph = defaultdict(list)


`indeg[a]` → how many dependencies assignment `a` still has
`graph[d]` → which assignments depend on `d`


for a in assignments:
    for d in assignments[a]["deps"]:
        graph[d].append(a)
        indeg[a] += 1


Builds the dependency graph
Counts incoming edges (dependencies)


q = deque([a for a in assignments if indeg[a] == 0])


Start with assignments that have **no dependencies**


while q:
    u = q.popleft()
    order.append(u)


Process assignments in valid order


for v in graph[u]:
    indeg[v] -= 1
    if indeg[v] == 0:
        q.append(v)


Reduce dependency count
Add assignment when all dependencies are resolved

Output: a safe execution order of assignments



5. Can All Assignments Finish in Given Days?


def can_finish(N, K, max_days, share_delay=False):


Parameters

 `N` → number of students
 `K` → max prompts per student per day
 `max_days` → deadline
`share_delay` → whether dependent tasks must wait an extra day



Inside the function

python
order = topo_sort()


Get valid assignment order


finish_day = {}
daily_usage = defaultdict(lambda: [0] * N)


`finish_day[a]` → day assignment `a` finishes
`daily_usage[day][student]` → workload used

earliest = 1


Earliest possible day assignment can start


for d in assignments[a]["deps"]:
    earliest = max(earliest, finish_day[d])


Ensure dependencies are completed first


for day in range(earliest, max_days + 1):


Try assigning work day-by-day


for s in range(N):
    if daily_usage[day][s] + assignments[a]["cost"] <= K:


Check if student has capacity


daily_usage[day][s] += assignments[a]["cost"]
finish_day[a] = day


Assign task and record completion day

If no placement is possible → return `False`



6. Earliest Completion Time


def earliest_completion_time(N, K, share_delay=False):


Starts from day `1`
Gradually increases days
Uses `can_finish()` to check feasibility

Stops when all assignments fit



7. Minimum Prompts per Day


def minimum_prompts(N, days, share_delay=False):


Starts with `K = 1`
Increases prompt limit
Finds minimum value allowing completion in given days



8. Command Line Interface (CLI)


if __name__ == "__main__":


This block runs **only when the file is executed directly.

Argument parsing


parser.add_argument("--students", type=int, required=True)


Number of students (mandatory)


parser.add_argument("--days", type=int)
parser.add_argument("--prompts", type=int)


Optional constraints



9. Example Runs

Find earliest completion time


python program.py --students 3 --prompts 5


Output:


Earliest completion time: 2 days




Find minimum prompts per day


python program.py --students 3 --days 2


Output:


Minimum prompts per student per day: X




10. Key Concepts Used

Topological Sorting
Greedy Scheduling
Dependency Graphs
Resource Constraints








