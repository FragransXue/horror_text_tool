import tkinter as tk
import random

# -----------------------------------
# 轻度打乱字序（颠倒文字）
# -----------------------------------
def scramble_text(text: str, strength: float = 0.3) -> str:
    """
    轻度打乱字序（保留首尾）
    strength: 0.0 ~ 1.0
    """
    text = text.strip()
    if len(text) <= 3 or strength <= 0:
        return text

    chars = list(text)
    middle = chars[1:-1]
    m = len(middle)

    k = max(1, int(m * strength))  # 根据强度抽取若干字符
    idx = random.sample(range(m), k)
    vals = [middle[i] for i in idx]
    random.shuffle(vals)

    for i, v in zip(idx, vals):
        middle[i] = v

    return chars[0] + ''.join(middle) + chars[-1]


# -----------------------------------
# 创建滑动条控件：调节乱序强度
# -----------------------------------
def create_scramble_controls(root, text_widget, result_var):
    """
    在 GUI 中创建一个滑条用于调节乱序程度
    strength 0.0~1.0
    """

    # 清理旧控件
    if hasattr(root, "scramble_controls"):
        for w in root.scramble_controls:
            w.destroy()
    root.scramble_controls = []

    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.scramble_controls.append(frame)

    tk.Label(frame, text="乱序强度").pack(side=tk.LEFT, padx=5)

    strength_var = tk.DoubleVar(value=0.3)  # 默认 0.3
    scale = tk.Scale(
        frame, from_=0.0, to=1.0,
        resolution=0.01,
        orient=tk.HORIZONTAL,
        variable=strength_var,
        length=200
    )
    scale.pack(side=tk.LEFT, padx=5)
    root.scramble_controls.append(scale)

    # 按钮：应用乱序
    def apply_scramble():
        try:
            start = text_widget.index(tk.SEL_FIRST)
            end = text_widget.index(tk.SEL_LAST)
        except tk.TclError:
            start = "1.0"
            end = "end-1c"

        raw = text_widget.get(start, end)
        new = scramble_text(raw, strength_var.get())

        text_widget.delete(start, end)
        text_widget.insert(start, new)

        result_var.set(f"✨ 乱序已应用（强度 {strength_var.get():.2f}）")

        for w in root.scramble_controls:
            w.destroy()
        root.scramble_controls = []

    btn = tk.Button(frame, text="应用", command=apply_scramble)
    btn.pack(side=tk.LEFT, padx=10)
    root.scramble_controls.append(btn)