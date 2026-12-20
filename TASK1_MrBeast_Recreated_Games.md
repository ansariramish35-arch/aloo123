# TASK 1 — Instagram Reels Clipping Package (DRAFT)

> **Status: BLOCKED — Needs permission confirmation. NOT ready to publish, and
> not yet cut.** Source is a public YouTube URL supplied by the user on
> 2026-12-20 ("First Task"). No clips below have been downloaded or rendered:
> direct download from this sandbox is network-blocked (yt-dlp → youtube.com
> TLS EOF, tested), no local video file was supplied, and no rights/campaign
> permission for MrBeast/Beast Industries footage has been confirmed.
> Public availability does **not** mean free to download, edit, repost, or
> monetize. This is a transcript-grounded draft edit plan to execute only
> after the blockers in "Project Check" are cleared. No views, virality,
> growth, approval, income, or payment outcome is promised anywhere below.

---

## Project Check

- **Authorized source path:** No local file supplied. Source URL (user-supplied): https://www.youtube.com/watch?v=hUYP14z7zOQ
- **Source file accessible:** No local file. In-sandbox `yt-dlp --skip-download` to youtube.com fails (TLS/SSL connection closed). Page metadata + full transcript were inspected via web fetch instead; the video file itself has **not** been inspected frame-by-frame.
- **Source duration and format, if inspected:** Per YouTube page (fetched 2026-12-20): **23:06**, landscape, Entertainment. Resolution, frame rate, codecs, and audio condition: **not inspected (no file) — unknown, not invented.** Thumbnail image was served with the page fetch.
- **Transcript available:** Yes — full auto-transcript text reviewed via the YouTube page (all 4 fetch chunks). **No timestamps** in the fetched transcript; caption-track API attempts failed (timedtext HTTP 500; Invidious unavailable). All timecodes below are therefore *"Timestamp needed — locate this moment in the source"* with the exact search phrase to click in YouTube's transcript panel.
- **Rights / permission status:** **NOT CONFIRMED.** Creator: **MrBeast** (`@MrBeast`) — "I Recreated Video Games in Real Life", uploaded 2026-12-16 per YouTube page. No permission, licence, or clipping-campaign authorization has been supplied or verified. Publication status for every clip: **Needs permission confirmation / BLOCKED.**
- **Campaign rules reviewed:** None supplied. Source-video description sponsor/partner disclosures noted (must be re-checked for any clip that touches those segments): Beast Games Season 3 on Prime Video; FortnitePartner (first-person mode segment); BlueShockPartner & RacingforParkinsonsPartner (Mario Kart segment thanks); GeminiPartner (Among Us segment); music via extrememusic.com (source music licensing for Instagram repost unconfirmed).
- **Reference files available:** No (see REELS_CLIPPING_PACKAGE.md / TOOLCHAIN.md). Unchanged.
- **Missing information:** Written permission/campaign authorization + its rules (tags, disclosures, allowed account, attribution, monetization); local video file or timestamped captions; clip destination account; target audience; output language; number of clips; preferred length; CTA; destination link; brand assets; editor/delivery limits.
- **Publication blockers or items needing confirmation:**
  1. **Rights:** MrBeast/Beast Industries permission or a verified official clipping campaign covering (a) editing, (b) posting on the intended account, (c) Instagram, (d) monetization if any.
  2. **File + timecodes:** Upload the video file (or timestamped .srt) to this repo; verify every locate-phrase against picture/audio before finalizing in/out points.
  3. **Sponsor/IP/music:** Fortnite/Gemini/BlueShock/Racing-for-Parkinson's segments, extrememusic tracks, and recreated game IP (Mario Kart, Call of Duty/Nuketown, Minecraft, Among Us, Fortnite) — clips touching sponsor pitches need disclosure + clearance decisions (see per-clip notes).
  4. **Visual verification:** This draft is transcript-only. Every visual claim (kart hit, paintball markers, pickle/hot-dog costumes, city explosion) must be eyeballed in the file before export.
  5. **Intake:** audience, language, account, CTA, campaign tags/disclosures (Appendix 1 of REELS_CLIPPING_PACKAGE.md).

### Source facts extracted (Phase 2, attributed — not independently verified)

