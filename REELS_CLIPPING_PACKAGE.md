# Instagram Reels Clipping Package — `aloo123`

> **Status: BLOCKED — Needs permission confirmation + authorized source video**
> No clips in this package are ready to edit from a verified source or ready to
> publish. No timecodes, quotes, titles, captions, or covers below are presented
> as extracted from a source video, because no source video was supplied or found.
> This file follows the required final-response format and states honestly what
> is known, what was searched, and exactly what must be supplied to unblock it.
> No outcome (views, virality, growth, campaign approval, payment, or revenue)
> is promised or implied anywhere in this package.

---

## Project Check

- **Authorized source path:** Not provided. The brief still contains the
  placeholder `[PASTE FULL LOCAL FILE PATH HERE]`. A search of this repository
  checkout (`/home/user/aloo123`, branch `arena/f124d9e3-aloo123`) and of
  `/home/user` (max depth 4) for `*.mp4`, `*.mov`, `*.mkv`, `*.srt`, `*.vtt`,
  and `*transcript*` returned **no video, subtitle, or transcript files**.
- **Source file accessible:** No — no source file exists to inspect.
- **Source duration and format, if inspected:** Not inspected (no file).
  Duration, orientation, resolution, frame rate, and audio condition are
  therefore unknown and are **not** invented here.
- **Transcript available:** No. Transcript/subtitles path in the brief is the
  unfilled placeholder `[PASTE FILE PATH OR WRITE "NOT PROVIDED"]`.
- **Rights / permission status:** **NOT CONFIRMED.** "PERMISSION / USAGE
  RIGHTS" in the brief is the unfilled placeholder
  `[CONFIRMED / NOT CONFIRMED / DETAILS]`. Publishing status for any future
  clip: **Needs permission confirmation.**
- **Campaign rules reviewed:** None. "CLIENT OR CAMPAIGN", "CAMPAIGN BRIEF OR
  RULES FILE PATH", and "CAMPAIGN RULES" are all unfilled placeholders. No
  required tags, hashtags, disclosures, prohibited content, submission
  requirements, or deadlines were supplied, so none can be applied or checked.
- **Reference files available:** No. The three reference paths in the brief are
  the literal placeholders `[REFERENCE_VIDEO_1_PATH]`,
  `[REFERENCE_VIDEO_2_PATH]`, and `[REFERENCE_VIDEO_3_PATH]`; no such files
  exist in this checkout. The reference-video files therefore **could not be
  inspected**. Their written descriptions in the brief (beginner
  clipping/content-rewards workflow; clipping-agency operations; moving from
  clipping campaigns to an agency offer) were used only as background, their
  YouTube URLs were not treated as cleared footage, and none of their
  performance, income, payment-rate, client, budget, or campaign claims are
  repeated here as verified or current facts.
- **Missing information:** Essentially the entire "PROJECT INPUTS" grid:
  authorized source path and URL; transcript/subtitles path; creator/brand
  name; creator Instagram handle; client/campaign; permission/usage rights;
  campaign brief path and rules; clip destination (creator's own / client /
  campaign submission / other); target audience; target country/region;
  output language; brand voice; number of clips requested; preferred clip
  length; call to action; destination link; required account tags/disclosures;
  visual brand assets (logo, colors, font, intro/outro); editing tool/delivery
  limits; and special instructions. None of these were filled in — the brief
  was submitted with every bracketed placeholder intact.
- **Publication blockers or items needing confirmation:**
  1. No authorized source video supplied — nothing to clip.
  2. Rights to edit, publish, and monetize unconfirmed; posting account
     (creator/client/clipper) unspecified.
  3. No campaign brief/rules: required tags, hashtags, disclosures, forbidden
     subjects/styles/music/claims, submission route, and deadlines unknown.
  4. No transcript with verified alignment to audio; no timecode source.
  5. Audience, language, length, CTA, destination link, and brand assets
     unspecified — clip ranking (Phase 3), covers, and captions cannot be
     finalized against criteria that do not exist yet.

### What was actually found in this repository (inspected 2026-12-20)

For grounding only — none of the following is video footage and none of it is
treated as an authorized clipping source:

