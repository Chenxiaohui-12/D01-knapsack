#工具模块: 实现文件读写，数据可视化、结果保存与导出功能

import matplotlib.pyplot as plt
import pandas as pd
from typing import List, Dict, Tuple


def plot_scatter(data: List[Dict]) -> None:
    #绘制重量-价值散点图
    weights = []
    values = []
    for i, item_set in enumerate(data):
        weights.extend([item_set["w1"], item_set["w2"], item_set["w3"]])
        values.extend([item_set["v1"], item_set["v2"], item_set["v3"]])

    plt.figure(figsize=(8, 6))
    plt.scatter(weights, values, c=range(len(weights)), cmap="viridis", alpha=0.7)
    plt.xlabel("重量")
    plt.ylabel("价值")
    plt.title("D{0-1}KP数据散点图")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.show()


def save_result_to_txt(
    file_path: str,
    capacity: int,
    item_count: int,
    max_value: int,
    solve_time: float,
    selected: List[Tuple[int, int]],
    data: List[Dict],
    total_weight: int
) -> None:
    #保存结果到TXT文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write("=== D{0-1}背包问题求解结果 ===\n")
        f.write(f"背包容量: {capacity}\n")
        f.write(f"项集总数: {item_count}\n")
        f.write(f"最大价值: {max_value}\n")
        f.write(f"求解时间: {solve_time:.4f}秒\n")
        f.write("\n选中项集与物品:\n")
        for item_set_idx, choice in selected:
            item = data[item_set_idx - 1]
            if choice == 1:
                w, v, name = item["w1"], item["v1"], "物品1"
            elif choice == 2:
                w, v, name = item["w2"], item["v2"], "物品2"
            else:
                w, v, name = item["w3"], item["v3"], "物品3"
            f.write(f"项集{item_set_idx}: {name}, 重量={w}, 价值={v}\n")
        f.write(f"\n总重量: {total_weight} (≤{capacity})")


def export_result_to_excel(
    file_path: str,
    capacity: int,
    item_count: int,
    max_value: int,
    solve_time: float,
    selected: List[Tuple[int, int]],
    data: List[Dict],
    total_weight: int
) -> None:
    #导出结果到Excel文件
    result_data = [
        ["D{0-1}背包问题求解结果", "", "", ""],
        ["背包容量", capacity, "", ""],
        ["项集总数", item_count, "", ""],
        ["最大价值", max_value, "", ""],
        ["求解时间(秒)", round(solve_time, 4), "", ""],
        ["", "", "", ""],
        ["选中项集", "选择物品", "重量", "价值"]
    ]
    for item_set_idx, choice in selected:
        item = data[item_set_idx - 1]
        if choice == 1:
            w, v, name = item["w1"], item["v1"], "物品1"
        elif choice == 2:
            w, v, name = item["w2"], item["v2"], "物品2"
        else:
            w, v, name = item["w3"], item["v3"], "物品3"
        result_data.append([item_set_idx, name, w, v])
    result_data.append(["总重量", "", total_weight, ""])

    df = pd.DataFrame(result_data)
    df.to_excel(file_path, index=False, header=False)