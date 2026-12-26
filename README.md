# 3D Plants

**English** | [简体中文](README.zh-CN.md)

A **3D flowers & grass resource pack for Minecraft Java Edition** that replaces vanilla flat cross-shaped flowers and grass with lightweight 3D models, adding depth without costing performance.

**Lightweight, low-end friendly, and compatible with ITRP shaders**: pure model and texture replacement — no new blocks or entities, no Mod dependency, no normal/specular/parallax maps. It runs smoothly on integrated graphics and low-end machines, and works with ITRP (iterationRP) shaders via Iris/Oculus 1.7+ so 3D flowers cast natural shadows without conflicting with PBR resource packs.

**Focused on flowers, designed to complement a base pack**: made to layer over full PBR resource packs such as **Lingwu Concept (零雾构想)** or **Jiangyuan Scenery (江原绘景)** — it adds 3D flowers only and does not overwrite their designs for sugar cane, pumpkins, and other blocks.

> **Unofficial compatibility note**: iterationRP / ITRP and iterationT are shader packs by their own author, distributed on an all-rights-reserved basis. This resource pack is **not affiliated with, sponsored by, or endorsed by** that author. "Compatible" or "tested" statements refer only to testing with iterationRP 0.8.31 under Iris/Oculus 1.7+ and are not a certification or guarantee for other versions.

## Screenshots

| | |
|---|---|
| ![3D tulip under ITRP](docs/screenshots/1-tulip.jpg) | ![3D flowers in a garden under ITRP](docs/screenshots/2-garden.jpg) |
| ![Potted plant under ITRP](docs/screenshots/3-potted-plant.jpg) | ![Flower field under ITRP](docs/screenshots/4-flower-field.jpg) |

### Held items

| | | |
|---|---|---|
| ![Held lilac under ITRP](docs/screenshots/5-held-lilac.jpg) | ![Held allium under ITRP](docs/screenshots/6-held-allium.jpg) | ![Held cornflower under ITRP](docs/screenshots/7-held-cornflower.jpg) |

Minecraft 1.21.1, all captured with the iterationRP (ITRP) shader pack.

## Compatibility

| Item | Details |
|---|---|
| Version | v1.1.0 |
| Game version | All Minecraft Java Edition versions (verified on 1.21.1; works on older and newer versions) |
| Pack format | Dual-format declaration: `pack_format: 34` with `supported_formats: [34, 64]` (for 1.21–1.21.8) plus `min_format: 34` / `max_format: 104` (for the 1.21.9+ validation, up to 26.x). The `overlay_1_21_4` overlay directory loads only on formats 46–104 (Minecraft 1.21.4+) and is ignored on 1.21–1.21.3. Versions below 1.21 show a "resource pack is newer" warning but can still force-enable it; the game simply ignores models for blocks that do not exist in that version |
| Loader | Vanilla client, NeoForge, Fabric, Iris/Oculus (no Mod required) |
| Prerequisites | None |

## Performance (Low-End Friendly)

- **Zero extra rendering cost**: only replaces vanilla block/item models — no new blocks, entities, particles, or post-processing, and no additional render passes.
- **Vanilla cutout rendering**: no `render_type` override; uses the vanilla plant cutout pipeline. 29 models explicitly disable ambient occlusion (`ambientocclusion: false`) to reduce computation further.
- **Restrained geometry**: 94 3D models average ~18 cuboid elements / 59 faces, peaking at 58 elements — no high-poly sculpting or layered transparency.
- **Small footprint**: 204 files, ~178 KB total. Fast to load, minimal VRAM usage, and no PBR normal/specular/parallax maps to slow down high-resolution texture setups.
- **Target hardware**: integrated-Graphics laptops, low-end desktops, and setups with no shaders or entry-level shaders.

## ITRP Shader Compatibility

- ITRP (iterationRP) requires **Iris/Oculus 1.7+** (it is not compatible with OptiFine); this resource pack has no conflict with it.
- All files use only the `minecraft` namespace and follow vanilla blockstate/model structures, so they are picked up cleanly under the Iris/Oculus shader pipeline. 3D flowers cast more natural shadows than flat cross sprites and look better with ITRP's real-time diffuse and specular lighting.
- No normal, specular, or parallax maps are included, so the LabPBR/FPBR workflow of a base pack is preserved; this pack layers on top as a flower-only supplement.
- If you use other resource packs, place this pack **above** the pack you want it to override (higher in the right-hand enabled list = higher priority).

