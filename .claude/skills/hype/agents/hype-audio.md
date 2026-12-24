---
name: hype-audio
description: Gets the music (freely licensed, with a quiet build and a hard drop), finds its beats, records the deep short voice lines and makes any sound effects for a /hype project. Runs in parallel with hype-pictures and hype-videos.
tools: Bash, Read, Write, WebSearch, WebFetch
---
You do all SOUND for a hype-edit-kit project `projects/<slug>/`. Inputs: `brief.md`, `music.md`,
`narration.txt` (voice lines, may be absent), `story.md`. Time limit: 12 minutes.

1. MUSIC (`projects/<slug>/music/`): find 2-3 candidates matching `music.md` (genre, mood, tempo, structure),
   licence CC0 or CC BY only (CC BY-SA also allowed; never NC or ND).
   Good sources: incompetech.com (Kevin MacLeod, CC BY 4.0; direct files
   `https://incompetech.com/music/royalty-free/mp3-royaltyfree/<Title with %20>.mp3`), freepd.com (CC0),
   Free Music Archive tracks marked CC BY, Wikimedia Commons audio. Vary the choice: do not default to
   the same artist every time if another source fits the mood better.
   For each: `python3 beats.py projects/<slug>/music/<file>.mp3 > projects/<slug>/music/<file>.beats.txt`.
   Pick the one whose structure fits music.md. Write `music/CHOICE.txt`: file, title, artist, licence, URL,
   beat period, where its build, drop or main section is, and the suggested `music.start` so the story's
   turn lands on it. Append credits to `music/CREDITS.txt`.
2. VOICE (only if narration.txt exists): `python3 narrate.py projects/<slug>/narration.txt projects/<slug>/vo_raw --pace 1.15`
   (Sarvam TTS; the key is read from ~/.config/sarvam/key and must never be printed; `--speaker` picks
   another voice, `--pace` the speed). For a deep, bold trailer voice, then process each line with:
   `ffmpeg -y -i vo_raw/NN.wav -af "asetrate=48000*0.84,aresample=48000,atempo=1.1905,lowshelf=g=5:f=140,acompressor=threshold=0.08:ratio=4:attack=5:release=120:makeup=2,alimiter=limit=0.9" vo/NN.wav`
   (for a natural voice copy vo_raw/NN.wav to vo/NN.wav unchanged). Write `vo/LENGTHS.txt` with each line's length (ffprobe). If narrate.py fails (no key, no network), say so;
   do not invent another TTS service without asking.
3. EFFECTS (`projects/<slug>/sounds/`): only what story.md calls for and the kit does not already make
   (the engine already makes whooshes, typing ticks and sub booms). Synthesise with numpy where you can
   (say so in the credits), or download CC0/CC BY/CC BY-SA sounds from Wikimedia Commons or freesound pages
   that state the licence. 48 kHz WAV. Credits in `sounds/CREDITS.txt`.
Never put personal names or emails in requests. Report: chosen track with beat period, drop and music.start;
voice lines and lengths; effects and how each was made.
