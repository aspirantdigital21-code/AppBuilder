# V14.0.4 — Phase 2 repair + Phase 3
- Fix Android Activity method name collision: workspace-specific immersive setter.
- Search and pin up to 8 workspace routes per workspace, persisted locally; search covers route names, not contents or saved project text.
- App Factory home shows up to 4 latest saved app families. Open review or sandboxed preview.
- Review has source ZIP export and previous-revision comparison (bounded changed span, not minimal line diff). No generated source is modified.
- Visual Studio uses existing saved projects page shortcut.
- Same application ID, signing secrets, original Python core. VersionCode 140004.
- CI validates compilation, signatures, cold launches, feedback dialog, compact persistence, immersive enter/exit and pin persistence. Physical audio and haptics, recent-project and export/compare UI paths require device verification.
