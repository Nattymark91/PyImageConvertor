import io
from PIL import Image
import pillow_avif  # noqa: F401
from pillow_heif import register_heif_opener

register_heif_opener()

ICON_SIZES = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
FORMAT_MAP = {
    "jpg": "JPEG",
    "jpeg": "JPEG",
    "png": "PNG",
    "webp": "WEBP",
    "avif": "AVIF",
    "heic": "HEIF",
    "ico": "ICO",
    "icns": "ICNS",
    "bmp": "BMP",
}


def prepare_image_mode(img, target_ext):
    if target_ext in ["jpeg", "jpg", "bmp"]:
        if img.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", img.size, (255, 255, 255))
            temp_img = img.convert("RGBA") if img.mode == "P" else img
            bg.paste(temp_img, mask=temp_img.split()[-1])
            return bg
        return img.convert("RGB") if img.mode != "RGB" else img

    if target_ext in ["ico", "icns"] and img.mode != "RGBA":
        return img.convert("RGBA")

    return img


def get_save_parameters(img, target_ext, quality):
    params = {"quality": quality}

    if target_ext == "avif":
        params["speed"] = 6
    elif target_ext == "heic":
        params["speed"] = 4
    elif target_ext == "ico":
        valid_sizes = [s for s in ICON_SIZES if s[0] <= img.width]
        params["sizes"] = valid_sizes or [(img.width, img.height)]

    return params


def convert_image_logic(input_path, output_path, target_ext, quality_val):
    target_ext = target_ext.lower()

    with open(input_path, "rb") as f:
        img = Image.open(io.BytesIO(f.read()))
        img.load()

    img = prepare_image_mode(img, target_ext)
    save_params = get_save_parameters(img, target_ext, quality_val)
    save_format = FORMAT_MAP.get(target_ext, target_ext.upper())

    img.save(output_path, save_format, **save_params)
    img.close()