- Format of the video: five real-life game recreations in elimination sequence — Mario Kart (karts, mystery-box items: mushroom = faster gear, banana = GPS-marked drop, green shell), Call of Duty Nuketown (paintball, teams yellow vs blue; team losing all players first is eliminated), Minecraft (3-level gold pyramid, teams India/USA/Mexico, craft tools in correct order), Among Us (hidden imposter revealed to viewers only; Gemini-assisted tasks; ends at 3 players; $10,000 twist line), Fortnite finale (headshots-only, shrinking zone; Cayman Islands vs France final; winner stated in-video as $250,000).
- Prize framing in-video: contestants compete for "a quarter million dollars" ($250,000) in this video; Beast Games S3 ($5M, Prime Video) is promoted in-video and in the description.
- Sensitive/qualified material flagged: a contestant storyline referencing escape from North Korea (personal-history claim — do not clip without full context + human review); "cut his pinky" joke after the pinky-swear (see Clip 3 do-not-use note); a Guinness World Record claim for the Fortnite segment (speaker claim — do not restate as verified fact in captions); "first time in 1,500 years" Colosseum line in the outro promo (do not clip as factual copy).
- View/like counts on the page at fetch (57,236,405 views / 773,649 likes, 2026-12-20) are volatile metadata — deliberately **not** used in any title, cover, or caption below.

---

## Clip Shortlist

| Rank | Clip label | Source timecode | Approx. duration | Main moment | Audience value | Context or risk note |
|---|---|---|---|---|---|---|
| 1 | MK_FINAL_SHELL_HIT | Timestamp needed — search: `"this is the time to hit me"` | ~25-40s (to confirm) | Jimmy invites a shell hit in the Mario Kart final; gets hit; racers behind him are eliminated | Instant stakes + payoff; race visual | Keep the "finish before me / six behind eliminated" rule lines; verify shell-hit visuals in file |
| 2 | NUKE_AMMO_JOKE | Timestamp needed — search: `"all I am to you, ammo"` | ~20-35s (to confirm) | Jimmy sniped instantly in paintball Nuketown; "You're ammo and money for me" banter | Funny, quotable, human moment | Include paintball-not-real-guns setup line; human-review marker visibility |
| 3 | AMONGUS_PINKY_REVEAL | Timestamp needed — search: `"pinky swearing"` | ~40-60s (to confirm) | Rick pinky-swears he's not the imposter, is voted out, then reveals he was | Twist payoff; among-us fans | Needs vote + $10k-twist context; **exclude** "cut his pinky" joke or keep only with clear joking context after human review |
| 4 | MC_PICKAXE_FAIL | Timestamp needed — search: `"never played Minecraft before"` | ~30-45s (to confirm) | Team confuses hammer/pickaxe while crafting under $250k pressure | Comedy + clear stakes; crafting visual | Keep one stakes line ("correct order" / quarter-million) |
| 5 | FORTNITE_FRANCE_WINS | Timestamp needed — search: `"pickle versus a hot dog"` | ~35-55s (to confirm) | Final two, storm closing, missed shots, France wins the in-video $250,000 | Climax payoff of whole video | **Verify pickle/hot-dog visuals** (transcript only so far); avoid Fortnite sponsor-pitch lines or add partner disclosure; omit Guinness claim |
| 6 | NUKE_CITY_BLOWUP (deferred) | Timestamp needed — search: `"blow up the city with a giant bomb"` | ~20-30s (to confirm) | Nuketown match ends by blowing up the replica city | Big visual payoff | Deferred: payoff is a Beast Games S3 promo tease (bunker) — disclosure/rights review first |
| — | OPENING_MONTAGE_HOOK (deferred) | Timestamp needed — first spoken lines | ~15-20s (to confirm) | "I recreated the biggest video games on the planet…" montage | Strong hook, no internal payoff | Deferred: teaser for full video; useful only if destination is driving full-video views |

**Selected for full draft packages below: Clips 1-5.** Deferred: city blow-up (promo-heavy), opening montage (no payoff). Also deferred/flagged: the North Korea escape storyline (sensitive personal claim — human review mandatory, do not short-clip), Mario Kart banana/GPS explainer (informative but slow; usable as an evergreen explainer only after a payoff is found in the file).

