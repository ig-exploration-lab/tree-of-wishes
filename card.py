import math
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FOREST = "#10251F"
GOLD = "#D7B778"
GOLD_LIGHT = "#EDCF91"
IVORY = "#F6EDD9"

BASE_DIR = Path(__file__).resolve().parent


def get_font(size, serif=False, signature=False):

    if signature:
        name = BASE_DIR / "fonts" / "Allura-Regular.ttf"
    elif serif:
        name = "DejaVuSerif.ttf"
    else:
        name = "DejaVuSans.ttf"

    try:
        return ImageFont.truetype(str(name), size)
    except OSError:
        if signature:
            try:
                return ImageFont.truetype(
                    "DejaVuSerif-Italic.ttf", size
                )
            except OSError:
                pass

        return ImageFont.load_default(size=size)


def generate_card(wish, recipient="friend", sender="Isabelly Gomes"):

    image = Image.new("RGB", (1200, 790), FOREST)
    draw = ImageDraw.Draw(image)

    # Gold frame
    draw.rounded_rectangle(
        (30, 30, 1170, 770),
        radius=20,
        outline=GOLD,
        width=2
    )

    def center(
        text, y, size,
        color=IVORY,
        serif=False,
        signature=False
    ):

        font = get_font(size, serif, signature)

        while draw.textlength(text, font=font) > 1020 and size > 16:
            size -= 2
            font = get_font(size, serif, signature)

        draw.text(
            (600, y),
            text,
            fill=color,
            font=font,
            anchor="mm"
        )

    # Christmas star
    # Draw a golden five-point star
    cx = draw._image.width / 2
    cy = 83

    points = []
    for i in range(10):
        angle = math.radians(-90 + i * 36)
        radius = 30 if i % 2 == 0 else 13
        points.append((
            cx + radius * math.cos(angle),
            cy + radius * math.sin(angle)
        ))

    draw.polygon(points, fill=GOLD_LIGHT)

    # Heading
    center("A LITTLE WISH FOR 2027", 145, 28, GOLD)

    # Greeting
    center(
        f"Dear {recipient or 'friend'},",
        193, 40, IVORY, True
    )

    center("My wish for you is", 239, 29)

    # Main wish
    center(
        wish["title"],
        303, 76, GOLD_LIGHT, True
    )

    # Wish message
    def wrap_message(text, size):

        font = get_font(size, serif=True)
        lines = []
        current = ""

        for word in text.split():
            test = f"{current} {word}".strip()

            if draw.textlength(test, font=font) > 1000 and current:
                lines.append(current)
                current = word
            else:
                current = test

        if current:
            lines.append(current)

        return lines

    message_size = 34
    lines = wrap_message(wish["message"], message_size)

    while len(lines) > 3 and message_size > 18:
        message_size -= 2
        lines = wrap_message(wish["message"], message_size)

    line_spacing = message_size + 6
    start_y = 389 - (len(lines) - 1) * line_spacing / 2

    for i, line in enumerate(lines):
        center(
            line,
            start_y + i * line_spacing,
            message_size,
            IVORY,
            True
        )

    # Gold divider
    draw.line(
        (80, 455, 1120, 455),
        fill=GOLD,
        width=2
    )

    # Christmas greetings
    center(
        "Merry Christmas & Happy 2027",
        508, 32, GOLD
    )

    center("With warm wishes,", 545, 28)

    # Handwritten signature
    center(
        sender or "Isabelly Gomes",
        598, 56, GOLD,
        signature=True
    )

    # Personal identity
    center(
        "A tech enthusiast. A restless mind.",
        645, 22, IVORY
    )

    # Personal website
    center(
        "isabellygomes.com",
        690, 23, GOLD
    )

    # Export card as PNG
    buffer = BytesIO()
    image.save(buffer, format="PNG")

    return buffer.getvalue()