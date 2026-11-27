# Chapter 6 research notes

First draft of "Ethics, Ownership, and Licensing in Development Data and AI". Written 2026-11-27.

## Structure

1. Case study: Worldcoin in Kenya (iris scans, about KES 7,000 in crypto, High Court ruling of 5 May 2025).
2. Podcast 269 (Why Better Data Matters).
3. Podcast 281 (Rethinking Digital Sovereignty for Communities): description only.
4. What a licence does (short, plain, my own text).
5. Practise: STACK placeholder (two ideas in a comment).
6. Try It: send the model, not the data (three simulated clinics, R code run, output pasted).
7. Ten exercises, thinking questions only.

## Transcripts

269: full transcript on the page, read through a helper. 9 June 2026, about 29 minutes. The episode's real title is "Why Better Data Matters" (the earlier plan called it something else, and a guessed URL 404'd). MP3 URL from the Download link: podcast-player/12557/... (not tested).
281: NO TRANSCRIPT ("Transcript coming soon"). 21 July 2026, about 19 minutes, MP3 podcast-player/12925/... The chapter's 281 section is a short note built only from the page description and says so. Episode numbering on the page looks reversed (Previous 282, Next 280), ignore. Check again when the transcript is out, and rewrite that section.

269 left out: the Sutskever line is kept (Kate quoting Hao). The climbing-wall anecdote is kept in a minimal, unattributed-to-person form because the transcript says it involved you, and the details are garbled (a "25 metres" versus "25 foot" query, "when she did her ankle in"). Add it in your voice if you want it. Also left out: the "company brain" discussion, the reference to George and a German group, the medical research example of cancer researchers and a community group. Garbled: "what that scarcity sounds like".

The podcasts do not discuss licensing, copyright, or consent. The chapter says so and has a short licence section from general knowledge, with no named licences or laws. Check it against your Moodle text for this topic (section 5990), which I haven't seen.

## Case study: what is verified

THREE news reports read (Techpoint, 7 May 2025; Kenyans.co.ke, Maurine Kirambia, 5 May 2025; tech-ish, Dickson Otieno, 5 May 2025). allAfrica returned 403. Kenya Law was not reached, so THE JUDGMENT WAS NOT READ and no case number or full caption was found.

Used: High Court, Justice Roselyne Aburili, 5 May 2025; judicial review by the Katiba Institute; orders in the Kenyans.co.ke text: mandamus to delete biometric data collected in Kenya, under the Data Protection Commissioner's supervision, within seven days; prohibition on further processing; certiorari quashing the decision to collect; findings: DPIA under section 31 of the Data Protection Act 2019 missing or inadequate, and consent obtained through the inducement of cryptocurrency; about KES 7,000 (about US$50, Techpoint); over 300,000 Kenyans (Techpoint only, unattributed; the chapter says so); government halted the exercise in 2023 on security and data concerns.

Disagreements between the reports, handled in the text: deletion deadline (seven days in two reports, "immediate" in tech-ish); launch year (2022 in Techpoint, 2022 to 2023 in tech-ish, a 2023 KICC drive in Kenyans.co.ke); respondent named as Worldcoin Foundation (order text) versus Worldcoin. The chapter therefore gives no dates beyond the year. Not used because the reports differ: who closed the 2024 criminal probe (DCI or DPP), the date of the suspension, the Data Commissioner's July 2023 warning.

Not known, and said in the chapter: any appeal, the company's response, whether data was actually deleted, where it was stored, whether the registration findings (data controller or processor) were part of the ruling (a search summary said so; none of the three reports did, so it is NOT used).

A search summary also described the 2020 and 2021 High Court rulings on Huduma Namba (Nubian Rights Forum; Katiba Institute, 14 October 2021, DPIA and retrospectivity). Those were NOT read and are NOT in the chapter text; exercise 5 asks the reader to look them up.

Overlap check: Worldcoin was not searched in Principles of Responsible AI; only Penda, Jacaranda and PROMPTS were. A quick Grep for Worldcoin there is worth doing before publishing.

## The Try It

Simulated, labelled so. Three clinics (40, 60, 30 patients), logistic model, seed 2026, test set 20,000. The "send the model" version is federated gradient descent: each clinic returns a gradient, the centre adds them and updates, 3,000 rounds. It converges to the pooled fit (identical to two decimal places), as it should for logistic regression, because the gradient is a sum over patients. Accuracy 75.5, 73.2, 73.4 alone; 76.1 pooled and federated. The chapter notes it's the easy case (same population, no privacy leakage from gradients, someone still has to run the centre). The line about "arithmetic, not magic" tracks David's quote. Output pasted from the actual run.

## Things to check or decide

- Whether Worldcoin is the case you want here. It is about consent and data, not an AI model, and the reports differ on details.
- Read the judgment (Kenya Law) and update the case, especially the findings on consent and registration.
- Hao (2025) is cited from the episode and not read.
- Your Moodle text for 5990, for the objectives and the licence section.
- Episode 281 once the transcript exists.
- STACK question to write.

## Rework (2026-11-27)

After feedback that the chapter should build more on the podcast, the chapter was retitled "Better Data, Not More Data" and reworked around 269's argument. The licence section was cut, and the intro, objectives, case closing section, the 269 section (new "Local and global at once" part) and exercise 7 were rewritten. The sections above that describe a licence section and a licence exercise are out of date. See intent-vs-delivered.md.

## Update (2026-11-27 verification pass)

Three more sources added (two legal commentaries and the applicant's statement); the judgment itself still could not be opened. See verification-report.md.
