from dataclasses import dataclass
from typing import List, Tuple


@dataclass(frozen=True)
class Task:
    task_id: str
    duration: int
    impact: int


def knapsack_select(tasks: List[Task], capacity: int) -> Tuple[List[Task], int, int]:
    """
    0/1 knapsack:
    - weight = Duration
    - value  = Impact

    Returns:
        selected_tasks, total_impact, total_duration
    """
    n = len(tasks)
    if n == 0 or capacity <= 0:
        return [], 0, 0

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    take = [[False] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        task = tasks[i - 1]
        d = int(task.duration)
        v = int(task.impact)

        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]

            if d <= w:
                candidate = dp[i - 1][w - d] + v
                if candidate > dp[i][w]:
                    dp[i][w] = candidate
                    take[i][w] = True

    best_w = max(range(capacity + 1), key=lambda w: (dp[n][w], -w))
    total_impact = dp[n][best_w]

    selected: List[Task] = []
    w = best_w
    for i in range(n, 0, -1):
        if take[i][w]:
            task = tasks[i - 1]
            selected.append(task)
            w -= task.duration

    selected.reverse()
    total_duration = sum(t.duration for t in selected)
    return selected, total_impact, total_duration