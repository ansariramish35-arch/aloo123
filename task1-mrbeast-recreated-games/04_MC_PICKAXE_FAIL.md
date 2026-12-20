# Clip 04 — MC_PICKAXE_FAIL (Hammer vs pickaxe confusion)

**Status: BLOCKED (rights + source file + timecode pending)** | Dub: Hindi | Subtitles: English

## A. Summary
- Idea: Minecraft pyramid — sahi item sahi order mein. ek team "hammer!" degi, jawab "yeh pickaxe hai!" — aur commentary kehta hai, ek chhoti galti $250,000 dubo sakti hai.
- Kyun strong hai: bina Minecraft jaane bhi funny samajh aata hai; Indian audience ko Minecraft bohot pasand hai.
- Dub length: ~14 second (5 lines). Confidence: Medium (shouts ke exact shabdon ko file/audio mein verify karna hoga).

## Dub script

| Speaker | English (source) | Hindi dub | English subtitle |
|---|---|---|---|
| Jimmy (rules) | The right item has to go in the right order | हर आइटम सही क्रम में रखना होगा | The right item must go in the right order |
| Contestant | Hammer! | हथौड़ा! | Hammer! |
| Jimmy | No, that's not a hammer, that's a pickaxe! | नहीं, ये हथौड़ा नहीं है — ये पिकैक्स है! | No, that's not a hammer. That's a pickaxe! |
| Jimmy/Narrator | They might lose a quarter of a million dollars because they don't play Minecraft | माइनक्राफ्ट न खेलने की वजह से वे ढाई लाख डॉलर हार सकते हैं | They might lose a quarter of a million dollars because they don't play Minecraft |
| Jimmy | All three teams crafted their pickaxes, but blue team got through first | तीनों टीमों ने पिकैक्स बनाया, लेकिन ब्लू टीम पहले पहुँची | All three teams crafted their pickaxes, but blue team got through first |

*"$250,000" ko $250K bolna safe hai — subtitle mein $250,000 rakha hai taaki source se match kare. Dub mein "ढाई लाख डॉलर" (quarter million) bola hai.*
Roman lines `dub-script.csv` mein.

## B. Timecodes
- Locate phrase: `never played Minecraft before`
- In: rules line se (ya "hammer!" shout se) · Out: blue-team-win line ke baad
- Status: **Timestamp needed** (`timecodes.json` mein bharna hai)

## C. Edit plan
1. Rules line (1 line) — bina iske confusion samajh nahi aayega
2. Hammer shout → correction → $250K stakes line bina kaate
3. Blue team payoff par end
- Background shouts ke unclear shabdo ko subtitle/dub mat karo — sirf clearly sunai dene wali lines.
- "Never played Minecraft" wali insult-style line ko dub mein soften karo ya kaat do (is package mein stakes-line rakhi hai, insult nahi).

## D. Framing
- `blurpad` default (pyramid wide shot) — item close-up mile to crop sochna

## E. Subtitles
- File: `subs/04_mc_pickaxe_en.srt` — template timings, dub ke baad align
- "Pickaxe" par emphasis (ASS styling option)

## F. Cover
- Primary (Roman Hindi): **Pickaxe pe $250K haar sakte hain!**
- Devanagari option: **पिकैक्स पे $250K हार सकते हैं!**
- Confusion wali reaction frame (verify karke) — dono items (hammer/pickaxe) dikhein to best

## G. Publishing (draft)
- Title: $250,000 on the line... and they grabbed the wrong tool (Minecraft IRL)
- Caption: "Minecraft pyramid mein har item sahi order mein rakhna tha. Ek team 'hammer!' boli — aur jawab mila 'yeh pickaxe hai'. Ek chhoti si galti $250,000 dubo sakti thi... [Source: MrBeast — I Recreated Video Games in Real Life] Permission confirm hone ke baad post hoga."
- Hashtags (draft): #Minecraft #MrBeast #RealLifeGaming
- Tag/disclosure: **Confirm before publishing**

## H. Export / render
```bash
bash render_clips.sh 04
```

## I. QC
- Rights: **CONFIRMED BY USER (2026-12-20)** · Timecode: **FAIL** · Context: PASS (rules + stakes lines) · Hook/Meaning: PASS · Claims: NEEDS REVIEW ($250K in-video prize attributed) · Subtitles: NEEDS REVIEW (shouts verify) · Cover: NEEDS REVIEW · Music/assets: FAIL/BLOCKED · **Final: BLOCKED**
