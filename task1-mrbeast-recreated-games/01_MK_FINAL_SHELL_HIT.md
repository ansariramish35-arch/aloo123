# Clip 01 — MK_FINAL_SHELL_HIT (Mario Kart shell hit)

**Status: BLOCKED (rights + source file + timecode pending)** | Dub: Hindi | Subtitles: English

## A. Summary
- Idea: Mario Kart final straightaway — Jimmy kehta hai "ab shell maarne ka time hai", shell lagta hai, peeche wale sab bahar.
- Kyun strong hai: setup → dare → hit → elimination payoff, kuch seconds mein complete.
- Dub length: 17.1 second (4 lines; audio generated, SRT aligned). Confidence: Medium (transcript strong, visuals/file verify baaki).

## Dub script (ye lines Hindi mein dub hongi)

| Speaker | English (source) | Hindi dub | English subtitle |
|---|---|---|---|
| Jimmy (setup) | You gotta pass me or you're gonna get out | तुम्हें मुझसे आगे निकलना होगा, वरना तुम बाहर हो जाओगे | You have to pass me, or you're out |
| Jimmy | If anyone has a shell, this is the time to hit me | जिसके पास भी शेल है, अब उसे चलाने का सही समय है | If anyone has a shell, now's the time to fire it |
| Contestant | Oh no, I got hit by a shell! | ओह नो! मुझे शेल लग गया! | Oh no! I got hit by a shell! |
| Jimmy | Everyone behind me is now eliminated... | मेरे पीछे वाले सब बाहर हो गए। आगे वाले अगले गेम में जाएँगे। | Everyone behind me is out. Everyone ahead moves on. |

Roman lines `dub-script.csv` mein hain. Voice: Jimmy = male (`hi-IN-MadhurNeural`).

## B. Timecodes
- Locate phrase: `If anyone has a shell, this is the time to hit me` (YouTube transcript search)
- In: `timecodes.json` mein bharna hai (`in: null` abhi) — **Timestamp needed**
- Out: elimination line ke end par (verify karke bharna)
- Must-keep context: finish-before-Jimmy rule + six-behind elimination wali lines

## C. Edit plan
1. Dare line se start (pehle ki race footage mat rakho)
2. Hit tak ka beat bina kaate rakho
3. Elimination line par end
- Koi fake shell sound effect nahi jo footage mein na ho. Sponsor thanks is moment mein transcript mein nahi hai — rakho bhi mat.

## D. Framing
- Default: `blurpad` (race wide shot vertical crop mein katega) — khaas close-up mile to `crop`
- Hindi audio source English audio ko replace karega render mein.

## E. Subtitles
- File: `subs/01_mk_shell_en.srt` (English, Hindi lines ka) — timing template hai, dub ke baad align karna
- Crowd shouts ke andaza shabdon ko subtitle mat karo

## F. Cover
- Primary (Roman Hindi): **Usne bola — shell maaro!**
- Devanagari option: **उसने कहा — शेल मारो!**
- Hit wali frame (file mein verify karke) + bold text neeche. Chhote phone size par preview zaroor karo.

## G. Publishing (draft — confirm karke hi post)
- Title: Hit by a shell in real-life Mario Kart
- Caption: "Final straightaway ka rule simple tha: Jimmy se pehle finish karo, warna bahar. Phir Jimmy ne khud bola — 'ab shell maarne ka time hai'... aur shell lag gaya! [Source: MrBeast — I Recreated Video Games in Real Life] Permission confirm hone ke baad post hoga."
- Hashtags (draft, campaign confirm baaki): #MarioKart #MrBeast #RealLifeGaming
- Creator tag / disclosure: **Confirm before publishing** (kuch diya nahi gaya abhi)
- CTA (optional): "Full video MrBeast ke channel par dekho" — sirf tab jab rights/link allowed ho

## H. Export / render
```bash
bash render_clips.sh 01
# Output: clips/mrbeast_01_mk_final_shell_hit_<date>.mp4 (1080x1920, Hindi audio, English subs burned)
```

## I. QC
- Rights: **CONFIRMED BY USER (2026-12-20)** · Timecode: **FAIL (Timestamp needed)** · Context: PASS (draft) · Hook: PASS · Meaning: PASS (koi reorder nahi) · Claims: NEEDS REVIEW (prize/rule = in-video baat, caption mein attributed) · Subtitles: NEEDS REVIEW (dub ke baad align) · Cover: NEEDS REVIEW (visual verify) · Music/assets: FAIL/BLOCKED · **Final: BLOCKED**
