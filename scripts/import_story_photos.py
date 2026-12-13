from pathlib import Path

from PIL import Image, ImageOps


SOURCE_DIR = Path(r"D:\18. 旅游创业\网站素材")
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "images" / "stories"

PHOTOS = [
    "微信图片_20261213145433_9860_8.jpg",
    "微信图片_20261213145434_9861_8.jpg",
    "微信图片_20261213145435_9862_8.jpg",
    "微信图片_20261213145436_9863_8.jpg",
    "微信图片_20261213145438_9865_8.jpg",
    "微信图片_20261213145439_9866_8.jpg",
    "微信图片_20261213151638_9867_8.jpg",
    "微信图片_20261213151712_9868_8.jpg",
    "微信图片_20261213151749_9869_8.jpg",
    "微信图片_20261213151820_9870_8.jpg",
    "微信图片_20261213151900_9871_8.jpg",
]


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for index, source_name in enumerate(PHOTOS, start=1):
        source_path = SOURCE_DIR / source_name
        if not source_path.exists():
            raise FileNotFoundError(f"Missing source photo: {source_path}")

        with Image.open(source_path) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            image.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
            output_path = OUTPUT_DIR / f"story-{index:02d}.jpg"
            image.save(
                output_path,
                "JPEG",
                quality=87,
                optimize=True,
                progressive=True,
            )
            print(f"{source_name} -> {output_path.name} ({image.width}x{image.height})")

    collage_width, collage_height, gap = 1600, 1200, 8
    cell_width = (collage_width - gap) // 2
    cell_height = (collage_height - gap) // 2
    collage = Image.new("RGB", (collage_width, collage_height), "#F7F3EA")
    collage_photos = ["story-01.jpg", "story-10.jpg", "story-06.jpg", "story-07.jpg"]
    positions = [
        (0, 0),
        (cell_width + gap, 0),
        (0, cell_height + gap),
        (cell_width + gap, cell_height + gap),
    ]

    for photo_name, position in zip(collage_photos, positions):
        with Image.open(OUTPUT_DIR / photo_name) as photo:
            fitted = ImageOps.fit(
                photo.convert("RGB"),
                (cell_width, cell_height),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.42),
            )
            collage.paste(fitted, position)

    collage_path = OUTPUT_DIR / "story-collage.jpg"
    collage.save(
        collage_path,
        "JPEG",
        quality=88,
        optimize=True,
        progressive=True,
    )
    print(f"Collage -> {collage_path.name} ({collage_width}x{collage_height})")


if __name__ == "__main__":
    main()