| File | What it is | Verified contents |
|---|---|---|
| `Major_Project_WaterQualityPrediction.docx` | VOIS AICTE Batch 2 (2026–2027) project brief: "Water Quality Prediction and Analysis" | Dataset description (pH, hardness, dissolved solids, chloramines, sulfate, conductivity, organic carbon, trihalomethanes, turbidity + `Potability` label 0/1); tasks: explore & clean, visualize, train (pipelines with median imputation/scaling; Logistic Regression, Decision Tree, Random Forest suggested), evaluate (accuracy, precision, recall, F1, confusion matrices, feature importance); deliverable: documented Jupyter Notebook; explicit limitation that predictions cannot replace official laboratory testing / are not lab-safety proof |
| `VOIS_Major_Project_PPT_Submission_Template.pptx` | 14-slide submission template | Slide shells only: title ("Water Potability Test"), problem statement, project description, end users, technology used, four RESULTS slides, future scope, GitHub link, certificate, thank-you. Results slides contain only the placeholder text "[Add screen shots of your code]" — **no verified model results exist in this repo** |
| `water_potability.csv` | Dataset | 3,276 data rows × 10 columns (9 features + `Potability`); `Potability` = 0 in 1,998 rows (61.0%), 1 in 1,278 rows (39.0%); missing values: Sulfate 781, pH 491, Trihalomethanes 162 (all other columns complete in this file) |

Consequence: any Reel copy about model accuracy, F1-scores, feature importance,
or "best model" would currently be **unsupported** — there is no notebook, no
results table, and no confusion matrix in this repo to quote. Such claims must
not be published until the underlying results are supplied and checked.

**Toolchain update (2026-12-20):** the full clipping stack is now installed and
verified in this sandbox — see `TOOLCHAIN.md` (FFmpeg static build with
libx264/libass, yt-dlp, faster-whisper, MoviePy/OpenCV, subtitle + cover
scripts in `scripts/`, plus pandas/scikit-learn/JupyterLab for the project).
One caveat: faster-whisper's model weights still need a single download from
an internet-enabled machine (Hugging Face is outside this sandbox's network
allowlist). A second new-generation pass (see the "New-generation pass" section
of `TOOLCHAIN.md`) additionally installed/run-verified: kajisho5/ffmpeg-skill,
AutoClip (doctor-ready in its isolated venv; needs an LLM key/Ollama locally),
OpenShorts source (Docker-only), scene detection, BM25 moment retrieval,
karaoke caption styling, dialogue enhancement, and face-tracked reframing
scripts. This does **not** change the blocked status below — tooling alone
does not supply a source video or permissions.

**Task 1 update (2026-12-20):** the user supplied a first source URL —
"First Task": MrBeast, *I Recreated Video Games in Real Life*
(23:06, uploaded 2026-12-16 per YouTube page). Metadata + full transcript
were inspected via web fetch (direct download is network-blocked in this
sandbox; no timestamped captions obtained). A transcript-grounded **draft**
package with 5 ranked clips is in `TASK1_MrBeast_Recreated_Games.md`. Status
remains **BLOCKED — Needs permission confirmation** (no MrBeast/clipping
campaign authorization supplied; sponsor/music/game-IP clearances open;
local file + verified timecodes still needed before any rendering).

---

## Clip Shortlist

| Rank | Clip label | Source timecode | Approx. duration | Main moment | Audience value | Context or risk note |
|---|---|---|---|---|---|---|
| — | *No clip qualified* | — (no source) | — | No authorized source video, transcript, audience, or campaign criteria were supplied, so no moment can be identified, timecoded, scored (Phase 3, criteria A–G), or verified | — | **0 clips.** Padding this table with invented moments, quotes, or timecodes would violate the accuracy rules (Phases 2 and 4). Supply the source + intake items below and the shortlist will be built from the actual recording |

**Clips selected: 0 of [NUMBER REQUESTED — not specified].**

### CLIP packages

