# 3D Plants — Release Notes (v1.1.0)

A lightweight 3D flowers & grass resource pack for Minecraft Java Edition, focused strictly on flowers and grass. Designed as a low-end-friendly supplement that layers over PBR base packs and was tested with iterationRP (ITRP) shaders. See [README.md](README.md) and [LICENSE](LICENSE).

> Unofficial note: this pack is not affiliated with or endorsed by the iterationRP / iterationT author, and contains no shader files. The v1.1.0 asset was rebuilt on 2026-12-26 with bundled `LICENSE`, `LICENSE-SUMMARY.md` and `CREDITS.md`; earlier downloads of the old asset lacked them. Rebuild with `scripts/pack_release.py` before any future repost.

## Contents

- **3D flowers**: Dandelion, Poppy, Orchid, Allium, Azure Bluet, four Tulip variants, Oxeye Daisy, Cornflower, Lily of the Valley, Wither Rose, Torchflower, Pitcher Plant, plus two-block-tall Sunflower, Lilac, Rose Bush, and Peony, along with their potted variants.
- **3D held items**: 25 flowers and plants — Dandelion, Poppy, Orchid, Allium, Azure Bluet, the four Tulip variants (Red, Orange, White, Pink), Oxeye Daisy, Cornflower, Lily of the Valley, Torchflower, Wither Rose, Dead Bush, Cactus Flower, Short Grass, Tall Grass, Short Dry Grass, Tall Dry Grass, Sunflower, Lilac, Rose Bush, Peony, and Pitcher Plant — render as 3D models in hand, as dropped items, in item frames, and on the head on every supported version. On 1.21.4+, inventory/hotbar/container icons stay vanilla 2D sprites (via the `overlay_1_21_4/` overlay: 25 item model definitions + 25 2D icon models, pack format 46+ only); on 1.21–1.21.3 the overlay is ignored, so the inventory and hotbar show the 3D model itself with a front-on `gui` transform scaled and centred to read like an icon. The held models also work with Punchy's Inspect animation and A Good Place's block placement animation.
- **3D grass**: Short Grass, Tall Grass, Dead Grass, and Dead Bush, with multiple random shape variants.
- **Pure resource pack**: only the `minecraft` namespace; no mod prerequisites, no OptiFine, Continuity, EMF/ETF dependency. Does not alter sugar cane, pumpkins, crops, terrain, or building blocks, and does not globally override `dirt`, `podzol_top`, `flower_pot`, or `light_gray_terracotta`.

## Performance & Shaders

- **Low-end friendly**: replaces vanilla models and flower textures only, with zero extra render passes and vanilla cutout rendering. 29 models disable ambient occlusion; 94 3D models average ~18 cuboid elements / 59 faces; the entire pack is 204 files, ~178 KB, with no PBR normal/specular/parallax maps.
- **ITRP shader compatible**: works with Iris/Oculus 1.7+; 3D flowers participate in shader lighting and shadows. No PBR channels, so it does not conflict with LabPBR/FPBR base packs.
- **Base pack pairing**: made to layer over full PBR packs such as **Lingwu Concept (零雾构想)** or **Jiangyuan Scenery (江原绘景)**. Place this pack **above** the base pack in **Options → Resource Packs** so the 3D flowers take effect while the base pack's designs for sugar cane, pumpkins, and other blocks remain intact.

## Compatibility & Installation

- **Game versions**: Minecraft Java Edition 1.21–26.x (`pack_format: 34` + `supported_formats: [34, 64]` for 1.21–1.21.8; `min_format: 34` + `max_format: 104` for the 1.21.9+ validation; verified on 1.21.1). The `overlay_1_21_4` overlay (`formats: [46, 64]`, `min_format: 46` / `max_format: 104`) loads only on 1.21.4+ and is ignored on 1.21–1.21.3. Versions below 1.21 show a "resource pack is newer" warning but can force-enable it, ignoring models for blocks that do not exist in that version.
- **Installation**: place `IcEcReam-3D-Plants-v1.1.0.zip` as-is in your game directory's `resourcepacks` folder and enable it in **Options → Resource Packs**. No extraction needed.

## Verification & License

- 69 block models + 25 3D held item models + 10 blockstates + 48 textures + `pack.mcmeta` + `pack.png` in the base pack (154 files) plus `overlay_1_21_4/` with 25 item model definitions + 25 inventory 2D icon models (50 files) = 204 files; all parent, texture, and blockstate model references are valid, with no orphan files.
- Icon uses the vanilla snow block texture with a vanilla poppy overlaid; vanilla textures are copyright Mojang Studios and are not relicensed by this pack.
- Copyright (c) 2026 IcEcReam-Mac-dev. Licensed under **CC BY-NC 4.0** (non-commercial use, share, and adapt; keep the license, attribution, third-party notice, and indicate changes). See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md).
- Packaged release zips built with `scripts/pack_release.py` include `LICENSE`, `LICENSE-SUMMARY.md`, and `CREDITS.md` at the zip root; `pack.mcmeta` uses "tested with iterationRP 0.8.31 (unofficial)" instead of an "ITRP Shader Compatible" claim.