Scores (Phase 3, 1-5; audience assumed general gaming/entertainment *unconfirmed* — re-score once audience is supplied): Clip 1: A5 B5 C5 D4 E4 F2* G4 · Clip 2: A4 B4 C4 D4 E5 F2* G3 · Clip 3: A4 B5 C5 D4 E3 F2* G3 · Clip 4: A4 B4 C4 D5 E4 F2* G4 · Clip 5: A3 B4 C5 D4 E3 F1* G3 (*F = brand/campaign fit scored 1-2 for **all** clips until permission/campaign rules exist — that is the blocker, not the content.)

---

## CLIP 1 — MK_FINAL_SHELL_HIT

### A. Clip summary
- Main idea: In the real-life Mario Kart final, Jimmy says "this is the time to hit me" — and immediately gets shelled; everyone behind him is eliminated.
- Why this moment: complete setup → dare → hit → elimination payoff in seconds; the race stakes are stated on-screen/in-dialogue.
- Intended audience: Unconfirmed (draft assumes general gaming/entertainment)
- Standalone context: Must retain: racers finishing before Jimmy move on; the six behind him are eliminated when he finishes.
- Recommended target duration: 25-40s (confirm against file)
- Confidence: Medium — transcript-strong, but visuals/timecodes unverified (no file)

### B. Source timecodes and transcript
- In-point: **Timestamp needed — locate by searching transcript for:** `If anyone has a shell, this is the time to hit me`
- Out-point: **Timestamp needed —** end at the elimination rule payoff (`Everyone behind me is now eliminated` / `everyone in front of me is going to the next video game`)
- Timecode status: **Timestamp needed** (no timestamped captions obtained; verify against player before export)
- Opening spoken words: "If anyone has a shell, this is the time to hit me." (exact wording to verify in audio; auto-transcript casing/punctuation unreliable)
- Closing spoken words: elimination/next-game line (verify exact)
- Exact key quote or moment: "Oh, nooo!! I got hit by a SHELL!" (verify)
- Words or context that must not be removed: finish-before-me rule; six-behind elimination rule
- Unclear audio: crowd shouts/overlaps throughout the race — transcribe only Jimmy's narrated rule lines + the hit reaction; mark crowd audio [unclear] rather than guessing words

### C. Edit decision list
| Order | Source time / duration | Edit action | Audio / dialogue | On-screen text or visual |
|---|---|---|---|---|
| 1 | Locate: shell-dare line | Start exactly on the dare line (no cold-cart race footage before it) | Jimmy dare line | Race wide shot; cover-safe framing |
| 2 | Next ~10-20s | Keep race-to-hit beat uninterrupted | Crowd + shell hit | Shell/hit visual — **verify in file** |
| 3 | Payoff | End on elimination rule line + reaction | Jimmy rule payoff | End card: none (avoid fake end screens) |

- First frame: kart race action with Jimmy visible (verify). Hook: the dare line itself. Main development: hit lands. Payoff: elimination consequence. Ending: rule line, no awkward mid-shout cut.
- Cut points: only at the dare, the hit, and the payoff line. No jump cuts inside shouted crowd audio.
- Do-not-edit notes: do not move the hit earlier/later relative to the dare; do not add shell sound effects that fake a hit the footage doesn't show; Mario Kart segment thanks (BlueShock/Racing for Parkinson's) are elsewhere in the segment — this moment contains no sponsor pitch in transcript, keep it that way.

### D. Vertical framing and design
- Crop/reframing: 9:16 crop risks losing karts at frame edges — prefer `blurpad` full-frame (scripts/make_vertical_clip.py) unless the kept beat is Jimmy close-up (verify in file; then `crop` with auto_reframe --detector auto).
- Speaker position: Jimmy/kart center; keep hit reaction in middle third.
- Subtitle placement: lower-third safe area; don't cover kart action center.
- Brand assets required: none supplied — confirm before adding logos/watermarks.
- Design risks: fast wide race footage in vertical crop can confuse — blurpad mitigates.

