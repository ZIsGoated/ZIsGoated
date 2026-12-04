# Minecraft Texture Art

An AI skill for creating and editing Minecraft Java item sprites and block textures at their native pixel size.

## What it does

- Draws original textures from scratch, including 16×16 sprites.
- Edits selected parts of a texture while preserving the other pixels.
- Checks PNG dimensions and transparency, and makes actual-size and tiled previews.

## How to use it

If your assistant supports skills, install this repository using its usual skill setup. In a regular chat, share [SKILL.md](SKILL.md) and describe the texture you want. Include a reference image when the result needs to match a shape, palette, or style. If the assistant asks for a linked reference or script, share that file too.

The optional [PNG helper](scripts/texels.py) requires Python 3 and Pillow.

## Example prompt

> Use Minecraft Texture Art to draw an original 16×16 void shard for Minecraft Java. Give it an asymmetrical black silhouette, two visible facets, and a thin purple crack. Export a transparent PNG and show it at actual size.
