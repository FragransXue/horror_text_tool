import os
import time


def save_output(content, folder="saved_results"):
    """
    保存文本内容到指定文件夹，使用时间戳自动命名。
    返回最终保存的完整文件路径。
    """

    if not content.strip():
        return None  # 空内容不保存

    # 生成文件夹
    if not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)

    # 使用时间戳命名：20240219_153045.txt
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}.txt"

    save_path = os.path.join(folder, filename)

    # 写入文件
    with open(save_path, "w", encoding="utf-8") as f:
        f.write(content)

    return save_path