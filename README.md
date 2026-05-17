# DeskPanda - 桌面大熊猫五星红旗版

> 桌面飘扬的五星红旗，桌面小鹰 HermesPet 变体

## 🇨🇳 形态

| 形态 | 名称 | 说明 |
|------|------|------|
| 🇇�🇳 | 五星红旗 | 3:2 规范比例，42×28 格子，672×448 像素 |

## 🚀 运行

```bash
python desk_panda.py
```

## 📦 打包

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "DeskPanda" desk_panda.py
```

生成 `dist/DeskPanda.exe`。

## 项目结构

```
DeskMate/
├── desk_panda.py      # 主程序（五星红旗版）
├── hermes_pet_full.py  # 原版四形态（鹦鹉/贪吃蛇/太极/红旗）
├── hermes_pet_full.py.bak  # 原版备份
├── hermes_pet_full.spec
└── README.md
```

## 版本

- **v6.1** (2026-05-17) — DeskPanda 五星红旗版，仅保留五星红旗形态
- **v6.1** (2026-05-17) — HermesPet 桌面小鹰四形态（鹦鹉/贪吃蛇/太极/五星红旗）