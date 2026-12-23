# Fish style guide (prototype, waiting for Mike's approval)
Reference fish: Guppy (plainest) and Cosmic Megalodon (richest). Every other fish sits between them.

- **Scale:** 1 Blender unit = 1 stud. Guppy 4.4 wide x 4.6 tall x 5.8 long. Megalodon 5.0 x 5.3 x 7.1 (longest allowed: about 7).
- **Pivot:** body centre, belly about 1.6 below. Nose on Blender -Y; the FBX export should put it on Roblox -Z (check on first import).
- **Shape:** big angled planes, species-specific outline. No voxel noise, no shared body.
- **Studs:** square, 0.36 wide, 0.12 high, about 0.65 apart, only on the back and rear sides. None on face, belly or fins.
- **Eyes:** large, square, on the angled cheek: dark frame, white, big pupil, one glint.
- **Fins:** thick (0.3 to 0.5) with an angled rim and one bright tip colour.
- **Colour:** flat palette picture, one swatch per colour. Light top, strong middle, pale belly.
- **Detail budget:** 2,600 triangles. Guppy 834, Megalodon 1,848 including glow.
- **Glow:** separate `<Name>_Glow` mesh, small areas, top fish only.
- **Files:** exact in-game model name, FBX with embedded palette. Rebuild with `art/fish/build.py`, sheets with `art/fish/sheet.ps1`.
- **Source:** original geometry made by script for this game. No outside assets.
