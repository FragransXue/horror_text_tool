import tkinter as tk
import random

# =========================================================
#                 文字偏移核心算法（Shift Text）
# =========================================================

# Unicode 偏移组合符号（不会形成方框）
UP = ["̍", "̎", "̑", "̓", "̔", "̋", "̽"]
DOWN = ["̖", "̗", "̘", "̙", "̜", "̝", "̞", "̟"]
LEFT = ["̘", "̙"]      # 可用的不多，但能产生方向错觉
RIGHT = ["̤", "̥", "̦"]

def shift_text(text, strength=3,
               enable_up=True, enable_down=True,
               enable_left=True, enable_right=True):

    result = []

    # 可用方向池
    dirs = []
    if enable_up: dirs.append(UP)
    if enable_down: dirs.append(DOWN)
    if enable_left: dirs.append(LEFT)
    if enable_right: dirs.append(RIGHT)

    # 若全都关了，直接返回原文本
    if not dirs:
        return text

    for ch in text:
        if ch.isspace():  # 空白不处理
            result.append(ch)
            continue

        applied = []
        for _ in range(strength):
            applied.append(random.choice(random.choice(dirs)))

        result.append(ch + "".join(applied))

    return "".join(result)


# =========================================================
#             Tk UI 控件面板（用于 main.py 调用）
# =========================================================

def create_shift_controls(root, text_widget, result_var, get_range_func):
    """
    root: 主窗口
    text_widget: 文本框
    result_var: 状态栏变量
    get_range_func: main.py 的 get_target_text_range()
    """

    # 清理旧控件
    if hasattr(root, "shift_controls"):
        for w in root.shift_controls:
            w.destroy()
    root.shift_controls = []

    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.shift_controls.append(frame)

    # ---------------- 强度控制（滑动条） ----------------
    tk.Label(frame, text="偏移强度（1~10）").grid(row=0, column=0, padx=5)
    strength_var = tk.IntVar(value=3)

    tk.Scale(frame, from_=1, to=10, orient=tk.HORIZONTAL,
             variable=strength_var, length=180)\
        .grid(row=0, column=1, padx=5)

    # ---------------- 方向勾选 ----------------
    options_frame = tk.Frame(frame)
    options_frame.grid(row=0, column=2, padx=10)

    up_var = tk.BooleanVar(value=True)
    down_var = tk.BooleanVar(value=True)
    left_var = tk.BooleanVar(value=True)
    right_var = tk.BooleanVar(value=True)

    tk.Checkbutton(options_frame, text="上偏移", variable=up_var).pack(anchor="w")
    tk.Checkbutton(options_frame, text="下偏移", variable=down_var).pack(anchor="w")
    tk.Checkbutton(options_frame, text="左偏移", variable=left_var).pack(anchor="w")
    tk.Checkbutton(options_frame, text="右偏移", variable=right_var).pack(anchor="w")

    # ---------------- 应用按钮 ----------------
    def apply_shift():
        start, end = get_range_func()

        original = text_widget.get(start, end)

        newtext = shift_text(
            original,
            strength=strength_var.get(),
            enable_up=up_var.get(),
            enable_down=down_var.get(),
            enable_left=left_var.get(),
            enable_right=right_var.get()
        )

        text_widget.delete(start, end)
        text_widget.insert(start, newtext)

        result_var.set("✨ 已应用文字偏移（Shift Text）")

        # 收起控件
        for w in root.shift_controls:
            w.destroy()
        root.shift_controls = []

    tk.Button(frame, text="应用", command=apply_shift)\
        .grid(row=0, column=3, padx=10)

    root.shift_controls.append(frame)