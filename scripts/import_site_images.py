from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parent.parent

SOURCES = [
    (
        Path(r"D:\18. 旅游创业\网站素材\微信图片_20261213144833_9858_8.jpg"),
        ROOT / "images" / "plan-my-trip-hero.jpg",
    ),
    (
        Path(r"D:\18. 旅游创业\网站素材\微信图片_20261213144832_9857_8.jpg"),
        ROOT / "images" / "policy-hero-section.jpg",
    ),
    (
        Path(r"D:\18. 旅游创业\广州\广州塔2.jpeg"),
        ROOT / "images" / "guangzhou-tower-day.jpg",
    ),
    (
        Path(r"D:\18. 旅游创业\网站素材\微信图片_20261213155859_9881_8.png"),
        ROOT / "images" / "gulongxia-lantern.jpg",
    ),
    (
        Path(r"D:\18. 旅游创业\网站素材\微信图片_20261213155841_9880_8.png"),
        ROOT / "images" / "foshan-destination.jpg",
    ),
    (
        Path(r"D:\18. 旅游创业\网站素材\微信图片_20261213143952_9849_8.jpg"),
        ROOT / "images" / "stories-cover.jpg",
    ),
    (
        Path(r"C:\Users\单傲\Downloads\downloaded-image (1).jpeg"),
        ROOT / "images" / "guangzhou-river-panorama.jpg",
    ),
    (
        Path(r"D:\18. 旅游创业\深圳\深圳天文台.jpeg"),
        ROOT / "images" / "video-hero-observatory.jpg",
    ),
]


def main() -> None:
    for source_path, output_path in SOURCES:
        if not source_path.exists():
            raise FileNotFoundError(f"Missing source image: {source_path}")

        with Image.open(source_path) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            image.thumbnail((2000, 2000), Image.Resampling.LANCZOS)
            image.save(
                output_path,
                "JPEG",
                quality=89,
                optimize=True,
                progressive=True,
            )
            print(f"{source_path.name} -> {output_path.name} ({image.width}x{image.height})")


if __name__ == "__main__":
    main()
