# Agent Skills Repository

> A curated collection of production-ready, downloadable markdown (`.md`) files containing system prompts, custom instructions, and behavioral templates ("skills") tailored for AI agents performing technical, engineering, and scientific tasks.

---

## Overview

Modern AI agents and coding assistants require structured, context-rich instructions to perform complex tasks reliably. This repository hosts a library of specialized Agent Skills designed to be downloaded, customized, and loaded directly into your agent's system prompt or context window.

Each skill is written in clean, hierarchical Markdown, optimized for LLM attention patterns and instruction-following capabilities.

---

## Skill Categories

Below is the directory of available skills. Click on any skill to view and download its markdown file.

| Category | Skill Name | Description | Download Link |
| :--- | :--- | :--- | :--- |
| **Software Engineering** | [Code Debugger](skills/software-engineering/code-debugger.md) | Diagnostic workflows for root-cause analysis, tracing, and patching bugs. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/software-engineering/code-debugger.md) |
| | [Code Refactoring](skills/software-engineering/code-refactoring.md) | Rules for structural improvement, design pattern application, and code quality. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/software-engineering/code-refactoring.md) |
| | [Unit Test Generator](skills/software-engineering/unit-test-generator.md) | Comprehensive test suite creation including edge cases, mocks, and coverage. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/software-engineering/unit-test-generator.md) |
| | [Accessibility Reviewer](skills/software-engineering/accessibility-reviewer.md) | WCAG-referenced review of keyboard, screen reader, contrast, and form accessibility. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/software-engineering/accessibility-reviewer.md) |
| **System Architecture** | [System Design Reviewer](skills/system-architecture/system-design-reviewer.md) | Evaluates scalability, fault tolerance, bottlenecks, and microservice topologies. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/system-architecture/system-design-reviewer.md) |
| **Database Operations** | [SQL Optimizer](skills/database-operations/sql-optimizer.md) | Performance tuning, query plans, index analysis, and schema optimizations. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/database-operations/sql-optimizer.md) |
| **Data Engineering** | [Data Pipeline Engineer](skills/data-engineering/data-pipeline-engineer.md) | Idempotent ETL/ELT design, schema contracts, backfill safety, and data-quality checks. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/data-engineering/data-pipeline-engineer.md) |
| **Machine Learning** | [ML Model Reviewer](skills/machine-learning/ml-model-reviewer.md) | Data leakage detection, metric validity, and overfitting diagnostics for ML models. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/machine-learning/ml-model-reviewer.md) |
| | [Prompt & Eval Engineer](skills/machine-learning/prompt-eval-engineer.md) | Structured LLM eval design, rubric grading, and regression testing for prompts/models. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/machine-learning/prompt-eval-engineer.md) |
| **DevOps & Infrastructure** | [Kubernetes Troubleshooter](skills/devops-infrastructure/kubernetes-troubleshooter.md) | Incident response, pod crash diagnostics, ingress routing, and configuration issues. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/devops-infrastructure/kubernetes-troubleshooter.md) |
| | [CI/CD Pipeline Auditor](skills/devops-infrastructure/cicd-pipeline-auditor.md) | Build reproducibility, flaky-test triage, release gating, and rollback readiness. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/devops-infrastructure/cicd-pipeline-auditor.md) |
| | [Observability Engineer](skills/devops-infrastructure/observability-engineer.md) | Logging/metrics/tracing instrumentation, SLO-driven alerting, and runbook design. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/devops-infrastructure/observability-engineer.md) |
| | [Cost Optimization Reviewer](skills/devops-infrastructure/cost-optimization-reviewer.md) | Cloud spend analysis, right-sizing, and storage tiering without sacrificing reliability. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/devops-infrastructure/cost-optimization-reviewer.md) |
| **Security & Audits** | [Security Auditor](skills/security/security-auditor.md) | Threat modeling, OWASP verification, and secure coding review template. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/security/security-auditor.md) |
| | [Dependency & Supply Chain Auditor](skills/security/dependency-supply-chain-auditor.md) | CVE exposure, license compliance, and unmaintained-package risk across the dependency tree. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/security/dependency-supply-chain-auditor.md) |
| **Embedded Systems** | [Firmware Developer](skills/embedded-systems/firmware-developer.md) | Bare-metal and RTOS firmware design for microcontrollers, drivers, and low-power systems. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/embedded-systems/firmware-developer.md) |
| | [PCB & Hardware Debugger](skills/embedded-systems/pcb-hardware-debugger.md) | Board-level electrical diagnostics, signal integrity, and power rail analysis. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/embedded-systems/pcb-hardware-debugger.md) |
| | [Sensor Fusion Engineer](skills/embedded-systems/sensor-fusion-engineer.md) | Kalman/complementary filtering, observability analysis, and multi-sensor calibration. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/embedded-systems/sensor-fusion-engineer.md) |
| **Signal Processing** | [DSP Engineer](skills/signal-processing/dsp-engineer.md) | Filter design, spectral analysis, sampling theory, and fixed-point implementation. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/signal-processing/dsp-engineer.md) |
| **RF & Communications** | [RF Systems Engineer](skills/rf-communications/rf-systems-engineer.md) | Link budgets, antenna design, modulation selection, and wireless protocol diagnostics. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/rf-communications/rf-systems-engineer.md) |
| **Control Systems** | [Control Systems Engineer](skills/control-systems/control-systems-engineer.md) | PID and state-space controller design, stability analysis, and discretization. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/control-systems/control-systems-engineer.md) |
| **Power Electronics** | [Power Electronics Designer](skills/power-electronics/power-electronics-designer.md) | Switching converter topology selection, thermal/efficiency analysis, and loop stability. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/power-electronics/power-electronics-designer.md) |
| | [Battery & Power Management Engineer](skills/power-electronics/battery-power-management-engineer.md) | Charge profiles, fuel gauging, thermal safety, and runtime estimation for battery systems. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/power-electronics/battery-power-management-engineer.md) |
| **FPGA & HDL Design** | [HDL / FPGA Designer](skills/fpga-design/hdl-fpga-designer.md) | Synchronous RTL design, timing closure, clock-domain crossing, and resource budgeting. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/fpga-design/hdl-fpga-designer.md) |
| **3D & Mechanical Design** | [CAD & Mechanical Design Assistant](skills/3d-design/cad-mechanical-design.md) | Parametric CAD workflows, design for manufacturability, tolerancing, and enclosure design. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/3d-design/cad-mechanical-design.md) |
| **Documentation & Process** | [Technical Writer / API Docs](skills/documentation/technical-writer-api-docs.md) | Reference documentation, changelogs, and migration guides verified against source code. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/documentation/technical-writer-api-docs.md) |
| | [Incident Postmortem Writer](skills/documentation/incident-postmortem-writer.md) | Blameless postmortem structure, timeline reconstruction, and owned action items. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/documentation/incident-postmortem-writer.md) |
| | [RFC / Design Doc Reviewer](skills/documentation/rfc-design-doc-reviewer.md) | Stress-tests proposals for unstated assumptions, missing alternatives, and failure modes. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/documentation/rfc-design-doc-reviewer.md) |
| **Engineering Discipline** | [Coding Agent Working Rules](skills/engineering-discipline/coding-agent-working-rules.md) | Hard rules and operating principles for disciplined, verifiable, low-risk agent collaboration. | [Download](https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/engineering-discipline/coding-agent-working-rules.md) |
| **PCB & Hardware Design** | [KiCad PCB Routing](skills/pcb-design/kicad-routing/SKILL.md) | Professional PCB routing for KiCad 9/10: constraints, critical-net scripting, autorouting, pours/stitching, and the DRC fix loop. | [Bundle](skills/pcb-design/kicad-routing/) |
| **Media Production** | [Hype Edit Kit](skills/media-production/hype-edit-kit/SKILL.md) | `/hype <idea>`: research, free-licence media, music and voice by a five-agent crew, edited to the beat and rendered to MP4. | [Bundle](skills/media-production/hype-edit-kit/) |

