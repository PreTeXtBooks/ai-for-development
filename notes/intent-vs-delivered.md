# What we intended, and what we have (chapters 1 to 6)

Written 2026-11-27, after chapter 6. Chapters 7 to 10 are still skeletons.

## What was asked for at the start

- A PreTeXt book, "Applications of Data and AI for Development" (MMI809), built like IWD and Principles of Responsible AI, in Lily's voice.
- Each chapter: a Kenya case study at the start that leads into the key point of that chapter's podcasts; a STACK question (Practise); a data-first Try It (look at the data, then name the idea); exercises.
- Ten chapters. The book may differ from the Moodle order. The Moodle build-alongside project is not for the book (to come back to).
- Rules we agreed: (Author, year) citations; dollars followed by KES at about KES 130 to the dollar; fact-check every example; attribute podcast-only claims; commit only when asked.

## Things that hold across every chapter so far

| Intended | What we have |
|----------|--------------|
| A STACK question per chapter, written by Lily | A placeholder section in each chapter with two ideas in a comment. No question exists yet. |
| Try It uses Lily's own material where it fits (the False Positives and Negatives documents) | Not yet. Chapters 1 to 6 each use a new simulated Try It written by me (R code run, output pasted). The False Positives and Negatives pieces are held for chapter 9. |
| Exercises with STACK in them where useful | Thinking questions only (8 to 10 per chapter). No STACK in exercises. |
| Written to match Moodle text | I never had the Moodle text for any chapter. Objectives are mine in all six. |
| Podcasts as the spine of each chapter | True for 1 to 5. Chapter 6 was the exception in the first draft, now fixed (see below). |
| Speakers in the episodes are Lily and David | Only partly. 137, 138 and 172 are written as Lily and David. Episodes 263 to 269 and 281 are David Stern and Kate Fleming, so they are written about in the third person. |
| Case studies as researched Kenya cases | Five of six rest on one to three secondary sources, and several are partly helper summaries (details per chapter below). |
| Sentences that sound like Lily | Matched from IWD and the Responsible AI book, but never checked against your ear. Expect to rewrite parts. |
| Every case a Kenya case | Yes, though not every case is about an AI model (see chapters 3, 5 and 6). |
| Build-alongside project | Left out, as agreed. |

## Chapter by chapter

### Chapter 1: How Does AI Impact Development?

**Intended:** Moodle topic 1 (5986). Podcasts 137 and 138, the ICTworks and MadCap blogs. Kenya case idea: PlantVillage Nuru, a cassava disease app, with the AI Use Cases in Sectors document as a source of examples.

**Have:** Case study "A Phone for Cassava" (Nuru, tested in Busia County, from Mrisho et al. 2020), sections for 137 and 138, "What Else Is Out There?" (ICTworks, MadCap), Try It "One Leaf or Six?", eight exercises.

**Differences**
- The case is a Tanzania-trained app tested in Busia, because the paper reports no Kenya retraining. The chapter says so. We did not find a larger Kenyan evaluation.
- The chapter does not use the AI Use Cases in Sectors survey as a section. Only the blog lists are used.
- Numbers come from a helper's reading of the paper, which corrected its own first summary. All of them should be checked against the paper, in particular Table 2.
- The year of 137 and 138 (2025) is inferred. The pages show no date.
- Nuru's current funding and status (exercise 5) is not looked up.
- Overlap with Principles of Responsible AI chapter 1 (FarmerAI, FarmerChat) was avoided by not repeating them.

### Chapter 2: Proxy Variables and Feedback Loops

**Intended:** Moodle topics 2 and 3 merged (5987, 5988). Podcast 172. Case ideas: the US healthcare algorithm (Obermeyer 2019), paired with SHA for Kenya.

