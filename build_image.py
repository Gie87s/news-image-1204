#!/usr/bin/env python3
"""
build_image.py - Renders a 1024x1024 PNG broadsheet-style page 'One Day, One Page'
summarizing six world news stories of Friday, 4 December 2026.
Improvement 1: Added colored top accent stripe per card matching region chip,
refined icon details (drone blades, candlestick wicks, thermometer fluid level).
Improvement 2: Added classic broadsheet framing double-border around canvas,
enhanced masthead edition metadata, and refined footer.
"""

from PIL import Image, ImageDraw, ImageFont
import os

FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

# Layout dimensions
CARD_W = 444
CARD_H = 276

STORIES = [
    {
        "tag": "AMERICAS",
        "icon": "scales",
        "headline": "Nvidia chief grilled in Senate",
        "detail": "Bipartisan senators probe his China links and personal affairs.",
        "chip_color": "#2471A3"
    },
    {
        "tag": "EUROPE",
        "icon": "drone",
        "headline": "Russian drones strike ports",
        "detail": "Ukrainian attack hits Temryuk port; civilians killed elsewhere.",
        "chip_color": "#7D3C98"
    },
    {
        "tag": "ASIA",
        "icon": "robot",
        "headline": "China mulls robot 'kill switch'",
        "detail": "Draft rules demand an emotional off-button on companion robots.",
        "chip_color": "#B9770E"
    },
    {
        "tag": "MIDDLE EAST",
        "icon": "handshake",
        "headline": "Beirut clashes hit day three",
        "detail": "Hezbollah protests a court case over 13 explosives smugglers.",
        "chip_color": "#117A65"
    },
    {
        "tag": "SOUTH ASIA",
        "icon": "boat",
        "headline": "Hasina puts off her return",
        "detail": "Dhaka brands the ex-PM an 'unwanted guest' sheltering in India.",
        "chip_color": "#A93226"
    },
    {
        "tag": "FINANCE",
        "icon": "coin",
        "headline": "Bitcoin sinks 14% in a day",
        "detail": "Encryption-cracking scare rattles crypto and banking stocks.",
        "chip_color": "#1E8449"
    }
]

def wrap_text(text, font, max_width):
    """Wrap text into lines fitting max_width using measured font length."""
    words = text.split()
    if not words:
        return []
    lines = []
    current_line = words[0]
    for word in words[1:]:
        test_line = current_line + " " + word
        if font.getlength(test_line) <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word
    lines.append(current_line)
    return lines

