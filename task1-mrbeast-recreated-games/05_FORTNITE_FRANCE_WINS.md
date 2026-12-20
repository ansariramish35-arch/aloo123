# Clip 05 — FORTNITE_FRANCE_WINS (Finale: pickle vs hot dog)

**Status: BLOCKED (rights + source file + timecode pending)** | Dub: Hindi | Subtitles: English

## A. Summary
- Idea: Fortnite finale — headshots-only battle royale. India bahar, Cayman vs France bacha. "Pickle vs hot dog — $250,000". Zone band, miss, phir France jeet gaya.
- Kyun strong hai: sabse bada winner payoff (France, $250,000 in-video prize).
- Dub length: ~18 second (7 lines). Confidence: Medium-Low (pickle/hot-dog costumes + sequence visuals verify zaroori).

## Dub script

| Speaker | English (source) | Hindi dub | English subtitle |
|---|---|---|---|
| Jimmy | This battle royale is headshots only | यह बैटल रॉयल सिर्फ़ हेडशॉट्स के लिए है | This battle royale is headshots only |
| Jimmy | Cayman vs France: a pickle vs a hot dog for $250,000 | केमैन बनाम फ्रांस: एक पिकल बनाम एक हॉट डॉग — $250,000 के लिए | Cayman vs France: a pickle vs a hot dog for $250,000 |
| Jimmy | The zone is closing in. Now or never! | ज़ोन बंद हो रहा है। अब या कभी नहीं! | The zone is closing in. Now or never! |
| Jimmy/Contestant | They missed each other! | दोनों एक-दूसरे से चूक गए! | They missed each other! |
| Jimmy | Got her! Cayman is out! | लग गया! केमैन बाहर! | Got her! Cayman is out! |
| Jimmy | France, you just won a quarter of a million dollars! | फ्रांस, तुमने ढाई लाख डॉलर जीत लिए! | You just won a quarter of a million dollars! |
| France player | I can't believe I just won at Fortnite! | मुझे विश्वास नहीं हो रहा, मैं Fortnite में जीत गया! | I can't believe I won at Fortnite! |

*Note: gender unknown hai (player female lagti hai transcript se — "got her" — file mein verify karke dub voice chuno; `generate_hindi_dub.sh` mein Swara bhi ready hai).*
Roman lines `dub-script.csv` mein hain.

## B. Timecodes
- Locate phrase: `pickle versus a hot dog`
- In: headshots-only line se · Out: winner reaction ke baad
- Status: **Timestamp needed** (`timecodes.json` mein bharna hai)

## C. Edit plan
1. Headshots-only line — iske bina finale samajh nahi aayega
2. Pickle-vs-hot-dog line + zone tension bina kaate
3. Miss → hit → France win → winner reaction par end
- **Visuals verify mandatory:** pickle/hot-dog costumes dikhne chahiye; nahi dikhe to clip ko "Cayman vs France finale" se label karo, "pickle vs hot dog" title se nahi.
- Sponsor thanks is moment mein nahi hai transcript mein — rakho bhi mat.

## D. Framing
- `blurpad` default (gameplay wide) — player close-ups mile to crop sochna

## E. Subtitles
- File: `subs/05_fortnite_france_en.srt` — template timings, dub ke baad align
- "$250,000" par emphasis (ASS styling option)

## F. Cover
- Primary (Roman Hindi): **Pickle vs Hot Dog: $250,000!**
- Devanagari option: **पिकल बनाम हॉट डॉग: $250,000!**
- Agar costumes nahi dikhe: **फ्रांस ने $250,000 जीत लिया!** / France won $250,000

## G. Publishing (draft)
- Title: Pickle vs hot dog for $250,000 (Fortnite finale in real life)
- Caption: "Finale mein sirf headshots chal rahe the. India bahar ho gaya, aur aakhir mein bacha sirf ek pickle vs ek hot dog — $250,000 ke liye. Phir France ne jeeta. [Source: MrBeast — I Recreated Video Games in Real Life] Permission confirm hone ke baad post hoga."
- Hashtags (draft): #Fortnite #MrBeast #BattleRoyale
- Tag/disclosure: **Confirm before publishing** (Fortnite partnership disclosure especially confirm karna — video description mein #FortnitePartner tag tha)

## H. Export / render
```bash
bash render_clips.sh 05
```

## I. QC
- Rights: **CONFIRMED BY USER (2026-12-20)** · Timecode: **FAIL** · Context: PASS (headshots-only line ke saath) · Hook: PASS · Meaning: PASS · Claims: NEEDS REVIEW ($250K in-video prize attributed) · Subtitles/Cover: NEEDS REVIEW (costumes verify) · Music/assets: FAIL/BLOCKED (gameplay IP + sponsor disclosure) · **Final: BLOCKED**