**Have:** Case study "A Roof, and a Satellite" (GiveDirectly's thatched-roof rule in Rarieda, Siaya County). Section on 172. "A Proxy That Carries Inequality With It" (Obermeyer). "Two Kinds of Loop". Try It "The Same Rule in Two Places". Eight exercises.

**Differences**
- The Kenya case is GiveDirectly, not SHA, because Principles of Responsible AI chapters 4 and 6 already use the SHA means test. SHA gets one pointer sentence.
- Obermeyer is abstract-level only. The full text was blocked.
- The paper and satellite sources (Haushofer and Shapiro 2016; Abelson et al. 2014) I read from extracted text. The GiveDirectly blog was read by a helper.
- The two kinds of loop (corrects, reinforces) are my split, borrowed from Responsible AI chapter 6. The course may use the words differently.
- Your year 10 maths set story from 172 is left out.
- The Try It is simulated, with percentages chosen to mirror GiveDirectly's reported shares.

### Chapter 3: Innovation, Hype, and Harm

**Intended:** Moodle 5989 (first third). Podcasts 263 and 264. Kenya case idea: the 2019 to 2020 desert locust outbreak ("prediction is not intervention"), or Google Flu Trends as an alternative. The Moodle text for 5989 was noted as being about statistical pitfalls.

**Have:** Case study "A Data Centre Kenya Couldn't Power" (the suspended Microsoft and G42 geothermal data centre at Olkaria). Sections for 263 and 264. Try It "When Does More Stop Helping?" (diminishing returns). Nine exercises.

**Differences**
- The locust case and Google Flu Trends were dropped. David mentions the Kenya data centre story in 263, so the case leads into the podcasts more directly.
- The chapter is now about infrastructure, power and the AI-empire narrative, not about statistical pitfalls or hype in individual AI-for-development projects. If the Moodle section is really about pitfalls, that content is not yet in the book.
- The Kenya facts rest on one news page (ThinkGeoEnergy). DatacenterDynamics returned a 403.
- Ruto's quote and the Bloomberg financing point were left out because I only saw them in search summaries.
- The case is about infrastructure, not an AI model.
- Hao (2025) is cited from the episode and not read.

### Chapter 4: Two Ways to Build AI

**Intended:** Moodle 5989 (middle). Podcasts 265 and 266. Kenya case idea: a small offline model (Nuru) against a big cloud chatbot (Ada Health, unsourced), or mTrac (a Uganda SMS system) as a simple rules-based comparison.

**Have:** Case study "A Second Pair of Eyes in Nairobi" (Penda Health's AI Consult). Sections for 265 and 266. Try It "A Rule, a Learner, and a Guided Learner". Ten exercises.

**Differences**
- Nuru is already chapter 1, Ada Health is unsourced, and mTrac is Uganda. So I used Penda Health instead. It is a big-model tool in Kenya, which fits the question "does a clinic need the biggest model?"
- The Penda paper's abstract and introduction were read verbatim. The results sections came back only as a helper's summary. The helper found inconsistencies (visit counts, "all clinicians", 15 versus 16 clinics). Press coverage of a published version gave different numbers and was not checked.
- Jacaranda's PROMPTS was considered and not used: it is already an exercise in Responsible AI chapter 1, and the AAAI paper was blocked.
- The Try It is simulated, and I designed the data to give the rule something to miss. My first version had the learner winning at every size, so I added noise columns. The chapter says so.

### Chapter 5: The Forces Shaping AI

**Intended:** Moodle 5989 (last third). Podcasts 267 and 268. Kenya case idea: who owns and pays for the tools (aWhere, drones, Zipline), with Kenya links to check.

**Have:** Case study "The Fare That Drivers Set Themselves" (Kenyan ride-hailing drivers, Reuters 2024). Sections for 267 and 268. Try It "Does the Fare Cover the Driver?" (illustrative numbers). Ten exercises.

**Differences**
- aWhere, drones and Zipline had no confirmed Kenya link, so I used ride-hailing, which matches Kate's platform playbook in 267. It is a platform and pricing case, not an AI-model case. You agreed to keep it.
- One source read (Reuters via TimesLIVE). Three other pages returned 403, so the 18% commission cap and the court case are not used.
- The article's dollar conversions don't agree with each other, so the chapter uses shillings only.
- The Try It numbers are invented round numbers, not Kenyan statistics.
- Kate's claim about Scale AI, Venezuela and Kenya is attributed and unverified.

### Chapter 6: Better Data, Not More Data (was: Ethics, Ownership, and Licensing in Development Data and AI)

**Intended:** Moodle 5990. Podcasts 269 and 281. Kenya case ideas: drone data in Kenya, Huduma Namba, the Data Protection Act 2019. The title and the Moodle blurb were about ethics, ownership and licensing. False Positives and Negatives was offered for this chapter and then judged to fit chapter 9.

**First draft had:** Worldcoin case, 269 section, a short 281 section, a plain "What a Licence Does" section, a send-the-model Try It, ten exercises.

**What went wrong:** I built the chapter around the Moodle title. Podcast 269 is about data quality, extraction, context and sending models to the data. It never discusses licensing, copyright or consent. 281 has no transcript. So the ethics and licensing material was mine, not from the podcasts.

**Now:**
- Retitled "Better Data, Not More Data". File and ids renamed (`ch6_better_data_not_more_data.ptx`, `ch-better-data-not-more-data`).
- Licence section cut. Exercise on reading a licence replaced.
- Intro, objectives and the case's closing section rewritten around 269's argument: bulk, no context, no way back (extraction).
- 269 section rebuilt as: more data or better data; built on extraction; local and global at once (company brain, Kate versus David on how fast to go); send the model to the data.
- 281 section kept short, from the page description only.
- Worldcoin kept as the opener, now framed as an extraction case.

**Still true**
- The Worldcoin case rests on three news reports. The judgment was not read, and the reports disagree on the deletion deadline and launch year.
- Huduma Namba and the Data Protection Act are only in an exercise and a passing reference. The ownership, ethics and licensing content from the Moodle section is no longer in the book. If you want it back, send your notes and we'd decide where it goes (possibly chapter 7).
- The 281 section needs rewriting when the transcript is out.
- 269's climbing-wall anecdote involves you. The transcript is garbled, so it is kept short and unnamed.

## Open questions for Lily

1. Does the Moodle text for 5989 (statistical pitfalls) and 5990 (looking beyond the hype) really look swapped against their titles, as I noted early on? Update: Lily's 5990 text arrived (see moodle-5990-text.md) and it is "looking beyond the hype" plus false positives and negatives plus ownership, consent and licensing, so the swap looks real. Update: the 5989 text has now arrived too (see moodle-5989-text.md). It is statistical pitfalls (unbalanced data, Simpson's Paradox, missing data), so the swap is confirmed. Lily's instruction: the book should follow the PODCASTS, not the Moodle text. So chapters 3 to 5 stay as they are, and the pitfalls material waits for a podcast to carry it ("How Data Lies" and the Simpson's Paradox podcast, both already used in Responsible AI).
2. Do you want the ethics, ownership and licensing material from your Moodle section somewhere in the book? Update: the text is in moodle-5990-text.md. Discussion 2 (what happens to data you feed an LLM) fits chapter 6 closely, and the eight-category evaluation framework could be reused across chapters. Waiting on the maize example before deciding.
3. Should cases always be about AI models, or are infrastructure and platform cases (chapters 3 and 5) fine?
4. When do you want to write the STACK questions? Every chapter has a placeholder.
5. Which source checks matter most before you share this? The ones I would do first: the Mrisho et al. numbers (chapter 1), Obermeyer full text (chapter 2), the Penda paper results (chapter 4), the Worldcoin judgment (chapter 6).

