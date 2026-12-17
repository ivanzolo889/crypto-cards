"""Рисует картинку-карточку для поста: заголовок, тип новости, источник и дата."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
FONT_BOLD = str(ROOT / "fonts" / "Inter-Bold.otf")
FONT_MED = str(ROOT / "fonts" / "Inter-Medium.otf")

W, H = 1080, 1350
PAD = 90
HANDLE = "@tam.syam.millioner"

# цвет акцента и подпись по типу источника
THEMES = {
    "regulator": ((255, 176, 59), "РЕГУЛЯТОРЫ"),
    "macro": ((94, 180, 255), "ЦЕНТРОБАНКИ"),
    "project": ((140, 120, 255), "ПРОТОКОЛЫ"),
    "issuer": ((38, 211, 150), "СТЕЙБЛКОИНЫ"),
    "exchange": ((255, 99, 132), "БИРЖИ"),
}


def wrap(draw: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        test = f"{line} {word}".strip()
        if draw.textlength(test, font=font) <= width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def render(headline: str, source: str, source_type: str, date: dt.date, out: Path) -> Path:
    accent, label = THEMES.get(source_type, ((200, 200, 200), "КРИПТО"))
    img = Image.new("RGB", (W, H), (12, 14, 22))
    draw = ImageDraw.Draw(img)

    # мягкий градиент сверху вниз
    for y in range(H):
        k = y / H
        draw.line([(0, y), (W, y)], fill=(int(12 + 14 * k), int(14 + 10 * k), int(22 + 26 * k)))
    # декоративное свечение в углу
    glow = Image.new("RGB", (W, H), accent)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse((W - 560, -420, W + 300, 440), fill=110)
    ImageDraw.Draw(mask).ellipse((-380, H - 300, 380, H + 380), fill=45)
    img.paste(glow, (0, 0), mask.filter(ImageFilter.GaussianBlur(160)))
    draw = ImageDraw.Draw(img)

    # плашка с темой
    f_label = ImageFont.truetype(FONT_BOLD, 34)
    tw = draw.textlength(label, font=f_label)
    draw.rounded_rectangle((PAD, PAD, PAD + tw + 56, PAD + 70), radius=35, fill=accent)
    draw.text((PAD + 28, PAD + 15), label, font=f_label, fill=(12, 14, 22))

    # заголовок: подбираем размер, чтобы влез
    box_w = W - 2 * PAD
    for size in (92, 84, 76, 68, 60, 54):
        f_head = ImageFont.truetype(FONT_BOLD, size)
        lines = wrap(draw, headline, f_head, box_w)
        line_h = int(size * 1.18)
        if len(lines) * line_h <= 720:
            break
    y = 300
    for line in lines:
        draw.text((PAD, y), line, font=f_head, fill=(245, 247, 252))
        y += line_h

    # низ: акцентная линия, источник, дата
    draw.rectangle((PAD, H - 230, PAD + 120, H - 222), fill=accent)
    f_src = ImageFont.truetype(FONT_MED, 40)
    draw.text((PAD, H - 190), f"Источник: {source}", font=f_src, fill=(220, 224, 235))
    draw.text((PAD, H - 130), date.strftime("%d.%m.%Y"), font=f_src, fill=(140, 146, 165))
    if HANDLE:
        hw = draw.textlength(HANDLE, font=f_src)
        draw.text((W - PAD - hw, H - 130), HANDLE, font=f_src, fill=accent)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=90)
    return out


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3], dt.date.today(), Path(sys.argv[4]))
