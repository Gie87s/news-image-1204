#!/usr/bin/env python3
from PIL import Image, ImageDraw
from build_image import STORIES, draw_card, CARD_W, CARD_H, get_fonts

def verify():
    font_reg, font_bold, font_headline, font_masthead, font_subtitle, font_chip, font_footer = get_fonts()
    all_pass = True
    
    for i, story in enumerate(STORIES):
        img = Image.new("RGB", (CARD_W, CARD_H), "#FFFFFF")
        draw = ImageDraw.Draw(img)
        content_height = draw_card(draw, 0, 0, CARD_W, CARD_H, story, font_reg, font_bold, font_headline, font_chip)
        
        # Check if content fits within CARD_H
        if content_height <= CARD_H:
            print(f"Card {i+1} ({story['region']}): PASS (height: {content_height}px / {CARD_H}px)")
        else:
            print(f"Card {i+1} ({story['region']}): FAIL (overflow: height {content_height}px > {CARD_H}px)")
            all_pass = False
            
    if not all_pass:
        print("Layout verification failed.")
        exit(1)
    else:
        print("All 6 cards passed layout verification successfully.")

if __name__ == "__main__":
    verify()
