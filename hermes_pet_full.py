#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HermesPet 桌面小鹰 v6.1 长方形版
形态1：可爱鹦鹉
形态2：贪吃蛇
形态3：太极（阴阳）
形态4：五星红旗（3:2长方形）

运行方式（Windows）：
  python hermes_pet_full.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

import tkinter as tk
from tkinter import font as tkfont
import random
import threading
import time
import math
import os
import json
import urllib.request

# ===================== 形态1：可爱鹦鹉（32x32）=====================
PARROT_NORMAL = [
    "................................",
    "................................",
    "..............ggWW..............",
    "............ggWWWWWW............",
    "...........gWWWWWWWWg...........",
    "..........gWWWWWWWWWW..........",
    ".........gWWWWWWWWWWWW.........",
    "........gWWWWWWWWWWWWW........",
    ".......gWWWWWWWbbbWWWg........",
    "......gWWWWWbbWWbbWWWggg......",
    "......gWWWbbbWWbbbWWWggg......",
    "......gWWWbbbWWbbbWWWggg......",
    "......gWWWWWWyyyWWWWWWggg......",
    "......WWWWWWyyyyyyyyWWWWWW....",
    "......WWWWWyyyyyyyyyWWWWWW....",
    "......WWWWWyyyyyyyyyWWWWWW....",
    ".......WWWWyyyyyyyyyWWWWW....",
    ".......WWWWWWWWWWWWWWWWWW....",
    "........WWWWWWWWWWWWWWWWWW....",
    "..........WWWWWWWWWWWWWWW......",
    ".........WWWWyyyyyyyyWWWW......",
    "..........WWWWyyyyyyyyWW........",
    "...........WWWWyyyyWWWW.........",
    "............WWyyyyWWyy..........",
    ".............WWWWWWWW...........",
    "............WWyyWWyyWW..........",
    "...........WWyyyyyyyyWW.........",
    "..........WWyyyyyyyyyyWW........",
    ".........WWyyyyyyyyyyyWW........",
    "........WWyyyyyyyyyyyyyWW......",
    ".......WWyyyyyyyyyyyyyyWW......",
    "................................",
]
PARROT_TALK = [
    "................................",
    "................................",
    "..............ggWW..............",
    "............ggWWWWWW............",
    "...........gWWWWWWWWg...........",
    "..........gWWWWWWWWWW..........",
    ".........gWWWWWWWWWWWW.........",
    "........gWWWWWWWWWWWWW........",
    ".......gWWWWWWWbbbWWWg........",
    "......gWWWWWbbWWbbWWWggg......",
    "......gWWWbbbWWbbbWWWggg......",
    "......gWWWbbbWWbbbWWWggg......",
    "......gWWWWWWyyyWWWWWWggg......",
    "......WWWWWWyyyyyyyyWWWWWW....",
    "......WWWWWyyyyyyyyyWWWWWW....",
    "......WWWWWyyyyyyyyyWWWWWW....",
    ".......WWWWyyyyyyyyyWWWWW....",
    ".......WWWWWWWWWWWWWWWWWW....",
    "........WWWWWWWWWWWWWWWWWW....",
    "..........WWWWWWWWWWWWWWW......",
    ".........WWWWyyyyyyyyWWWW......",
    "..........WWWWyyyyyyyyWW........",
    "...........WWWWyyyyWWWW.........",
    "............WWyyyyWWyy..........",
    ".............WWWWWWWW...........",
    "...........WWyyyy..yyyyWW.......",
    "..........WWyyyy....yyyyWW......",
    ".........WWyyyy......yyyyWW.....",
    "........WWyyyyyy......yyyyWW....",
    ".......WWyyyyyyyy......yyyyWW...",
    "................................",
]
PARROT_BLINK = [
    "................................",
    "................................",
    "..............ggWW..............",
    "............ggWWWWWW............",
    "...........gWWWWWWWWg...........",
    "..........gWWWWWWWWWW..........",
    ".........gWWWWWWWWWWWW.........",
    "........gWWWWWWWWWWWWW........",
    ".......gWWWWWWWWWWWWWWWWg......",
    "......gWWWWWWWWWWWWWWWWWggg....",
    "......gWWWWWWWWWWWWWWWWWggg....",
    "......gWWWWWWWWWWWWWWWWWggg....",
    "......gWWWWWWyyyWWWWWWWWggg....",
    "......WWWWWWyyyyyyyyWWWWWW....",
    "......WWWWWyyyyyyyyyWWWWWW....",
    "......WWWWWyyyyyyyyyWWWWWW....",
    ".......WWWWyyyyyyyyyWWWWW....",
    ".......WWWWWWWWWWWWWWWWWW....",
    "........WWWWWWWWWWWWWWWWWW....",
    "..........WWWWWWWWWWWWWWW......",
    ".........WWWWyyyyyyyyWWWW......",
    "..........WWWWyyyyyyyyWW........",
    "...........WWWWyyyyWWWW.........",
    "............WWyyyyWWyy..........",
    ".............WWWWWWWW...........",
    "............WWyyWWyyWW..........",
    "...........WWyyyyyyyyWW.........",
    "..........WWyyyyyyyyyyWW........",
    ".........WWyyyyyyyyyyyWW........",
    "........WWyyyyyyyyyyyyyWW......",
    ".......WWyyyyyyyyyyyyyyWW......",
    "................................",
]

