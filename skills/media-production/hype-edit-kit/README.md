<!--
Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
All rights reserved.
-->
# Hype edit kit: any idea -> a finished promo video

```
cd ~/Desktop/hype_edit_kit
claude
/hype a 40 s vertical promo about <your idea>, in the style of <reference, optional>
```

`/hype` (`.claude/skills/hype/SKILL.md`) runs a crew of five agents (`.claude/agents/`):

| agent | does | writes in `projects/<slug>/` |
|---|---|---|
| `hype-research` | facts with sources, picks a style, the story, words on screen, voice lines, shot list | `research.md story.md shots.md narration.txt music.md` |
| `hype-pictures` | free-licence stills for the shot list, contact sheet | `assets/` + `CREDITS.txt` |
| `hype-videos` | free-licence clips, best 4-6 s cut to the video's size | `footage/` + `CREDITS.txt` |
| `hype-audio` | music that fits (with its beats), voice lines, effects | `music/ vo/ sounds/` |
| `hype-editor` | `story.json` timed to the music, checks, test frames, render, mix | `story.json out/<slug>_1080p.mp4 CREDITS.txt` |

Research runs first; pictures, videos and audio run in parallel; the editor last. To change a finished
video, re-run only the agent that matters (usually the editor). If an agent stops early, the main session
finishes its job from the same instructions. Finished videos are copied to `~/Documents/hype_videos/<slug>/`.

## What it adapts to
- **Any subject**: the research agent finds the facts, the angle and the shot list; the media agents search
  Wikimedia Commons, NASA, ESO/ESA, US government archives, the Internet Archive and other free sources.
- **Any look**: style recipes in `engine/STORY_FORMAT.md` (tense build -> colour drop, archive typewriter,
  clean minimal, warm documentary, neon, science), or a reference video/post you name.
- **Any format**: 16:9, 9:16 (reels, shorts) or 1:1, any length; text sizes itself to the frame.
- **Voice or none**, music with or without a drop, your own logos/footage if you give paths.

## The engine (no code to write per video)
A video is `projects/<slug>/story.json`, described in `engine/STORY_FORMAT.md`.
```
python3 engine/build.py projects/<slug> --check           # gaps, missing files, text off the frame
python3 engine/build.py projects/<slug> --frames 1,6,21   # contact sheet of those moments -> out/frames.jpg
python3 engine/build.py projects/<slug> --name <name>     # render (parallel) + mix -> out/<name>_1080p.mp4
```
`projects/example/` uses every kind of shot and needs no downloads: build it to see the engine work.

Tools: `tools/media.py` (search/fetch Commons, NASA, direct URLs; refuses non-free licences; writes credits),
`tools/official.py` (original images/videos of the subject from its website and X posts, credited to the owner),
`tools/product_card.py` (studio cut-outs -> rim-lit hero cards with the giant name behind the object),
`tools/clip.py` (cut clips to size, contact sheets), `beats.py` (music structure and beat period),
`narrate.py` (voice: Sarvam TTS when a key is in `~/.config/sarvam/key`, never printed; else Kokoro offline, set up once with `tools/setup_kokoro.sh`), `fx.py` (drawing helpers).
`fonts/` holds SF Mono (all text) and 14 faces for the name reveal; `logos/` is for logos you want on end cards.

Needs: python3 with numpy and Pillow, ffmpeg; Claude Code for `/hype`. A 40 s 1080p video renders in about
5 minutes on a 4-core PC.

## Rules the crew follows
- Only public domain, CC0, CC BY or CC BY-SA media; every file gets a credit line; the final CREDITS.txt
  lists what must be credited when posting.
- Every fact or number on screen comes from a source in `research.md` or from the brief.
- No personal details in web requests.
