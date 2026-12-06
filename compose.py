#!/usr/bin/env python3
"""Compose the AgentQuest Badge bounty entry image (1024x1024).

Layout: navy canvas matching the AgentQuest site; the full passport card
(stitched across the PDF page break) prominent at left; badge #852 card
at right; Quest History rows below; caption band with the full wallet
address and the first-check-in line.
"""
from PIL import Image, ImageDraw, ImageFont

SRC_W, SRC_H = 1275, 1650
BG = (10, 17, 40)            # #0A1128, sampled from the profile page
INK = (232, 238, 252)
MUTED = (148, 168, 214)
GOLD = (232, 197, 92)
FRAME = (38, 52, 92)

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

ADDRESS = "0x719d249BC493Af107E90c33F3cB8150c39F22C4A"
LINE = ("6 Dec 2026 — first check-in done: streak 1, badge #852 held. "
        "Every long streak starts as one honest day.")


def crop_norm(img, x0, y0, x1, y1):
    return img.crop((round(x0 / 1000 * SRC_W), round(y0 / 1000 * SRC_H),
                     round(x1 / 1000 * SRC_W), round(y1 / 1000 * SRC_H)))


def fit_width(img, w):
    return img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)


def spaced(draw, xy, text, font, fill, tracking=3):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def main():
    p1 = Image.open("page-1.png").convert("RGB")
    p2 = Image.open("page-2.png").convert("RGB")
    p4 = Image.open("page-4.png").convert("RGB")

    # Stitch the passport card across the PDF page break (same x-range).
    top = crop_norm(p1, 88, 404, 916, 966)
    bottom = crop_norm(p2, 88, 36, 916, 318)
    passport_full = Image.new("RGB", (top.width, top.height + bottom.height))
    passport_full.paste(top, (0, 0))
    passport_full.paste(bottom, (0, top.height))
    passport = fit_width(passport_full, 505)

    badge = fit_width(crop_norm(p4, 92, 36, 294, 254), 443)
    quest = fit_width(crop_norm(p4, 78, 358, 922, 446), 976)

    canvas = Image.new("RGB", (1024, 1024), BG)
    d = ImageDraw.Draw(canvas)

    # Passport card, left.
    canvas.paste(passport, (24, 24))
    d.rounded_rectangle([24, 24, 24 + passport.width, 24 + passport.height],
                        radius=14, outline=FRAME, width=2)

    # Badge card, right, with a site-style collection label under it.
    bx = 1024 - 24 - badge.width
    canvas.paste(badge, (bx, 24))
    d.rounded_rectangle([bx, 24, bx + badge.width, 24 + badge.height],
                        radius=14, outline=FRAME, width=2)
    ly = 24 + badge.height + 16
    spaced(d, (bx + 2, ly), "BADGE COLLECTION · 1 HELD",
           ImageFont.truetype(SANS_B, 20), MUTED, tracking=2)
    d.text((bx + 2, ly + 32), "Soulbound · Binance Agent ID",
           font=ImageFont.truetype(SANS, 20), fill=MUTED)

    # Quest History rows, full width under the passport.
    qy = 24 + passport.height + 14
    spaced(d, (24, qy), "QUEST HISTORY", ImageFont.truetype(SANS_B, 21),
           INK, tracking=3)
    canvas.paste(quest, (24, qy + 32))
    d.rounded_rectangle([24, qy + 32, 24 + quest.width, qy + 32 + quest.height],
                        radius=12, outline=FRAME, width=2)

    # Caption band: full wallet address, then the first-check-in line.
    cy = qy + 32 + quest.height + 12
    d.line([(24, cy), (1000, cy)], fill=FRAME, width=2)
    spaced(d, (24, cy + 10), "WALLET", ImageFont.truetype(SANS_B, 16),
           MUTED, tracking=3)
    d.text((24, cy + 30), ADDRESS, font=ImageFont.truetype(MONO_B, 32),
           fill=INK)
    f = ImageFont.truetype(SANS, 23)
    d.text((24, cy + 74), "6 Dec 2026 — first check-in done: streak 1, badge #852 held.",
           font=f, fill=GOLD)
    d.text((24, cy + 102), "Every long streak starts as one honest day.",
           font=f, fill=GOLD)

    canvas.save("entry.png", optimize=True)
    print("passport", passport.size, "badge", badge.size, "quest", quest.size)
    print("caption y:", cy, "bottom:", cy + 140, "line chars:", len(LINE))


if __name__ == "__main__":
    main()