# ===================== 形态2：贪吃蛇（32x32）=====================
SNAKE_NORMAL = [
    "................................",
    "................................",
    "............oooo................",
    "...........oooooo...............",
    "..........ooWWWWooo.............",
    ".........ooWWbbbWWoo............",
    "........ooWWbbbbbWWooo.........",
    ".......ooWWWWbbbbbWWWWoo......",
    "......ooWWWWWWbbbbbWWWWWoo....",
    "......WWWWWWWbbbbbbWWWWWWW....",
    ".....oWWWWWWWbbbbbbbWWWWWWoo..",
    ".....WWWWWWWbbbbbbbbbWWWWWW...",
    "....oWWWWWWbbbbbbbbbbbWWWWWoo.",
    "....WWWWWbbbbbbbbbbbbbbWWWWW..",
    "....WWWWbbbbbbbbbbbbbbbbbWWWW..",
    "....WWWWbbbbbbbbbbbbbbbbbWWW...",
    "...oWWWWbbbbbbbbbbbbbbbbbWWoo..",
    "...oWWWWbbbbbbbbbbbbbbbbbWWoo..",
    "...oWWWWbbbbbbbbbbbbbbbbbWWo...",
    "....WWWWbbbbbbbbbbbbbbbbbWWo...",
    "....WWWWbbbbbbbbbbbbbbbbbWWo...",
    ".....WWWWbbbbbbbbbbbbbbbbWW....",
    ".....oWWWWbbbbbbbbbbbbbbWWo....",
    "......WWWWbbbbbbbbbbbbbbWW.....",
    "......oWWWWbbbbbbbbbbbbWWo.....",
    ".......WWWWbbbbbbbbbbWW.......",
    ".......oWWWWbbbbbbbbbbWWo......",
    "........WWWWbbbbbbbbbbWW........",
    "........oWWWWbbbbbbbbWWo.......",
    ".........WWWWbbbbbbbbWW........",
    ".........oWWWWWWWWWWWWo........",
    "................................",
]
SNAKE_TONGUE = [
    "................................",
    "................................",
    "..........oooRRR...............",
    "...........oooooo...............",
    "..........ooWWWWooo.............",
    ".........ooWWbbbWWoo............",
    "........ooWWbbbbbWWooo.........",
    ".......ooWWWWbbbbbWWWWoo......",
    "......ooWWWWWWbbbbbWWWWWoo....",
    "......WWWWWWWbbbbbbWWWWWWW....",
    ".....oWWWWWWWbbbbbbbWWWWWWoo..",
    ".....WWWWWWWbbbbbbbbbWWWWWW...",
    "....oWWWWWWbbbbbbbbbbbWWWWWoo.",
    "....WWWWWbbbbbbbbbbbbbbWWWWW..",
    "....WWWWbbbbbbbbbbbbbbbbbWWWW..",
    "....WWWWbbbbbbbbbbbbbbbbbWWW...",
    "...oWWWWbbbbbbbbbbbbbbbbbWWoo..",
    "...oWWWWbbbbbbbbbbbbbbbbbWWoo..",
    "...oWWWWbbbbbbbbbbbbbbbbbWWo...",
    "....WWWWbbbbbbbbbbbbbbbbbWWo...",
    "....WWWWbbbbbbbbbbbbbbbbbWWo...",
    ".....WWWWbbbbbbbbbbbbbbbbWW....",
    ".....oWWWWbbbbbbbbbbbbbbWWo....",
    "......WWWWbbbbbbbbbbbbbbWW.....",
    "......oWWWWbbbbbbbbbbbbWWo.....",
    ".......WWWWbbbbbbbbbbWW.......",
    ".......oWWWWbbbbbbbbbbWWo......",
    "........WWWWbbbbbbbbbbWW........",
    "........oWWWWbbbbbbbbWWo.......",
    ".........WWWWbbbbbbbbWW........",
    ".........oWWWWWWWWWWWWo........",
    "................................",
]
SNAKE_BLINK = [
    "................................",
    "................................",
    "............oooo................",
    "...........oooooo...............",
    "..........ooWWWWooo.............",
    ".........ooWWWWWWWoo............",
    "........ooWWWWWWWWWooo.........",
    ".......ooWWWWWWWWWWWWoo......",
    "......ooWWWWWWWWWWWWWoo......",
    "......WWWWWWWWWWWWWWWWWWoo....",
    ".....oWWWWWWWWWWWWWWWWWWoo....",
    ".....WWWWWWWWWWWWWWWWWWWWW....",
    "....oWWWWWWWWWWWWWWWWWWWoo...",
    "....WWWWWbbbbbbbbbbbbbbWWWWW..",
    "....WWWWbbbbbbbbbbbbbbbbbWWWW..",
    "....WWWWbbbbbbbbbbbbbbbbbWWW...",
    "...oWWWWbbbbbbbbbbbbbbbbbWWoo..",
    "...oWWWWbbbbbbbbbbbbbbbbbWWoo..",
    "...oWWWWbbbbbbbbbbbbbbbbbWWo...",
    "....WWWWbbbbbbbbbbbbbbbbbWWo...",
    "....WWWWbbbbbbbbbbbbbbbbbWWo...",
    ".....WWWWbbbbbbbbbbbbbbbbWW....",
    ".....oWWWWbbbbbbbbbbbbbbWWo....",
    "......WWWWbbbbbbbbbbbbbbWW.....",
    "......oWWWWbbbbbbbbbbbbWWo.....",
    ".......WWWWbbbbbbbbbbWW.......",
    ".......oWWWWbbbbbbbbbbWWo......",
    "........WWWWbbbbbbbbbbWW........",
    "........oWWWWbbbbbbbbWWo.......",
    ".........WWWWbbbbbbbbWW........",
    ".........oWWWWWWWWWWWWo........",
    "................................",
]

