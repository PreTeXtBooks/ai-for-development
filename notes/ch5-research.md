# Chapter 5 research notes

First draft of "The Forces Shaping AI". Written 2026-11-27.

## Structure

1. Case study: Kenya's ride-hailing drivers setting their own fares (Reuters, 2024).
2. Podcast 267 (do more with more; the playbook; compute and data; who pays).
3. Podcast 268 (product versus system; there is no cloud; labour; data and trust).
4. Practise: STACK placeholder (two ideas in a comment).
5. Try It: does the fare cover the driver? (illustrative numbers, R code run, output pasted).
6. Ten exercises, thinking questions only.

## Transcripts

Both full transcripts are on the episode pages, read through helpers. 267: 2 June 2026, about 22 min. 268: 5 June 2026, about 23 min. Speakers David Stern and Kate Fleming (third person). Audio URLs from the pages' Download links, not tested: podcast-player/12510/267-... and /12535/268-...

Garbled or unverified: Altman paraphrase in 267 (David says he's paraphrasing; left out); "aqua funding", "tax incorporations" (garbled, left out); the "five largest AI firms vs five largest European economies" figure (unsourced, attributed and flagged in the chapter); the Nvidia researcher article (unnamed; flagged); the Cambridge company and its funding (left out); 268: Musk or Bezos space data centres (left out), the "$24 billion" founder figure (left out), Scale AI, Venezuela and Kenya claims (Kate's, attributed and flagged), "Karen" is Karen Hao by context but never named on the page. Left out: Kate and David's Innovate UK example, the UK versus US research and commercialisation discussion, the taxi fare dollar figure.

## Case study: what is verified

One source read: Reuters, 19 August 2024, "Hard-pressed Kenyan drivers defy Uber's algorithm, set their own fares", as published by TimesLIVE. Used: competitors Uber, Bolt, Little, Faras; price war; drivers' strikes over low commissions (twice in 2024, at least once in 2023); drivers coordinate fares on a walkie-talkie app and print fare guides; one driver multiplies the app fare by 1.5; guide minimum about 300 shillings, app fares around 200 shillings or less; about half of passengers agree to pay more (one driver's estimate); Uber said such arrangements break its guidelines, its East Africa head said it was reviewing overcharging reports; Bolt's Kenya manager said it was discouraging fare-hiking.

PROBLEM: the article's dollar conversions of the 200 and 300 shilling figures don't agree with each other (both given as $2.33). The chapter says so and uses shillings only. Check against the article itself. Also the helper's wording on the 200 shillings ("sometimes with further discounts") was ambiguous; the chapter says "around 200 shillings or less".

NOT verified (three pages returned 403): TechCabal 2024 pieces and IOL. The search summaries mention a 2022 regulator move to cap commissions at 18%, a High Court challenge, and a drivers' demand for 10%. None of that is in the chapter. Launch dates of Uber and Bolt in Nairobi, driver numbers and earnings are not used.

This is a platform and algorithmic-pricing case, not an AI-model case. I chose it because it matches Kate's playbook in 267 and is Kenyan, and said so in the chapter. The chapter does not claim Uber ran the playbook; it asks which stage the case is at, and exercise 1 asks the reader to look for evidence.

Also looked at: Kenyan agri platforms (IFPRI says many digital farm services rely on subsidies; Digifarm over 1 million registered but about 30% active, from an AGRA paper). Not used; only search snippets. Could be a better AI-specific case if you'd like one.

## The Try It

Illustrative, labelled: 130 km driven, 100 paid, KES 20 a km fuel and wear, KES 1,500 a day loan; fares KES 30 to 70 a km; commissions 10%, 18%, 25% (the 18% and 25% are only round numbers, not from the sources). Break-even fares 45.6, 50.0, 54.7. Output pasted from the actual run.

## Things to check or decide

- Whether ride-hailing is the case you want here, or something more AI-specific.
- The dollar mismatch in the Reuters article.
- Whether to name Scale AI and Kenya at all (it is Kate's claim only). I did, attributed, with "we haven't checked".
- Zuboff (2019) and Hao are cited by the speakers; not read.
- Overlap with Principles of Responsible AI Ch 2 (Sama and OpenAI workers). I did not retell it; the chapter only mentions content moderators through Kate.
- Moodle text for this topic wasn't supplied; the objectives are mine.
- STACK question to write.

## Correction (2026-11-27 verification pass)

The earlier helper report that the Reuters article gave dollar conversions that disagreed with each other was WRONG. The article prints one conversion ($2.33 for 300 shillings), consistent with about KES 129 to the dollar. The chapter no longer says otherwise. See verification-report.md.
