import json
import os

CONFIG_FILE = os.path.join(os.path.dirname(__file__), "..", "resources", "config.json")

def load_config():
    default = {
        "font_family": "Noto Sans Symbols 2",
        "font_size": 14,
        "window_width": 900,
        "window_height": 700,
        "default_garble_percentage": 80,
        "default_repeat_times": 10
    }
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            default.update(cfg)
        except Exception as e:
            print(f"加载配置失败: {e}")
    return default

def save_config(cfg: dict):
    try:
        os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"保存配置失败: {e}")