# ===================== 颜色定义 =====================
P_COLORS = {
    'g': '#2E7D32', 'W': '#81C784', 'b': '#1A1A1A',
    'y': '#FFD54F', 'r': '#FF7043', '.': None,
}
S_COLORS = {
    'o': '#FF8F00', 'W': '#FFB74D', 'b': '#1A1A1A', 'R': '#E53935', '.': None,
}

def parse_sprite(lines, colors):
    return [[colors.get(c) for c in row] for row in lines]

# ===================== 飞书通知 =====================
class FeishuNotifier:
    def __init__(self):
        self.enabled = False
        self.app_id = ""
        self.app_secret = ""
        self.access_token = ""
        self.token_expire = 0
    
    def load_config(self, config_path=None):
        if config_path is None:
            config_path = os.path.join(os.path.dirname(sys.argv[0]), "hermes_pet_config.json")
        if os.path.exists(config_path):
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    config = json.load(f)
                self.app_id = config.get("feishu_app_id", "")
                self.app_secret = config.get("feishu_app_secret", "")
                self.enabled = bool(self.app_id and self.app_secret)
            except:
                pass
    
    def get_token(self):
        if not self.enabled:
            return None
        if time.time() < self.token_expire - 300:
            return self.access_token
        try:
            url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
            data = json.dumps({"app_id": self.app_id, "app_secret": self.app_secret}).encode()
            req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
            resp = urllib.request.urlopen(req, timeout=10)
            result = json.loads(resp.read())
            if result.get("code") == 0:
                self.access_token = result["tenant_access_token"]
                self.token_expire = time.time() + result.get("expire", 7200)
                return self.access_token
        except:
            pass
        return None
    
    def send(self, text, chat_id=None):
        if not self.enabled:
            return False
        token = self.get_token()
        if not token:
            return False
        try:
            url = "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id"
            payload = {
                "receive_id": chat_id or "oc_38f0eac7653303d9122f55f1dcc79af7",
                "msg_type": "text",
                "content": json.dumps({"text": text})
            }
            data = json.dumps(payload).encode()
            req = urllib.request.Request(url, data=data, headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            })
            resp = urllib.request.urlopen(req, timeout=10)
            return json.loads(resp.read()).get("code") == 0
        except:
            return False

