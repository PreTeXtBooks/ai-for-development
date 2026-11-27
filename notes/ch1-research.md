# Chapter 1 research notes

First draft of "How Does AI Impact Development?". Written 2026-11-26.

## Structure

1. Case study: PlantVillage Nuru, cassava disease app, tested in Busia County (Kenya).
2. Podcast 137 (AI for People Who Aren't a Market).
3. Podcast 138 (Feedback, and Keeping People in the Loop).
4. What Else Is Out There (ICTworks list, MadCap blog).
5. Practise: STACK placeholder, for Lily to write.
6. Try It: one leaf or six? (data first, with R code that was run and works).
7. Eight exercises, all thinking questions.

## What is verified, and how

**Mrisho et al. (2020), Frontiers in Plant Science 11:590889.** Read on the Frontiers site (the PMC copy was blocked by a bot check). The reading was done by a helper agent and reported back, which also said its first summary had errors that it corrected from the verbatim text. So: every number in the chapter should be checked against the paper before publishing, in particular Table 2.

Used from the paper:
- Experts' visual diagnosis against the lab test, 75 plants: CMD 95%, CBSD 81%.
- Training data: 2,756 images from field sites in coastal Tanzania (Chambezi, Bagamoyo), labelled by IITA experts. Six classes.
- Works offline (diagnosis and advice). English and Swahili.
- In-field test, 50 plants, one leaf: CMD 59%, CBSD 21%, green mite 56%, overall 49%. Six leaves: CMD 93%, CBSD 73%, green mite 93%.
- 170-photo comparison: 2020 app about 65% average over four phones, 2018 app about 40%. Trained researchers 86%, trained extension officers 49%, trained farmers 23%, untrained 21%, 32% and 12%.
- Busia County study: 30 extension agents and 50 farmers, half with phones, 100 plants in two weeks. Agents about 35% to about 50% after training, 50.5% after two weeks with Nuru (not significant). Farmers about 30% to about 31% (not significant).
- Limitations: single-leaf diagnosis unreliable, latent CBSD infection, accuracy may fall with more look-alike conditions, mild symptoms 13 to 37%.
- The authors say ongoing work in western Kenya indicates Nuru is improving farmers' diagnosis. The paper's own numbers don't show that. The chapter says so.
- The paper does not report retraining for Kenya.

**Things to check in the paper:**
- The abstract gives different ranges (Nuru 65%, agents 40 to 58%, farmers 18 to 31%, six leaves 74 to 88%) from the body's point values. The chapter uses the body.
- Figure 1's caption says 90 plants, the text says 50. Not explained in the paper.
- Exactly what "after training" means in the Busia result, and which groups got it.
- Initials for the authors (we only have surnames), so the bibliography entry lists surnames only.

**CGIAR innovation page** (mel.cgiar.org, id 251, reporting year 2019). Read directly. These are the project's own claims, not independent evaluation. Used only for "publicly supported, publicly developed". It lists Kenya and Tanzania as countries and says "over 10,000 user reports" in East Africa (not used). It does not give Kenyan counties, partners or phone numbers.

**ICTworks (Vota, 2024).** Read in full by a helper. The Kenyan election violence figure (50 to 150 days ahead, 85%) is reported only there. The original study is not looked up. XRapid is described as no longer active.

**MadCap blog.** A vendor guest post by Mohd Sohel Ather. Two conflicting dates on the page (23 October 2026, "originally published" 2 February 2023). Cited as n.d.

## Attributed to David or Lily (podcast only, not verified)

Everything in sections 2 and 3 of the chapter is from the transcripts of 137 and 138 and is attributed to David. In particular: the forum and the foundation head's joke, the aunt and the birds, India's closed commercial image banks, farmers in Niger not being a market, the pesticide company app, the 1990s techniques, the 2% of 100,000 students example, Kenya's tutor market, M-Pesa and employment, labour costs in Europe versus Kenya. Kenya is not mentioned in 137. M-Pesa and STACK are only in 138.

Things I left out on purpose: David's US pesticide-savings figure (he says he can't recall it), the Niger income and population figures (inconsistent in the transcript), DeepSeek, the Paris AI summit, the Gates Foundation polio comparison.

## Things to confirm

- Year of episodes 137 and 138. The pages show no date. I used 2025, because David mentions an AI summit in France happening "as we speak" and a recent Chinese open-source model. Check the actual date.
- Several transcript passages look garbled (noted by the helper). Listen to the audio before quoting anything word for word. The only quoted phrases in the chapter are "choose your own adventure" and "good enough to be functional".
- Whether the Busia study is still the best Kenya case, or whether a newer Nuru evaluation exists.
- Overlap with Principles of Responsible AI Ch 1 (FarmerAI, FarmerChat, and the potato farmer chatbot Try It). This chapter doesn't repeat them.

## Still to do

- STACK question (placeholder, with two ideas in a comment).
- Nuru's current status and funding, which Exercise 5 asks the reader to find, so we should know the answer.
- Podcast audio embed uses the player URLs on idems.international. Check they play in the built book.
- Read through for voice. I tried to match IWD and the Responsible AI book, but you'll hear things that aren't you.

## Update (2026-11-27 verification pass)

The Nuru paper was re-read verbatim and the chapter corrected on a few details (75 plants for each disease, the four-phones phrase removed, a note on the paper's own inconsistencies). See verification-report.md.
