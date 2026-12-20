# Clip 02 — NUKE_AMMO_JOKE (Paintball Nuketown snipe)

**Status: Rights confirmed by user (2026-12-20). Dub ready (19.6s), SRT aligned. Pending: source file + timecode.** | Dub: Hindi | Subtitles: English

## A. Summary
- Idea: Paintball Nuketown mein Jimmy turant snipe ho jata hai — "kya main sirf ammo hoon?" jawab: "tum ammo aur paisa ho."
- Kyun strong hai: sabse funny, sabse standalone moment; setup ek line ka hai.
- Dub length: ~14 second (6 lines). Confidence: Medium (visuals/markers verify baaki).

## Dub script

| Speaker | English (source) | Hindi dub | English subtitle |
|---|---|---|---|
| Narrator | Since we don't have real guns, we'll be using paintball guns | असली गन नहीं है, इसलिए हम पेंटबॉल गन इस्तेमाल करेंगे | No real guns here, so we're using paintball guns |
| Jimmy | I just got sniped from across the map! | मुझे मैप के उस पार से स्नाइपर ने आउट कर दिया! | I just got sniped from across the map! |
| Jimmy | Bruh, I didn't even get to play! | यार, मुझे खेलने का मौका ही नहीं मिला! | I didn't even get to play! |
| Jimmy | Is this all I am to you, ammo? | क्या मैं तुम्हारे लिए सिर्फ एमो हूँ? | Is this all I am to you, ammo? |
| Opponent | You're ammo and money for me. | तुम मेरे लिए एमो और पैसा हो। | You're ammo and money for me. |
| Jimmy | Mr. Money! | मिस्टर मनी! | Mr. Money! |

Roman lines `dub-script.csv` mein. Voices: sab male (Jimmy/opponent alag tone dena record mein).

## B. Timecodes
- Locate phrase: `all I am to you, ammo`
- In: paintball setup line se (1 line context) · Out: "Mr. Money!" beat ke baad
- Status: **Timestamp needed** — `timecodes.json` mein bharna hai

## C. Edit plan
1. Paintball wali 1 line (yer zaroori — bina iske marker real gun jaise lag sakte hain)
2. Snipe reaction bina kaate
3. Ammo/money exchange pura, "Mr. Money!" par end
- Added gun sounds nahi. Battle shouts ke beech wali lines subtitle mat karo.

## D. Framing
- `blurpad` default (wide Nuketown map vertical crop mein katega). Subtitles neeche, reaction face par nahi.

## E. Subtitles
- File: `subs/02_nuke_ammo_en.srt` — template timings, dub ke baad align
- Emphasis shabdon par cascade: **ammo**, **money** (ASS styling local machine par chaahe to)

## F. Cover
- Primary (Roman Hindi): **Bina khele hi snipe ho gaya!**
- Devanagari option: **बिना खेले ही स्नाइप हो गया!**
- Snipe reaction frame (verify karke)

## G. Publishing (draft)
- Title: Sniped instantly in real-life Nuketown
- Caption: "Ye paintball Nuketown hai — real guns nahi. Jimmy map ke paar se snipe ho gaya bina khele, aur phir jo 'ammo aur paisa' wali baat hui... khud sun lo. [Source: MrBeast — I Recreated Video Games in Real Life] Permission confirm hone ke baad post hoga."
- Hashtags (draft): #CallOfDuty #Nuketown #Paintball
- Tag/disclosure: **Confirm before publishing**

## H. Export / render
```bash
bash render_clips.sh 02
```

## I. QC
- Rights: **CONFIRMED BY USER (2026-12-20)** · Timecode: **FAIL** · Context: PASS (paintball line ke saath) · Hook: PASS · Meaning: PASS · Claims: PASS (koi factual claim nahi) · Subtitles/Cover: NEEDS REVIEW (visuals verify) · Music/assets: FAIL/BLOCKED · **Final: BLOCKED**
- Extra human review: destination account par paintball markers visible hain — policy check kar lena.
