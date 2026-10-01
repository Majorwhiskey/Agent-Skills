# Changelog

All notable changes to this catalog are documented here. Format loosely follows [Keep a Changelog](https://keepachangelog.com/).

## 2026-10-01

### Added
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
