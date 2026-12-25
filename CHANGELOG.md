# Changelog

All notable changes to this catalog are documented here. Format loosely follows [Keep a Changelog](https://keepachangelog.com/).

## 2026-12-25

### Changed
- **Hype Edit Kit**: real subject images and banger music every time. `tools/official.py` pulls the original images/videos of anything the story names from its official website and X posts (credited to the owner); `tools/product_card.py` turns studio cut-outs into rim-lit hero cards with the giant name behind the object. Research lists "Official images" sources, pictures pulls them first, the editor shows the real thing whenever it is named. Music must always hit hard with an early drop; a user-supplied track wins.
- **Hype Edit Kit**: every video is now its own film. `projects/HISTORY.md` logs each video's look, music and voice; the research agent must pick a look unlike the last two, the audio agent never reuses a track (no default artist/source), the editor appends the new row. Five new style recipes (tactical HUD, white-hot strobe, forged steel, cinematic trailer, saffron fire) and uniqueness rules in `engine/STORY_FORMAT.md`, drawn from analysing reference hype edits (monochrome + one accent, clean bold sans titles, 2-3 cuts/s, logo on black).
- **Hype Edit Kit**: human-sounding voice. `narrate.py --engine auto|sarvam|kokoro` falls back to Kokoro-82M (offline, Apache 2.0; `tools/setup_kokoro.sh`) when no Sarvam key exists; `tools/kokoro_tts.py` speaks phrases separately and joins them with real pauses at "..." and "—". Narration is now written to be spoken (varied rhythm, pauses). macOS `say` is banned.
- **Hype Edit Kit**: `"font": "montserrat"` in story.json switches all text to Montserrat (SIL OFL, bundled in `fonts/montserrat/`).
- `.gitignore`: per-video hype projects (large media, renders) and user logos stay local.

## 2026-12-24

### Added
- **Media Production**: Hype Edit Kit (`/hype`) — a bundle skill (`skills/media-production/hype-edit-kit/`) that turns any idea into a short cinematic promo MP4: a five-agent crew (definitions in `agents/`) researches the story, fetches freely licensed pictures, clips, music and voice, and edits it to the beat with the bundled render engine. Ships the engine, tools, fonts and a no-download `projects/example/`; downloaded footage and renders are not included.

## 2026-10-01

### Added
- `install-claude-skills.sh` — installs every skill in `skills/index.json` as a Claude Code skill (`.claude/skills/<id>/SKILL.md` with frontmatter, bundles copied whole) into `.claude/skills` (project) or `~/.claude/skills` (`--user`), so anyone cloning the repo gets every skill auto-loaded by Claude Code. Documented as README "Method 5".
- `.claude/skills/` populated in this repo itself (one folder per catalog entry, generated the same way) so Claude Code dogfoods its own catalog here.
- **PCB & Hardware Design**: KiCad PCB Routing — a bundle skill (`skills/pcb-design/kicad-routing/`) covering professional PCB routing for KiCad 9/10: constraint planning, critical-net scripting, Freerouting/KiCadRoutingTools autorouting, ground pours and stitching, and the DRC fix loop. Moved in from the repo root and wired into the catalog.
- "Bundle Skills" concept: `skills/index.json` entries can now be `"type": "bundle"` with a `files` array listing every file in a multi-file skill folder (SKILL.md + scripts/references/templates/tests), alongside the existing single-`.md` skills.

### Changed
- `download-all.sh` now downloads every file listed in a skill's `files` array (bundle skills) in addition to single-file skills' `path`.
- `README.md`: added the PCB & Hardware Design row and a new "Bundle Skills" section explaining the multi-file format.

## 2026-07-15

### Added
- `LICENSE` (MIT).
- `skills/index.json` — machine-readable catalog of every skill (id, category, path, description) for scripted access.
- `download-all.sh` — downloads every skill in the catalog into a local `skills/` directory.
- 21 new skill files:
  - Software Engineering: Accessibility Reviewer.
  - Data Engineering: Data Pipeline Engineer.
  - Machine Learning: ML Model Reviewer, Prompt & Eval Engineer.
  - DevOps & Infrastructure: CI/CD Pipeline Auditor, Observability Engineer, Cost Optimization Reviewer.
  - Security & Audits: Dependency & Supply Chain Auditor.
  - Embedded Systems: Firmware Developer, PCB & Hardware Debugger, Sensor Fusion Engineer.
  - Signal Processing: DSP Engineer.
  - RF & Communications: RF Systems Engineer.
  - Control Systems: Control Systems Engineer.
  - Power Electronics: Power Electronics Designer, Battery & Power Management Engineer.
  - FPGA & HDL Design: HDL / FPGA Designer.
  - 3D & Mechanical Design: CAD & Mechanical Design Assistant.
  - Documentation & Process: Technical Writer / API Docs, Incident Postmortem Writer, RFC / Design Doc Reviewer.
  - Engineering Discipline: Coding Agent Working Rules.

### Changed
- Removed emoji usage from `README.md` and all existing skill file headers for a consistent, professional tone.
- Rewrote `README.md` overview and expanded the skills table to cover all categories.

## 2026-07-15 (initial)

### Added
- Initial repository structure with `README.md` and the first seven skill files across Software Engineering, System Architecture, Database Operations, DevOps & Infrastructure, and Security.
