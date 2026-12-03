#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make.fun news-image-20261203: 用 Pillow 代码绘制 2026-12-03 全球新闻日图。

五个当天重点（均有原始来源，见 SOURCES.md）：
1. Kyiv 无人机袭击（9 死 59 伤，德国使馆受损，12/3 报道伤亡数）
2. 华盛顿：NVIDIA CEO 黄仁勋 12/3 出席参议院 AI 出口管制公开听证
3. 北京/平壤：习近平与金正恩会谈茶叙（12/2-3 报道）
4. 霍尔木兹海峡：伊朗威胁打击地区能源设施，油价上行（12/2-3 报道）
5. 莫桑比克：中部 Sofala 省公交相撞至少 10 死（12/3 报道）
另加一行已核验小数据：美国 11 月 ADP 私营就业 +76K（低于预期）。
"""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
NAVY = (10, 22, 44)          # 深海军蓝报纸底色
NAVY2 = (16, 34, 62)         # 分区底色
PAPER = (238, 233, 220)      # 纸白
ACCENT = (232, 90, 60)       # 编辑橙红
ACCENT2 = (240, 196, 90)     # 暖黄（油/芯片）
BLUE = (110, 170, 230)       # 浅蓝线条
GREY = (150, 160, 175)
INK = (28, 48, 78)           # 剪影填充

FONT_DIR = "/System/Library/Fonts"
def font(size, bold=True):
    names = ["Supplemental/Arial Bold.ttf"] if bold else ["Supplemental/Arial.ttf"]
    for n in names:
        p = os.path.join(FONT_DIR, n)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # 报纸底纹：细网格地图感
    for x in range(0, W, 64):
        d.line([(x, 110), (x, H)], fill=(14, 28, 52), width=1)
    for y in range(110, H, 64):
        d.line([(0, y), (W, y)], fill=(14, 28, 52), width=1)

    # ===== 主标题 =====
    d.rectangle([0, 0, W, 108], fill=(8, 18, 36))
    d.line([(0, 108), (W, 108)], fill=ACCENT, width=6)
    f_big = font(72)
    f_sub = font(26, bold=False)
    t = "3 DECEMBER 2026"
    tw = d.textlength(t, font=f_big)
    d.text(((W - tw) / 2, 8), t, font=f_big, fill=PAPER)
    st = "THE WORLD'S NEWS IN ONE PAGE  •  GLOBAL RISK & POWER SHIFTS"
    sw = d.textlength(st, font=f_sub)
    d.text(((W - sw) / 2, 76), st, font=f_sub, fill=GREY)

    boxes_top = [(24, 132, 320, 470), (352, 132, 672, 470), (704, 132, 1000, 470)]
    boxes_bot = [(24, 500, 496, 880), (528, 500, 1000, 880)]

    def panel(b, title, lines):
        """分区框：顶部标题条 + 底部标签行；中部留给图标（图标区不得越过标签区）。"""
        x0, y0, x1, y1 = b
        d.rectangle(b, fill=NAVY2, outline=(40, 58, 90), width=2)
        f_t = font(30)
        d.rectangle([x0, y0, x1, y0 + 44], fill=(24, 44, 76))
        d.text((x0 + 14, y0 + 8), title, font=f_t, fill=PAPER)
        f_l = font(24)
        yy = y1 - 30 - len(lines) * 28
        for ln in lines:
            d.text((x0 + 14, yy), ln, font=f_l, fill=(210, 216, 226))
            yy += 28

    # ---- 1. KYIV：天际线 + 无人机（图标区 190..372，标签区 386+）----
    panel(boxes_top[0], "KYIV", ["DRONE STRIKE", "9 KILLED · 59 INJURED", "GERMAN EMBASSY HIT"])
    x0, y0, x1, y1 = boxes_top[0]
    base = 310
    for sx, sh, sw2 in [(x0+28, 80, 58), (x0+66, 110, 46), (x0+116, 66, 60),
                        (x0+156, 92, 34), (x0+196, 126, 44), (x0+246, 74, 52)]:
        d.rectangle([sx, base - sh, sx + sw2, base], fill=INK, outline=BLUE)
    # 金顶
    d.ellipse([x0+200, base-152, x0+238, base-114], fill=ACCENT2, outline=PAPER)
    d.line([(x0+219, base-162), (x0+219, base-150)], fill=ACCENT2, width=3)
    # 无人机 + 航迹
    ux, uy = x0 + 120, 210
    for i in range(6):
        d.line([(x0+24+i*16, 178), (x0+34+i*16, 178)], fill=GREY, width=3)
    d.line([(ux-44, uy), (ux+44, uy)], fill=ACCENT, width=5)
    d.line([(ux, uy-20), (ux, uy+20)], fill=ACCENT, width=5)
    d.ellipse([ux-11, uy-11, ux+11, uy+11], fill=ACCENT, outline=PAPER, width=2)
    # 爆炸标记
    d.polygon([(x0+205, base-2), (x0+216, base-36), (x0+227, base-2)], fill=ACCENT)

    # ---- 2. WASHINGTON：柱廊 + 芯片 ----
    panel(boxes_top[1], "WASHINGTON", ["NVIDIA CEO HUANG", "SENATE HEARING", "AI EXPORT CONTROLS"])
    x0, y0, x1, y1 = boxes_top[1]
    # 三角山墙 + 柱廊（图标区上半）
    d.polygon([(x0+50, 200), (x0+226, 200), (x0+138, 156)], fill=INK, outline=BLUE)
    for i in range(5):
        cx = x0 + 62 + i * 34
        d.rectangle([cx, 202, cx + 20, 268], fill=INK, outline=BLUE)
    d.rectangle([x0+50, 270, x0+226, 280], fill=INK, outline=BLUE)
    # 芯片（听证主题）
    ccx, ccy = x0 + 138, 318
    d.rectangle([ccx-30, ccy-30, ccx+30, ccy+30], fill=(20, 40, 70), outline=ACCENT2, width=3)
    d.rectangle([ccx-15, ccy-15, ccx+15, ccy+15], fill=ACCENT2)
    for a in (-24, 0, 24):
        d.line([(ccx+a, ccy-30), (ccx+a, ccy-38)], fill=ACCENT2, width=3)
        d.line([(ccx+a, ccy+30), (ccx+a, ccy+38)], fill=ACCENT2, width=3)
        d.line([(ccx-30, ccy+a), (ccx-38, ccy+a)], fill=ACCENT2, width=3)
        d.line([(ccx+30, ccy+a), (ccx+38, ccy+a)], fill=ACCENT2, width=3)

    # ---- 3. BEIJING：会面（桌椅轮廓，不用人物肖像）----
    # 来源明确说明这是金正恩对中国的正式访问，避免误写成“访问平壤”。
    panel(boxes_top[2], "BEIJING", ["XI–KIM TALKS", "STATE VISIT IN CHINA", "TEA AT ZHONGNANHAI"])
    x0, y0, x1, y1 = boxes_top[2]
    # 两国旗色块（★ 用画的多边形，避免字体缺字形）
    d.rectangle([x0+56, 176, x0+100, 202], fill=ACCENT)
    d.polygon([(x0+78,182),(x0+82,190),(x0+90,190),(x0+84,195),(x0+86,203),
               (x0+78,198),(x0+70,203),(x0+72,195),(x0+66,190),(x0+74,190)], fill=ACCENT2)
    d.rectangle([x0+164, 176, x0+208, 202], fill=BLUE)
    d.ellipse([x0+177, 180, x0+195, 198], fill=PAPER)
    # 拱形会面桥
    d.arc([x0+90, 216, x0+174, 300], 180, 360, fill=ACCENT2, width=5)
    # 相对两椅 + 中央茶壶
    d.rectangle([x0+50, 268, x0+108, 322], outline=BLUE, width=4)
    d.rectangle([x0+156, 268, x0+214, 322], outline=ACCENT, width=4)
    d.ellipse([x0+122, 288, x0+142, 308], fill=ACCENT2, outline=PAPER)
    d.line([(x0+40, 330), (x0+224, 330)], fill=BLUE, width=4)

    # ---- 4. HORMUZ：油轮 + 航道（图标区 560..770）----
    panel(boxes_bot[0], "STRAIT OF HORMUZ", ["IRAN WARNS ON ENERGY TARGETS", "OIL RISK · BRENT NEAR $95"])
    x0, y0, x1, y1 = boxes_bot[0]
    d.polygon([(x0+50, 570), (x0+140, 570), (x0+340, 756), (x0+430, 756)],
              fill=(14, 32, 58), outline=BLUE)
    tx, ty = x0 + 210, 660
    d.polygon([(tx-64, ty+22), (tx+72, ty+22), (tx+54, ty+4), (tx-46, ty+4)], fill=ACCENT2, outline=PAPER)
    d.rectangle([tx-20, ty-18, tx+30, ty+4], fill=ACCENT, outline=PAPER)
    for i in range(3):
        d.rectangle([tx-12+i*14, ty-13, tx-3+i*14, ty-2], fill=PAPER)
    # 油价上行箭头
    d.line([(x0+80, 730), (x0+126, 684)], fill=ACCENT, width=6)
    d.polygon([(x0+126, 684), (x0+107, 686), (x0+124, 701)], fill=ACCENT)
    d.text((x0+136, 706), "OIL ↑", font=font(28), fill=ACCENT2)

    # ---- 5. MOZAMBIQUE：道路碰撞（Sofala 省，12/3 报道）----
    panel(boxes_bot[1], "MOZAMBIQUE", ["BUS COLLISION · 10 KILLED", "SOFALA PROVINCE"])
    x0, y0, x1, y1 = boxes_bot[1]
    d.polygon([(x0+60, 756), (x0+160, 570), (x0+240, 570), (x0+440, 756)],
              fill=(22, 40, 66), outline=(40, 58, 90))
    for i in range(6):
        yy2 = 96 + i * 26
        xx2 = x0 + 196 + i * 13
        d.line([(xx2, y0+yy2), (xx2+16, y0+yy2)], fill=ACCENT2, width=4)
    # 相撞两巴士
    d.rectangle([x0+226, 636, x0+312, 684], fill=ACCENT, outline=PAPER, width=2)
    d.rectangle([x0+330, 664, x0+416, 712], fill=BLUE, outline=PAPER, width=2)
    cxx, cyy = x0+322, 660
    d.polygon([(cxx, cyy-24), (cxx+7, cyy-7), (cxx+24, cyy), (cxx+7, cyy+7),
               (cxx, cyy+24), (cxx-7, cyy+7), (cxx-24, cyy), (cxx-7, cyy-7)], fill=PAPER)

    # ===== 底部 ADP 数据条（已核验小数据）=====
    d.rectangle([0, 910, W, 966], fill=(8, 18, 36))
    d.line([(0, 910), (W, 910)], fill=(40, 58, 90), width=3)
    f_d = font(30)
    s1 = "US ADP PRIVATE JOBS  +76K"
    s2 = "  •  BELOW FORECAST"
    w1 = d.textlength(s1, font=f_d)
    x_start = (W - w1 - d.textlength(s2, font=f_d)) / 2
    d.text((x_start, 918), s1, font=f_d, fill=ACCENT2)
    d.text((x_start + w1, 918), s2, font=f_d, fill=GREY)

    # 底缘出品行
    f_c = font(20, bold=False)
    cs = "DRAWN BY CODE • MAKE.FUN NEWS-IMAGE-20261203 • SOURCES IN REPO"
    cw = d.textlength(cs, font=f_c)
    d.text(((W - cw) / 2, 978), cs, font=f_c, fill=(90, 100, 115))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