### E. Subtitle instructions
- Burned-in SRT/ASS from verified transcript only; max 2 lines; emphasis: **SHELL**, **eliminated**.
- Words requiring verification: rule lines (finish/eliminated/next game). Crowd shouts: transcribe sparingly or omit; never invent.
- Delivery: burned-in + sidecar .srt on request.

### F. Instagram cover tile
- Exact primary wording: **He dared them to shell him**
- Optional secondary: Real-life Mario Kart
- Composition: Jimmy/kart hit-reaction frame (verify), bold white text bottom-third on dark gradient.
- Safe-area: centre-safe; preview at phone size. Wording is paraphrase of the dare + hit — supported by transcript; confirm visual before use.

### G. Publishing package
- Reel title / headline: Hit by a shell in real-life Mario Kart
- Caption / description: "Final straightaway rules in this Mario Kart race: anyone who finished before Jimmy moved on — and the six racers behind him were eliminated when he finished. Then someone actually hit him with a shell. [Source: "I Recreated Video Games in Real Life" — MrBeast, YouTube] Clip posted pending permission confirmation."
- CTA: Optional CTA (none supplied): "Watch the full video on MrBeast's channel" only if rights/destination allow linking.
- Hashtags: #MarioKart #RealLifeGaming #MrBeast — **confirm campaign tags before publishing; add none that imply endorsement**
- Required account tags: **Confirm before publishing** (none supplied). Attribution to @MrBeast/channel as rights holder to be confirmed in permission terms.
- Required disclosure: **Confirm before publishing.** No sponsor pitch in this moment per transcript; destination-account + paid-partnership settings per campaign terms.
- Optional pinned comment: "Rule was: finish ahead of Jimmy or you're out. The shell came right after he said 'now's the time to hit me.'"
- Link handling: NONE (no destination link supplied)
- Human confirmation needed: rights, shell-hit visual, timecodes, subtitle text.

### H. Export instructions
- Filename: `mrbeast_01_mk_final_shell_hit_[upload-date].mp4` (date = export date once authorized)
- 9:16, 1080×1920, source fps, MP4/H.264/AAC, loudnorm -14 LUFS option (--loudnorm), +faststart.

### I. Final quality-control checklist
- Source rights confirmed: **FAIL — BLOCKED** (no permission supplied)
- Clip timecodes checked: **FAIL — Timestamp needed** (no file/captions)
- Clip has enough context: PASS (draft, transcript-based; re-verify in file)
- Hook supported by actual clip: PASS (dare line is the hook)
- Edit preserves speaker meaning: PASS (no reordering)
- Names/numbers/claims checked: NEEDS REVIEW (prize/rule lines are in-video claims; attribute to the video)
- Subtitles match audio: NEEDS REVIEW (no audio checked yet)
- Cover wording accurate: NEEDS REVIEW (verify hit visual)
- Safe areas: NEEDS REVIEW (depends on chosen framing)
- Music/graphics/B-roll authorized: FAIL — BLOCKED (source music = extrememusic; no added assets cleared)
- Campaign requirements followed: FAIL — BLOCKED (none supplied)
- Caption/CTA/tags/disclosures correct: NEEDS REVIEW (draft only)
- Export spec: PASS (spec defined; not yet rendered)
- **Final publication status: BLOCKED**

---

## CLIP 2 — NUKE_AMMO_JOKE

### A. Clip summary
- Main idea: In paintball Nuketown, Jimmy is sniped almost immediately and asks if he's just "ammo" — answer: "You're ammo and money for me."
- Why this moment: fast, funny, self-contained banter with a clear visual gag (instant elimination).
- Confidence: Medium (transcript-strong; visuals/markers need review)

### B. Source timecodes and transcript
- In-point: **Timestamp needed — search:** `I just got sniped from across the map`
- Out-point: **Timestamp needed —** after the "Mr. MONEY!" beat (verify exact closing words in audio)
- Timecode status: **Timestamp needed**
- Opening spoken words: snipe reaction line (verify), preceded optionally by setup: "we'll be using paintball guns" (from Nuketown intro — search `"paintball guns"`)
- Exact key quote: "Is this all I am to you, ammo?!" / "You're ammo and money for me." (verify wording)
- Must not remove: paintball context line (prevents real-weapon misreading); the loot/ammo exchange itself
- Unclear audio: overlapping battle shouts — keep only the exchange lines

