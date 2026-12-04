# Research notes for a texture-making agent

Apply the notes below directly while drawing. The bibliography at the end records the sources for attribution and explicitly requested further research.

## Agent skills and AI workflows

| Source | Decision to borrow |
| --- | --- |
| smile-minecraft / minecraft-pixel-art and mc-asset | Use material-matched vanilla references. Separate palette roles and choose different review views for inventory cutouts and seamless faces. Count colors in the actual reference before choosing a budget. |
| hyfzero / indexed-pixel-art | Let the language model author a discrete matrix. Reject bad dimensions or indices and reopen the rendered file. Coordinate patches suit revisions. Use a Minecraft reference to choose transparency and palette. |
| MingfengHong / pixel-art-studio | Keep editable native sources, establish one representative piece, and review the family together. For item families, geometry and attachment points can carry identity across different colors. |
| abagames / generating-dot-assets | In a generated-raster workflow, inspect foreground isolation, crop, palette and native export as separate operations. Review the result after reduction. |
| PixelLab inpainting guide | Distinguish the visible context of an edit from the region receiving new paint. When prompting this workflow, describe the entire visible subject. Adapt mask polarity to the tool. |

These sources informed the workflow. The bundled helper is independent and runs locally with Pillow.

## Video study notes

### Making a Minecraft item with Plantkillable

The artist builds a green gem. These notes use the English captions and sampled frames showing the reference palette, colored planes, lighting and grayscale comparison.

- **0:27–1:37.** Compare existing gems and their changes in value, hue and saturation. The green example moves cool in shadow and warm in light. For an agent, sample the reference before proposing a ramp; the lesson's approximate color count describes a typical item, not a cap.
- **1:38–2:39.** Set orientation and footprint, then separate the major faces with temporary flat colors. Diamond and lapis illustrate how different shapes can distinguish objects in the same color family. Use a temporary plane map if a rendered object keeps looking flat.
- **2:40–3:56.** Place illumination on the visible planes. A continuous bright inner border can flatten a volumetric form. Adjust outline tones and sharpen highlights according to the surface.
- **3:57–4:22.** A small reflection on the far rim helps sell the gem's optical properties. Compare the result in grayscale. A matte leather cover calls for a different highlight treatment.

### Making a Minecraft block with Plantkillable

The English captions describe the construction of cobblestone bricks.

- **0:27–1:35.** Pick references for shape, material and palette independently. Decide how far apart the values should be by looking at the target material.
- **1:36–2:10.** Map brick heights and mortar with flat patches. Enable repeat on both axes during the rough layout, while moving a whole cluster is still easy.
- **2:10–4:09.** Account for the direction of light, relief, grain and reflectivity. Keep shadows responsive to the stone shapes and highlights appropriate to rough cobble.
- **4:41.** Judge the texture on a placed block. For a related ore or brick family, inspect it beside the host stone as well as against itself.

## Artist references translated into agent checks

- Establish a midtone, separate planes with light and shadow, then add the surface treatment. Scale the working grid only for inspection.
- Select an actual material for every visible part. A smooth metal edge and matte leather need different value transitions. Faithful's guide targets a 32× pack; use the material observations at 16×, not the enlargement rules.
- Mojang's Jasper Boerstra describes reducing antialiasing after players reported blurry textures and keeping style coherent across a pack. For a tiny sprite, first check the native boundary before adding intermediate shades.
- Judge adjacent color clusters and the negative space between them. Remove isolated pixels when they obscure the shape. Inspect the order of stair steps on diagonals.
- Concentrate wear where it explains the material and leave resting areas. Compare related icons at one projection and scale.

## Calibration case

A LimeSMP book revision illustrates two independent constraints. The reference was the Java 1.20.1 inventory book. A model-generated cover could match its angle while changing the internal shape of the paper. In the accepted direction, the script painted the cover on the native grid and preserved both the alpha silhouette and all 26 paper texels. The family used 13–15 visible colors; the black leather, folded steel and paper had different roles. These measurements belong to this case. Derive the mask and palette again for other references. Iron's Spells ’n Spellbooks provided construction references for the bindings.

## Bibliography

- [smile-minecraft / minecraft-pixel-art](https://github.com/smile-minecraft/mc-asset/blob/main/skills/minecraft-pixel-art/SKILL.md)
- [mc-asset](https://github.com/smile-minecraft/mc-asset/blob/main/skills/mc-asset/SKILL.md)
- [hyfzero / indexed-pixel-art](https://github.com/hyfzero/indexed-pixel-art/blob/main/SKILL.md)
- [MingfengHong / pixel-art-studio](https://github.com/MingfengHong/pixel-art-studio)
- [abagames / generating-dot-assets](https://github.com/abagames/agentic-gamedev-skills/blob/4ed8d751d08b5c1be14ccca02ce0b9a9bea60593/.agents/skills/generating-dot-assets/SKILL.md)
- [PixelLab inpainting guide](https://www.pixellab.ai/docs/options/inpainting)
- [CurseForge Academy item lesson](https://www.youtube.com/watch?v=9saINzV0ifQ)
- [CurseForge Academy block lesson](https://www.youtube.com/watch?v=FrXxMJ_C5ao)
- [Blockbench Minecraft Style Guide](https://www.blockbench.net/wiki/guides/minecraft-style-guide/#item-textures)
- [Faithful Texturing Guidelines](https://docs.faithfulpack.net/pages/textures/f32-texturing-guidelines)
- [Minecraft artist interview](https://www.minecraft.net/en-us/article/try-new-minecraft-textures)
- [Cure on Pixel Joint](https://pixeljoint.com/forum/forum_posts.asp?TID=11299)
- [Derek Yu on lines and volume](https://www.derekyu.com/makegames/pixelart.html)
- [SLYNYRD on texture](https://www.slynyrd.com/blog/2018/2/15/pixelblog-2-texture)
- [SLYNYRD on 16×16 item families](https://www.slynyrd.com/blog/2019/12/21/pixelblog-24-items)
- [Reference mod release](https://modrinth.com/mod/irons-spells-n-spellbooks/version/cBUZsds9)
