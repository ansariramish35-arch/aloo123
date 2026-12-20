# TASK 1 — MrBeast: I Recreated Video Games in Real Life (Hindi Dub Clips)

> **Indian viewers ke liye: Hindi audio (dub) + English subtitles (Hindi lines ka English)**
> Status: **Edit package COMPLETE hai. Rights user ne confirm kar diye hain
> (2026-12-20, chat statement — koi alag license document file par nahi hai).**
> Ab sirf 2 cheezein pending hain — (1) source video file is folder mein
> "source.mp4" naam se daalni hai, (2) 5 clips ke exact in/out timecodes
> `timecodes.json` mein bharne hain. Inke bina render nahi hoga.
> Koi views/viral/income promise nahi hai.

## Ye folder mein kya hai

| File | Kya hai |
|---|---|
| `00_EDIT_PACKAGE.md` | Project check + 5 clips ki shortlist (sabse strong moments) |
| `01_MK_FINAL_SHELL_HIT.md` | Clip 1 — Mario Kart shell hit (Hindi dub script ke saath) |
| `02_NUKE_AMMO_JOKE.md` | Clip 2 — Nuketown "ammo" joke |
| `03_AMONGUS_PINKY_REVEAL.md` | Clip 3 — Among Us pinky-swear reveal |
| `04_MC_PICKAXE_FAIL.md` | Clip 4 — Minecraft pickaxe fail |
| `05_FORTNITE_FRANCE_WINS.md` | Clip 5 — Fortnite finale, France jeeta |
| `dub-script.csv` | Har clip ki line-by-line script: English source line → Hindi (Devanagari) → Hindi (Roman) → English subtitle |
| `subs/*.srt` | English subtitles (Hindi dub lines ke) — clips 01–03 real dub durations se aligned; 04–05 template (dub baaki) |
| `generate_hindi_dub.sh` | Edge-TTS se Hindi dub audio banane ki script (internet wali machine par chalegi; yahan sandbox mein Microsoft endpoint blocked hai — tested) |
| `timecodes.json` | Har clip ke exact in/out yahan bharne hain (abhi `null` hai, locate phrases diye hain) |
| `render_clips.sh` | Final render: source video + Hindi dub + English subtitle burn = 1080x1920 vertical clip |
| `dub/`, `clips/`, `covers/` | Generated audio / final clips / cover images yahan banenge (git-ignored) |

## Aapko sirf 3 steps karne hain

```text
STEP 1 — Rights: DONE — user ne 2026-12-20 ko confirm kiya hai ki is video ko
         clip karke post karne ki permission hai. (Account/tags/disclosure
         publish time par confirm karna — koi document file par nahi dala gaya.)

STEP 2 — Source file: video file is folder mein "source.mp4" naam se daalo.
         (Sandbox se YouTube download nahi hota — tested, TLS blocked.
         Isi liye file aapko upload karni padegi. Badi file hai to GitHub
         web upload ki 25MB/100MB limit dhyan rakho — chhota/lite version
         bhi chalega agar quality thik ho.)

STEP 3 — Timecodes: har clip file mein diya gaya English search phrase
         YouTube transcript mein dhoondho, exact in/out (seconds) likho
         timecodes.json mein, phir:
           bash generate_hindi_dub.sh     # Hindi dub audio banega (internet chahiye)
                                        # (clips 01-03 ka dub already ready hai `dub/` mein)
           bash render_clips.sh           # sab clips render honge
           bash render_clips.sh 01        # sirf clip 1
```

## Dub kaise banegi (do options)

1. **Edge-TTS (automated):** `generate_hindi_dub.sh` — male voice `hi-IN-MadhurNeural`,
   female voice `hi-IN-SwaraNeural`. Internet wali machine par chalao.
2. **Insaan ki awaaz (best quality):** `dub-script.csv` ki Hindi lines kisi
   voice artist se record karao (`dub/01_hindi_dub.wav` ... `05_hindi_dub.wav`),
   phir `render_clips.sh` same chalega.

## Sound/subtitle ka rule is package mein

- Audio = Hindi dub (source English audio replace ho jayega render mein)
- Subtitles = English, jo Hindi dub lines ka matlab dikhayenge (`subs/*.srt`, burn-in)
- Source ke English quotes script mein reference ke liye hain — dub unki Hindi translation hai

## Blockers (short mein)

- Rights/permission: **CONFIRMED BY USER (2026-12-20, chat statement).** Koi
  alag license document file par nahi hai. Description mein
  Fortnite/Gemini/BlueShock/Racing-for-Parkinson's partners + extrememusic hai —
  sponsor wale hisse clips se bahar rakhe gaye hain; destination account ke
  tags/disclosure publish se pehle confirm karna baaki hai.
- Source file: repo mein nahi hai abhi
- Exact timecodes: transcript se locate phrases diye hain; file milte hi
  player par verify karke `timecodes.json` bharna hai — invention nahi hai