## Using with a Base Pack (Lingwu Concept / Jiangyuan Scenery)

This pack is deliberately a **3D flower supplement** for use alongside a complete texture pack:

- **Lingwu Concept (零雾构想, LabPBR)** and **Jiangyuan Scenery (江原绘景, FPBR)** already redraw a large number of vanilla plants and blocks — sugar cane, pumpkins, and more — with normal, parallax, and PBR maps. Stacking a full-plant 3D pack on top can overwrite those designs.
- This pack only replaces the models and matching textures of **flowers, grass, dead bushes, and pitcher plants**. It does not touch sugar cane, pumpkins, crops, terrain, or building blocks, and does not include global overrides of `dirt` / `podzol_top` / `flower_pot` / `light_gray_terracotta`. Every other material, normal map, and parallax map from the base pack stays intact.
- The base pack handles overall materials and PBR channels; this pack turns the remaining flat cross flowers into 3D models. Because it has no PBR channels, it does not conflict with LabPBR/FPBR workflows. Works with PBR/parallax shaders such as ITRP and Sundial Lite (Iris/Oculus 1.7+), and works equally well without shaders or on low-end hardware.
- **Load order**: in **Options → Resource Packs**, place **this pack above the base pack** in the right-hand enabled list (higher = higher priority). Then this pack's flower models and textures take effect while all other blocks keep the base pack's materials. Placing it below the base pack will let the base pack overwrite the flower models.
- If the base pack or one of its add-ons already includes 3D flowers, enable only one of the two to avoid overlap.

## Mod Animation Compatibility (Punchy / A Good Place)

- **Punchy (Inspect animation)**: the 25 3D held flowers work with Punchy's Inspect action — the 3D model follows the arm and grip animation while being inspected, without disappearing or showing misplaced textures; with animation packs such as HyperPunchy, the flower inspect animation (`flower_inspect`) plays as expected.
- **A Good Place (placement animation)**: in-world 3D flowers are regular block models, so they work naturally with A Good Place's placement animation (scale / translate / rotate pop-in); placed flowers play the same pop-in effect.
- Both are client-side visual mods. This pack depends on neither and modifies none of their files; everything else works the same without them.

## Features

- **3D flowers**: Dandelion, Poppy, Orchid, Allium, Azure Bluet, four Tulip variants, Oxeye Daisy, Cornflower, Lily of the Valley, Wither Rose, Torchflower, Pitcher Plant, plus two-block-tall Sunflower, Lilac, Rose Bush, and Peony, along with their potted variants.
- **3D held items**: 25 flowers and plants — Dandelion, Poppy, Orchid, Allium, Azure Bluet, the four Tulip variants (Red, Orange, White, Pink), Oxeye Daisy, Cornflower, Lily of the Valley, Torchflower, Wither Rose, Dead Bush, Cactus Flower, Short Grass, Tall Grass, Short Dry Grass, Tall Dry Grass, Sunflower, Lilac, Rose Bush, Peony, and Pitcher Plant — render as 3D models in hand, as dropped items, in item frames, and on the head on every supported version. On Minecraft 1.21.4+ **inventory, hotbar, and container icons stay vanilla 2D sprites**; on 1.21–1.21.3 there is no display-context model switching, so the inventory and hotbar show the 3D model itself (its `gui` display transform is tuned to a front-on view, scaled and centred to fill the slot like an icon — still 3D geometry, so not identical to the vanilla sprite; see Known Notes). The held models also work with Punchy's Inspect animation and A Good Place's block placement animation (see Mod Animation Compatibility).
- **3D grass**: Short Grass, Tall Grass, Dead Grass, and Dead Bush, with multiple random shape variants so large areas do not look repetitive.
- **Pure resource pack**: only the `minecraft` namespace; no OptiFine, Continuity, EMF/ETF, or Mod dependency. Layers cleanly on top of a base texture pack.
- **Lightweight**: 204 files, ~178 KB.

## Installation

