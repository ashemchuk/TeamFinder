from io import BytesIO
from random import choice
from uuid import uuid4

from django.conf import settings
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont

from core.constants import AVATAR_FONT_SIZE, AVATAR_SIZE

COLORS = (
    "steelblue",
    "slateblue",
    "teal",
    "indianred",
    "darkcyan",
    "sienna",
    "slategray",
    "seagreen",
    "mediumpurple",
    "royalblue",
)

FONT_PATH = (
    settings.BASE_DIR / "static/fonts" / "Neue_Haas_Grotesk_Display_Pro_75_Bold.otf"
)


def generate_avatar(name):
    letter = name[0].upper()

    image = Image.new("RGB", (AVATAR_SIZE, AVATAR_SIZE), choice(COLORS))
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(FONT_PATH, AVATAR_FONT_SIZE)
    center = AVATAR_SIZE // 2

    draw.text(
        (center, center),
        letter,
        font=font,
        fill="white",
        anchor="mm",
    )

    buffer = BytesIO()
    image.save(buffer, format="PNG")

    return ContentFile(buffer.getvalue(), name=f"{uuid4()}.png")