### C. Edit decision list
| Order | Source time / duration | Edit action | Audio / dialogue | On-screen text or visual |
|---|---|---|---|---|
| 1 | Locate: paintball line (optional 1-line setup) | Brief context, then jump to snipe | Setup line | Nuketown wide |
| 2 | Snipe beat | Keep reaction uninterrupted | "sniped from across the map" | Hit/elimination visual (verify) |
| 3 | Banter | Keep exchange to "Mr. MONEY!" | Jimmy + opponent | Faces if visible (verify) |

- Do-not-edit: do not present paintball markers as real firearms — keep the paintball line and paintball visual context; no added gun sounds.

### D. Vertical framing and design
- Blurred-pad recommended (wide Nuketown map loses context in crop). Subtitles lower-third; don't cover the snipe reaction.
- Risk: fast cuts across the map — verify each kept frame reads in vertical.

### E. Subtitle instructions
- Emphasis: **ammo**, **money**. Verify "looting" wording in audio (auto-transcript may paraphrase). Burned-in + sidecar.

### F. Instagram cover tile
- Primary: **Sniped before he could play** · Secondary: Paintball Nuketown, real life
- Composition: snipe-reaction frame (verify), bold bottom text._preview at small size.

### G. Publishing package
- Title: Sniped instantly in real-life Nuketown
- Caption: "Paintball Nuketown, real guns replaced with paintball markers — Jimmy got sniped from across the map before he could play, and the loot conversation that followed was brutal. [Source: MrBeast — 'I Recreated Video Games in Real Life'] Posted pending permission confirmation."
- CTA: Optional CTA (see Clip 1). Hashtags: #CallOfDuty #Nuketown #Paintball — confirm campaign tags.
- Tags/disclosure/pinned/link: same confirm-before-publishing status as Clip 1. Pinned suggestion: "He didn't even get to play — 'Bruh, I didn't even get to PLAY' energy."
- Human confirmation: rights; marker/visual policy review on the destination account; timecodes; exact banter wording.

### H. Export instructions
- `mrbeast_02_nuke_ammo_joke_[date].mp4`; 1080×1920, source fps, H.264/AAC, -14 LUFS, +faststart.

### I. QC checklist
Rights FAIL/BLOCKED · Timecodes FAIL (Timestamp needed) · Context PASS (with paintball line) · Hook PASS · Meaning PASS · Claims PASS (no factual claims; banter) · Subtitles NEEDS REVIEW · Cover NEEDS REVIEW (verify snipe visual) · Safe areas NEEDS REVIEW · Music/assets FAIL/BLOCKED · Campaign FAIL/BLOCKED · Caption/tags NEEDS REVIEW · Export PASS (spec) · **Status: BLOCKED**

---

## CLIP 3 — AMONGUS_PINKY_REVEAL

### A. Clip summary
- Main idea: Down to three, Rick pinky-swears he's not the imposter, gets voted out — then admits he was, while the others collect the $10,000 twist.
- Why this moment: strongest twist/payoff in the video; needs the vote context to land.
- Confidence: Medium-Low (structure clear in transcript; exact vote/reveal wording + who-speaks lines must be verified in audio — several similar "I'm not the imposter" lines)

### B. Source timecodes and transcript
- In-point: **Timestamp needed — search:** `pinky swearing` (locate the pinky-swear exchange; include the immediately preceding final-three setup)
- Out-point: **Timestamp needed —** after reveal payoff lines (others' $10,000 / Rick's final chance at the in-video $250,000 — verify exact wording)
- Opening spoken words: final-three / pinky exchange — **verify speaker attribution in audio** (multiple contestants say similar lines)
- Must not remove: (1) three-players-left rule, (2) $10,000-on-correct-vote twist line, (3) pinky swear, (4) vote result, (5) reveal. 
- **Do-not-use (draft decision):** the "cut his pinky" joke exchange — exclude from the edit (tone/context risk) unless a human reviewer approves keeping it with full joking context.
- Unclear audio: overlapping emergency-meeting cross-talk — only scripted rule/reveal lines get burned subtitles.

