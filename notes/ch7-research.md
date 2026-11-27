# Chapter 7 research notes

First draft of "The People Behind the AI". Written 2026-11-27. Retitled from the Moodle title "Data, AI, and Digital Equity in Development" (5993; the Moodle text was not seen) to follow the podcasts.

## Structure

1. Case study: ElimuLeo, an SMS maths tool for primary children in rural Kenya (two randomised trials).
2. Podcast 270 (Human Capital and the Future of AI).
3. Podcast 271 (Why AI Matters Now).
4. Practise: STACK placeholder (two ideas in a comment; 270 itself mentions STACK).
5. Try It: a tool that does nothing, and a follow-up survey that reaches more of the households who liked it (simulated, R run, output pasted).
6. Ten exercises, thinking questions only.

## Transcripts

Both full transcripts are on the episode pages, read through helpers. 270: 12 June 2026, about 25 min, MP3 podcast-player/12586/... 271: 16 June 2026, about 26 min, MP3 podcast-player/12599/... (not tested). David Stern and Kate Fleming (third person).

Garbled or unsourced, left out or flagged: Amazon Fresh tagging story, self-driving car death and the 1990s postcode sorting history (David's; the chapter hedges the Amazon story and drops the others); the "latest article" on students and AI (not cited; flagged); "WeBWork" is probably WeBWorK; ParentApp versus ParentText naming is inconsistent and Kate says she wasn't at IDEMS at the start (the chapter says so and calls it "a parenting app"); 271: "gate holding" for gatekeeping, "border society"; the American Revolution and democracy discussion is summarised lightly; Kate's reference to a historian's argument about democracy is left out; David's "taxing every transaction" is attributed and flagged as unsupported. TinkerPlots acquisition story is David's, flagged. Kate's ParentApp/lanes story is hers, flagged.

The podcasts do not discuss digital equity as a term, Kenya, or Africa. The chapter says so.

## Case study: what is verified

READ BY ME: the working paper, Figueiredo Walter, Gray-Lobe and Kabay (2023), "Can brick phones bridge the digital learning divide? Evidence from SMS-based math practice", EdWorkingPaper 23-791 (version dated June 14, 2023). The text was extracted from the PDF the fetch tool saved (57 pages). I read the abstract, introduction, survey follow-up, results (sections 4.1 and 4.2 and 4.3), and the conclusion. I did not read the tables.

Used from the paper: ElimuLeo is free, developed by Precision Development (PxD) with the Kenya Institute of Curriculum Development (KICD); two-way SMS shortcode; adaptive difficulty based on accuracy; the paper doesn't say if it is rules or learning (the chapter says so); the participants are smallholder households who used PxD's agricultural advice; experiment 1 invited December 2020, experiment 2 April 2021; over a quarter of invited households used it; usage highest when schools closed and lapsed without reminders; treated completed 32 problems versus 0 (exp 1) and 41 versus 14 (exp 2) (not in the chapter); follow-up 53% control versus 61% treated (exp 1), 49% versus 52% (exp 2); treated 4 and 3.5 percentage points more likely to report having children; no effect on enrolment (96.9% control); for households without electricity +5.4 percentage points attending school on the day of interview (base 63.8%) and +0.11 grades, about 57% of the gap; no effect for households with electricity; marginal cost about 80 cents per 100 problems at market rates; authors' own caveats: "potentially endogenous outcome observation", follow-up too low to rule out contamination by selection, maths skill measured from platform usage data, parents' engagement through reminders may matter, qualitative notes on parents copying problems on paper and phone charging; funders Echidna Foundation, Douglas B. Marshall Jr. Family Foundation, IPA and the Development Innovation Lab; the paper says Kenya cancelled the 2020 school year (citing a news report).

Discrepancy: the paper says "over a quarter" of invited households used the tool; the IPA project page (read by a helper) says "approximately 40 percent" opted in. The chapter says so.

Check before publishing: this is a working paper, not peer reviewed as far as we know. We don't know whether a journal version exists with different numbers. The authors' effect sizes on maths skill (in standard deviations) were not extracted and are not in the chapter; get them from the tables if you want them.

Searched but not used: Kenya's Digital Literacy Programme (DLP) tablets, with evidence of uneven rollout and teacher training gaps (Kerkhoff 2022; Homa Bay study; ITU claims). Only search snippets, so not used. M-Shule (Jordan et al. 2024, BJET) and Eneza are mentioned in the paper but not evaluated here. Could be a second Kenyan case.

## The Try It

Simulated, labelled so. 10,000 households, tool with zero effect, motivated households progress more, treatment raises the chance motivated households answer the phone. Output pasted from the run: everyone 59.8% versus 59.4%; reached households 59.2% versus 64.6%; motivated among reached: 1,032 of 2,046 (control) versus 1,841 of 2,867 (treated). First version (n=4,000, weaker effects) showed almost no gap by chance, so I made the effects stronger and the sample larger. The chapter says the authors suggest the real bias, if any, may run the other way.

## Things to check or decide

- Whether ElimuLeo is the case you want (it is a low-tech adaptive tool, not clearly AI; the chapter says so).
- The title "The People Behind the AI".
- Moodle text for 5993 not seen.
- STACK question to write.
- Maize thread: see todo-maize.md.