None. There is no Clip 1, Clip 2, … to document in sections A–I, because
creating packages would require inventing source timecodes, opening/closing
spoken words, quotes, and edit decisions — all explicitly prohibited by the
brief ("Never invent a timecode", "Do not invent dialogue"). The complete
A–I template to fill for each future clip is provided in the appendix below so
the next submission can be processed without restructuring.

---

## Conditional topic seeds for a *future* authorized recording

> The items below are **not clips**. They have no source timecodes, no spoken
> quotes, and no approved titles/captions/covers. They are discussion topics
> grounded in the documents actually present in this repo, listed only so that,
> *if* the user records or supplies an authorized walkthrough of this project,
> the clip review (Phases 2–3) knows what to listen/look for. Each seed still
> requires a real moment in the supplied footage, verified timecodes, retained
> context (especially the "not a substitute for lab testing" qualifier), and
> rights/campaign confirmation before any package is issued.

1. **"A prediction is not a safety certificate."** — The brief's own limitation
   (docx §3/§5): model predictions support early analysis alongside traditional
   testing and cannot replace official laboratory water testing. Strongest
   accuracy-safety topic; any future clip must keep this qualifier intact.
2. **"The dataset is messier than it looks."** — Verified from
   `water_potability.csv`: 3,276 rows; missing Sulfate (781), pH (491), and
   Trihalomethanes (162); potable/non-potable split 1,278 / 1,998. Grounds a
   cleaning/preprocessing moment *if the recording actually shows it*.
3. **"Comparing three classifiers honestly."** — The brief asks which model
   balances precision/recall/F1 best on a held-out test set, with median
   imputation/scaling inside pipelines to avoid leakage. **Blocked today:**
   no results exist in this repo (PPT results slides are placeholders), so no
   winner, score, or feature-importance claim may be stated until the notebook
   is supplied.

---

## Batch-Level Notes

- **Repeated themes to avoid across the batch:** N/A — no batch exists yet.
  When clips are selected: one moment per idea; do not re-cut the same point
  three ways; do not use dataset-statistics moments (seed 2) for more than one
  clip; keep the lab-testing qualifier on every performance/limitation clip.
- **Suggested posting order:** Not applicable until clips exist. (No posting
  schedule is recommended without clips, audience, and campaign rules.)
- **Shared visual system for covers:** Not defined — no brand assets supplied.
  Defaults recorded for future work only (not guarantees): 9:16, 1080 × 1920,
  text/faces inside Instagram safe areas, cover text previewed at small phone
  size, no bait wording ("you won't believe", "guaranteed", "secret") unless
  the clip itself supports it.
- **Assets or information still needed:** Everything in "Missing information"
  above — first and foremost the authorized source video file (plus transcript
  if one exists) and written permission/campaign rules.
- **Final recommendation:**
  - Ready to edit: **No**
  - Ready to publish: **No**
  - Needs human review: **Yes** — rights, campaign rules, and intake inputs
  - **Blocked pending permission or brief clarification: YES**

---

## Appendix 1 — Intake to complete (copy back with real values)

```text
AUTHORIZED SOURCE VIDEO PATH:            [e.g. /home/user/videos/podcast.mp4]
SOURCE VIDEO URL, IF RELEVANT:           [or NOT PROVIDED]
TRANSCRIPT OR SUBTITLES PATH:            [or NOT PROVIDED]
CREATOR / BRAND:                         [NAME]
CREATOR INSTAGRAM HANDLE:                [HANDLE or NOT PROVIDED]
CLIENT OR CAMPAIGN:                      [NAME or NONE / NOT PROVIDED]
PERMISSION / USAGE RIGHTS:               [CONFIRMED / NOT CONFIRMED / DETAILS]
CAMPAIGN BRIEF OR RULES FILE PATH:       [PATH or NOT PROVIDED]
CAMPAIGN RULES (tags/hashtags/disclosures/prohibited content): [PASTE]
CLIP DESTINATION:                        [CREATOR'S OWN / CLIENT / CAMPAIGN SUBMISSION / OTHER]
TARGET AUDIENCE:                         [AGE, INTERESTS, LANGUAGE]
TARGET COUNTRY OR REGION:                [COUNTRY / REGION / NOT SPECIFIED]
OUTPUT LANGUAGE:                         [LANGUAGE]
BRAND VOICE:                             [friendly / direct / educational / ...]
NUMBER OF CLIPS REQUESTED:               [NUMBER]
PREFERRED CLIP LENGTH:                   [e.g. 20–45 SECONDS]
CALL TO ACTION:                          [CTA or NO CTA]
DESTINATION LINK:                        [URL or NONE]
REQUIRED ACCOUNT TAGS / DISCLOSURES:     [DETAILS or NONE PROVIDED]
VISUAL BRAND ASSETS:                     [LOGO, COLORS, FONT, INTRO/OUTRO PATHS]
EDITING TOOL / DELIVERY LIMITS:          [CAPCUT / PREMIERE / DAVINCI / OTHER]
SPECIAL INSTRUCTIONS:                    [ANYTHING ELSE]
REFERENCE VIDEO FILES (optional):        [REAL PATHS or "NOT PROVIDED"]
```

