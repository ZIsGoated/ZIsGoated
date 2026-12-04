---
name: minecraft-texture-art
description: Draw, revise, or review vanilla-style Minecraft Java item sprites and block-face textures on their native pixel grid. Use for scripted pixel art, reference-locked edits, image-model briefs, and texture families for mods or resource packs.
---

# Minecraft texture art

Make the deliverable a native game texture. Choose the rendering method from the request and the project's rules. When the method is open and the user wants exact 16×16 geometry, use an editable grid or a small script. The agent makes the artistic decisions; the renderer assigns one final RGBA value per texel. An image model is also a useful route for open-ended art or when specifically requested.

## Use local sources while drawing

For ordinary texture creation, edits and review, use the supplied images, project assets, installed client or mod JARs, and the bundled [art and video notes](references/research-notes.md). The notes contain the techniques directly. Follow external links, search for tutorials or retrieve videos and transcripts only when the user explicitly requests research. If exact geometry depends on a missing reference, ask for the source image or its local path.

## Establish the target

- Identify the game version, the asset actually sampled by the model, its dimensions and its alpha behavior. A book inventory icon, an open-book GUI and an entity UV sheet have different layouts. For a UV sheet, animation or GUI, retain its existing layout and use an appropriate workflow.
- Inspect the matching client JAR or the supplied source. Pick one reference for geometry and another for material if useful. Mark each as **edit target**, **shape reference**, or **material reference**. For a named mod's whole family, resolve its item models and overrides, check variants and animation frames, and state the version and scope.
- Turn the brief into concrete decisions: the angle and footprint, the protected parts, the material that carries the design, the one feature that must read in a slot, and the form of delivery. If a representative sprite has been accepted, use its actual file as the baseline for the family.

## Draw

1. At native scale, block in the silhouette and the largest visible planes. For a book these may be spine, upper board, paper and lower board. For a gem they may be distinct facets. In an exact edit, start from the reference pixels and restrict paint to an explicit editable region. An identical alpha silhouette alone cannot protect an internal page edge.
2. Assign tones by material role: base, form shadow, lit plane, optional accent. Sample a neighboring vanilla asset to set the useful contrast range. Keep a shared viewing angle and lighting direction across a family. Give each subtype an identifiable construction such as a clasp, folded cap, inset stone or cracked plate. Use the user's palette budget when specified.
3. Put the highlight on the plane that catches light, usually the upper left in a vanilla item. Give matte surfaces broad, low-contrast wear. Give polished edges a short bright reflection adjacent to a darker face. On a tiny crystal, separate two facets before adding a glint. A single bright texel can be a rivet when the surrounding strap explains it.
4. Keep deliberate empty space. Shape the dark opening under a wave crest or between ice plates as carefully as the bright material. A plain travel book can have an unmarked panel. Follow the existing staircase on straight diagonals; inspect accidental one-pixel hooks that can read as drips.
5. For a block face, draw a flat tile at the target resolution. Establish material or height regions first. Compare it in a 2×2 repeat and beside a neighboring host texture. A seam can be a continuous stripe or a conspicuous repeated motif even if opposite edge colors match. Require identical perimeter pixels only when the brief calls for it.

Use [agent recipes](references/agent-recipes.md) for a runnable grid, masked edits, image-model prompt templates and defect-specific corrections.

## Review the output

- Reopen the saved PNG. Verify its on-disk format, dimensions, single frame and intended transparency. For a shape lock, compare every alpha value with the reference. For an internal lock, separately compare RGBA under a protection mask constructed from the reference or the brief.
- Use the bundled Pillow helper when useful. From the skill directory run `python3 scripts/texels.py check candidate.png --alpha cutout --preview review.png`. For blocks use `--alpha opaque --tile`, or `--alpha preserve` for intentional translucent pixels. Supply `--size W H` when the target is not 16×16.
- **Open the review image.** It shows the candidate at ×8 and 1:1 on light and dark backgrounds, plus a grayscale view. With a reference, compare them side by side. Check whether the material reads and the critical negative space stays open in the small view. A passing validator establishes file properties; visual judgment establishes readability.
- For a batch, inspect one representative at slot size before extending it, then inspect the set together. If a pilot already exists, go straight to the remaining designs. When integrating, use the project's normal in-game review and verify the model actually selects the texture. For preview-only work, deliver the native PNG and the comparison in the requested location.
