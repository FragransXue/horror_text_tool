import tkinter as tk

# -----------------------------------
# 错误编码转换核心函数
# -----------------------------------
def encode_corrupt(text: str, encode_from: str, decode_to: str) -> str:
    try:
        return text.encode(encode_from, errors="replace").decode(decode_to, errors="replace")
    except:
        return text  # 出错时保留原文


# -----------------------------------
# GUI 控制面板：选择编码方式
# -----------------------------------
def create_encoding_controls(root, text_widget, result_var):
    """
    下拉选择【错误编码模式】，应用后生成乱码
    """

    # 清理旧控件
    if hasattr(root, "encoding_controls"):
        for w in root.encoding_controls:
            w.destroy()
    root.encoding_controls = []

    frame = tk.Frame(root)
    frame.pack(pady=5)
    root.encoding_controls.append(frame)

    tk.Label(frame, text="文字误读方式").pack(side=tk.LEFT, padx=5)

    # 可选的错误编码组合
    encoding_modes = [
        ("UTF-8 → GBK 误读", "utf-8", "gbk"),
        ("GBK → UTF-8 误读", "gbk", "utf-8"),
        ("UTF-8 → Latin-1 误读", "utf-8", "iso-8859-1"),
        ("GBK → Latin-1 误读", "gbk", "iso-8859-1"),
    ]

    mode_var = tk.StringVar(value=encoding_modes[0][0])

    dropdown = tk.OptionMenu(frame, mode_var, *[m[0] for m in encoding_modes])
    dropdown.pack(side=tk.LEFT, padx=5)
    root.encoding_controls.append(dropdown)

    # 按钮：应用错误编码
    def apply_encoding():
        mode_name = mode_var.get()
        encode_from, decode_to = None, None
        for name, e_from, d_to in encoding_modes:
            if name == mode_name:
                encode_from, decode_to = e_from, d_to
                break

        try:
            start = text_widget.index(tk.SEL_FIRST)
            end = text_widget.index(tk.SEL_LAST)
        except tk.TclError:
            start = "1.0"
            end = "end-1c"

        raw = text_widget.get(start, end)
        new = encode_corrupt(raw, encode_from, decode_to)

        text_widget.delete(start, end)
        text_widget.insert(start, new)

        result_var.set(f"🔤 错误编码已应用（{mode_name}）")

        for w in root.encoding_controls:
            w.destroy()
        root.encoding_controls = []

    btn = tk.Button(frame, text="应用", command=apply_encoding)
    btn.pack(side=tk.LEFT, padx=10)
    root.encoding_controls.append(btn)