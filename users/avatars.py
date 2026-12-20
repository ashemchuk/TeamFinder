from io import BytesIO
from random import choice
from uuid import uuid4

from django.conf import settings
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont


COLORS = (
    'steelblue',
    'slateblue',
    'teal',
    'indianred',
    'darkcyan',
    'sienna',
    'slategray',
    'seagreen',
    'mediumpurple',
    'royalblue',
)

FONT_PATH = (
    settings.BASE_DIR / 'static/fonts'
    / 'Neue_Haas_Grotesk_Display_Pro_75_Bold.otf'
)


def generate_avatar(name):
    letter = name[0].upper()

    image = Image.new('RGB', (512, 512), choice(COLORS))
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(FONT_PATH, 260)

    draw.text(
        (256, 256),
        letter,
        font=font,
        fill='white',
        anchor='mm',
    )

    buffer = BytesIO()
    image.save(buffer, format='PNG')

    return ContentFile(buffer.getvalue(), name=f'{uuid4()}.png')
