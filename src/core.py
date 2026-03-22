#D{0-1}背包问题**核心算法**模块

#实现数据加载、排序、动态规划求解功能


import time
from typing import List, Dict, Tuple


def load_d01kp_data(file_path: str) -> List[Dict]:

    #加载D{0-1}KP数据文件
    #每行格式: w1 v1 w2 v2 w3 v3

    data = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = list(map(int, line.split()))
            if len(parts) != 6:
                raise ValueError(f"无效数据行: {line}")
            w1, v1, w2, v2, w3, v3 = parts
            ratio = v3 / w3 if w3 != 0 else 0.0
            data.append({
                "w1": w1, "v1": v1,
                "w2": w2, "v2": v2,
                "w3": w3, "v3": v3,
                "ratio": ratio
            })
    return data


def sort_by_third_item_ratio(data: List[Dict]) -> List[Dict]:
    #按项集第三项的价值:重量比非递增排序
    return sorted(data, key=lambda x: x["ratio"], reverse=True)


def dynamic_programming_solve(
    data: List[Dict],
    capacity: int
) -> Tuple[int, List[Tuple[int, int]], float, int]:

    #动态规划求解D{0-1}背包问题
    #返回: (最大价值, 选中项集与物品列表, 求解时间, 总重量)

    start_time = time.time()
    n = len(data)
    if n == 0:
        return 0, [], 0.0, 0

    # 初始化DP表与路径记录
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    path = [[0] * (capacity + 1) for _ in range(n + 1)]  # 0:不选 1/2/3:选第几个物品

    for i in range(1, n + 1):
        item = data[i - 1]
        w1, v1 = item["w1"], item["v1"]
        w2, v2 = item["w2"], item["v2"]
        w3, v3 = item["w3"], item["v3"]

        for w in range(1, capacity + 1):
            dp[i][w] = dp[i - 1][w]
            path[i][w] = 0

            # 尝试选第一个物品
            if w1 <= w and dp[i - 1][w - w1] + v1 > dp[i][w]:
                dp[i][w] = dp[i - 1][w - w1] + v1
                path[i][w] = 1
            # 尝试选第二个物品
            if w2 <= w and dp[i - 1][w - w2] + v2 > dp[i][w]:
                dp[i][w] = dp[i - 1][w - w2] + v2
                path[i][w] = 2
            # 尝试选第三个物品
            if w3 <= w and dp[i - 1][w - w3] + v3 > dp[i][w]:
                dp[i][w] = dp[i - 1][w - w3] + v3
                path[i][w] = 3

    # 回溯获取最优解
    max_value = dp[n][capacity]
    selected = []
    w = capacity
    total_weight = 0
    for i in range(n, 0, -1):
        choice = path[i][w]
        if choice != 0:
            selected.append((i, choice))
            if choice == 1:
                w -= data[i - 1]["w1"]
                total_weight += data[i - 1]["w1"]
            elif choice == 2:
                w -= data[i - 1]["w2"]
                total_weight += data[i - 1]["w2"]
            elif choice == 3:
                w -= data[i - 1]["w3"]
                total_weight += data[i - 1]["w3"]
    selected.reverse()

    solve_time = time.time() - start_time
    return max_value, selected, solve_time, total_weight