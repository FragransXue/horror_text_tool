import tkinter as tk

# ------------------- 整句重复函数 -------------------
def repeat_text(text, times=10):
    """
    按整句重复文本，不自动换行
    :param text: 待处理文本
    :param times: 重复次数
    :return: 重复后的文本
    """
    text = text.strip()
    if not text:
        return ""
    return text * times  # 直接整句重复，不加换行


# ------------------- 在主窗口创建滑动条控件 -------------------
def create_repeat_controls(root, text_widget, result_var):
    """
    在主窗口下方生成滑动条 + 应用按钮
    滑动条选择重复次数（1~30次），默认10次
    """
    # 清理旧控件
    if hasattr(root, 'repeat_controls'):
        for widget in root.repeat_controls:
            widget.destroy()
    root.repeat_controls = []

    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.repeat_controls.append(frame)

    tk.Label(frame, text="重复次数").pack(side=tk.LEFT, padx=5)
    times_var = tk.IntVar(value=10)  # 默认10次
    scale = tk.Scale(frame, from_=1, to=30, orient=tk.HORIZONTAL, variable=times_var, length=200)
    scale.pack(side=tk.LEFT, padx=5)
    root.repeat_controls.append(scale)

    def apply_repeat():
        # 获取选中范围或全文
        try:
            start = text_widget.index(tk.SEL_FIRST)
            end = text_widget.index(tk.SEL_LAST)
        except tk.TclError:
            start = "1.0"
            end = "end-1c"

        text = text_widget.get(start, end)
        new_text = repeat_text(text, times=times_var.get())

        text_widget.delete(start, end)
        text_widget.insert(start, new_text)
        result_var.set(f"✅ 重复已应用 ({times_var.get()} 次)")
        for widget in root.repeat_controls:
            widget.destroy()
        root.repeat_controls = []

    apply_btn = tk.Button(frame, text="应用", command=apply_repeat)
    apply_btn.pack(side=tk.LEFT, padx=10)
    root.repeat_controls.append(apply_btn)