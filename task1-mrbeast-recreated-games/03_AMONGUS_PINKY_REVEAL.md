# Clip 03 — AMONGUS_PINKY_REVEAL (Pinky promise → imposter reveal)

**Status: BLOCKED (rights + source file + timecode pending)** | Dub: Hindi | Subtitles: English

## A. Summary
- Idea: Among Us final teen par "vote karo — imposter bahar to sabko $10,000". Rick pinky promise karke sabko bharosa deta hai. Vote se Rick bahar, phir reveal: **woh imposter tha.**
- Kyun strong hai: deception setup + sabse bada twist. Kisi ko Among Us na pata ho tab bhi samajh aata hai.
- Dub length: ~14 second (5 lines). Confidence: Medium (sequence transcript se confirmed).

## Dub script

| Speaker | English (source) | Hindi dub | English subtitle |
|---|---|---|---|
| Jimmy (rules) | When there's three people left, the game ends... | जब सिर्फ तीन लोग बचेंगे, गेम खत्म होगा | When three players are left, the game ends |
| Jimmy | Vote the imposter out and everyone still in gets $10K | अगर तुमने इंपोस्टर को वोट करके बाहर किया, तो बचे हुए सबको $10,000 मिलेंगे | Vote out the imposter and everyone still in gets $10,000 |
| Rick | I'm not the imposter — pinky promise | मैं impostor नहीं हूँ। पिंकी प्रॉमिस। | I'm not the imposter. Pinky swear. |
| Jimmy | Rick is eliminated | रिक बाहर हो गया | Rick is eliminated |
| Rick (reveal) | I have to be honest... I was the imposter | मुझे सच बताना होगा... मैं ही इंपोस्टर था | I have to be honest. I was the imposter. |

Roman lines `dub-script.csv` mein. Voices: Jimmy + Rick dono male.

## B. Timecodes
- Locate phrase: `pinky swearing`
- In: rules line se · Out: reveal line ke baad (1 reaction beat)
- Status: **Timestamp needed** (`timecodes.json` mein bharna hai)

## C. Edit plan
1. Rules (2 lines) — iske bina prize twist samajh nahi aayega
2. Pinky promise + vote + Rick elimination bina kaate
3. Reveal par end
- **"Cut his pinky" wala joke bilkul mat rakho** — dub mein bhi nahi, edit mein bhi nahi (excluded decision).
- "$10K" ko caption mein in-video prize ke roop mein attributed rakhna.

## D. Framing
- `crop` default is clip ke liye (vote/reveal ke close-ups vertical crop mein chalenge — visual verify karke chuno)
- Agar wide board shot aaye to `timecodes.json` mein `blurpad` kar dena

## E. Subtitles
- File: `subs/03_amongus_pinky_en.srt` — template timings, dub ke baad align
- "Imposter" par emphasis reveal line mein (ASS styling auto option hai)

## F. Cover
- Primary (Roman Hindi): **Pinky promise... jhooth tha!**
- Devanagari option: **पिंकी प्रॉमिस... झूठ था!**
- Reveal reaction frame (verify karke)

## G. Publishing (draft)
- Title: The pinky-swear imposter reveal (real-life Among Us)
- Caption: "Teen bache the aur $10,000 dao par the. Rick ne pinky promise karke sabko bharosa diya ke woh imposter nahi hai. Phir vote ke baad jo khulasa hua... [Source: MrBeast — I Recreated Video Games in Real Life] Permission confirm hone ke baad post hoga."
- Hashtags (draft): #AmongUs #Imposter #RealLifeGames
- Tag/disclosure: **Confirm before publishing**

## H. Export / render
```bash
bash render_clips.sh 03
```

## I. QC
- Rights: **CONFIRMED BY USER (2026-12-20)** · Timecode: **FAIL** · Context: PASS (rules lines ke saath) · Hook/Meaning: PASS · Claims: PASS ($10K in-video prize, attributed) · Subtitles/Cover: NEEDS REVIEW · Music/assets: FAIL/BLOCKED · **Final: BLOCKED**
- Excluded: pinky-cut joke (dub + edit dono se bahar).
