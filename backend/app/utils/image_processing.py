from io import BytesIO
from pathlib import Path
from uuid import uuid4

from PIL import Image, ImageOps

IMAGE_DIR_PATH = Path("static/uploads/logos")


def process_image(content: bytes) -> str:
    # we will first check if the directory exists
    IMAGE_DIR_PATH.mkdir(exist_ok=True, parents=True)

    # we will open the image as bytes
    with Image.open(BytesIO(content)) as original:
        img = ImageOps.exif_transpose(original)

        # we will crop the image
        image = ImageOps.fit(
            img,
            (
                300,
                300,
            ),
            method=Image.Resampling.LANCZOS,
        )

        # we will check the image mode here
        if image.mode in ("RGBA", "P", "L"):
            image = image.convert("RGB")

        # we will create a unie filename here

        filename = f"{uuid4().hex}.jpg"
        filepath = IMAGE_DIR_PATH / filename

        # we will save the image here
        image.save(filepath, "JPEG", quality=85, optimize=True)

    return filename


def delete_profile_image(filename: str | None) -> None:

    if filename is None:
        return

    filepath = IMAGE_DIR_PATH / filename

    if filepath.exists():
        filepath.unlink()
