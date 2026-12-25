# story.json: the whole video as data

The editor writes `projects/<slug>/story.json`; `python3 engine/build.py projects/<slug>` renders it.
A path is looked up in the project folder first, then in the kit (so `logos/…`, `fonts/…`, `footage/…` of
the kit work from any project). 30 fps, SF Mono everywhere unless story.json sets `"font": "montserrat"`. Worked example with every kind of shot and no
downloads: `projects/example/story.json` (`python3 engine/build.py projects/example --name example`).

```json
{
 "title": "what it is",
 "size": [1920, 1080],                            // optional: [1080,1920] vertical (reels, shorts), [1080,1080] square
 "total": 39.6,                                    // seconds; must equal the last shot's end
 "music": {"file": "music/track.mp3", "start": 0.0, "gain": 0.9},   // start = seconds into the track
 "tint":  [[4,18,24],[190,236,232]],               // optional: the build's duotone (dark, light); default teal
 "vivid": [[[40,0,0],[255,90,60]], ...],           // optional: colours the montage cycles through
 "grain": 9,                                       // optional: film grain amount
 "font": "sfmono",                                 // optional: "montserrat" = clean bold sans for all words, titles, giant (OFL)
 "audio":     [{"t": 10.2, "file": "sounds/chirp.wav", "gain": 0.9}],   // effects / ambience at a time
 "narration": [{"t": 0.25, "file": "vo/01.wav", "gain": 1.15}],        // voice; the music ducks under it
 "hits":   [20.2],                                 // sub booms (put one on the music's drop)
 "whoosh": [19.8],                                 // extra whooshes (into a drop, into the end card)
 "shots": [ ... ]
}
```

## Shots

Every shot has `kind` and either `dur` (seconds, follows the previous shot) or `t0`+`t1`. Shots must
cover 0 → total with no gap. Optional on any picture shot:

| key | meaning |
|---|---|
| `words` | `[[text, x, y, appear_at], …]`: small SF Mono words placed at x, y (fractions of the frame), appearing at fraction `appear_at` of the shot. One or two words per shot, in different places: this is the style. |
| `word_size` | font size of `words` (default 34) |
| `grade` | `"tint"` (default, duotone), `"natural"` (real colour), `"vivid"` (next montage colour), or `[[dark],[light]]` |
| `neg` | true = negative image |
| `port` | true = round porthole mask |
| `zoom`, `cx`, `cy` | stills: zoom and centre of the slow push-in (default 1, 0.5, 0.5) |
| `ch` | colour-fringe pixels (default: a flash of 3 px at the start of the shot) |
| `whoosh` | false = no automatic whoosh into this shot |
| `vignette` | false = no vignette |

`src` is a still (`"assets/p01.jpg"`) or a video `{"video": "footage/v01.mp4", "ss": 0.3, "crop": "null"}`
(`ss` = start second in the file; `crop` = an ffmpeg filter applied before scaling, `"null"` for none; e.g.
`"crop=1080:608:0:860"` cuts a 16:9 band out of a portrait clip).

| kind | keys | what it draws |
|---|---|---|
| `shot` | `src` | the picture or video, graded |
| `split` | `a`, `b` (stills), `grade_b` | two halves side by side, right half warm |
| `black` | `words` | black frame with words |
| `type` | `lines` (list), `size`, `sub` | typewriter text with a glowing dot, a tick per character |
| `giant` | `word`, `src` (optional), `size`, `fill` | one huge word over a graded picture |
| `caption` | `src`, `year`, `text` | archive still with a "YEAR words" caption band |
| `reveal` | `word`, `src` (optional bg), `size`, `settle` | the name flickering through 14 typefaces every 0.1 s, settling on SF Mono Heavy at fraction `settle` (0.72) |
| `end` | `logos` (list), `tagline` | logos fading in and out on black |
| `montage` | `step`, `srcs`, `t0` (optional) | expands to one `shot` per src, `step` seconds each, `grade` vivid cycling; an item may be `{"src": …, "grade": "natural", "neg": true, "zoom": 1.4, "cy": .55}` |

## Style recipes (pick one per idea, mix, or invent; set them through tint, vivid, grade and the shot kinds)

