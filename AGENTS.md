# Roblox development
Read the repository instructions and Rojo project mapping before editing. Verify the Studio place and repository match before syncing. Back up existing place content before first sync. Review the Rojo change list for deletions and stop on unexpected changes.
Use Claude for asset discovery and Luau implementation. Use ChatGPT for original asset generation and review. Record source, creator, license or permission, and Roblox asset ID for imported assets. Inspect third-party scripts before use.
Use a feature branch per task. Check git status before switching branches. Preserve unrelated work. Coordinate edits so only one agent writes to a file at a time. Build the correct Rojo project, run available tests and playtest affected behavior. Commit focused changes and push the feature branch at tested milestones. Never include credentials. Leave merges and publishing to the owner unless explicitly requested.

Keep a separate T3 thread for each game. Work only in the intended repository. Never mix game assets, decisions, or Git changes across games.
Limit concurrent Studio instances to two per game, including existing windows. Check Studio IDs first and connect only one writer to the matching Rojo server.
ChatGPT may be prompted directly for original art when needed. Keep private code and credentials out of art prompts.
Use Claude Opus 5.6 High for Blender kits. For complex kit work use Extra High. Establish one representative asset first and record scale, palette, silhouette, material choices, detail budget and export settings in the game style guide. Match subsequent assets to that reference and verify them in Studio.

Consult HANDOFF.local.md when available. Check Packages.local/Fish-Handoff/06_UI_Expansion and 02_NEW_ART_DIRECTION.md before using legacy references. Verify the active place and work in a duplicate. Never publish or test on real saves.
