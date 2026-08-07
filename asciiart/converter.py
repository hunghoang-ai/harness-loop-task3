from PIL import Image

DEFAULT_CHARSET = "@%#*+=-:. "


def image_to_ascii(path, width=80, charset=DEFAULT_CHARSET):
    image = Image.open(path).convert("L")
    original_width, original_height = image.size
    aspect_ratio = original_height / original_width
    height = max(1, round(width * aspect_ratio * 0.55))
    image = image.resize((width, height))

    scale = len(charset) - 1
    chars = [charset[pixel * scale // 255] for pixel in image.getdata()]

    rows = (
        "".join(chars[row_start : row_start + width])
        for row_start in range(0, len(chars), width)
    )
    return "\n".join(rows)