## Chapter 7 (added 2026-11-27): The People Behind the AI

**Intended:** Moodle 5993 "Data, AI, and Digital Equity in Development" (text not seen). Podcasts 270 and 271. Kenya case idea: incomplete clinic reporting (Gething et al. 2015; missing data does not mean no need), Kenya's health information system possibly DHIS2.

**Have:** Retitled to follow the podcasts. Case study "Maths on a Brick Phone" (ElimuLeo, SMS maths in rural Kenya, a 2023 working paper that I read). Sections for 270 (the human work behind AI, teachers, the bar for evidence, two lanes, human capital) and 271 (structures first, dependencies, TinkerPlots, structures over software). Try It "A Tool That Does Nothing" (simulated: a follow-up survey that reaches more of the households who liked a tool makes a useless tool look good). Ten exercises.

**Differences**
- The podcasts are about people and structures, not digital equity or missing data, so the Gething case was dropped and the title changed. Digital equity comes in through who builds and who is left out (ElimuLeo reaches households without electricity).
- The Moodle pitfalls material (unbalanced data, Simpson's Paradox, missing data) still has no podcast to carry it. The Try It touches missing follow-up data, which is related, but it is not the missing-data teaching in 5989.
- ElimuLeo is an adaptive SMS tool; the paper doesn't say it is AI.
- Source: a June 2023 working paper (not peer reviewed as far as we know). I read the text but not the tables, so the effect sizes on maths scores are not in the chapter.

## See also

`notes/moodle-coverage-table.md` has the per-chapter table of what Lily suggested, what is in the book, and what is missing, plus the Moodle items with no home yet and a log of items that moved between chapters. The book is based on the podcast series (263 to 274 and 281, plus 137, 138 and 172); Moodle material goes in where it fits.

## Chapters 9 and 10 (added 2026-11-27)

See moodle-coverage-table.md (rows for chapters 9 and 10), ch9-research.md and ch10-research.md. Chapter 9 (Stress-Testing an Idea) has no podcast and holds the pitfalls and false positives and negatives material by Lily's decision. Chapter 10 (Adaptation and Realism) follows podcast 274 with the IBLI insurance case.
