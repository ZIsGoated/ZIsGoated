"""Render discrete texels and review static Minecraft textures. Requires Python 3 and Pillow."""
import argparse
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps


def read_spec(path, base_path):
    spec = json.loads(path.read_text(encoding="utf-8"))
    width, height = spec["size"]
    if any(type(n) is not int or n < 1 for n in (width, height)):
        raise ValueError("size must contain two positive integers")
    rows = spec["rows"]
    if not isinstance(rows, list) or len(rows) != height:
        raise ValueError(f"expected {height} rows")
    palette = {".": (0, 0, 0, 0)}
    for key, value in spec["palette"].items():
        if len(key) != 1 or key in ".=" or key.isspace():
            raise ValueError(f"invalid palette key {key!r}")
        if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?", value):
            raise ValueError(f"invalid RGB or RGBA hex for {key!r}")
        rgba = value[1:] if len(value) == 9 else value[1:] + "ff"
        palette[key] = tuple(bytes.fromhex(rgba))
    if base_path:
        with Image.open(base_path) as base:
            if base.size != (width, height) or base.n_frames != 1:
                raise ValueError("base dimensions or frame count do not match the grid")
            image = base.convert("RGBA")
    else:
        image = Image.new("RGBA", (width, height))
    for y, row in enumerate(rows):
        if not isinstance(row, str) or len(row) != width:
            raise ValueError(f"row {y} must contain exactly {width} symbols")
        for x, key in enumerate(row):
            if key == "=" and base_path:
                continue
            if key not in palette:
                raise ValueError(f"unknown key {key!r} at ({x}, {y}); '=' needs --base")
            image.putpixel((x, y), palette[key])
    return image


def read_native(path, size):
    with path.open("rb") as stream:
        header = stream.read(26)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR" or header[24:26] != bytes((8, 6)):
        raise ValueError("expected an on-disk 8-bit RGBA PNG")
    with Image.open(path) as im:
        if im.format != "PNG" or im.size != size or im.n_frames != 1 or im.get_format_mimetype() == "image/apng":
            raise ValueError(f"expected one static PNG frame at {size}")
        im.verify()
    with Image.open(path) as im:
        return im.copy()


def check_reference(candidate, reference_path, same_alpha, protected_path):
    if not reference_path:
        if same_alpha or protected_path:
            raise ValueError("reference checks need --reference")
        return None
    with Image.open(reference_path) as src:
        if src.size != candidate.size or src.n_frames != 1:
            raise ValueError("reference dimensions or frame count mismatch")
        ref = src.convert("RGBA")
    if same_alpha and ref.getchannel("A").tobytes() != candidate.getchannel("A").tobytes():
        raise ValueError("alpha silhouette differs from reference")
    if protected_path:
        with Image.open(protected_path) as mask:
            if mask.mode not in ("1", "L") or mask.size != candidate.size or mask.n_frames != 1:
                raise ValueError("protection mask must be a matching binary grayscale image")
            mask = mask.convert("L")
        values = set(mask.getdata())
        if 255 not in values or not values <= {0, 255}:
            raise ValueError("protection mask needs white protected pixels and binary values")
        for i, (before, after, protected) in enumerate(zip(ref.getdata(), candidate.getdata(), mask.getdata())):
            if protected and before != after:
                raise ValueError(f"protected RGBA changed at ({i % ref.width}, {i // ref.width})")
    return ref


def preview(im, reference, tile):
    columns = [reference, im] if reference else [im]
    gray = ImageOps.grayscale(im).convert("RGBA")
    gray.putalpha(im.getchannel("A"))
    columns.append(gray)
    if tile:
        repeated = Image.new("RGBA", (im.width * 2, im.height * 2))
        for x in (0, im.width):
            for y in (0, im.height):
                repeated.paste(im, (x, y))
        columns.append(repeated)
    gap = 8
    widths = [image.width * 8 + image.width + 3 * gap for image in columns]
    row_height = max(image.height for image in columns) * 8 + 2 * gap
    sheet = Image.new("RGB", (sum(widths), row_height * 2))
    for row, bg in enumerate(("#d8d6cf", "#3d3d43")):
        y = row * row_height
        sheet.paste(bg, (0, y, sheet.width, y + row_height))
        x = gap
        for image, width in zip(columns, widths):
            big = image.resize((image.width * 8, image.height * 8), Image.Resampling.NEAREST)
            sheet.paste(big, (x, y + (row_height - big.height) // 2), big)
            sheet.paste(image, (x + big.width + gap, y + (row_height - image.height) // 2), image)
            x += width
    return sheet


def write_new(im, path):
    with path.open("xb") as out:
        im.save(out, format="PNG")


def audit(args):
    image = read_native(args.png, tuple(args.size))
    alpha = set(image.getchannel("A").getdata())
    if alpha == {0}:
        raise ValueError("empty image")
    if args.alpha == "opaque" and alpha != {255}:
        raise ValueError("opaque face contains transparency")
    if args.alpha == "cutout" and alpha != {0, 255}:
        raise ValueError("cutout requires both transparent and opaque pixels and no partial alpha")
    colors = len({rgba for rgba in image.getdata() if rgba[3]})
    if args.max_colors is not None and colors > args.max_colors:
        raise ValueError(f"{colors} visible RGBA colors exceed the specified budget")
    reference = check_reference(image, args.reference, args.same_alpha, args.protect)
    if args.preview:
        write_new(preview(image, reference, args.tile), args.preview)
    print(json.dumps({"size": image.size, "visible_colors": colors, "alpha_values": sorted(alpha)}))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    render = commands.add_parser("render", help="render a palette-key grid to a new PNG")
    render.add_argument("spec", type=Path)
    render.add_argument("png", type=Path)
    render.add_argument("--base", type=Path)
    check = commands.add_parser("check", help="audit a native PNG and optionally make a review sheet")
    check.add_argument("png", type=Path)
    check.add_argument("--size", type=int, nargs=2, default=(16, 16), metavar=("W", "H"))
    check.add_argument("--alpha", choices=["cutout", "opaque", "preserve"], required=True)
    check.add_argument("--reference", type=Path)
    check.add_argument("--same-alpha", action="store_true")
    check.add_argument("--protect", type=Path, metavar="MASK")
    check.add_argument("--max-colors", type=int)
    check.add_argument("--preview", type=Path)
    check.add_argument("--tile", action="store_true", help="add a two-by-two repeat to the preview")
    args = cli.parse_args()
    try:
        if args.command == "render":
            im = read_spec(args.spec, args.base)
            write_new(im, args.png)
        else:
            audit(args)
    except (OSError, ValueError, TypeError, AttributeError, KeyError, SyntaxError) as err:
        cli.exit(1, f"{err}\n")


if __name__ == "__main__":
    main()
