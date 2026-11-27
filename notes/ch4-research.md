# Chapter 4 research notes

First draft of "Two Ways to Build AI". Written 2026-11-27.

## Structure

1. Case study: Penda Health's AI Consult in Nairobi clinics (Korom et al., 2025).
2. Podcast 265 (Connectionist versus Symbolist AI).
3. Podcast 266 (Building Better AI with Less).
4. Practise: STACK placeholder (two ideas in a comment).
5. Try It: a rule, a learner and a guided learner (simulated, R code run, output pasted).
6. Ten exercises, thinking questions only.

## Transcripts

Both full transcripts are on the episode pages, read through helpers. 265: 26 May 2026, about 28 min. 266: 29 May 2026, about 28 min. Speakers David Stern and Kate Fleming (third person in the chapter). Audio URLs are from the pages' Download links, not tested: podcast-player/12396/265-... and /12475/266-...

Garbled or unclear: 265 "symbolist and the constructivist" (probably connectionist), "a communication sin or play", "proximates intelligence"; 266 "big crop models" (probably a transcription problem, and used with care in the chapter as David's claim), "policy capture has been done by AI", the Cambridge start-up "87 million" figure (left out). Kate's IBM Watson point in 265 is hedged and left out. Left out of 266: the audiobook licensing point, IDEMS strategy and funding discussion. 265's page navigation labels Next and Previous oddly; ignore.

## Case study: what is verified

Source: arXiv 2507.16947, "AI-based Clinical Decision Support for Primary Care: A Real-World Study", submitted 22 July 2025. The abstract and the first ~40,000 characters of the HTML were verbatim. Sections 3.2 to 5.1 (methods detail, results, limitations) came back only as a helper's summary. The PDF was too large to fetch.

Verbatim or close to it: 15 clinics studied (Penda operates 16), Nairobi, 39,849 visits, 106 clinicians, 16% fewer diagnostic errors and 13% fewer treatment errors, traffic-light levels (green tick, yellow bell, red pop-up), prompt tailored to Kenyan guidelines and Penda protocols, "no cases where AI Consult advice actively caused harm", not feeling better 3.8% vs 4.3% "not statistically significant", the workflow-aligned and active deployment point, affiliations (Penda, Nairobi County, OpenAI).

From the summary only (check before publishing): GPT-4o as the default model (the chapter hedges), physician raters blinded to arm, Likert scale, relative risk reductions with confidence intervals, about 60% outcome data missing (the chapter says "much of the follow-up data was missing"), induction versus active period dates, latency under three seconds (not used).

Inconsistencies the helper found: visit counts (20,589 plus 18,990 = 39,579 vs 39,849); the abstract's "all clinicians" vs only 36 of 57 responding to the survey; 16 clinics vs 15. The chapter uses 15 clinics and 39,849 visits and does not use "all clinicians".

Cost, connectivity and model size: not found. The chapter says we couldn't find them.

Press coverage (NPR, 23 July 2026, search summary only) describes a randomised trial in Nature Medicine of nearly 10,000 encounters. That doesn't match the preprint's 39,849 visits, and I haven't read it. The reference says "arXiv preprint". Check whether a published version exists and which numbers it gives.

Why not PROMPTS (Jacaranda): it's already an exercise in Principles of Responsible AI Ch 1. The AAAI paper on its triage model was blocked (bot page), so none of its model details are known. Nuru is Ch 1 here. Ada Health is unsourced.

## The simulation

Simulated, labelled in the chapter. Data-generating process: four real predictors (fast breathing, convulsion, days of fever, under one with 3 or more days of fever) plus 12 pure-noise columns; the rule is fast breathing or convulsion. We chose it to give the rule something to miss, and the chapter says so. Single run, seed 2026, test set of 20,000. First attempt had no noise columns and the learner won at every size, so the noise columns were added to make the small-data point. The chapter says that. Output pasted from the actual run. An "OR the rule and the model" hybrid was tried and dropped because it only reproduced the rule.

## Things to check or decide

- Whether Penda is the case you want, since it's a big-model tool and the chapter then argues for small ones. It is a fair question to put to a real Kenyan deployment, but check you're comfortable with how the chapter frames it.
- Penda paper numbers against the full text, and whether a published version exists.
- Hao (2025) cited but not read. Dartmouth 1956 and the camps are Kate and Hao as relayed in the episode.
- Moodle text for this topic wasn't supplied; the objectives are mine.
- STACK question to write.
- The chapter title is a working title.

## Update (2026-11-27 verification pass)

The Penda paper was then read verbatim through the limitations section. GPT-4o is confirmed as the default model; the paper says it sits in a cloud-hosted records system and gives no cost figures or model size. See verification-report.md.