Plus, if the intended source is a walkthrough of the water-potability project
in this repo: supply the Jupyter Notebook (or results export) so any accuracy,
F1, confusion-matrix, or feature-importance claim can be verified before it is
written into a title, cover, or caption.

## Appendix 2 — Per-clip package template (fill per selected clip, Phases 4–8)

```text
## CLIP [NUMBER] — [INTERNAL LABEL]
### A. Clip summary
- Main idea / Why this moment / Intended audience / Standalone context /
  Recommended target duration / Confidence High|Medium|Low + reason
### B. Source timecodes and transcript
- In-point (HH:MM:SS) / Out-point / Duration / Timecode status:
  Verified|Approximate|Timestamp needed / Opening spoken words /
  Closing spoken words / Exact key quote / Context that must not be removed /
  Unclear audio requiring review
### C. Edit decision list (table: Order | Source time/duration | Edit action |
   Audio/dialogue | On-screen text or visual)
  + First frame, hook, main development, payoff, ending, cut points,
    optional jump cuts, B-roll/graphics (authorized only), do-not-edit notes
### D. Vertical framing and design
- Crop/reframing, speaker position, details to preserve, subtitle placement,
  safe-area guidance, color/contrast, brand assets, design risks
### E. Subtitle instructions
- Style, max lines, emphasis words, punctuation/speaker labels, words to
  verify, burned-in vs. separate file (subtitles must match audio verbatim)
### F. Instagram cover tile
- Exact primary wording, optional secondary, composition, subject placement,
  background, type style, contrast, safe-area notes, small-screen check
### G. Publishing package
- Reel title/headline, caption, CTA (or "Optional CTA"), hashtags,
  required account tags, required disclosure, optional pinned comment,
  link handling, human confirmation needed
### H. Export instructions
- Filename [creator]_[clip-number]_[topic]_[date].mp4, 9:16, 1080×1920,
  source frame rate where practical, MP4/H.264/AAC unless brief says otherwise
### I. Final QC checklist (PASS / FAIL / NEEDS REVIEW per item)
- Rights confirmed; timecodes checked; enough context; hook supported by clip;
  speaker meaning preserved; names/numbers/claims checked; subtitles match
  audio; cover accurate; safe areas respected; music/graphics/B-roll
  authorized; campaign requirements followed; caption/CTA/tags/disclosures
  correct; export spec met; final status READY / NEEDS HUMAN REVIEW / BLOCKED
```

## Appendix 3 — Unblock checklist (in order)

1. Add the authorized source video to this repo (or give its full local path)
   and its transcript/subtitles file if available — or state "NOT PROVIDED".
2. Confirm in writing: rights to edit/publish/monetize, the account it may be
   posted on, and any campaign rules (tags, hashtags, disclosures, bans,
   deadline, submission route).
3. Complete Appendix 1 (audience, language, voice, clip count, length, CTA,
   link, brand assets, tooling limits).
4. If claiming project results: add the notebook/results files.
5. Re-run: Phase 1 checks → full-source review (Phase 2) → scored shortlist
   (Phase 3, A–G) → timecoded packages (Phases 4–8) with honest QC status.
