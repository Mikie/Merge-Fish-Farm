# Fish style B: block style (second proposal, waiting for Mike and Astra)
Closer to how the Wolf Farm and Chicken Farm animals are built. The first proposal stays in `STYLE.md` until one is chosen.

- **Shape:** plain boxes only. Big head, rounded by smaller step boxes on top, belly and face, slimmer body, thin tail root. Fins step in 2 or 3 boxes. No slanted cuts, no rounded parts.
- **Surface:** no studs on the fish; studs belong to the farm. Every face is painted in square patches of about 0.25 stud, using three close shades.
- **Colour:** bright back, strong middle, pale belly with a straight edge.
- **Eyes:** dark glossy box set nearly flush into the front corners, one glint that wraps the corner, warm lower rim. No white bars (they read as angry or as a letter). Smile is painted on the face, no snout block. High tiers may use glowing slits and heavy brows.
- **One big idea per fish:** each has its own outline. Guppy = huge round fan tail. Cosmic Megalodon = planet ring with moons and a dropped jaw.
- **Glow:** high tiers only, one colour per fish, separate `<Name>_Glow` mesh to become Neon.
- **Size:** 1 unit = 1 stud. Guppy 4.2 wide x 5.1 tall x 6.4 long. Megalodon 5.0 x 5.4 x 7.0.
- **Cost:** Guppy 204 triangles, Megalodon 852 with glow. One 512 texture per fish.
- **Build:** `build_block.py` (kit in `blockkit.py`), sheets with `sheet_block.ps1`. The build reports faces that would flicker.
- **Source:** original geometry and texture made by script for this game. No outside assets.
