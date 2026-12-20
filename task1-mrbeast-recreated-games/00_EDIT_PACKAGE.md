# 00 — Edit Package (Shortlist + Project Check)

**Audience: Indian viewers | Audio: Hindi dub | Subtitles: English (Hindi lines ka)**
Status: **BLOCKED — permission confirmation pending.** Ye plan execution-ready hai;
render tab hoga jab `source.mp4` + rights confirmation + timecodes milenge.

## Project Check

- **Source URL:** https://www.youtube.com/watch?v=hUYP14z7zOQ (user ne "First Task" diya)
- **Video:** MrBeast — *I Recreated Video Games in Real Life*, 23:06, uploaded 2026-12-16 (YouTube page, 2026-12-20 fetch)
- **Local file:** Nahi hai abhi (2026-12-20 ko repo + Dropbox dono check kiye — empty). Sandbox se YouTube download blocked hai (TLS, tested) — file upload karni padegi: is folder mein `source.mp4`
- **Transcript:** Full English transcript page se mila; timestamps nahi mile (caption API fail) — isliye exact in/out baaki hain, locate phrases diye hain. Jhootha timecode nahi banaya gaya.
- **Dub:** Clips 01–03 ka Hindi dub audio ready hai (`dub/01_hindi_dub.wav` 17.1s, `02` 19.6s, `03` 18.7s; SRTs aligned). Clip 04 aadha (3/5 lines), clip 05 baaki — per-turn 10-line generation limit ki wajah se batches mein poora hoga. (Edge-TTS endpoint sandbox mein blocked hai — tested; isliye Arena Hindi TTS voices use ki gayi hain.)
- **Rights:** **CONFIRMED BY USER (2026-12-20, chat statement; koi alag document file par nahi).** Description partners: FortnitePartner, GeminiPartner, BlueShockPartner, RacingforParkinsonsPartner; music extrememusic.com. Sponsor wale hisse clips se bahar rakhe hain; account tags/disclosure publish se pehle confirm karna baaki hai.
- **Destination account / CTA / campaign tags:** confirm karna baaki hai

## Shortlist (rank order)

| Rank | Clip (file) | Moment | Dub length* | Risk note |
|---|---|---|---|---|
| 1 | `01_MK_FINAL_SHELL_HIT.md` | Mario Kart final mein shell hit + elimination rule | 17.1s dub ✓ | Visual verify; rule lines rakho |
| 2 | `02_NUKE_AMMO_JOKE.md` | Paintball Nuketown mein instant snipe + "ammo" joke | ~14s dub | Paintball wali line rakho (real-gun confusion na ho) |
| 3 | `03_AMONGUS_PINKY_REVEAL.md` | Pinky-swear → vote → imposter reveal | 18.7s dub ✓ | "Cut his pinky" joke **nahi** dub karna (excluded) |
| 4 | `04_MC_PICKAXE_FAIL.md` | Crafting mein hammer/pickaxe confusion | ~14s dub | Shouts sirf clearly sunai dene wale subtitle karo |
| 5 | `05_FORTNITE_FRANCE_WINS.md` | Finale: France jeeta $250K (in-video prize) | ~18s dub | Pickle/hot-dog visuals verify; Fortnite disclosure confirm |

Deferred (is batch mein nahi): city blow-up (promo tease hai), opening montage (payoff nahi),
North Korea wali personal storyline (sensitive — human review ke bina clip nahi).

\*Dub length matlab Hindi lines bolne ka andaza samay — asal clip length source in/out se aayegi;
dub ko clip ke andar fit karna hai (render mein `-shortest`).

## Posting order (permission ke baad)

02 → 01 → 04 → 03 → 05 (halka funny pehle, finale payoff sabse last)
