from io import BytesIO
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image


SHORTCODES = [
    "Dg2iFRvItMJ",
    "DgvmlGmhDKK",
    "DfrzUPLoQHK",
    "DbksLWyISCV",
    "Dbh2JI2odmo",
    "Df15AURodpC",
    "Df9t8pYIo4G",
]

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "images" / "video-thumbnails"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0 Safari/537.36"
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for index, shortcode in enumerate(SHORTCODES, start=1):
        source_url = f"https://www.instagram.com/p/{shortcode}/media/?size=l"
        request = Request(
            source_url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
                "Referer": "https://www.instagram.com/",
            },
        )
        with urlopen(request, timeout=30) as response:
            image = Image.open(BytesIO(response.read())).convert("RGB")
            image.thumbnail((1200, 1600), Image.Resampling.LANCZOS)
            output_path = OUTPUT_DIR / f"reel-{index:02d}.jpg"
            image.save(
                output_path,
                "JPEG",
                quality=88,
                optimize=True,
                progressive=True,
            )
            print(f"{shortcode} -> {output_path.name} ({image.width}x{image.height})")


if __name__ == "__main__":
    main()
