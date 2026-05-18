import tkinter as tk
import random

# ===================== ZALGO 组合符号 =====================
ZALGO_UP = [chr(i) for i in range(0x0300, 0x036F)]
ZALGO_DOWN = [chr(i) for i in range(0x1DC0, 0x1DFF)]
ZALGO_MID = [chr(i) for i in range(0x0483, 0x0489)]

# ===================== 混乱符号函数 =====================
def add_chaos_symbols(text, intensity=5):
    """
    在原文本基础上添加混乱符号，而不是替换
    intensity: 控制符号数量和密度
    """
    symbols = "!@#$%^&*~+=?/<>"
    result = ""
    for char in text:
        result += char
        if char.strip():
            for _ in range(random.randint(0, intensity)):
                result += random.choice(symbols)
    return result

# ===================== Zalgo 函数 =====================
def add_zalgo_text(text, intensity=5):
    """
    在原文本上添加 Zalgo 组合符号
    """
    result = ""
    for char in text:
        result += char
        if char.strip():
            for _ in range(random.randint(0, intensity)):
                result += random.choice(ZALGO_UP + ZALGO_DOWN + ZALGO_MID)
    return result

# ===================== 创建混乱符号控件 =====================
def create_chaos_controls(root, text_widget, result_var):
    """
    在主窗口生成滑动条 + Zalgo开关 + 应用按钮
    滑动条控制混乱符号或 Zalgo 强度
    """
    # 清理旧控件
    if hasattr(root, 'chaos_controls'):
        for widget in root.chaos_controls:
            widget.destroy()
    root.chaos_controls = []

    # 面板容器
    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.chaos_controls.append(frame)

    # --------- 滑动条 ---------
    tk.Label(frame, text="混乱程度 / Zalgo 强度").pack(side=tk.LEFT, padx=5)
    intensity_var = tk.IntVar(value=5)
    scale = tk.Scale(frame, from_=1, to=20, orient=tk.HORIZONTAL, variable=intensity_var, length=200)
    scale.pack(side=tk.LEFT, padx=5)
    root.chaos_controls.append(scale)

    # --------- Zalgo 开关 ---------
    zalgo_var = tk.BooleanVar()
    zalgo_check = tk.Checkbutton(frame, text="启用 Zalgo 效果", variable=zalgo_var)
    zalgo_check.pack(side=tk.LEFT, padx=10)
    root.chaos_controls.append(zalgo_check)

    # --------- 应用按钮 ---------
    def apply_chaos():
        # 获取选中范围或全文
        try:
            start = text_widget.index(tk.SEL_FIRST)
            end = text_widget.index(tk.SEL_LAST)
        except tk.TclError:
            start = "1.0"
            end = "end-1c"

        text = text_widget.get(start, end)

        # 根据选择生成新文本
        if zalgo_var.get():
            new_text = add_zalgo_text(text, intensity=intensity_var.get())
        else:
            new_text = add_chaos_symbols(text, intensity=intensity_var.get())

        # 替换文本（原文本基础上添加符号）
        text_widget.delete(start, end)
        text_widget.insert(start, new_text)

        # 状态提示
        result_var.set(f"✅ {'Zalgo' if zalgo_var.get() else '混乱符号'}已应用 (强度 {intensity_var.get()})")

        # 销毁控件
        for widget in root.chaos_controls:
            widget.destroy()
        root.chaos_controls = []

    apply_btn = tk.Button(frame, text="应用", command=apply_chaos)
    apply_btn.pack(side=tk.LEFT, padx=10)
    root.chaos_controls.append(apply_btn)