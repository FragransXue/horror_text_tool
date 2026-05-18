from modules.utils import (
    random_chinese, random_ascii, random_digits,
    random_rune, random_braille, random_sigil, random_ancient,
    random_lookalike
)
import random
import tkinter as tk
from tkinter import ttk


def create_garble_controls(root, text_widget, result_var):
    """
    使用下拉菜单（Combobox）选择乱码类型
    """

    # 清理旧控件
    if hasattr(root, 'garble_controls'):
        for widget in root.garble_controls:
            widget.destroy()
    root.garble_controls = []

    # 外框架
    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.garble_controls.append(frame)

    # -------- 滑动条 ----------
    tk.Label(frame, text="应用百分比 (%)").pack(side=tk.LEFT, padx=5)

    intensity_var = tk.IntVar(value=100)
    scale = tk.Scale(
        frame, from_=0, to=100, orient=tk.HORIZONTAL,
        variable=intensity_var, length=180
    )
    scale.pack(side=tk.LEFT, padx=5)
    root.garble_controls.append(scale)

    # -------- 下拉菜单 ----------
    tk.Label(frame, text="乱码类型").pack(side=tk.LEFT, padx=5)

    garble_options = [
        "中文",
        "英文",
        "数字",
        "卢恩",
        "盲文",
        "祭祀符号",
        "古文字",
        "形似字符",
    ]

    type_var = tk.StringVar(value="中文")

    combobox = ttk.Combobox(
        frame,
        textvariable=type_var,
        values=garble_options,
        state="readonly",
        width=10
    )
    combobox.pack(side=tk.LEFT, padx=10)
    root.garble_controls.append(combobox)

    # -------- 应用按钮 ----------
    def apply_garble():
        try:
            start = text_widget.index(tk.SEL_FIRST)
            end = text_widget.index(tk.SEL_LAST)
        except tk.TclError:
            start = "1.0"
            end = "end-1c"

        text = text_widget.get(start, end)
        intensity = intensity_var.get()
        gtype = type_var.get()

        new_text = ""

        # 类型映射
        mapping = {
            "中文": lambda: random_chinese(1),
            "英文": lambda: random_ascii(1),
            "数字": lambda: random_digits(1),
            "卢恩": random_rune,
            "盲文": random_braille,
            "祭祀符号": random_sigil,
            "古文字": random_ancient,
            "形似字符": random_lookalike,
        }

        for c in text:
            if c.strip() and random.randint(0, 100) < intensity:
                new_text += mapping[gtype]()
            else:
                new_text += c

        # 写回文本框
        text_widget.delete(start, end)
        text_widget.insert(start, new_text)

        result_var.set(f"✅ 已应用 ({intensity}% / {gtype})")

        # 清理 UI
        for widget in root.garble_controls:
            widget.destroy()
        root.garble_controls = []

    apply_btn = tk.Button(frame, text="应用", command=apply_garble)
    apply_btn.pack(side=tk.LEFT, padx=10)
    root.garble_controls.append(apply_btn)