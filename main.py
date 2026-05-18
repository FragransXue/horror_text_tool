import tkinter as tk
import os
import shutil
from tkinter import messagebox
from modules.garble import create_garble_controls
from modules.repeat import create_repeat_controls
from modules.blackbox import create_blackbox_controls
from modules.chaos import create_chaos_controls
from modules.distortion import create_distort_controls
from modules.shift_text import create_shift_controls
from modules.effect_scramble import create_scramble_controls
from modules.encoding import create_encoding_controls

from modules.file_manager import save_output
from modules.config_manager import load_config, save_config

root = tk.Tk()
# -------------------- 历史版本管理 --------------------
history_dir = "history"

if not os.path.exists(history_dir):
    os.mkdir(history_dir)

version_counter = 0  # 全局版本号

root.title("文字恐怖谷工具 v3.0")  # 窗口命名

# -------------------- 占位符 --------------------
placeholder_text = "在这里输入文字或直接点击按钮..."
placeholder_tag = "placeholder"

text_widget = tk.Text(root, width=70, height=15, font=("Noto Sans Symbols 2", 14), undo=True)
text_widget.pack(padx=10, pady=10)

# 插入占位符
text_widget.insert("1.0", placeholder_text)
text_widget.tag_add(placeholder_tag, "1.0", "end")
text_widget.tag_config(placeholder_tag, foreground="gray")

def remove_placeholder(event=None):
    current_text = text_widget.get("1.0", "end-1c")
    if current_text == placeholder_text:
        text_widget.delete("1.0", "end")
        text_widget.tag_delete(placeholder_tag)

text_widget.bind("<FocusIn>", remove_placeholder)
text_widget.bind("<Key>", remove_placeholder)

def save_version():
    global version_counter
    version_counter += 1

    filepath = os.path.join(history_dir, f"version_{version_counter}.txt")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text_widget.get("1.0", "end-1c"))

def undo_version():
    close_all_panels()
    global version_counter

    if version_counter <= 0:
        result_var.set("⚠️ 没有更多可撤销的版本")
        return

    # 最新版本文件删除
    latest = os.path.join(history_dir, f"version_{version_counter+1}.txt")
    if os.path.exists(latest):
        os.remove(latest)

    # 读取上一个版本
    prev = os.path.join(history_dir, f"version_{version_counter}.txt")
    if os.path.exists(prev):
        with open(prev, "r", encoding="utf-8") as f:
            content = f.read()

        # 写回文本框
        text_widget.delete("1.0", "end")
        text_widget.insert("1.0", content)

    version_counter -= 1
    result_var.set("↩️ 已撤销")

def save_result_action():
    close_all_panels()
    content = text_widget.get("1.0", tk.END)

    result_path = save_output(content)

    if result_path:
        messagebox.showinfo("保存成功", f"文件已保存：\n{result_path}")
    else:
        messagebox.showwarning("提示", "没有可保存的内容!")

# -------------------- 获取操作文本范围 --------------------
def get_target_text_range():
    try:
        start = text_widget.index(tk.SEL_FIRST)
        end = text_widget.index(tk.SEL_LAST)
        if text_widget.get(start, end).strip() == "":
            raise tk.TclError
        return start, end
    except tk.TclError:
        return "1.0", "end-1c"  # 未选中文字时，作用于全部文字

# -------------------- 功能按钮 --------------------

# -------------------- 统一关闭所有功能面板 --------------------
def close_all_panels():
    panel_lists = [
        "garble_controls",
        "repeat_controls",
        "blackbox_controls",
        "chaos_controls",
        "distort_controls",
        "shift_controls",
        "scramble_controls",
        "encoding_controls",
    ]

    for panel in panel_lists:
        if hasattr(root, panel):
            for w in getattr(root, panel):
                w.destroy()
            setattr(root, panel, [])

# 安全初始化所有控件列表，避免首次调用 AttributeError
if not hasattr(root, "garble_controls"):
    root.garble_controls = []
if not hasattr(root, "repeat_controls"):
    root.repeat_controls = []
if not hasattr(root, "blackbox_controls"):
    root.blackbox_controls = []
if not hasattr(root, "chaos_controls"):
    root.chaos_controls = []
