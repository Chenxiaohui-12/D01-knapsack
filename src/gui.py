#**图形界面**
#D{0-1}背包问题求解器GUI模块
#基于tkinter实现友好的**用户交互界面**

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
from .core import load_d01kp_data, sort_by_third_item_ratio, dynamic_programming_solve
from .utils import plot_scatter, save_result_to_txt, export_result_to_excel


class D01KnapsackGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("D{0-1}背包问题求解器")
        self.root.geometry("900x600")

        # 全局状态
        self.data = None
        self.sorted_data = None
        self.optimal_value = 0
        self.selected_items = []
        self.solve_time = 0.0
        self.capacity = 0
        self.total_weight = 0

        self._create_widgets()

    def _create_widgets(self) -> None:
        #创建界面组件
        # 菜单栏
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="打开数据文件", command=self._load_data)
        file_menu.add_command(label="保存结果到TXT", command=self._save_to_txt)
        file_menu.add_command(label="导出结果到Excel", command=self._save_to_excel)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)
        menubar.add_cascade(label="文件", menu=file_menu)

        plot_menu = tk.Menu(menubar, tearoff=0)
        plot_menu.add_command(label="绘制散点图", command=self._plot_scatter)
        menubar.add_cascade(label="可视化", menu=plot_menu)

        data_menu = tk.Menu(menubar, tearoff=0)
        data_menu.add_command(label="按第三项价值重量比排序", command=self._sort_data)
        menubar.add_cascade(label="数据处理", menu=data_menu)

        self.root.config(menu=menubar)

        # 主布局
        frame_left = tk.Frame(self.root, padx=10, pady=10)
        frame_left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        frame_right = tk.Frame(self.root, padx=10, pady=10)
        frame_right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # 左侧组件
        tk.Label(frame_left, text="数据文件状态", font=("Arial", 12, "bold")).pack(anchor=tk.W)
        self.file_label = tk.Label(frame_left, text="未加载数据", fg="red")
        self.file_label.pack(anchor=tk.W, pady=5)

        tk.Label(frame_left, text="背包容量", font=("Arial", 10)).pack(anchor=tk.W, pady=(10, 0))
        self.capacity_entry = tk.Entry(frame_left)
        self.capacity_entry.pack(anchor=tk.W, pady=5)
        self.capacity_entry.insert(0, "100")

        tk.Button(frame_left, text="加载数据", command=self._load_data, width=15).pack(anchor=tk.W, pady=5)
        tk.Button(frame_left, text="排序数据", command=self._sort_data, width=15).pack(anchor=tk.W, pady=5)
        tk.Button(frame_left, text="绘制散点图", command=self._plot_scatter, width=15).pack(anchor=tk.W, pady=5)
        tk.Button(frame_left, text="求解最优解", command=self._solve, width=15).pack(anchor=tk.W, pady=5)

        # 右侧组件
        tk.Label(frame_right, text="求解结果", font=("Arial", 12, "bold")).pack(anchor=tk.W)
        self.result_text = tk.Text(frame_right, height=25, width=50)
        self.result_text.pack(fill=tk.BOTH, expand=True, pady=5)

        # 状态栏
        self.status_bar = tk.Label(self.root, text="就绪", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def _load_data(self) -> None:
        #加载数据文件
        file_path = filedialog.askopenfilename(
            title="选择D{0-1}KP数据文件",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        if not file_path:
            return
        try:
            self.data = load_d01kp_data(file_path)
            self.file_label.config(text=f"已加载: {os.path.basename(file_path)}, 共{len(self.data)}个项集", fg="green")
            self.status_bar.config(text=f"数据加载完成: {len(self.data)}个项集")
            self.sorted_data = None
        except Exception as e:
            messagebox.showerror("加载失败", f"加载数据时出错: {str(e)}")

    def _sort_data(self) -> None:
        #排序数据
        if not self.data:
            messagebox.showwarning("警告", "请先加载数据!")
            return
        self.sorted_data = sort_by_third_item_ratio(self.data)
        self.status_bar.config(text="数据已按第三项价值重量比排序")
        messagebox.showinfo("排序完成", f"已排序{len(self.sorted_data)}个项集")

    def _plot_scatter(self) -> None:
        #绘制散点图
        if not self.data:
            messagebox.showwarning("警告", "请先加载数据!")
            return
        plot_scatter(self.data)

    def _solve(self) -> None:
        #求解最优解
        if not self.data:
            messagebox.showwarning("警告", "请先加载数据!")
            return
        try:
            self.capacity = int(self.capacity_entry.get())
            if self.capacity <= 0:
                raise ValueError("容量必须为正整数")
        except ValueError as e:
            messagebox.showerror("输入错误", f"背包容量输入错误: {str(e)}")
            return

        self.optimal_value, self.selected_items, self.solve_time, self.total_weight = \
            dynamic_programming_solve(self.data, self.capacity)

        # 显示结果
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, "=== D{0-1}背包问题求解结果 ===\n")
        self.result_text.insert(tk.END, f"背包容量: {self.capacity}\n")
        self.result_text.insert(tk.END, f"项集总数: {len(self.data)}\n")
        self.result_text.insert(tk.END, f"最大价值: {self.optimal_value}\n")
        self.result_text.insert(tk.END, f"求解时间: {self.solve_time:.4f}秒\n")
        self.result_text.insert(tk.END, "\n选中项集与物品:\n")
        for item_set_idx, choice in self.selected_items:
            item = self.data[item_set_idx - 1]
            if choice == 1:
                w, v, name = item["w1"], item["v1"], "物品1"
            elif choice == 2:
                w, v, name = item["w2"], item["v2"], "物品2"
            else:
                w, v, name = item["w3"], item["v3"], "物品3"
            self.result_text.insert(tk.END, f"项集{item_set_idx}: {name}, 重量={w}, 价值={v}\n")
        self.result_text.insert(tk.END, f"\n总重量: {self.total_weight} (≤{self.capacity})")
        self.status_bar.config(text=f"求解完成: 最大价值={self.optimal_value}, 耗时={self.solve_time:.4f}秒")

    def _save_to_txt(self) -> None:
        #保存结果到TXT
        if self.optimal_value == 0 and not self.selected_items:
            messagebox.showwarning("警告", "请先求解问题!")
            return
        file_path = filedialog.asksaveasfilename(
            title="保存结果到TXT",
            defaultextension=".txt",
            filetypes=[("文本文件", "*.txt")]
        )
        if not file_path:
            return
        try:
            save_result_to_txt(
                file_path, self.capacity, len(self.data),
                self.optimal_value, self.solve_time,
                self.selected_items, self.data, self.total_weight
            )
            messagebox.showinfo("保存成功", f"结果已保存到: {os.path.basename(file_path)}")
        except Exception as e:
            messagebox.showerror("保存失败", f"保存时出错: {str(e)}")

    def _save_to_excel(self) -> None:
        #导出结果到Excel
        if self.optimal_value == 0 and not self.selected_items:
            messagebox.showwarning("警告", "请先求解问题!")
            return
        file_path = filedialog.asksaveasfilename(
            title="导出结果到Excel",
            defaultextension=".xlsx",
            filetypes=[("Excel文件", "*.xlsx")]
        )
        if not file_path:
            return
        try:
            export_result_to_excel(
                file_path, self.capacity, len(self.data),
                self.optimal_value, self.solve_time,
                self.selected_items, self.data, self.total_weight
            )
            messagebox.showinfo("导出成功", f"结果已导出到: {os.path.basename(file_path)}")
        except Exception as e:
            messagebox.showerror("导出失败", f"导出时出错: {str(e)}")