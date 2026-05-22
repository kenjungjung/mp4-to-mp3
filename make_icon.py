"""Generate app icons for Windows (.ico) and macOS (.icns)."""
import struct
import sys
import zlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def draw_icon(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background circle
    margin = size // 12
    draw.ellipse([margin, margin, size - margin, size - margin], fill=(41, 98, 255))

    # Music note shape
    s = size / 64  # scale factor (base design at 64px)
    # Note head (filled circle)
    nx, ny, nr = 20 * s, 44 * s, 7 * s
    draw.ellipse([nx - nr, ny - nr, nx + nr, ny + nr], fill="white")
    # Note stem
    sx = nx + nr - s
    draw.rectangle([sx, ny - 26 * s, sx + 3 * s, ny - nr], fill="white")
    # Note flag
    draw.polygon(
        [
            (sx + 3 * s, ny - 26 * s),
            (sx + 18 * s, ny - 18 * s),
            (sx + 3 * s, ny - 14 * s),
        ],
        fill="white",
    )

    # "MP3" label
    label_size = max(8, size // 6)
    try:
        font = ImageFont.truetype("arial.ttf", label_size)
    except Exception:
        font = ImageFont.load_default()

    text = "MP3"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((size / 2 - tw / 2, size * 0.72 - th / 2), text, fill="white", font=font)

    return img


def make_ico(path: Path) -> None:
    sizes = [16, 32, 48, 64, 128, 256]
    images = [draw_icon(s) for s in sizes]
    images[0].save(
        path,
        format="ICO",
        sizes=[(s, s) for s in sizes],
        append_images=images[1:],
    )
    print(f"Created {path}")


def make_icns(path: Path) -> None:
    """Build a minimal .icns file from PNG frames."""
    ICON_TYPES = [
        ("is32", 16),
        ("il32", 32),
        ("ih32", 48),
        ("it32", 128),
        ("ic08", 256),
        ("ic09", 512),
        ("ic10", 1024),
    ]

    frames = []
    for type_code, size in ICON_TYPES:
        img = draw_icon(size)
        import io
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        png_bytes = buf.getvalue()
        frames.append((type_code.encode(), png_bytes))

    # Build icns binary
    total_size = 8  # header
    for code, data in frames:
        total_size += 8 + len(data)

    with open(path, "wb") as f:
        f.write(b"icns")
        f.write(struct.pack(">I", total_size))
        for code, data in frames:
            f.write(code)
            f.write(struct.pack(">I", 8 + len(data)))
            f.write(data)

    print(f"Created {path}")


if __name__ == "__main__":
    assets = Path("assets")
    assets.mkdir(exist_ok=True)
    make_ico(assets / "icon.ico")
    make_icns(assets / "icon.icns")
    print("Icons generated successfully.")
