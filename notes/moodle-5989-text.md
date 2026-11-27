# Moodle section 5989: "Innovation, Hype, and Harm in AI for Development"

Pasted by Lily on 2026-11-27, condensed here. Her instruction with it: the book should now follow the PODCASTS, not the Moodle text or the linked readings as much.

## What the section says

**Aims.** Even with good intentions, data can mislead. Statistical pitfalls often come from practical constraints, and development decisions that depend on data can have large real-world consequences. Objectives: identify pitfalls such as unbalanced data, Simpson's Paradox and the significance of missing data; reflect on the limits of datasets commonly used in development; apply these ideas to improve your own project design and analysis.

**Consume.**
- Podcast "How Data Lies" (idems.international/podcast/017-responsible-ai-how-data-lies/). Reflect: how can data mislead without anyone intending harm; which forms of bias were surprising; how does it connect to proxies and feedback loops.
- Video: Five Reasons for Unfair Models.
- Unbalanced data: groups over-represented, under-represented or missing. Video on balanced data.
- Simpson's Paradox: a podcast (rss.com, "minute"), a gif and a video.
- Missing data: in development it may be missing because rural areas are harder to survey, informal populations are unregistered, displaced communities are undocumented. "Missing does not mean unimportant. Often, missingness itself reflects inequality." If missing values are concentrated among poorer farmers, how would removing them bias conclusions?
- Return to the MAIZE dataset: are some regions much larger than others; is one sex more represented; is one variety concentrated in a region? If one variety seems to yield more, is it better, or just used in high-performing regions?

**Discussion prompts.** (1) Unbalanced or missing data in development: a health survey that oversamples urban areas; a crop-detection tool trained only on large commercial farms; an education system that tracks only enrolled students. (2) When statistics mislead: misleading averages (income up 15% but median tells a different story), Simpson's Paradox in school dropout (Region A lower overall but higher for boys and girls separately), misinterpreting coverage (85% vaccinated, but only among those who could show a card). (3) Simpson's Paradox in practice.

**Assignment.** Reflection (300 to 500 words): identify a data-related risk in your project (unbalanced sample, missing data, over-aggregation); explain how it could distort findings; propose how to detect it, mitigate it and communicate the limitation.

## Where this sits against the book

- This text is about STATISTICAL PITFALLS, not about hype or innovation. So the swap I suspected between the 5989 and 5990 texts is confirmed: 5989's title is "Innovation, Hype, and Harm" but its text is pitfalls; 5990's title is "Ethics, Ownership, and Licensing" but its text is hype plus false positives and negatives plus ownership (see moodle-5990-text.md).
- Chapters 3, 4 and 5 are built on podcasts 263 to 268 (the Empire of AI series), which are about hype, harm, how AI is built and the forces behind it. None of that series covers unbalanced data, Simpson's Paradox or missing data. So this pitfalls material is NOT in chapters 3 to 5 and doesn't belong there if the book follows the podcasts.
- The podcasts that carry this material are "How Data Lies" (017) and the Simpson's Paradox podcast. "How Data Lies" and Simpson's Paradox are already used in Principles of Responsible AI chapters 5 and 6 (8 mentions), so reusing them needs a decision about overlap.
- Possible homes, only if a podcast supports them: chapter 7 (Data, AI, and Digital Equity, podcasts 270 and 271, with the incomplete clinic reporting case on missing data) and chapter 9 (evaluation).
- The maize dataset: the section's check questions (regions, sex, variety) are a ready-made data-first Try It. Not seen yet. Lily will bring it back later.
- Moodle activities (discussions, assignment, project) are not book content.

## To check or get

- The "How Data Lies" and Simpson's Paradox podcasts and their transcripts, if we want them in the book.
- The maize dataset and the blog "Maize Data: Innovation or Harm?" (5990) and the maize items in 5989.