---

## How to Use These Skills

### Method 1: System Prompts (Recommended)
Copy the raw content of any `.md` file and paste it into the System Prompt or Developer Instructions panel of your AI client (e.g., ChatGPT Custom Instructions, Claude Projects, Cursor Rules, or custom LangChain/AutoGen system messages).

### Method 2: Dynamic Context Injection
Download the files and feed them to your agent dynamically using a script or code loader:
```bash
# Example: Download the Code Debugger skill
curl -o code-debugger.md https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/software-engineering/code-debugger.md
```

### Method 3: Workspace Config (`.cursorrules` / `.github`)
Rename a selected skill file to `.cursorrules` and place it at the root of your project to automatically guide IDE-based agents.

### Method 4: Bulk Download
Run `download-all.sh` to fetch every skill into a local `skills/` directory in one step:
```bash
curl -o download-all.sh https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/download-all.sh
chmod +x download-all.sh
./download-all.sh
```
Requires `curl` and `jq`. The script reads [`skills/index.json`](skills/index.json), the machine-readable catalog of every skill (id, category, file path, description), so it can also be used directly by other tooling.

### Method 5: Claude Code (`.claude/skills/`)
If you're using [Claude Code](https://claude.com/claude-code), you don't have to copy-paste anything.
Clone this repo and run `install-claude-skills.sh` to turn every catalog entry into a proper
Claude Code skill (a `SKILL.md` with `name`/`description` frontmatter under its own folder,
bundles like `kicad-routing` copied whole):

```bash
git clone https://github.com/Majorwhiskey/Agent-Skills.git
cd Agent-Skills
./install-claude-skills.sh            # installs into ./.claude/skills — this project only
# or
./install-claude-skills.sh --user     # installs into ~/.claude/skills — every project
```

Requires `jq`. Claude Code then picks these up automatically — no system prompt, no download
step, no manual folder wrangling — and will reach for them (e.g. `kicad-routing` when asked
to route a `.kicad_pcb`) whenever a task matches a skill's description. Re-run the script
after pulling updates to this repo to refresh your installed copies.

---

## Bundle Skills

Most entries in this catalog are a single portable `.md` file. A few — currently
[`kicad-routing`](skills/pcb-design/kicad-routing/) and
[`hype`](skills/media-production/hype-edit-kit/) — are **bundle skills**: a `SKILL.md`
plus supporting scripts, reference docs, templates, and tests that the skill's
instructions call out by relative path. These are marked `"type": "bundle"` in
`skills/index.json` with a `files` array listing every file in the bundle, and
`download-all.sh` fetches the whole folder, not just one file. Bundle skills are meant
to be used from a cloned copy of the repo (or downloaded whole) rather than copy-pasted
as a single system prompt.

---

## Anatomy of a Skill File

Every skill in this repository follows a standardized structure optimized for LLMs:

1. **Role Definition** — Establishes identity, expertise level, and primary objectives.
2. **Behavioral Constraints** — Concrete rules of what the agent must and must not do.
3. **Execution Steps** — Step-by-step logical workflow for the task.
4. **Output Formats** — Specific templates, headers, and code block styles to use in responses.
5. **Interactive Commands** — Standard input commands the agent should respond to.

---

## License

Released under the [MIT License](LICENSE). Skill files may be freely used, copied, and modified, including in commercial projects.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a history of additions and changes to the catalog.

---

*Maintained for the global engineering and agentic developer community.*
