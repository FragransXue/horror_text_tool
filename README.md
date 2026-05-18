**文字恐怖谷工具 v3.0** 是一款 Windows 平台下的文字实验桌面工具，专注生成各种“恐怖谷风格”的文字效果。  
它可用于艺术创作、文字实验或恐怖风格文本展示，功能丰富且操作简便。

---

## **📁 项目结构**

```

horror_text_tool/
├─ main.py                    # 主程序入口
├─ horror_text_tool.spec       # PyInstaller 打包配置
├─ build/                     # PyInstaller 打包中间文件
├─ dist/                      # 打包生成的 exe 和保存结果
│   ├─ horror_text_tool.exe
│   └─ saved_results/         # 保存输出文本
├─ modules/                   # 功能模块
│   ├─ blackbox.py
│   ├─ chaos.py
│   ├─ config_manager.py
│   ├─ distortion.py
│   ├─ effect_scramble.py
│   ├─ encoding.py
│   ├─ file_manager.py
│   ├─ garble.py
│   ├─ repeat.py
│   ├─ shift_text.py
│   ├─ utils.py
│   └─ variants.py
├─ resources/                 # 静态资源
│   ├─ config.json             # 默认配置文件（可选）
│   ├─ fonts/                  # 字体文件
│   │    ├─ NotoSansSymbols2-Regular.ttf
│   │    ├─ Noto_Sans_Symbols_2.zip
│   │    └─ OFL.txt
│   ├─ icons/                  # 图标
│   │    └─ app_icon.ico
│   └─ images/                 # 背景等素材
│        └─ background.png
└─ **pycache**/               # Python 编译缓存

````

---

## **💻 功能介绍**

| 功能 | 描述 |
|------|------|
| **乱码** | 随机生成中文、英文或数字乱码，支持调节强度 |
| **重复** | 按整句重复文本，可调重复次数 |
| **方块替代** | 将选中字替换为方块符号 |
| **混乱符号** | 使用特殊符号或 Zalgo 生成怪异效果 |
| **文字失真** | 母语字形替换、偏旁替换等效果 |
| **文字偏移** | 字符上下左右微调，模拟 CRT/旧电视干扰 |
| **字序颠倒** | 将句子中的字符部分或完全颠倒 |
| **错误编码** | 模拟乱码：GBK/UTF-8/ISO8859-1 交叉编码 |
| **撤销** | 支持历史版本回退 |
| **保存结果** | 保存生成文本为 TXT 文件，保存在 `dist/saved_results` |

---

## 软件界面示例

![](resources/images/screenshot.png)

---

## **📦 安装与运行**

### 1. 克隆或下载项目

```bash
git clone <your_repo_url>
cd horror_text_tool
````

### 2. 安装依赖

```bash
python -m pip install --upgrade pip
python -m pip install pillow
```

> Tkinter 通常随 Python 自带，无需单独安装。

### 3. 运行程序

```bash
python main.py
```

或者使用打包后的 exe：

```bash
dist/horror_text_tool.exe
```

---

## **🎨 用户界面**

* 功能按钮分为两行，基础操作（撤销/保存）单独放置
* 点击按钮展开对应功能面板，调整滑动条或参数即可应用
* 历史版本自动记录，关闭程序时自动清理缓存
* 状态栏显示操作提示

---

## **🛠 打包为 exe**

使用 PyInstaller 打包：

```powershell
python -m pip install pyinstaller
python -m PyInstaller --onefile --noconsole --name horror_text_tool --icon resources/icons/app_icon.ico main.py
```

> 打包完成后，exe 位于 `dist/horror_text_tool.exe`，可直接在 Windows 上运行。

如果有资源文件（背景、字体、图标）需要打包，可用 `--add-data` 参数：

```powershell
python -m PyInstaller --onefile --noconsole --name horror_text_tool ^
--add-data "resources/fonts;resources/fonts" ^
--add-data "resources/icons;resources/icons" ^
--add-data "resources/images;resources/images" main.py
```

---

## **⚠️ 注意事项**

* Windows 默认字体对特殊符号支持有限，部分 Zalgo 或字符可能显示方框
* 功能面板打开后可随时关闭，确保不会影响其他功能
* 历史版本存储在 `history/` 文件夹，程序退出后自动清理

---

## **📜 许可证**

MIT License 或自定义许可（请自行添加 LICENSE 文件）

---

## **💡 开发建议**

* 功能模块独立，便于扩展新效果
* 所有静态资源集中在 `resources/` 目录
* 日志和历史版本机制方便调试和用户回退
* 打包成 exe 后无需安装 Python

---

## **📌 联系 / 反馈**

* 邮箱或 GitHub Issues 提交问题
* 欢迎提交新效果或界面优化建议

```

