# 3D Plants — Release Notes

A lightweight 3D flowers & grass resource pack for Minecraft Java Edition, focused strictly on flowers and grass. Designed as a low-end-friendly supplement that layers over PBR base packs and works with ITRP shaders. See [README.md](README.md) and [LICENSE.md](LICENSE.md).

## Contents

- **3D flowers**: Dandelion, Poppy, Orchid, Allium, Azure Bluet, four Tulip variants, Oxeye Daisy, Cornflower, Lily of the Valley, Wither Rose, Torchflower, Pitcher Plant, plus two-block-tall Sunflower, Lilac, Rose Bush, and Peony, along with their potted variants.
- **3D held items**: Dandelion, Poppy, Orchid, Allium, Azure Bluet, the four Tulip variants (Red, Orange, White, Pink), Oxeye Daisy, Cornflower, Lily of the Valley, and Torchflower — 13 items — render as 3D models in hand, in the hotbar, and in item frames.
- **3D grass**: Short Grass, Tall Grass, Dead Grass, and Dead Bush, with multiple random shape variants.
- **Pure resource pack**: only the `minecraft` namespace; no mod prerequisites, no OptiFine, Continuity, EMF/ETF dependency. Does not alter sugar cane, pumpkins, crops, terrain, or building blocks, and does not globally override `dirt`, `podzol_top`, `flower_pot`, or `light_gray_terracotta`.

## Performance & Shaders

- **Low-end friendly**: replaces vanilla models and flower textures only, with zero extra render passes and vanilla cutout rendering. 24 models disable ambient occlusion; 82 models average ~18 cuboid elements / 60 faces; the entire pack is 142 files, ~148 KB, with no PBR normal/specular/parallax maps.
- **ITRP shader compatible**: works with Iris/Oculus 1.7+; 3D flowers participate in shader lighting and shadows. No PBR channels, so it does not conflict with LabPBR/FPBR base packs.
- **Base pack pairing**: made to layer over full PBR packs such as **Lingwu Concept (零雾构想)** or **Jiangyuan Scenery (江原绘景)**. Place this pack **above** the base pack in **Options → Resource Packs** so the 3D flowers take effect while the base pack's designs for sugar cane, pumpkins, and other blocks remain intact.

## Compatibility & Installation

- **Game versions**: Minecraft Java Edition 1.21–26.x (`pack_format: 34` + `supported_formats: [34, 64]` for 1.21–1.21.8; `min_format: 34` + `max_format: 104` for the 1.21.9+ validation; verified on 1.21.1). Versions below 1.21 show a "resource pack is newer" warning but can force-enable it, ignoring models for blocks that do not exist in that version.
- **Installation**: place `IcEcReam-3D-Plants.zip` as-is in your game directory's `resourcepacks` folder and enable it in **Options → Resource Packs**. No extraction needed.

## Verification & License

- 69 block models + 13 item models + 10 blockstates + 48 textures + `pack.mcmeta` + `pack.png` = 142 files; all parent, texture, and blockstate model references are valid, with no orphan files.
- Icon uses the vanilla snow block texture with a vanilla poppy overlaid; vanilla textures are copyright Mojang Studios.
- Licensed under **CC BY-NC 4.0** (non-commercial use, share, and adapt; keep the license and third-party copyright notice). See [LICENSE.md](LICENSE.md).
