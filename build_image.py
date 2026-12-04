#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

CARD_W = 460
CARD_H = 250

STORIES = [
    {
        "region": "AMERICAS",
        "headline": "Nvidia chief grilled in Senate",
        "detail": "Bipartisan senators probe his China links and personal affairs.",
        "icon": "scales"
    },
    {
        "region": "EUROPE",
        "headline": "Russian drones strike ports",
        "detail": "Ukrainian attack hits Temryuk port; civilians killed elsewhere.",
        "icon": "drone"
    },
    {
        "region": "ASIA",
        "headline": "China mulls robot 'kill switch'",
        "detail": "Draft rules demand an emotional off-button on companion robots.",
        "icon": "robot"
    },
    {
        "region": "MIDDLE EAST",
        "headline": "Beirut clashes hit day three",
        "detail": "Hezbollah protests a court case over 13 explosives smugglers.",
        "icon": "handshake"
    },
    {
        "region": "SOUTH ASIA",
        "headline": "Hasina puts off her return",
        "detail": "Dhaka brands the ex-PM an 'unwanted guest' sheltering in India.",
        "icon": "boat"
    },
    {
        "region": "FINANCE",
        "headline": "Bitcoin sinks 14% in a day",
        "detail": "Encryption-cracking scare rattles crypto and banking stocks.",
        "icon": "coin"
    }
]

def get_fonts():
    font_dir = "/usr/share/fonts/truetype/dejavu/"
    try:
        font_regular = ImageFont.truetype(os.path.join(font_dir, "DejaVuSans.ttf"), 14)
        font_bold = ImageFont.truetype(os.path.join(font_dir, "DejaVuSans-Bold.ttf"), 14)
        font_headline = ImageFont.truetype(os.path.join(font_dir, "DejaVuSerif-Bold.ttf"), 18)
        font_masthead = ImageFont.truetype(os.path.join(font_dir, "DejaVuSerif-Bold.ttf"), 36)
        font_subtitle = ImageFont.truetype(os.path.join(font_dir, "DejaVuSans-Bold.ttf"), 13)
        font_chip = ImageFont.truetype(os.path.join(font_dir, "DejaVuSans-Bold.ttf"), 10)
        font_footer = ImageFont.truetype(os.path.join(font_dir, "DejaVuSans.ttf"), 11)
    except IOError:
        font_regular = ImageFont.load_default()
        font_bold = font_regular
        font_headline = font_regular
        font_masthead = font_regular
        font_subtitle = font_regular
        font_chip = font_regular
        font_footer = font_regular
    return font_regular, font_bold, font_headline, font_masthead, font_subtitle, font_chip, font_footer

def wrap_text(text, font, max_width, draw):
    words = text.split()
    lines = []
    current_line = []
    for word in words:
        test_line = " ".join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        w = bbox[2] - bbox[0]
        if w <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
                current_line = [word]
            else:
                lines.append(word)
    if current_line:
        lines.append(" ".join(current_line))
    return lines

