import argparse
from collections import defaultdict, deque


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

AIDS = list(assignments.keys())



def topo_sort():
    indeg = defaultdict(int)
    graph = defaultdict(list)

    for a in assignments:
        for d in assignments[a]["deps"]:
            graph[d].append(a)
            indeg[a] += 1

    q = deque([a for a in assignments if indeg[a] == 0])
    order = []

    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    return order



def can_finish(N, K, max_days, share_delay=False):
    order = topo_sort()

    finish_day = {}
    daily_usage = defaultdict(lambda: [0] * N)

    for a in order:
        earliest = 1
        for d in assignments[a]["deps"]:
            if share_delay:
                earliest = max(earliest, finish_day[d] + 1)
            else:
                earliest = max(earliest, finish_day[d])

        assigned = False
        for day in range(earliest, max_days + 1):
            for s in range(N):
                if daily_usage[day][s] + assignments[a]["cost"] <= K:
                    daily_usage[day][s] += assignments[a]["cost"]
                    finish_day[a] = day
                    assigned = True
                    break
            if assigned:
                break

        if not assigned:
            return False

    return True



def earliest_completion_time(N, K, share_delay=False):
    day = 1
    while True:
        if can_finish(N, K, day, share_delay):
            return day
        day += 1



def minimum_prompts(N, days, share_delay=False):
    K = 1
    while True:
        if can_finish(N, K, days, share_delay):
            return K
        K += 1



if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--students", type=int, required=True)
    parser.add_argument("--days", type=int, default=None)
    parser.add_argument("--prompts", type=int, default=None)
    parser.add_argument("--share_delay", action="store_true")

    args = parser.parse_args()

    N = args.students

    if args.prompts is not None:
        K = args.prompts
        print(
            "Earliest completion time:",
            earliest_completion_time(N, K, args.share_delay),
            "days",
        )

    if args.days is not None:
        D = args.days
        print(
            "Minimum prompts per student per day:",
            minimum_prompts(N, D, args.share_delay),
        )