def draw_icon(draw, icon_type, box):
    """Draw refined simple icon using PIL primitives within box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w = x1 - x0
    h = y1 - y0
    
    if icon_type == "candlestick":
        bar_w = max(4, int(w * 0.16))
        bx1 = x0 + w * 0.28
        draw.line([bx1, y0 + 2, bx1, y1 - 2], fill="#2471A3", width=2)
        draw.rectangle([bx1 - bar_w/2, y0 + 8, bx1 + bar_w/2, y1 - 10], fill="#2471A3")
        bx2 = x0 + w * 0.72
        draw.line([bx2, y0 + 4, bx2, y1 - 4], fill="#C0392B", width=2)
        draw.rectangle([bx2 - bar_w/2, y0 + 14, bx2 + bar_w/2, y1 - 6], fill="#C0392B")

    elif icon_type == "drone":
        dx, dy = cx, cy
        arm = w * 0.38
        draw.line([dx - arm, dy - 2, dx + arm, dy - 2], fill="#333333", width=3)
        draw.line([dx - 2, dy - arm, dx - 2, dy + arm], fill="#333333", width=3)
        draw.ellipse([dx - 6, dy - 6, dx + 6, dy + 6], fill="#C0392B")
        for rx, ry in [(dx - arm, dy - arm/2), (dx + arm, dy - arm/2), (dx - arm, dy + arm/2), (dx + arm, dy + arm/2)]:
            draw.ellipse([rx - 5, ry - 3, rx + 5, ry + 3], outline="#111111", width=2)

    elif icon_type == "boat":
        hull_pts = [
            (x0 + w * 0.12, y0 + h * 0.62),
            (x1 - w * 0.12, y0 + h * 0.62),
            (x1 - w * 0.22, y1 - h * 0.08),
            (x0 + w * 0.22, y1 - h * 0.08)
        ]
        draw.polygon(hull_pts, fill="#B9770E")
        draw.line([cx, y0 + h * 0.12, cx, y0 + h * 0.62], fill="#1A1A1A", width=2)
        sail_pts = [(cx + 2, y0 + h * 0.15), (cx + w * 0.35, y0 + h * 0.42), (cx + 2, y0 + h * 0.48)]
        draw.polygon(sail_pts, fill="#7D3C98")

    elif icon_type == "handshake":
        draw.line([x0 + w * 0.08, y0 + h * 0.68, cx, cy], fill="#117A65", width=4)
        draw.line([x1 - w * 0.08, y0 + h * 0.32, cx, cy], fill="#117A65", width=4)
        draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill="#C0392B")
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], outline="#117A65", width=1)

    elif icon_type == "scales":
        draw.line([cx, y0 + 2, cx, y1 - 6], fill="#A93226", width=3)
        draw.line([cx - w * 0.28, y1 - 6, cx + w * 0.28, y1 - 6], fill="#A93226", width=3)
        draw.line([x0 + w * 0.12, y0 + h * 0.28, x1 - w * 0.12, y0 + h * 0.28], fill="#A93226", width=2)
        # Left pan
        draw.arc([x0 + w * 0.02, y0 + h * 0.48, x0 + w * 0.32, y0 + h * 0.78], 0, 180, fill="#A93226", width=2)
        draw.line([x0 + w * 0.08, y0 + h * 0.28, x0 + w * 0.17, y0 + h * 0.48], fill="#A93226", width=1)
        draw.line([x0 + w * 0.26, y0 + h * 0.28, x0 + w * 0.17, y0 + h * 0.48], fill="#A93226", width=1)
        # Right pan
        draw.arc([x1 - w * 0.32, y0 + h * 0.48, x1 - w * 0.02, y0 + h * 0.78], 0, 180, fill="#A93226", width=2)
        draw.line([x1 - w * 0.26, y0 + h * 0.28, x1 - w * 0.17, y0 + h * 0.48], fill="#A93226", width=1)
        draw.line([x1 - w * 0.08, y0 + h * 0.28, x1 - w * 0.17, y0 + h * 0.48], fill="#A93226", width=1)

    elif icon_type == "robot":
        draw.rounded_rectangle([x0 + w * 0.2, y0 + h * 0.22, x1 - w * 0.2, y1 - h * 0.15], radius=6, outline="#B9770E", width=3)
        draw.line([cx, y0 + h * 0.06, cx, y0 + h * 0.22], fill="#B9770E", width=3)
        draw.ellipse([cx - 4, y0 + h * 0.02, cx + 4, y0 + h * 0.12], fill="#B9770E")
        for ex in (x0 + w * 0.34, x1 - w * 0.34):
            draw.ellipse([ex - 4, cy - 8, ex + 4, cy + 2], fill="#B9770E")
        draw.line([x0 + w * 0.35, y1 - h * 0.28, x1 - w * 0.35, y1 - h * 0.28], fill="#B9770E", width=3)

    elif icon_type == "coin":
        draw.ellipse([x0 + w * 0.18, y0 + h * 0.12, x1 - w * 0.18, y1 - h * 0.12], outline="#1E8449", width=4)
        draw.text((cx, cy - 2), "B", fill="#1E8449", font=ImageFont.truetype(FONT_BOLD, 26), anchor="mm")
        draw.line([x1 - w * 0.10, y0 + h * 0.10, x0 + w * 0.10, y1 - h * 0.10], fill="#C0392B", width=4)

    elif icon_type == "thermometer":
        tw = max(6, int(w * 0.22))
        th = h * 0.82
        tx0 = cx - tw / 2
        ty0 = y0 + 2
        draw.rounded_rectangle([tx0, ty0, tx0 + tw, ty0 + th - 6], radius=tw/2, fill="#E5E7E9", outline="#1E8449", width=2)
        bulb_d = tw * 1.35
        draw.ellipse([cx - bulb_d/2, (ty0 + th - 6) - bulb_d, cx + bulb_d/2, ty0 + th - 6], fill="#C0392B")
        draw.rectangle([cx - 2, ty0 + th * 0.3, cx + 2, (ty0 + th - 6) - bulb_d/2], fill="#C0392B")

def draw_card(draw, box, story):
    """
    Draws a single news card within box (x0, y0, x1, y1).
    Includes a top accent stripe matching chip color for visual polish.
    Performs measured text wrapping and vertical space check.
    Returns True if card rendered successfully without overflow, False otherwise.
    """
    x0, y0, x1, y1 = box
    padding = 14
    inner_x0 = x0 + padding
    inner_y0 = y0 + padding
    inner_x1 = x1 - padding
    inner_y1 = y1 - padding
    available_w = inner_x1 - inner_x0
    available_h = inner_y1 - inner_y0

    # Fonts
    try:
        font_tag = ImageFont.truetype(FONT_BOLD, 10)
        font_headline = ImageFont.truetype(FONT_BOLD, 15)
        font_detail = ImageFont.truetype(FONT_REGULAR, 12)
    except IOError:
        font_tag = ImageFont.load_default()
        font_headline = ImageFont.load_default()
        font_detail = ImageFont.load_default()

    # 1. Measure tag chip
    tag_text = story["tag"]
    tag_text_w = font_tag.getlength(tag_text)
    chip_w = tag_text_w + 14
    chip_h = 20

    # Icon size and position (top right of card interior)
    icon_size = 40
    icon_box = (inner_x1 - icon_size, inner_y0, inner_x1, inner_y0 + icon_size)

    # 2. Wrap headline and detail
    headline_lines = wrap_text(story["headline"], font_headline, available_w)
    detail_lines = wrap_text(story["detail"], font_detail, available_w)

    headline_line_h = 20
    detail_line_h = 16

    total_content_h = (
        max(chip_h, icon_size) +
        12 +
        len(headline_lines) * headline_line_h +
        6 +
        len(detail_lines) * detail_line_h
    )

    if total_content_h > available_h:
        return False

    # Draw Card Background & Border
    draw.rounded_rectangle([x0, y0, x1, y1], radius=8, fill="#FFFFFF", outline="#E2DCD3", width=1)

    # Draw colored top accent stripe on card header
    accent_h = 4
    draw.rounded_rectangle([x0, y0, x1, y0 + accent_h + 4], radius=8, fill=story["chip_color"])
    draw.rectangle([x0, y0 + accent_h, x1, y0 + accent_h + 4], fill=story["chip_color"])

    # Draw Chip
    chip_x0 = inner_x0
    chip_y0 = inner_y0 + (icon_size - chip_h) / 2
    chip_x1 = chip_x0 + chip_w
    chip_y1 = chip_y0 + chip_h
    draw.rounded_rectangle([chip_x0, chip_y0, chip_x1, chip_y1], radius=4, fill=story["chip_color"])
    
    # Draw Chip Text (vertically centered)
    text_bbox = font_tag.getbbox(tag_text)
    text_h = text_bbox[3] - text_bbox[1]
    text_y = chip_y0 + (chip_h - text_h) / 2 - text_bbox[1]
    draw.text((chip_x0 + 7, text_y), tag_text, fill="#FFFFFF", font=font_tag)

    # Draw Icon
    draw_icon(draw, story["icon"], icon_box)

    # Draw Headline
    curr_y = inner_y0 + max(chip_h, icon_size) + 12
    for line in headline_lines:
        draw.text((inner_x0, curr_y), line, fill="#1A1A1A", font=font_headline)
        curr_y += headline_line_h

    curr_y += 2 # small gap

    # Draw Detail
    for line in detail_lines:
        draw.text((inner_x0, curr_y), line, fill="#4A4A4A", font=font_detail)
        curr_y += detail_line_h

    return True

def generate_broadsheet(output_path="entry.png"):
    img = Image.new("RGB", (1024, 1024), color="#F6F1E7")
    draw = ImageDraw.Draw(img)

    # Improvement 2: Classic Broadsheet Double-Border Framing
    draw.rectangle([20, 20, 1024 - 20, 1024 - 20], outline="#1A1A1A", width=3)
    draw.rectangle([24, 24, 1024 - 24, 1024 - 24], outline="#C3BBAF", width=1)

    # Fonts for masthead & footer
    try:
        font_title = ImageFont.truetype(FONT_SERIF_BOLD, 36)
        font_meta = ImageFont.truetype(FONT_REGULAR, 10)
        font_sub = ImageFont.truetype(FONT_BOLD, 14)
        font_footer = ImageFont.truetype(FONT_REGULAR, 11)
    except IOError:
        font_title = ImageFont.load_default()
        font_meta = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_footer = ImageFont.load_default()

    # Improvement 2: Top edition metadata row above masthead
    meta_left = "Vol. XXIV No. 338"
    meta_right = "Global Edition • Free"
    draw.text((45, 38), meta_left, fill="#555555", font=font_meta)
    meta_right_w = font_meta.getlength(meta_right)
    draw.text((1024 - 45 - meta_right_w, 38), meta_right, fill="#555555", font=font_meta)

    # Masthead Title
    title_text = "ONE DAY, ONE PAGE"
    title_w = font_title.getlength(title_text)
    draw.text(((1024 - title_w) / 2, 55), title_text, fill="#1A1A1A", font=font_title)

    # Subtitle / Date (Mandatory & Prominent)
    sub_text = "Friday, 4 December 2026 • World News Summary Edition"
    sub_w = font_sub.getlength(sub_text)
    draw.text(((1024 - sub_w) / 2, 105), sub_text, fill="#C0392B", font=font_sub)

    # Thin rules under masthead
    draw.line([45, 132, 1024 - 45, 132], fill="#1A1A1A", width=2)
    draw.line([45, 136, 1024 - 45, 136], fill="#D3CBC0", width=1)

    # Grid layout: 2 cols x 3 rows
    cols = 2
    rows = 3
    margin_x = 45
    margin_y = 150
    gap_x = 22
    gap_y = 14

    idx = 0
    for r in range(rows):
        for c in range(cols):
            if idx >= len(STORIES):
                break
            x0 = margin_x + c * (CARD_W + gap_x)
            y0 = margin_y + r * (CARD_H + gap_y)
            x1 = x0 + CARD_W
            y1 = y0 + CARD_H

            story = STORIES[idx]
            success = draw_card(draw, (x0, y0, x1, y1), story)
            if not success:
                raise RuntimeError(f"Card {idx} ({story['tag']}) overflowed its bounding box!")
            idx += 1

    # Footer
    footer_y = 1024 - 42
    draw.line([45, footer_y - 8, 1024 - 45, footer_y - 8], fill="#D3CBC0", width=1)
    footer_text = "built with gemini-cli - make.fun bounty"
    footer_w = font_footer.getlength(footer_text)
    draw.text(((1024 - footer_w) / 2, footer_y), footer_text, fill="#777777", font=font_footer)

    img.save(output_path, "PNG")
    print(f"Successfully generated {output_path} (Improvement 2 applied)")

if __name__ == "__main__":
    generate_broadsheet()