### C. Edit decision list
| Order | Source time / duration | Edit action | Audio / dialogue | On-screen text or visual |
|---|---|---|---|---|
| 1 | Final-three setup | Shortest accurate setup (3 left; correct vote pays $10k) | Setup/twist lines | Meeting visuals (verify) |
| 2 | Pinky swear | Keep uninterrupted | Pinky-swear exchange | Faces/hands if visible (verify) |
| 3 | Vote + reveal | Keep vote result then reveal payoff; cut the pinky-cut joke | Reveal lines | Reaction (verify) |

- Sponsor note: Gemini task-help/app lines are **outside** this moment in the transcript — keep them out; if any Gemini branding is visible in kept frames, flag for partner-disclosure review (GeminiPartner in source description).

### D. Vertical framing and design
- Meeting-room faces likely suit tracked crop (auto_reframe --detector auto) — verify each kept face in frame; blurpad if group shot. Subtitles must not cover faces/hands (pinky visual).

### E. Subtitle instructions
- Emphasis: **imposter**, **$10,000**. Speaker labels recommended (Rick vs others) **only after audio verification** of who says what. Burned-in + sidecar.

### F. Instagram cover tile
- Primary: **He pinky-swore he was NOT the imposter** · Secondary: Then he revealed the truth
- Composition: pinky-swear/reveal reaction frame (verify). Don't use the word "cut" from the excluded joke in cover copy.

### G. Publishing package
- Title: The pinky-swear imposter reveal
- Caption: "Down to three in real-life Among Us. The twist: vote out the imposter and everyone still in gets $10,000. Rick pinky-swore he was innocent… then the reveal happened. [Source: MrBeast — 'I Recreated Video Games in Real Life'] Posted pending permission confirmation."
- CTA/tags/disclosure/pinned/link: confirm-before-publishing (same status). Hashtags draft: #AmongUs #MrBeast — confirm campaign set. Pinned dare: none (avoid encouraging deception-as-gameplay imitation beyond describing the show segment — keep pinned factual).
- Human confirmation: rights; speaker attribution; $10k twist exact terms as spoken; pinky-joke exclusion; any visible Gemini branding.

### H. Export instructions
- `mrbeast_03_amongus_pinky_reveal_[date].mp4`; 1080×1920, source fps, H.264/AAC, -14 LUFS.

### I. QC checklist
Rights FAIL/BLOCKED · Timecodes FAIL (Timestamp needed) · Context PASS (with 3-left + twist lines) · Hook PASS (pinky swear) · Meaning NEEDS REVIEW (verify attributions) · Claims NEEDS REVIEW (attribute $10k/$250k to in-video rules as spoken) · Subtitles NEEDS REVIEW · Cover NEEDS REVIEW (verify pinky visual) · Safe areas NEEDS REVIEW · Music/assets FAIL/BLOCKED · Campaign FAIL/BLOCKED · Caption/tags NEEDS REVIEW · Export PASS · **Status: BLOCKED**

---

## CLIP 4 — MC_PICKAXE_FAIL

### A. Clip summary
- Main idea: Teams must craft the correct Minecraft tool in the correct order — one team keeps calling a pickaxe a hammer while a quarter-million prize hangs over them; all three teams eventually craft stone pickaxes, blue first through.
- Why this moment: relatable comedy (never played the game) + crystal-clear stakes.
- Confidence: Medium (transcript-strong; crafting-table visuals to verify)