if not hasattr(root, "distort_controls"):
    root.distort_controls = []
if not hasattr(root, "shift_controls"):
    root.shift_controls = []
if not hasattr(root, "scramble_controls"):
    root.scramble_controls = []
if not hasattr(root, "encoding_controls"):
    root.encoding_controls = []


# -------------------- 通用清理函数 --------------------
def clear_controls(control_list_name):
    """根据 control_list 名称清除旧控件"""
    controls = getattr(root, control_list_name, [])
    for widget in controls:
        widget.destroy()
    setattr(root, control_list_name, [])


# -------------------- 各功能面板入口 --------------------
def show_garble_controls():
    save_version()
    close_all_panels()
    clear_controls("garble_controls")
    create_garble_controls(root, text_widget, result_var)
    save_version()

def show_repeat_controls():
    save_version()
    close_all_panels()
    clear_controls("repeat_controls")
    create_repeat_controls(root, text_widget, result_var)

def show_blackbox_controls():
    save_version()
    close_all_panels()
    clear_controls("blackbox_controls")
    create_blackbox_controls(root, text_widget, result_var)

def show_chaos_controls():
    save_version()
    close_all_panels()
    clear_controls("chaos_controls")
    create_chaos_controls(root, text_widget, result_var)

def show_distort_controls():
    save_version()
    close_all_panels()
    clear_controls("distort_controls")
    create_distort_controls(root, text_widget, result_var)

def show_shift_controls():
    save_version()
    close_all_panels()
    clear_controls("shift_controls")
    create_shift_controls(root, text_widget, result_var, get_target_text_range)

def show_scramble_controls():
    save_version()
    close_all_panels()
    clear_controls("scramble_controls")
    create_scramble_controls(root, text_widget, result_var)

def show_encoding_controls():
    save_version()
    close_all_panels()
    clear_controls("encoding_controls")
    create_encoding_controls(root, text_widget, result_var)

# -------------------- 界面布局 --------------------
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

# ==================== 基础操作区 ====================
sys_btn_frame = tk.Frame(btn_frame)
sys_btn_frame.pack(pady=5)

tk.Button(sys_btn_frame, text="撤销", width=15, height=2, command=undo_version)\
    .pack(side=tk.LEFT, padx=5)
tk.Button(sys_btn_frame, text="保存结果", width=15, height=2, command=save_result_action)\
    .pack(side=tk.LEFT, padx=5)

# ==================== 功能按钮区 ====================
# 第一排
effect_row1 = tk.Frame(btn_frame)
effect_row1.pack(pady=5)

tk.Button(effect_row1, text="乱码", width=15, height=2, command=show_garble_controls)\
    .pack(side=tk.LEFT, padx=5)
tk.Button(effect_row1, text="重复", width=15, height=2, command=show_repeat_controls)\
    .pack(side=tk.LEFT, padx=5)
tk.Button(effect_row1, text="方块替代", width=15, height=2, command=show_blackbox_controls)\
    .pack(side=tk.LEFT, padx=5)
tk.Button(effect_row1, text="混乱符号", width=15, height=2, command=show_chaos_controls)\
    .pack(side=tk.LEFT, padx=5)

# 第二排
effect_row2 = tk.Frame(btn_frame)
effect_row2.pack(pady=5)

tk.Button(effect_row2, text="文字失真", width=15, height=2, command=show_distort_controls)\
    .pack(side=tk.LEFT, padx=5)
tk.Button(effect_row2, text="文字偏移", width=15, height=2, command=show_shift_controls)\
    .pack(side=tk.LEFT, padx=5)
tk.Button(effect_row2, text="字序颠倒", width=15, height=2, command=show_scramble_controls)\
    .pack(side=tk.LEFT, padx=5)
tk.Button(effect_row2, text="错误编码", width=15, height=2, command=show_encoding_controls)\
    .pack(side=tk.LEFT, padx=5)


# -------------------- 状态提示 --------------------
result_var = tk.StringVar()
result_label = tk.Label(root, textvariable=result_var, fg="green", font=("微软雅黑", 12))
result_label.pack(pady=5)

def on_close():
    # 删除历史文件夹
    if os.path.exists(history_dir):
        shutil.rmtree(history_dir)

    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)

root.mainloop()