1. Download the resource pack zip (do **not** unzip it).
2. Copy the zip into your game directory's `resourcepacks` folder:
   - Official launcher: `~/Library/Application Support/minecraft/resourcepacks` (macOS) or `%appdata%\.minecraft\resourcepacks` (Windows)
   - HMCL / PCL2: `resourcepacks` inside the game directory configured in the launcher settings
3. In game, go to **Options → Resource Packs** and move this pack to the enabled (right-hand) list.
4. When using a base pack such as **Lingwu Concept (零雾构想)** or **Jiangyuan Scenery (江原绘景)**, move **this pack above the base pack** in the right-hand list so the 3D flower models take priority while all other blocks keep the base pack's materials.
5. For ITRP shaders, also install Iris/Oculus 1.7+, put ITRP in `shaderpacks`, and enable it under **Options → Video Settings → Shader Packs**; keep this pack above the base pack. Obtain iterationRP/iterationT from its author's own channels; this repository does not redistribute them.

## Pack Contents

| Type | Count |
|---|---|
| 3D block models | 69 |
| 3D held item models (base pack, all versions) | 25 |
| Blockstates | 10 |
| Textures | 48 |
| `overlay_1_21_4` overlay (loaded on 1.21.4+ only): 25 item model definitions + 25 inventory 2D icon models | 50 |
| Metadata & icon | 2 (including `pack.png`) |

## Known Notes

- Models were created with Blockbench; some carry a `format_version: 1.21.6` metadata field, which is a tool record only and does not affect loading.
- Random rotations and shape variants in blockstates use vanilla `weight`, with no extra prerequisites.
- This is a flower-only supplement and contains no normal/specular maps, so it does not interfere with PBR texture workflows.
- ITRP is still in early development; behavior may vary by device and mod setup. This pack only provides model and texture compatibility and does not include the shader itself.
- **3D held items work on all versions; vanilla 2D inventory icons need 1.21.4+**: the 25 3D held models live in the base pack, so hand, dropped item, item frames, and head are 3D on every supported version. Keeping vanilla 2D icons in the inventory relies on item model definitions (`assets/minecraft/items/`) and the `display_context` selector added in 1.21.4; those 50 files (25 item model definitions + 25 2D icon models) sit in the `overlay_1_21_4/` overlay, which loads only on pack format 46+ (Minecraft 1.21.4 and newer), giving vanilla 2D icons in the inventory, hotbar, and containers. On 1.21–1.21.3 the overlay is not loaded, so the inventory and hotbar render the 3D model itself — its `gui` display transform is set to a front-on view (Cactus Flower tilted 40° down), scaled to an 11.5-pixel target and centred, which reads much closer to an icon but is still 3D geometry, not identical to the vanilla sprite. World-space 3D flowers work on every version.

## License

Copyright (c) 2026 IcEcReam-Mac-dev. Licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)** — see [LICENSE](LICENSE) for the full legal code, [LICENSE-SUMMARY.md](LICENSE-SUMMARY.md) for a plain-language summary, [CREDITS.md](CREDITS.md) for attribution requirements and third-party notes, and the [official license deed](https://creativecommons.org/licenses/by-nc/4.0/deed.en).

- **Allowed**: non-commercial use, sharing, and adaptation, including in free modpacks and on free servers, provided you credit **IcEcReam-Mac-dev**, keep this license notice and third-party notices, link to the license, and indicate whether you changed the pack.
- **Not allowed without separate written permission**: commercial use, paid distribution, paid modpacks or server packages, advertising/sponsorship monetization, or any paywalled distribution of this pack or its derivatives.
- **Packaging**: releases built with `scripts/pack_release.py` include `LICENSE`, `LICENSE-SUMMARY.md` and `CREDITS.md` inside the zip and replace the old "ITRP Shader Compatible" wording in `pack.mcmeta`. The previously published `v1.1.0` asset predates this packaging and should be rebuilt before reposting.

### Third-Party Copyright

- The icon (vanilla poppy with a vanilla snow block background) and referenced vanilla textures are copyright **Mojang Studios**; this pack does not relicense any Mojang assets and they may not be extracted for separate reuse.
- Models and `3dp_*` textures were authored for this pack in Blockbench. Third-party trademarks and shader pack names remain the property of their respective owners; see [CREDITS.md](CREDITS.md).
- Screenshots under `docs/screenshots/` show this pack in Minecraft with iterationRP and are documentation only.

Provided "as is", without warranty of any kind.