# ===================== 番茄钟 =====================
class PomodoroTimer:
    def __init__(self):
        self.work_minutes = 25
        self.break_minutes = 5
        self.is_working = True
        self.remaining = self.work_minutes * 60
        self.active = False
    
    def start(self):
        self.active = True
        self.is_working = True
        self.remaining = self.work_minutes * 60
    
    def reset(self):
        self.active = False
        self.remaining = self.work_minutes * 60
        self.is_working = True
    
    def tick(self):
        if not self.active:
            return None
        self.remaining -= 1
        if self.remaining <= 0:
            self.is_working = not self.is_working
            self.remaining = (self.work_minutes if self.is_working else self.break_minutes) * 60
            return "working" if self.is_working else "break"
        return None
    
    def status(self):
        m, s = divmod(self.remaining, 60)
        return f"{'Work' if self.is_working else 'Break'} {m:02d}:{s:02d}"

# ===================== 主应用 =====================
class HermesPetApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.attributes('-transparentcolor', 'white')
        
        # 448x448（32x32格子 x 14像素）
        self.pixel_size = 5
        self.width = 32 * self.pixel_size
        self.height = 32 * self.pixel_size
        self.root.geometry(f'{self.width}x{self.height}')
        
        self.screen_w = self.root.winfo_screenwidth()
        self.screen_h = self.root.winfo_screenheight()
        self.x = (self.screen_w - self.width) // 2
        self.y = (self.screen_h - self.height) // 2
        self.root.geometry(f'+{self.x}+{self.y}')
        
        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height,
                                bg='white', highlightthickness=0)
        self.canvas.pack()
        
        # 拖拽
        self.dragging = False
        self.drag_offset_x = 0
        self.drag_offset_y = 0
        self.canvas.bind('<Button-1>', self.on_drag_start)
        self.canvas.bind('<B1-Motion>', self.on_drag_move)
        self.canvas.bind('<ButtonRelease-1>', self.on_drag_end)
        self.root.bind('<Double-Button-1>', self.on_double_click)
        
        # 飞书
        self.feishu = FeishuNotifier()
        self.feishu.load_config()
        
        # 番茄钟
        self.pomodoro = PomodoroTimer()
        
        # 移动
        self.move_thread = threading.Thread(target=self.auto_move, daemon=True)
        self.move_active = True
        self.target_x = self.x
        self.target_y = self.y
        self.move_speed = 4
        
        # 形态
        self.form = 'parrot'
        
        # 动画状态
        self.frame = 0
        self.blink_timer = 0
        self.is_blinking = False
        self.is_talking = False
        self.talk_timer = 0
        
        # 气泡
        self.bubble_window = None
        self.status_text = ""
        self.status_timer = 0
        
        # 精灵
        self.sprites = {
            'parrot_normal': parse_sprite(PARROT_NORMAL, P_COLORS),
            'parrot_talk': parse_sprite(PARROT_TALK, P_COLORS),
            'parrot_blink': parse_sprite(PARROT_BLINK, P_COLORS),
            'snake_normal': parse_sprite(SNAKE_NORMAL, S_COLORS),
            'snake_tongue': parse_sprite(SNAKE_TONGUE, S_COLORS),
            'snake_blink': parse_sprite(SNAKE_BLINK, S_COLORS),
        }
        
        self.canvas.bind('<Button-3>', self.show_menu)
        
        self.move_thread.start()
        self.anim_thread = threading.Thread(target=self.animator, daemon=True)
        self.anim_thread.start()
        
        self.root.protocol('WM_DELETE_WINDOW', self.on_close)
        
        self.draw_sprite()
        print("Hermes Pet v6.0 started! 4 forms: Parrot | Snake | TaiChi | Flag")
        self.root.mainloop()
    
    def draw_sprite(self, sprite_key=None):
        if sprite_key is None:
            sprite_key = f'{self.form}_{"blink" if self.is_blinking else "normal"}'
            if self.is_talking:
                sprite_key = f'{self.form}_talk'
        
        # 太极和红旗用特殊绘制
        if self.form in ('taichi', 'flag'):
            self.draw_special_form(sprite_key)
            return
        
        sprite = self.sprites.get(sprite_key, self.sprites.get(f'{self.form}_normal'))
        if sprite is None:
            return
        self.canvas.delete('all')
        
        for row_idx, row in enumerate(sprite):
            for col_idx, color in enumerate(row):
                if color:
                    x1 = col_idx * self.pixel_size
                    y1 = row_idx * self.pixel_size
                    x2 = x1 + self.pixel_size - 1
                    y2 = y1 + self.pixel_size - 1
                    self.canvas.create_oval(x1, y1, x2, y2, fill=color, outline='')
        
        if self.status_text and self.status_timer > 0:
            self.canvas.create_text(self.width//2, 5, text=self.status_text,
                                   fill='#444', font=('Arial', 10, 'bold'), anchor='n')
    
    def draw_special_form(self, sprite_key):
        """绘制太极和红旗 - 用Canvas图形不用精灵"""
        self.canvas.delete('all')
        cx = self.width // 2
        cy = self.height // 2
        r = self.width // 2 - 10  # 半径
        
        if self.form == 'taichi':
            self.draw_taichi(cx, cy, r)
        elif self.form == 'flag':
            self.draw_flag(cx, cy, r)
        
        if self.status_text and self.status_timer > 0:
            self.canvas.create_text(self.width//2, 5, text=self.status_text,
                                   fill='#444', font=('Arial', 10, 'bold'), anchor='n')
    
    def draw_taichi(self, cx, cy, r):
        """绘制太极图（标准样式）
        设计元素：圆形边界 | S形曲线 | 黑白双色 | 鱼眼点（阴中阳/阳中阴）
        """
        # ===== 外层圆环 =====
        outer_r = r
        self.canvas.create_oval(cx - outer_r, cy - outer_r, cx + outer_r, cy + outer_r,
                               fill='#1A1A1A', outline='')

        # ===== 右侧白色半圆 =====
        # 圆心右移 r/2，绘制右半圆
        self.canvas.create_oval(cx - outer_r//2, cy - outer_r, cx + outer_r + outer_r//2, cy + outer_r,
                               fill='#FFFFFF', outline='')

        # ===== S形曲线分割线（核心） =====
        # S曲线上半部：黑鱼头（上方突出的半圆）
        self.canvas.create_oval(cx - outer_r//2 - outer_r//2, cy - outer_r//2,
                               cx + outer_r//2, cy + outer_r//2,
                               fill='#1A1A1A', outline='')

        # S曲线下半部：白鱼头（下方突出的半圆）
        self.canvas.create_oval(cx - outer_r//2, cy - outer_r//2,
                               cx + outer_r//2 + outer_r//2, cy + outer_r//2,
                               fill='#FFFFFF', outline='')

        # ===== 鱼眼点（阴中阳/阳中有阴） =====
        eye_r = outer_r // 8  # 鱼眼半径

        # 黑鱼眼（白色，在左上半圆中）
        self.canvas.create_oval(cx - outer_r//2 + outer_r//5 - eye_r,
                               cy - outer_r//4 - eye_r,
                               cx - outer_r//2 + outer_r//5 + eye_r,
                               cy - outer_r//4 + eye_r,
                               fill='#FFFFFF', outline='')

        # 白鱼眼（黑色，在右下半圆中）
        self.canvas.create_oval(cx + outer_r//2 + outer_r//5 - eye_r,
                               cy + outer_r//4 - eye_r,
                               cx + outer_r//2 + outer_r//5 + eye_r,
                               cy + outer_r//4 + eye_r,
                               fill='#1A1A1A', outline='')

        # ===== 外圈细边框 =====
        self.canvas.create_oval(cx - outer_r, cy - outer_r, cx + outer_r, cy + outer_r,
                               outline='#333333', width=2)
    
    def draw_star(self, cx, cy, r):
        """绘制五角星"""
        points = []
        for i in range(10):
            angle = math.radians(i * 36 - 90)
            radius = r if i % 2 == 0 else r * 0.382
            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)
            points.append(x)
            points.append(y)
        return points
    
    def draw_flag(self, cx, cy, r):
        """绘制五星红旗（3:2规范比例，42x28格子）
        旗面红色，长宽比3:2
        大星：外接圆直径=旗高十分之三，顶角朝上，左上方
        四星：外接圆直径=旗高十分之一，各以顶角朝向大星
        """
        # 固定42x28格子（3:2比例）
        grid_w = 42
        grid_h = 28
        # 每个格子的像素大小（从窗口高度等比计算）
        scale = self.height // grid_h  # 448/28 = 16

        # 实际像素尺寸
        canvas_w = self.width   # 672
        canvas_h = self.height  # 448

        # 红色背景
        self.canvas.create_rectangle(0, 0, canvas_w, canvas_h,
                                     fill='#DE2910', outline='')

        # ===== 大五角星 =====
        # 旗高十分之三 → 大星外接圆直径 = grid_h * 0.3
        big_r_outer = grid_h * scale * 0.15  # 半径
        # 大星中心：左上方 → 整体右移下移
        big_cx = canvas_w * 0.15
        big_cy = canvas_h * 0.26

        # 大星顶角朝上(默认-90°)，无需旋转
        big_pts = []
        for i in range(10):
            angle = math.radians(i * 36 - 90)
            radius = big_r_outer if i % 2 == 0 else big_r_outer * 0.382
            x = big_cx + radius * math.cos(angle)
            y = big_cy + radius * math.sin(angle)
            big_pts.extend([x, y])
        self.canvas.create_polygon(big_pts, fill='#FFDE00', outline='')

        # ===== 四颗小星 =====
        # 旗高十分之一 → 小星外接圆直径 = grid_h * 0.1
        small_r = grid_h * scale * 0.05  # 小星半径

        # 四颗小星位置：最上往右移，其余往大星靠近
        small_offsets = [
            (6.5, -3.5),   # 小星1：最上，往右移
            (7.5, 0.5),    # 小星2：往左斜上
            (7.5, 4.5),    # 小星3：往左斜上
            (3.5, 7.5),    # 小星4：往大星靠近
        ]

        for dx, dy in small_offsets:
            scx = big_cx + dx * scale
            scy = big_cy + dy * scale

            # 计算顶角朝向大星的角度
            angle_to_big = math.atan2(big_cy - scy, big_cx - scx)
            rot = math.degrees(angle_to_big) + 90

            pts = []
            for i in range(10):
                angle = math.radians(i * 36 - 90 + rot)
                radius = small_r if i % 2 == 0 else small_r * 0.382
                x = scx + radius * math.cos(angle)
                y = scy + radius * math.sin(angle)
                pts.extend([x, y])
            self.canvas.create_polygon(pts, fill='#FFDE00', outline='')
    
    def animator(self):
        while self.move_active:
            try:
                time.sleep(0.06)
                self.frame += 1
                
                # 眨眼（鹦鹉和蛇）
                if self.form in ('parrot', 'snake'):
                    self.blink_timer += 1
                    if self.blink_timer > random.randint(100, 180):
                        self.is_blinking = True
                        self.blink_timer = 0
                    if self.is_blinking and self.blink_timer > 8:
                        self.is_blinking = False
                
                # 说话
                if self.is_talking:
                    self.talk_timer += 1
                    if self.talk_timer % 10 == 0:
                        self.draw_sprite()
                    if self.talk_timer > 35:
                        self.is_talking = False
                        self.talk_timer = 0
                
                # 状态
                if self.status_timer > 0:
                    self.status_timer -= 1
                
                # 番茄钟
                pomodoro_change = self.pomodoro.tick()
                if pomodoro_change:
                    msg = "Break done! Work!" if pomodoro_change == "working" else "Work done! Break~"
                    self.show_bubble(msg)
                    self.set_status(msg[:15])
                    if self.feishu.enabled:
                        self.feishu.send(msg)
                
                # 画
                if not self.is_talking:
                    self.draw_sprite()
                              
            except Exception as e:
                print(f"Animation error: {e}")
    
    def auto_move(self):
        while self.move_active:
            try:
                moving = abs(self.target_x - self.x) > 5 or abs(self.target_y - self.y) > 5
                
                if not moving:
                    wait = random.randint(8, 18)
                    time.sleep(wait)
                    
                    margin = self.width // 2
                    new_x = random.randint(margin, max(margin, self.screen_w - self.width - margin))
                    new_y = random.randint(60, max(60, self.screen_h - self.height - margin))
                    self.target_x = new_x
                    self.target_y = new_y
                    
                    if random.random() < 0.3:
                        laws = [
                            "Archive Law #7: Unified leadership!",
                            "Archive Law #10: Archive on time!",
                            "Archive Law #15: Fines for violations!",
                            "Archive Law #20: Publish catalogs!",
                            "Archive Law #21: Open after 30 years!",
                            "DA/T22-2015: Organize by piece!",
                            "11 categories in universities!",
                            "Retention: Permanent / 30yr / 10yr!",
                            "Paper + Electronic dual system!",
                            "Archives are national memory!",
                        ]
                        self.show_bubble(random.choice(laws))
                        self.is_talking = True
                        self.talk_timer = 0
                
                dx = self.target_x - self.x
                dy = self.target_y - self.y
                dist = (dx**2 + dy**2)**0.5
                
                if dist > self.move_speed:
                    self.x += int(dx * self.move_speed / dist)
                    self.y += int(dy * self.move_speed / dist)
                    self.root.after(0, lambda: self.root.geometry(f'+{self.x}+{self.y}'))
                    if self.bubble_window:
                        self.root.after(0, lambda: self.update_bubble_position())
                
                time.sleep(0.04)
                
            except Exception as e:
                print(f"Move error: {e}")
    
    def update_bubble_position(self):
        if self.bubble_window:
            try:
                bx = self.x + self.width + 8
                by = self.y + 30
                self.bubble_window.geometry(f'+{bx}+{by}')
            except:
                pass
    
    def show_bubble(self, text, duration=5000):
        def _show():
            if self.bubble_window:
                try:
                    self.bubble_window.destroy()
                except:
                    pass
            
            bx = self.x + self.width + 8
            by = self.y + 30
            
            bubble_win = tk.Toplevel(self.root)
            bubble_win.overrideredirect(True)
            bubble_win.attributes('-topmost', True)
            bubble_win.configure(bg='#FFFDE7')
            
            msg = tk.Message(bubble_win, text=text, font=('Microsoft YaHei', 12, 'bold'),
                           bg='#FFFDE7', fg='#212121', relief='solid', bd=2,
                           padx=14, pady=8, width=200)
            msg.pack()
            
            self.bubble_window = bubble_win
            bubble_win.after(duration, bubble_win.destroy)
        
        self.root.after(0, _show)
    
    def set_status(self, text, duration=5000):
        self.status_text = text
        self.status_timer = duration // 50
    
    def on_drag_start(self, event):
        self.dragging = True
        self.drag_offset_x = event.x
        self.drag_offset_y = event.y
        self.target_x = self.root.winfo_x()
        self.target_y = self.root.winfo_y()
    
    def on_drag_move(self, event):
        if self.dragging:
            new_x = self.root.winfo_x() + (event.x - self.drag_offset_x)
            new_y = self.root.winfo_y() + (event.y - self.drag_offset_y)
            self.x, self.y = new_x, new_y
            self.root.geometry(f'+{new_x}+{new_y}')
    
    def on_drag_end(self, event):
        self.dragging = False
    
    def on_double_click(self, event):
        self.on_close()
    
    def switch_form(self, form):
        old_form = self.form
        self.form = form

        # 红旗需要3:2长方形窗口
        if form == 'flag':
            # 保存原始尺寸
            self._orig_w = self.width
            self._orig_h = self.height
            # 切换到3:2尺寸，pixel_size=16 保持红旗设计(42x28格)能完整显示
            self.height = 28 * 16   # 448
            self.width = 42 * 16    # 672
            self.root.geometry(f'{self.width}x{self.height}')
            # 重建canvas
            self.canvas.destroy()
            self.canvas = tk.Canvas(self.root, width=self.width, height=self.height,
                                    bg='white', highlightthickness=0)
            self.canvas.pack()
            self.canvas.bind('<Button-1>', self.on_drag_start)
            self.canvas.bind('<B1-Motion>', self.on_drag_move)
            self.canvas.bind('<ButtonRelease-1>', self.on_drag_end)
            self.canvas.bind('<Button-3>', self.show_menu)
            self.root.bind('<Double-Button-1>', self.on_double_click)
            # 重新居中
            self.x = (self.screen_w - self.width) // 2
            self.y = (self.screen_h - self.height) // 2
            self.target_x = self.x
            self.target_y = self.y
            self.root.geometry(f'+{self.x}+{self.y}')
        elif old_form == 'flag' and hasattr(self, '_orig_w'):
            # 从红旗切回，恢复原始尺寸
            self.width = self._orig_w
            self.height = self._orig_h
            self.root.geometry(f'{self.width}x{self.height}')
            # 重建canvas
            self.canvas.destroy()
            self.canvas = tk.Canvas(self.root, width=self.width, height=self.height,
                                    bg='white', highlightthickness=0)
            self.canvas.pack()
            self.canvas.bind('<Button-1>', self.on_drag_start)
            self.canvas.bind('<B1-Motion>', self.on_drag_move)
            self.canvas.bind('<ButtonRelease-1>', self.on_drag_end)
            self.canvas.bind('<Button-3>', self.show_menu)
            self.root.bind('<Double-Button-1>', self.on_double_click)
            self.x = (self.screen_w - self.width) // 2
            self.y = (self.screen_h - self.height) // 2
            self.target_x = self.x
            self.target_y = self.y
            self.root.geometry(f'+{self.x}+{self.y}')

        self.is_talking = False
        self.is_blinking = False
        self.draw_sprite()
        names = {'parrot': 'Parrot', 'snake': 'Snake', 'taichi': 'Tai Chi', 'flag': 'Flag'}
        self.show_bubble(f"I'm {names[form]} now!")
    
    def show_menu(self, event):
        names = {'parrot': 'Parrot', 'snake': 'Snake', 'taichi': 'Tai Chi', 'flag': 'Flag'}
        form_name = names.get(self.form, self.form)
        
        menu = tk.Menu(self.root, tearoff=0, font=tkfont.Font(size=10))
        menu.add_command(label=f"Hermes v6.0 [{form_name}]", state='disabled')
        menu.add_separator()
        menu.add_command(label="🦜 Parrot", command=lambda: self.switch_form('parrot'))
        menu.add_command(label="🐍 Snake", command=lambda: self.switch_form('snake'))
        menu.add_command(label="☯ Tai Chi", command=lambda: self.switch_form('taichi'))
        menu.add_command(label="🇨🇳 Flag", command=lambda: self.switch_form('flag'))
        menu.add_separator()
        menu.add_command(label="▶ Pomodoro", command=lambda: self.pomodoro.start())
        menu.add_command(label="⏹ Stop", command=lambda: self.pomodoro.reset())
        menu.add_command(label=f"Status: {self.pomodoro.status()}")
        menu.add_separator()
        menu.add_command(label="Say Hello", command=lambda: self.show_bubble("Hello! I'm Hermes!"))
        menu.add_command(label="Archive Law", command=lambda: self.show_bubble("Archive Law #7: Unified leadership!"))
        menu.add_command(label="Feishu Test",
                        command=lambda: self.feishu.send("Hermes Pet test") if self.feishu.enabled else None)
        menu.add_command(label="Center", command=self.teleport_center)
        menu.add_separator()
        menu.add_command(label="Exit", command=self.on_close)
        menu.tk_popup(event.x_root, event.y_root)
    
    def teleport_center(self):
        self.x = (self.screen_w - self.width) // 2
        self.y = (self.screen_h - self.height) // 2
        self.target_x = self.x
        self.target_y = self.y
        self.root.geometry(f'+{self.x}+{self.y}')
        self.show_bubble("Centered!")
    
    def on_close(self):
        self.move_active = False
        self.root.destroy()
        sys.exit(0)


if __name__ == '__main__':
    print("=" * 60)
    print("  Hermes Pet v6.0 - Four Forms")
    print("  1: Parrot (Green head + Yellow)")
    print("  2: Snake (Orange body)")
    print("  3: Tai Chi (Black + White yin-yang)")
    print("  4: Flag (Red + 5 yellow stars)")
    print("  Right-click to switch forms!")
    print("=" * 60)
    
    try:
        HermesPetApp()
    except Exception as e:
        print(f"Startup failed: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")