| recipe | feel | how |
|---|---|---|
| **tense build → colour drop** | thriller, tech reveal | teal `tint`, portholes, negatives, 1-2 small `words` per shot; on the drop a `montage` at half a beat with `vivid` colours; `reveal` the name |
| **archive typewriter** | history, "how we got here" | `type` openers on black, `caption` shots ("1932 first radar") in amber/sepia `tint` [[30,14,0],[255,200,140]], `giant` words, one `hits` per act |
| **clean minimal** | product, corporate, explainer | `black` + `words` and `grade: natural` pictures, slow 1.5-2.5 s shots, `vignette: false`, `grain` 3, few colours |
| **warm documentary** | people, field work, community | natural colour footage, longer shots, a soft warm `tint` [[20,10,5],[250,225,190]] on stills, voice lines carry it, montage only at the end |
| **neon / night** | gaming, events, nightlife | `vivid` set to magenta/cyan pairs, `neg` frames, `ch` 6-8 colour fringe, step = one beat |
| **space / science** | research, astronomy, deep tech | dark teal build, `grade: natural` for space footage (its colour is the point), chirps/hiss in `audio` |
| **tactical HUD** | defence, security, aerospace | phosphor-green `tint` [[0,14,4],[150,255,170]], `ch` 5-6 on every cut, `giant` numbers with `fill` [150,255,170], `split` for comparisons, coordinates/callsigns as `words` in the corners, montage step = one beat, `vivid` greens and one red alarm colour, no portholes |
| **white-hot strobe** | launches, sport, anything loud | `black`/white alternation: `giant` black-on-white words (`fill` [0,0,0] over a bright `grade`), `neg` flashes on every second beat, montage step = half a beat from the first second, `grain` 4, `vignette: false`; colour only on the payoff |
| **forged steel** | manufacturing, engineering, heritage | cold steel duotone [[6,8,12],[200,214,230]] for the build, molten orange `vivid` [[40,6,0],[255,140,40]] at the turn, `giant` one-word verbs (FORGED, BORED, PROVEN) full-bleed, slow `zoom` 1.3-1.6 push-ins, sparks as flash cuts |
| **cinematic trailer** | big reveals, brand films | `type` title cards on black between acts ("IN 1958…"), `grade: natural` pictures with heavy `vignette`, longer 1.2-2 s shots until the last 8 s, then a beat-cut crescendo; voice carries the story with real pauses |
| **saffron fire** | national pride, made in India, festivals | warm black-to-saffron duotone [[20,4,0],[255,170,60]], white `giant` words, the montage cycling saffron/white/green only once at the climax, flag-like horizontal `split` bands, `hits` on every act change |

## Every video must be its own (read `projects/HISTORY.md` first)
- Do not reuse the recipe of the last two videos, and change at least three of: recipe, palette, opener
  (type / giant word / cold open on a picture / black with a voice line), signature device (porthole,
  split screen, countdown, giant numbers, negative strobe, reveal), montage step, pacing curve.
- The name `reveal` and the 3-2-1 countdown are devices, not defaults: use each at most every other video.
- Write the look in story.md as a one-line "signature" (palette + opener + device + pace) and make sure it
  differs from every row in HISTORY.md.

The user's reference (a video, a post, a brand) beats any recipe: describe it in story.md and copy its pace,
colours and text placement.

## Timing rules that make it feel cut to the music

- Read `music/beats.txt` (from `python3 beats.py music/<track>.mp3`): the beat period, the drop and the quiet build.
- Choose `music.start` so the track's drop lands where the story turns (the first montage).
- Before the drop: one shot per bar or half bar (1.5–2 s, 0.8 s for flashes). After it: `montage` with
  `step` = one beat or half a beat (0.3–0.4 s), every picture different.
- A voice line starts on the shot whose words it says; check each `vo/NN.wav` length with ffprobe.
- `reveal`'s voice line goes at `t0 + settle × duration`.

## Checks

- `python3 engine/build.py projects/x --check`: gaps, unknown kinds, missing files, words off the frame.
- `python3 engine/build.py projects/x --frames 0.8,6.2,21`: a contact sheet of those moments; LOOK at it.
- The full build prints the loudness per second: the build quieter, the drop louder, dips where the voice ducks the music.
