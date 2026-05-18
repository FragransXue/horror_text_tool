import tkinter as tk
import random

# ------------------- 方块替代函数 -------------------
def blackbox_text(text, mode="black", intensity=100):
    """
    按比例替换文本为黑方块/空心方块/空格
    :param text: 原文本
    :param mode: "black"=黑方块 ■, "hollow"=空心方块 □, "space"=空格
    :param intensity: 替换比例 0~100
    :return: 替换后的文本
    """
    if not text:
        return ""
    
    new_text = ""
    for c in text:
        if c.strip() and random.randint(0, 100) < intensity:
            if mode == "black":
                new_text += "■"
            elif mode == "hollow":
                new_text += "□"
            elif mode == "space":
                new_text += " "
            else:
                new_text += c
        else:
            new_text += c
    return new_text


# ------------------- 在主窗口创建控件 -------------------
def create_blackbox_controls(root, text_widget, result_var):
    """
    在主窗口下方生成滑动条 + 选项 + 应用按钮
    滑动条控制替换比例，选项选择替换模式
    """
    # 清理旧控件
    if hasattr(root, 'blackbox_controls'):
        for widget in root.blackbox_controls:
            widget.destroy()
    root.blackbox_controls = []

    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.blackbox_controls.append(frame)

    # --------- 滑动条控制替换比例 ---------
    tk.Label(frame, text="替换比例 (%)").pack(side=tk.LEFT, padx=5)
    intensity_var = tk.IntVar(value=100)
    scale = tk.Scale(frame, from_=0, to=100, orient=tk.HORIZONTAL, variable=intensity_var, length=200)
    scale.pack(side=tk.LEFT, padx=5)
    root.blackbox_controls.append(scale)

    # --------- 模式选择 ---------
    mode_var = tk.StringVar(value="black")
    mode_frame = tk.Frame(frame)
    mode_frame.pack(side=tk.LEFT, padx=10)
    root.blackbox_controls.append(mode_frame)

    tk.Radiobutton(mode_frame, text="黑方块 ■", variable=mode_var, value="black").pack(side=tk.LEFT)
    tk.Radiobutton(mode_frame, text="空心方块 □", variable=mode_var, value="hollow").pack(side=tk.LEFT)
    tk.Radiobutton(mode_frame, text="空格", variable=mode_var, value="space").pack(side=tk.LEFT)

    # --------- 应用按钮 ---------
    def apply_blackbox():
        # 获取选中范围或全文
        try:
            start = text_widget.index(tk.SEL_FIRST)
            end = text_widget.index(tk.SEL_LAST)
        except tk.TclError:
            start = "1.0"
            end = "end-1c"

        text = text_widget.get(start, end)
        new_text = blackbox_text(text, mode=mode_var.get(), intensity=intensity_var.get())

        text_widget.delete(start, end)
        text_widget.insert(start, new_text)
        result_var.set(f"✅ 方块替代已应用 ({mode_var.get()}, {intensity_var.get()}%)")
        for widget in root.blackbox_controls:
            widget.destroy()
        root.blackbox_controls = []

    apply_btn = tk.Button(frame, text="应用", command=apply_blackbox)
    apply_btn.pack(side=tk.LEFT, padx=10)
    root.blackbox_controls.append(apply_btn)