### B. Source timecodes and transcript
- In-point: **Timestamp needed — search:** `never played Minecraft before`
- Out-point: **Timestamp needed —** after "blue team is the first through" line (verify)
- Opening spoken words: hammer/pickaxe confusion exchange (verify exact: "HAMMER!" / "that's not a hammer — that's a PICKAXE!")
- Must not remove: correct-order rule line + quarter-million stakes line ("They might lose a quarter of a million dollars 'cuz they don't play Minecraft" — Jimmy's narration; attribute as commentary, not fact)
- Unclear audio: shouted crafting instructions — subtitle only clear instruction lines; mark rest [unclear]

### C. Edit decision list
| Order | Source time / duration | Edit action | Audio / dialogue | On-screen text or visual |
|---|---|---|---|---|
| 1 | Rules (1 line) | Correct-order rule | Narration rule line | Crafting table visual (verify) |
| 2 | Confusion beat | Hammer/pickaxe exchange uninterrupted | Team shouts (clear lines only) | Faces/table (verify) |
| 3 | Stakes + payoff | Stakes line, then all-crafted/blue-first payoff | Narration | Obstacle wall visual (verify) |

### D. Vertical framing and design
- Crafting table + faces: check both fit — blurpad if table detail matters, tracked crop if faces matter; decide from file. Lower-third subtitles.

### E. Subtitle instructions
- Emphasis: **PICKAXE**, **quarter of a million**. Verify shouted words; do not subtitle guessed shouts.

### F. Instagram cover tile
- Primary: **They might lose $250K over a pickaxe** (paraphrase — no quote marks) · Secondary: Real-life Minecraft pyramid
- Composition: crafting-table/pickaxe frame (verify).

### G. Publishing package
- Title: Real-life Minecraft crafting went wrong
- Caption: "Three levels, three teams (India, USA, Mexico), one rule: craft the right tools in the right order. One team had clearly never played Minecraft — and in Jimmy's words, they might lose a quarter of a million dollars over it. [Source: MrBeast — 'I Recreated Video Games in Real Life'] Posted pending permission confirmation."
- CTA/tags/disclosure: confirm before publishing (same status). Hashtags draft: #Minecraft #RealLifeGaming.
- Human confirmation: rights; visuals (hammer/pickaxe exchange actually visible); prize attribution wording.

### H. Export instructions
- `mrbeast_04_mc_pickaxe_fail_[date].mp4`; 1080×1920, source fps, H.264/AAC, -14 LUFS.

### I. QC checklist
Rights FAIL/BLOCKED · Timecodes FAIL (Timestamp needed) · Context PASS (rules+stakes kept) · Hook PASS · Meaning PASS (draft) · Claims NEEDS REVIEW (attribute prize line to narration) · Subtitles NEEDS REVIEW · Cover NEEDS REVIEW (verify visual) · Safe areas NEEDS REVIEW · Music/assets FAIL/BLOCKED · Campaign FAIL/BLOCKED · Caption/tags NEEDS REVIEW · Export PASS · **Status: BLOCKED**

---

## CLIP 5 — FORTNITE_FRANCE_WINS

### A. Clip summary
- Main idea: Fortnite finale down to Cayman Islands vs France (headshots only, storm closing): repeated misses, then France wins the in-video $250,000.
- Why this moment: the video's climax payoff; final-two tension needs only two context lines.
- Confidence: Medium-Low (payoff lines clear; costume description + sponsor proximity need visual/file verification)

### B. Source timecodes and transcript
- In-point: **Timestamp needed — search:** `pickle versus a hot dog`
- Out-point: **Timestamp needed —** after France win reaction ("France is NEVER gonna believe it" beat — verify exact closing words; stop before Beast Games trailer outro)
- Opening spoken words: "It's now Cayman versus France" / pickle-vs-hot-dog line — **verify the pickle/hot-dog description against visuals before any use**
- Must not remove: headshots-only rule (search `"headshots ONLY"`, may need a 1-line text-free setup from earlier in segment — include as clip head if framing needs it), storm-closing line, miss/win payoff lines.
- Must exclude: Fortnite first-person-mode sponsor pitch lines anywhere in the kept span; the Guinness World Record claim (omit from caption/cover unless independently verified — speaker claim only); Beast Games trailer outro.
- Unclear audio: rapid final calls — verify "Cayman is OUT" / win lines in audio.

### C. Edit decision list
| Order | Source time / duration | Edit action | Audio / dialogue | On-screen text or visual |
|---|---|---|---|---|
| 1 | Final-two setup | Cayman vs France + stakes line | Setup lines | Finalists (verify costumes) |
| 2 | Misses/storm | Keep miss-miss-storm escalation; no sponsor pitch | Calls + storm line | Zone/storm visual (verify) |
| 3 | Payoff | Hit → out → win reaction; hard stop before outro promo | Win lines | Winner reaction (verify) |

### D. Vertical framing and design
- Wide battle-royale field: blurpad likely safest; tracked crop only if winner close-up dominates the payoff (verify). Subtitles lower-third, clear of storm/action center.

### E. Subtitle instructions
- Emphasis: **OUT**, **won**. Verify country names + win lines in audio. Burned-in + sidecar.

### F. Instagram cover tile
- Primary: **Pickle vs hot dog for $250,000** — **NEEDS VISUAL VERIFICATION before use** (if costumes don't match, replace with: "Final two for $250,000: Cayman vs France")
- Composition: final-two frame (verify), bold bottom text.

### G. Publishing package
- Title: France wins the real-life Fortnite final
- Caption: "Headshots only, storm closing in, two players left: Cayman Islands vs France for the in-video $250,000 prize. Misses, reload panic, then the winning hit. [Source: MrBeast — 'I Recreated Video Games in Real Life'] Posted pending permission confirmation."
- CTA/tags/disclosure: **FortnitePartner proximity — confirm disclosure requirements before publishing even though the pitch lines are excluded**; no campaign tags supplied. Hashtags draft: #Fortnite #BattleRoyale — confirm set.
- Human confirmation: rights; costume/visual verification; sponsor disclosure decision; prize attribution ("in-video prize" wording kept).

### H. Export instructions
- `mrbeast_05_fortnite_france_wins_[date].mp4`; 1080×1920, source fps, H.264/AAC, -14 LUFS.

### I. QC checklist
Rights FAIL/BLOCKED · Timecodes FAIL (Timestamp needed) · Context PASS (headshots+storm lines) · Hook NEEDS REVIEW (verify pickle/hot-dog visual) · Meaning PASS (draft) · Claims NEEDS REVIEW (attribute prize; Guinness claim excluded) · Subtitles NEEDS REVIEW · Cover NEEDS REVIEW (visual verification mandatory) · Safe areas NEEDS REVIEW · Music/assets FAIL/BLOCKED · Campaign FAIL/BLOCKED · Caption/tags/disclosure NEEDS REVIEW (FortnitePartner) · Export PASS · **Status: BLOCKED**

---

## Batch-Level Notes

- **Repeated themes to avoid across the batch:** don't lead all five clips with the same "real life game $250K" framing — vary hooks (dare, joke, twist, crafting fail, finale). Don't reuse the same reaction shot across clips. Keep sponsor-pitch spans (Mario-Kart thanks, Gemini help, Fortnite mode pitch, Beast Games trailer) out of every edit above.
- **Suggested posting order (only after unblocking):** 2 (ammo joke — lightest standalone) → 1 (shell hit) → 4 (pickaxe) → 3 (pinky reveal) → 5 (France finale, strongest payoff last). Revisit once audience/account are known.
- **Shared visual system for covers:** bold white-on-dark-gradient bottom-third text, one accurate primary line (+ optional short secondary), no view-count bait, no fake quotes — paraphrases are unquoted, verbatim lines need audio verification.
- **Assets or information still needed:** permission/campaign confirmation (incl. creator tag/attribution + sponsor disclosures), local video file, timestamped captions, account/audience/language/CTA/link, brand assets.
- **Final recommendation:**
  - Ready to edit: **No** — pending file + timecode verification (edit plans above are execution-ready once a file lands: `make_vertical_clip.py` blurpad/crop, `auto_reframe.py --detector auto`, `style_subtitles.py`, `--loudnorm`)
  - Ready to publish: **No**
  - Needs human review: **Yes** (rights, visuals, sponsor/music/IP, sensitive-storyline exclusion)
  - **Blocked pending permission or brief clarification: YES**

### Unblock checklist for Task 1 (in order)
1. Confirm in writing who authorized clipping this MrBeast video, for which account, on Instagram, with what tags/disclosures/attribution (or the official campaign rules link/file).
2. Upload the video file to this repo (or a timestamped .srt + file) — sandbox cannot fetch youtube.com directly (TLS blocked, tested).
3. Confirm Appendix-1 intake (audience, language, count/length, CTA, link, brand assets).
4. Then: probe file → locate each search phrase → set exact in/out → verify visuals/subtitles → render 9:16 exports + covers → full QC re-check. No step above has been pre-empted by inventing timecodes or visuals.
