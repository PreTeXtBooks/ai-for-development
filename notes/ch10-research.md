# Chapter 10 research notes

First draft of "Adaptation and Realism". Written 2026-11-27. Moodle 5995 (blurb only) with podcast 274, the series finale.

## Structure

1. Case study: index-based livestock insurance (IBLI) in northern Kenya, "Insurance Read From Space".
2. Podcast 274 (The Power of the AI Narrative).
3. What might go wrong? (three questions, trade-offs).
4. Practise: STACK placeholder (two ideas in a comment).
5. Try It: a perfect index, and still not enough (simulated, R run, output pasted; links to chapter 9, a payout rule is a classifier).
6. Looking Back (nine questions, one per chapter or pair).
7. Eleven exercises.

## Transcript

274: full transcript on the page, read through a helper. 26 June 2026, about 20 minutes, MP3 podcast-player/12707/... (not tested). The page numbering around this episode is inconsistent ("12. The Power of the AI Narrative" appears as the next episode; the previous is listed as 275 "The Agency Fund's Social Sector Tech Stack: The Back End"). The chapter says to look for the title.

Attributed and unverified, flagged in the chapter: the 2020 to 2022 lobbying and PR account and OpenAI's role (Kate); policymakers ringing AI companies in 2022; the US versus China framing; the transatlantic cable analogy (David); price figures of US$15 to US$1,000 a month (Kate, no source); the unnamed Nvidia researcher; Kate's Nairobi highways (she asks to be corrected, and says China built them). Left out: the Altman remark (David, from memory, "San Altman" in the transcript), DeepSeek, Rumelt's book, Kate's personal use of LLMs beyond a line. Garbled: "under lane", "San Altman", "Deep Seek". Kenya appears only in the Nairobi highways example.

## Case study: what is verified

READ BY ME from text I extracted from the two saved PDFs (PyMuPDF):
- ILRI Research Brief 52, May 2015 (Jensen, Barrett and Mude), "The favourable impacts of Index-Based Livestock Insurance: Evaluation results from Ethiopia and Kenya". IBLI launched in Marsabit in January 2010; later Isiolo and Wajir (August 2013), Garissa and Mandera (January 2015), and Borana in Ethiopia (July 2012); index is a satellite vegetation index (NDVI); 10,067 contracts sold and US$149,007 in indemnities as of April 2015; Marsabit survey 924 households over five years; covers 62 to 77% of herd mortality risk; most basis risk is between-household variation; more than 40% of sampled households bought it at least once; disadoption; two Marsabit sales windows cancelled; demand responds to price, liquidity, basis risk; 2011 drought: insured households 36% less likely to expect distress sales and 25% less likely to expect cutting meals; more spending on veterinary and vaccination services; more milk; the cost-effectiveness comparison with the Hunger Safety Net Programme (comparable at current scale, an order of magnitude better at the margin); the authors' summary "not a single-shot solution". The brief says the Government of Kenya was exploring a Kenya Livestock Insurance Program (as of 2015); NOT used in the chapter because it is out of date.
- Working paper "Index Insurance Quality and Basis Risk: Evidence from Northern Kenya" (Jensen, Barrett and Mude), the 2016 revise-and-resubmit version: the index was built econometrically to minimise basis risk; basis risk is mostly idiosyncratic and "very little of it can be explained by household characteristics"; the "lottery tickets under an insurance label" warning; footnote that one of the eight seasons was a severe, "1-in-60-year" drought and two others were less severe, so drought may be over-represented. Reading was of the abstract, introduction and early sections only; I did not read the results tables.
- Independence: the authors are at Cornell and ILRI and part of the IBLI research team; no independent evaluation was found. The chapter says so. No recent evaluation was found either, so the programme's current state is unknown.
- Not used because only in search snippets: uptake falling over 2010 to 2012 in a separate study; "less than 5%" uptake elsewhere; a 20% premium rise leading to a 55% drop in take-up.

## The Try It

Simulated, labelled so. 200 households, 8 seasons, area averages (0.05, 0.06, 0.04, 0.30, 0.08, 0.15, 0.05, 0.07), household loss Normal around the area average with sd 0.10, payout if the area average is above 15% (a perfect index), "big loss" is over 20%. Output pasted from the run: paid and big loss 169; paid but no big loss 31; not paid but big loss 158; neither 1,242. Season 6 sits exactly at the strike (0.15, not above), so nothing is paid while 32.5% of households have a big loss. That edge case is a feature of the invented numbers and the chapter says it is sharp because of that.

## Things to check or decide

- Whether IBLI is the case you want. It is satellite data and insurance, and the product isn't AI as such; the case makes the adaptation and realism point and links to chapter 9.
- Moodle 5995 seen as a blurb only.
- The Looking Back section is mine; check it matches your sense of the book.
- STACK question to write.
- Maize thread: todo-maize.md. All ten chapters now have a draft, so this is the moment to bring it up.