def draw_icon(draw, x, y, size, icon_type, font_chip):
    draw.rectangle([x, y, x + size, y + size], fill="#F4F1EA", outline="#D3CFC9", width=1)
    cx = x + size / 2
    cy = y + size / 2
    
    if icon_type == "scales":
        draw.line([(cx - 7, y + 8), (cx + 7, y + 8)], fill="#222222", width=2)
        draw.line([(cx, y + 8), (cx, y + 11)], fill="#222222", width=2)
        draw.line([(cx - 7, y + 8), (cx - 9, y + 16)], fill="#222222", width=1)
        draw.line([(cx - 7, y + 8), (cx - 5, y + 16)], fill="#222222", width=1)
        draw.arc([cx - 11, y + 15, cx - 3, y + 21], start=0, end=180, fill="#222222")
        draw.line([(cx + 7, y + 8), (cx + 5, y + 16)], fill="#222222", width=1)
        draw.line([(cx + 7, y + 8), (cx + 9, y + 16)], fill="#222222", width=1)
        draw.arc([cx + 3, y + 15, cx + 11, y + 21], start=0, end=180, fill="#222222")
    elif icon_type == "drone":
        draw.rectangle([cx - 3, cy - 3, cx + 3, cy + 3], fill="#222222")
        draw.line([(cx - 3, cy - 3), (cx - 9, cy - 9)], fill="#222222", width=2)
        draw.line([(cx + 3, cy - 3), (cx + 9, cy - 9)], fill="#222222", width=2)
        draw.line([(cx - 3, cy + 3), (cx - 9, cy + 9)], fill="#222222", width=2)
        draw.line([(cx + 3, cy + 3), (cx + 9, cy + 9)], fill="#222222", width=2)
        draw.ellipse([cx - 12, cy - 12, cx - 6, cy - 6], outline="#222222", width=1)
        draw.ellipse([cx + 6, cy - 12, cx + 12, cy - 6], outline="#222222", width=1)
        draw.ellipse([cx - 12, cy + 6, cx - 6, cy + 12], outline="#222222", width=1)
        draw.ellipse([cx + 6, cy + 6, cx + 12, cy + 12], outline="#222222", width=1)
    elif icon_type == "robot":
        draw.rectangle([cx - 7, cy - 4, cx + 7, cy + 9], fill="#222222")
        draw.line([(cx, cy - 4), (cx, cy - 9)], fill="#222222", width=2)
        draw.ellipse([cx - 2, cy - 11, cx + 2, cy - 7], fill="#222222")
        draw.rectangle([cx - 4, cy - 1, cx - 2, cy + 2], fill="#FFFFFF")
        draw.rectangle([cx + 2, cy - 1, cx + 4, cy + 2], fill="#FFFFFF")
        draw.line([(cx - 3, cy + 5), (cx + 3, cy + 5)], fill="#FFFFFF", width=2)
    elif icon_type == "handshake":
        draw.line([(cx - 11, cy - 5), (cx - 2, cy + 2)], fill="#222222", width=3)
        draw.line([(cx + 11, cy - 5), (cx + 2, cy + 2)], fill="#222222", width=3)
        draw.line([(cx - 3, cy + 2), (cx + 3, cy + 2)], fill="#222222", width=3)
    elif icon_type == "boat":
        draw.polygon([(cx - 9, cy + 5), (cx + 9, cy + 5), (cx + 6, cy + 11), (cx - 6, cy + 11)], fill="#222222")
        draw.line([(cx, cy + 5), (cx, cy - 7)], fill="#222222", width=2)
        draw.polygon([(cx, cy - 7), (cx + 7, cy + 1), (cx, cy + 3)], fill="#222222")
    elif icon_type == "coin":
        draw.ellipse([cx - 9, cy - 9, cx + 1, cy + 1], outline="#222222", width=2)
        draw.text((cx - 5, cy - 8), "$", fill="#222222", font=font_chip)
        draw.line([(cx, cy + 1), (cx + 9, cy + 10)], fill="#B22222", width=2)
        draw.polygon([(cx + 5, cy + 10), (cx + 9, cy + 10), (cx + 9, cy + 6)], fill="#B22222")

