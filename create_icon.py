from pathlib import Path
from PIL import Image, ImageDraw

folder = (
    Path(__file__).resolve().parent
    / "assets"
    / "icons"
)

folder.mkdir(parents=True, exist_ok=True)

image = Image.new(
    "RGBA",
    (512, 512),
    (0, 0, 0, 0)
)

draw = ImageDraw.Draw(image)

# Background

draw.rounded_rectangle(
    (10, 10, 502, 502),
    radius=110,
    fill="#0b1120"
)

# Clipboard

draw.rounded_rectangle(
    (105, 95, 407, 440),
    radius=40,
    fill="#6366f1"
)

# Clipboard clip

draw.rounded_rectangle(
    (185, 55, 327, 130),
    radius=20,
    fill="#a5b4fc"
)

# Task checklist

for y in [185, 265, 345]:

    draw.line(
        [
            (145, y),
            (165, y + 20),
            (200, y - 20)
        ],
        fill="#34d399",
        width=15,
        joint="curve"
    )

    draw.rounded_rectangle(
        (225, y - 8, 365, y + 8),
        radius=8,
        fill="#ffffff"
    )

# Save PNG icon

image.save(folder / "taskflow.png")

# Save Windows ICO

image.save(
    folder / "taskflow.ico",
    sizes=[
        (16, 16),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256)
    ]
)

print("TaskFlow Pro icons created successfully!")