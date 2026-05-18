import tkinter as tk
import random
from modules.variants import variants_map  # 你的异体字总表

# ------------------- 母语失真核心函数 -------------------
def distort_text(text, intensity=50):
    """
    文字失真：按概率替换为异体字、形近字、偏旁变化
    :param text: 原文本
    :param intensity: 替换概率 0~100
    """
    result = []
    for ch in text:
        if ch in variants_map and random.randint(0, 100) < intensity:
            result.append(random.choice(variants_map[ch]))
        else:
            result.append(ch)
    return "".join(result)


# ------------------- 创建控件面板 -------------------
def create_distort_controls(root, text_widget, result_var):

    # 清理旧控件（统一逻辑）
    if hasattr(root, "distort_controls"):
        for w in root.distort_controls:
            w.destroy()
    root.distort_controls = []

    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.distort_controls.append(frame)

    # --------- 滑动条（强度控制） ---------
    tk.Label(frame, text="文字失真强度 (%)").pack(side=tk.LEFT, padx=5)
    intensity_var = tk.IntVar(value=50)
    scale = tk.Scale(frame, from_=0, to=100, orient=tk.HORIZONTAL,
                     variable=intensity_var, length=200)
    scale.pack(side=tk.LEFT, padx=5)
    root.distort_controls.append(scale)

    # --------- 应用按钮 ---------
    def apply_distort():
        # 获取选中区或全文
        try:
            start = text_widget.index(tk.SEL_FIRST)
            end = text_widget.index(tk.SEL_LAST)
        except tk.TclError:
            start = "1.0"
            end = "end-1c"

        txt = text_widget.get(start, end)
        new = distort_text(txt, intensity=intensity_var.get())

        text_widget.delete(start, end)
        text_widget.insert(start, new)

        result_var.set(f"✅ 文字失真已应用 ({intensity_var.get()}%)")

        # 清理控件
        for w in root.distort_controls:
            w.destroy()
        root.distort_controls = []

    apply_btn = tk.Button(frame, text="应用", command=apply_distort)
    apply_btn.pack(side=tk.LEFT, padx=10)
    root.distort_controls.append(apply_btn)