def draw_card(draw, x, y, width, height, story, font_reg, font_bold, font_headline, font_chip):
    card_box = [x, y, x + width, y + height]
    draw.rectangle(card_box, fill="#FFFFFF", outline="#D3CFC9", width=1)
    
    pad_x = 18
    pad_y = 16
    cur_x = x + pad_x
    cur_y = y + pad_y
    
    # 1. Region chip
    region_text = story["region"]
    bbox_chip = draw.textbbox((0, 0), region_text, font=font_chip)
    chip_w = bbox_chip[2] - bbox_chip[0] + 12
    chip_h = bbox_chip[3] - bbox_chip[1] + 6
    
    chip_color_map = {
        "AMERICAS": "#1B365D",
        "EUROPE": "#004B49",
        "ASIA": "#8B0000",
        "MIDDLE EAST": "#6B4423",
        "SOUTH ASIA": "#1B4D3E",
        "FINANCE": "#4A2E6B"
    }
    chip_bg = chip_color_map.get(region_text, "#333333")
    
    draw.rectangle([cur_x, cur_y, cur_x + chip_w, cur_y + chip_h], fill=chip_bg)
    draw.text((cur_x + 6, cur_y + 3), region_text, fill="#FFFFFF", font=font_chip)
    
    # 2. Icon top-right
    icon_size = 28
    icon_x = x + width - pad_x - icon_size
    icon_y = cur_y
    draw_icon(draw, icon_x, icon_y, icon_size, story["icon"], font_chip)
    
    cur_y += max(chip_h, icon_size) + 14
    
    # 3. Headline
    max_text_w = width - (2 * pad_x)
    headline_lines = wrap_text(story["headline"], font_headline, max_text_w, draw)
    for line in headline_lines:
        draw.text((cur_x, cur_y), line, fill="#1A1A1A", font=font_headline)
        bbox_l = draw.textbbox((0, 0), line, font=font_headline)
        cur_y += (bbox_l[3] - bbox_l[1]) + 4
        
    cur_y += 6
    
    # 4. Detail line
    detail_lines = wrap_text(story["detail"], font_reg, max_text_w, draw)
    for line in detail_lines:
        draw.text((cur_x, cur_y), line, fill="#555555", font=font_reg)
        bbox_l = draw.textbbox((0, 0), line, font=font_reg)
        cur_y += (bbox_l[3] - bbox_l[1]) + 4
        
    return cur_y - y

def build_news_image(output_path="entry.png"):
    width, height = 1024, 1024
    img = Image.new("RGB", (width, height), "#FDFBF7")
    draw = ImageDraw.Draw(img)
    
    font_reg, font_bold, font_headline, font_masthead, font_subtitle, font_chip, font_footer = get_fonts()
    
    # Double border frame
    draw.rectangle([16, 16, width - 16, height - 16], outline="#1A1A1A", width=2)
    draw.rectangle([22, 22, width - 22, height - 22], outline="#1A1A1A", width=1)
    
    # Masthead
    masthead_text = "ONE DAY, ONE PAGE"
    bbox_m = draw.textbbox((0, 0), masthead_text, font=font_masthead)
    mw = bbox_m[2] - bbox_m[0]
    mx = (width - mw) / 2
    my = 38
    draw.text((mx, my), masthead_text, fill="#1A1A1A", font=font_masthead)
    
    # Subtitle line in red
    sub_text = "Friday, 4 December 2026 • World News Summary Edition"
    bbox_s = draw.textbbox((0, 0), sub_text, font=font_subtitle)
    sw = bbox_s[2] - bbox_s[0]
    sx = (width - sw) / 2
    sy = my + (bbox_m[3] - bbox_m[1]) + 8
    draw.text((sx, sy), sub_text, fill="#B22222", font=font_subtitle)
    
    # Thin rule under masthead
    rule_y = sy + (bbox_s[3] - bbox_s[1]) + 16
    draw.line([(40, rule_y), (width - 40, rule_y)], fill="#1A1A1A", width=2)
    draw.line([(40, rule_y + 4), (width - 40, rule_y + 4)], fill="#1A1A1A", width=1)
    
    # Grid of cards (2x3)
    start_y = rule_y + 20
    col_gap = 24
    row_gap = 20
    left_margin = 40
    
    col_w = CARD_W
    row_h = CARD_H
    
    for i, story in enumerate(STORIES):
        col = i % 2
        row = i // 2
        cx = left_margin + col * (col_w + col_gap)
        cy = start_y + row * (row_h + row_gap)
        draw_card(draw, cx, cy, col_w, row_h, story, font_reg, font_bold, font_headline, font_chip)
        
    # Footer
    footer_rule_y = height - 55
    draw.line([(40, footer_rule_y), (width - 40, footer_rule_y)], fill="#D3CFC9", width=1)
    
    footer_text = "Published daily in London & New York • Vol. XXIV No. 342 • All Rights Reserved"
    bbox_f = draw.textbbox((0, 0), footer_text, font=font_footer)
    fw = bbox_f[2] - bbox_f[0]
    fx = (width - fw) / 2
    fy = footer_rule_y + 12
    draw.text((fx, fy), footer_text, fill="#666666", font=font_footer)
    
    img.save(output_path, "PNG")
    print(f"Generated {output_path}")

if __name__ == "__main__":
    build_news_image()
