# DeskMate - HermePet 桌面小鹰

四形态像素桌宠，支持形态切换（按 `T` 键），适合 Windows/Linux/macOS。

## 🦅 形态

| 形态 | 名称 | 快捷键 |
|------|------|--------|
| 1 | 可爱鹦鹉 | T |
| 2 | 贪吃蛇 | T |
| 3 | 太极（阴阳） | T |
| 4 | 五星红旗 | T |

## 🚀 运行

```bash
python hermes_pet_full.py
```

## 📦 打包

```bash
pip install pyinstaller
pyinstaller hermes_pet_full.spec
```

生成 `dist/hermes_pet_full.exe`。

## 项目结构

```
DeskMate/
├── hermes_pet_full.py   # 主程序（含四形态像素帧）
├── hermes_pet_full.spec # PyInstaller 打包配置
└── README.md
```

## 版本

- **v6.1** (2026-05-17) — 初始发布，四形态像素桌宠