# Chapter 2 research notes

First draft of "Proxy Variables and Feedback Loops". Written 2026-11-26.

## Structure

1. Case study: GiveDirectly's thatched-roof rule in Rarieda (Siaya County), the satellite version, what the cash did to roofs, and why the rule stopped working in Homa Bay.
2. Podcast 172 (proxies done right, then the trouble they cause).
3. A proxy that carries inequality (Obermeyer et al., US).
4. Two kinds of loop (corrects, reinforces).
5. Practise: STACK placeholder, for Lily to write.
6. Try It: the same roof rule in two simulated regions (data first, R code run, outputs pasted).
7. Eight exercises, thinking questions only.

Why not the SHA means test: Principles of Responsible AI Ch 4 and 6 already use it, and Ch 6 also uses millet and the Tanzania teachers from podcast 172. This chapter reuses millet and Tanzania briefly (they're in 172), but the Kenya case is new. It mentions SHA once, as a pointer.

## Verified from the sources (I read the text myself)

**Haushofer and Shapiro (2016), QJE.** Text extracted from the saved PDF (a helper couldn't read it).
- GiveDirectly began in Kenya in 2011. At the time of the study eligibility was a thatched rather than metal roof. GD had "independently established" the criterion as predictive of poverty. The authors checked that metal-roof ownership goes with higher spending and assets (footnote 4, comparing with a sample of metal-roof households).
- Rarieda district identified from census data. The 120 villages with the highest proportion of thatched roofs; 60 randomly chosen for treatment. About 100 households per village.
- The cash raised the chance of a metal roof by 24 percentage points against a control mean of 16% at endline. Footnote 21: recipients who bought a metal roof disqualified themselves from the program.
- Census in treatment villages March to November 2011, control villages April to June 2012. Because of this, 170 households that upgraded their roofs in between were excluded, about 78 of which should have been in the sample. The team resurveyed 3,356 metal-roof households. The resulting spillover effect was five households, 1.1% of the sample. (The chapter mentions the resurvey only.)
- The transfer was KES 25,200. The paper gives US$404 in purchasing power terms, which isn't a market exchange rate, so the chapter leaves it out.

**Abelson, Varshney and Sun (2014), KDD.** Text extracted from the saved PDF.
- Roof as a proxy for poverty. Thatched roofs leak and collapse, need replacing once or twice a year at US$100 or US$150. Metal roofs last ten to fifteen years.
- Crowd labelling: ten volunteers, 1,468 images, one weekend. 8,536 roofs, 5,999 thatched and 2,537 metal. Baseline accuracy of always saying thatched 70.28%; tenfold cross-validation accuracy 89.67%.
- Deployed in three districts in Kenya. Villages received or were receiving over US$4 million. About 100 person-hours saved. These are the authors' own claims. One author works for GiveDirectly.
- Dollar amounts are converted at KES 130 to the dollar and say "the 2026 rate". The 2014 and 2011 figures weren't worth that rate then, which the chapter doesn't say. You may want to.

**GiveDirectly blog (21 January 2016).** Read by a helper. Siaya about 40% thatched, Homa Bay fewer than 3%. Four criteria: accuracy, perceived fairness, gameability, cost. Community targeting fair and cost-effective but not particularly accurate (clanism). No single objective replacement. New algorithm with several factors, "harder to game", "slightly more expensive". The post gives no accuracy figures and no evidence that households changed roofs to qualify.

**Obermeyer et al. (2019), Science.** ABSTRACT AND SUMMARIES ONLY (the science.org and PubMed pages were blocked, and the helper couldn't read them). From search results quoting the abstract: cost used as the target; at the same risk score Black patients were considerably sicker; correcting this would raise the share of Black patients getting extra help from 17.7% to 46.5%. Check the full text (eScholarship has a copy: escholarship.org/uc/item/6h92v832) before publishing.

## From podcast 172 (attributed to David; not verified)

Millet (grain hard to weigh reliably; seed head weight highly correlated, cheaper, more reliable), the caveats (grain to residue split, variety trials), breeding heavy heads, schools and grades, funding, the Tanzania staff-student ratio and arts teachers, university rankings, "reducing the complexity down to the proxy". The transcript has some garbled passages (the helper listed them); the chapter doesn't quote the garbled ones. Lily's own anecdote about being moved down a maths set in year 10 is in the episode. I left it out because it's personal; add it if you'd like.

## The simulation

Simulated, labelled as such in the chapter. Region A: 40% poor, P(thatched if poor) 0.8, P(thatched if not poor) 0.1. Region B: 40% poor, 0.05 and 0.01. Chosen so Region A has about 40% thatched and Region B fewer than 3%, mirroring GiveDirectly's reported shares. seed 2026. The output in the chapter was pasted from the actual run.

## Things to check or decide

- Whether to tell the reader the 2011 and 2014 dollar figures are converted at the 2026 rate.
- Obermeyer full text.
- The helper's point that Rarieda is in Siaya County: the paper says "Rarieda, Kenya" and GiveDirectly's blog says Siaya County. I joined them from my own knowledge that Rarieda is in Siaya.
- The Moodle text for this topic wasn't supplied. The objectives are mine. Check them against what the course says.
- "Feedback loop" in the course: I used two kinds (corrects, reinforces), the same split as in Principles of Responsible AI Ch 6. Say if the course uses the words differently.
- STACK question to write.

## Update (2026-11-27 verification pass)

The full Obermeyer abstract was checked through Europe PMC. The GiveDirectly blog was re-read directly and every claim in the chapter matches. See verification-report.md.
