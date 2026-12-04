# Agent recipes

## Exact-grid drawing

Use Pillow 9.1 or newer with the bundled `scripts/texels.py`. Work in a scratch directory; pass paths to the helper from its installed skill directory. Outputs are new files. A grid declares its size, a single-character palette and one string per row. `.` means transparent, `=` copies the corresponding base texel. Colors accept `#RRGGBB` or `#RRGGBBAA`. Coordinates start at the top left. The renderer rejects malformed rows and unknown keys.

### A book-cover edit you can run

Extract `assets/minecraft/textures/item/book.png` from the Minecraft Java **1.20.1** client JAR as `book.png`. The following small example makes a bronze fastening and its shadow. It illustrates data encoding and protection; a full painted cover uses more of the surface. Re-evaluate the coordinates for another source.

```python
import json
from pathlib import Path
from PIL import Image

rows = [list("=" * 16) for _ in range(16)]
for y, x, stroke in [(5, 9, "hg"), (6, 9, "sgg"), (7, 10, "sg")]:
    rows[y][x:x + len(stroke)] = stroke

spec = {
    "size": [16, 16],
    "palette": {"s": "#594027", "g": "#A67B49", "h": "#D0AE76"},
    "rows": ["".join(row) for row in rows],
}
Path("clasp.json").write_text(json.dumps(spec), encoding="utf-8")

# Allowed paint region comes from the brief, independently of the output image.
# White protects the original texel; black permits editing.
mask = Image.new("L", (16, 16), 255)
for y, span in [(5, range(9, 11)), (6, range(9, 12)), (7, range(10, 12))]:
    for x in span:
        mask.putpixel((x, y), 0)
mask.save("protected.png")
```

```sh
python3 "$SKILL_DIR/scripts/texels.py" render clasp.json clasp.png --base book.png
python3 "$SKILL_DIR/scripts/texels.py" check clasp.png --alpha cutout --reference book.png --same-alpha --protect protected.png --preview review.png
```

For a new item, author the same grid with transparent background cells and omit the base. For a host-stone variant, a protection mask can lock the host border while allowing new mineral clusters inside. For an opaque tile run `check tile.png --alpha opaque --tile --preview tile-review.png`. Preview columns are reference (if provided), candidate, grayscale, and repeat (if requested). The small copy next to each enlargement is 1:1. Rerendering an unchanged spec should produce identical decoded pixels.

## Image-model brief

Choose references the model can actually see. Give each image one job. Example:

> Make one closed, charcoal-leather inventory book for Minecraft Java. Reference A sets the book angle, spine position, page thickness and transparent margin. Reference B sets the appearance of folded iron. Replace the cover with matte charcoal and two fitted metal corner guards. Light catches the top lip of each guard. Leave the central leather quiet. Design for a real 16×16 RGBA cutout with one grid and a medium palette. Keep the background transparent. Exclude cast shadows outside the item, text and extra sigils.

For an inpainting tool, describe the whole object and then name the editable region. Read that tool's mask convention. Save a lossless base. If exact preservation is required, restore protected texels from the base and compare them after export. A prompt or fixed seed does not enforce geometry. For a tile, change the brief to one flat edge-to-edge face and specify the host material and neighboring tiles.

If a generator returns a large raster, find the intended tile bounds and grid phase before reducing. Inspect row widths, the silhouette and a recognizable feature. Use a whole-cell sample and palette remapping without dithering when they preserve those features. If there is no coherent grid, use the result as a concept. Redraw at native size when the requested workflow allows it, or make a targeted regeneration when it requires a model.

## Turn criticism into a local edit

| User observation | What to inspect | Smallest useful intervention |
| --- | --- | --- |
| Pixels look like drips | Compare alpha, then the stepped boundary between adjacent materials | Restore the protected boundary; move the offending highlight back onto the face |
| Pages have lost their shape | Compare the paper and board lip under a mask even when the silhouette matches | Copy both from the source and limit paint to the cover plane |
| The item is flat | Hide decoration and inspect a grayscale native copy | Separate two visible planes and use a short contact shadow at their joint |
| The emblem is a blob | Squint at the gap inside or beside the motif | Reopen that gap; merge neighboring midtones |
| Variants read as recolors | Compare the family in grayscale at slot scale | Change how the binding is constructed or where the hardware attaches |
| A tiled wall shows a stripe | Inspect a repeated patch and offset it by half a tile | Repair the crossing clusters and vary the placement of dominant marks |
