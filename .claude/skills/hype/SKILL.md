---
name: hype
description: Make a short, fast, cinematic promo video (MP4) from any idea with the hype edit kit - research and story, pictures, videos, music and voice found under free licences by parallel agents, then edited to the beat and rendered. Use for "/hype <idea>", "make a promo/hype video about ...", or to change a video made this way.
---

# /hype <idea>

You run a small film crew of subagents. The kit is the folder holding this SKILL.md (`engine/`, `tools/`,
`fonts/`, `logos/`, `projects/`, `agents/`); run every command from there. Read `README.md` once if you have not.

The five crew definitions live in `agents/` (`hype-research`, `hype-pictures`, `hype-videos`, `hype-audio`,
`hype-editor`). If those agent types are not installed, copy `agents/*.md` into `.claude/agents/` (project)
or `~/.claude/agents/` (user); until then, spawn a general-purpose agent with that file's instructions.

## 0. Brief (you, 1 minute)
- Make a slug from the idea (lowercase, underscores) and create `projects/<slug>/` with subfolders
  `assets footage music sounds vo out`.
- Write `projects/<slug>/brief.md`: the idea in the user's words; audience; length (default 40 s);
  format (default 16:9 1920x1080; 9:16 1080x1920 for reels/shorts/stories; 1:1 1080x1080); style or a
  reference video/post if the user gave one (else the research agent picks one of the recipes in
  `engine/STORY_FORMAT.md`); voice (default: a few short lines; none if the user says so); brand, logos
  and tagline (only what the user gives; `logos/` holds logos the user saved there); any of the user's
  own material to use (paths); the subject's official channels (website, X, LinkedIn) and whether the user
  owns/represents it; anything to avoid; licence rule (only PD, CC0, CC BY, CC BY-SA, plus official images of
  the subject and the user's own material; credits
  recorded).
- Ask the user ONLY if something decisive is missing and cannot be defaulted (e.g. which product the
  video is about). Otherwise state your defaults in one line and go.

## Every video is unique
`projects/HISTORY.md` logs each finished video's look, music and voice. Research picks a look unlike the
last ones, audio never reuses a track, the editor appends the new row. If a user says videos feel the same,
read HISTORY.md and tell the crew exactly what to change. Voice: Sarvam when a key exists, else Kokoro
(offline; `tools/setup_kokoro.sh` once). Never macOS `say`.

## Real images and a banger, every time
- **The real thing, not a lookalike.** Every product, item, object, place or person the research names gets its
  ORIGINAL images, pulled first, from its official channels: the brand's website (`tools/official.py site`),
  its official X posts (`tools/official.py x`), press kits and official YouTube thumbnails; LinkedIn and
  Instagram need a login, so ask the user to drop those images into `projects/<slug>/assets/official/`.
  Free-licence stock only fills atmosphere around them (textures, process, places). Studio cut-outs become
  hero cards with `tools/product_card.py` (rim-lit, giant name behind the object). Official images are not
  freely licensed: they are fine when the user is, works for or has permission from the owner (say so in
  the brief); otherwise tell the user they need the owner's permission before posting.
- **Banger music every time.** High energy with a hard drop that lands early in the cut (by ~15 s): phonk,
  drill, trap, hard EDM or hybrid trailer percussion, loud after the drop (about -9 dB short-term). Never a
  soft ambient bed. A track the user gives wins, from the second they name (`music.start`); the crew warns
  that a commercial track may be muted or claimed on social platforms.

## 1. Story (agent `hype-research`, ~10 min)
Spawn `hype-research` with the project path. It writes `research.md`, `story.md`, `shots.md`,
`narration.txt`, `music.md`. Read `story.md` yourself; if a claim looks shaky, check `research.md`.

## 2. Media, in parallel (three agents in ONE message)
Spawn `hype-pictures`, `hype-videos` and `hype-audio` together, each with the project path and a hard
12-minute limit. While they work, tell the user the story in a few lines.

## 3. Edit (agent `hype-editor`, ~10-15 min)
When all three are back, spawn `hype-editor` with the project path and a summary of what the media agents
could not get (so it substitutes rather than waits).

## 4. Review and report (you)
- Read `projects/<slug>/out/frames.jpg` and the editor's loudness line. If something is wrong, send the
  editor back (SendMessage to it, or a new hype-editor run) with specific fixes.
- Copy the MP4 and CREDITS.txt to `~/Documents/hype_videos/<slug>/` and open it (`open` on macOS, `xdg-open` on Linux).
- Report: path, length, the sections with times, what the voice says, the attribution the user must show
  if they post it, and what is unverified (you have not watched it end to end unless you have).

## Changing a finished video
Re-run only what changed: words/timing/order -> `hype-editor` alone; new pictures -> `hype-pictures` then the
editor; new music -> `hype-audio` (music only) then the editor. A build is
`python3 engine/build.py projects/<slug> --name <name>`.

## If an agent fails
An agent can stop early (API error, account limit, network). Check what it already saved in the project
folder, then do the rest of its job yourself following its file in `agents/`. Never wait on a dead
agent, and never claim its work was done.

## Rules
- Stock is only freely licensed media; `tools/media.py` refuses others. Official images of the subject
  (`tools/official.py`) and the user's own files are the exceptions, credited "(c) owner | source". Every file
  has a credit line.
- Every fact or number on screen comes from `research.md` (sourced) or the brief.
- SF Mono for all text by default (the engine does this); `"font": "montserrat"` in story.json for a clean bold sans when the brief or reference calls for it.
- Never put the user's name, email or project details in web requests.
- Ask before deleting anything outside a scratch folder you made.
