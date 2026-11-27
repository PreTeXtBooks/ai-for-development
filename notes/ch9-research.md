# Chapter 9 research notes

First draft of "Stress-Testing an Idea". Written 2026-11-27. Merges Moodle 5991 (Evaluation and Peer Review) and 5992 (Applying Data in Development). NO podcast (Lily will come back to it).

## Structure

1. Case study: "A Paper That Disagrees With Itself" (the eCHIS survey, Muriithi et al. 2026) as a peer-review case.
2. What a good review does (strengths, things to improve, risks; the six general questions from 5991).
3. The six-question checklist (proxies, feedback loops, pitfalls, false positives and negatives, ownership, feasibility), answered for eCHIS.
4. Three ways data misleads (unbalanced data, Simpson's Paradox, missing data).
5. Two kinds of mistake (false positives and negatives; base rates).
6. What's already out there (five questions; open versus commercial).
7. Practise: placeholder for Lily's interactive STACK question, spec in ch9-stack-threshold-spec.md.
8. Try It: three data-first R examples (the 65,536-row limit, Simpson's Paradox, base rates).
9. Eleven exercises.

## What is verified

- eCHIS survey: READ FROM THE PAPER'S OWN TEXT (Table 1, Table 5 and Section 3.6, the Discussion, the Abstract, Section 3.5 and Section 2.3), via a helper who read the verbatim HTML. Every paper figure in the chapter comes from there: Table 1 eCHIS 3 (0.97) and paper-based 307 (99.03); Discussion "preferred by more than 99 percent"; Table 5 paths H3a coherence to PU .0716 p 0.463, H3b coherence to PEOU .3911 p 0.000, H4a cognitive participation to PU .2783 p 0.045, H4b to PEOU .0745 p 0.541, H5a and H5b collective action not significant, H6a reflexive monitoring to PU .1657 p 0.169, H6b to PEOU .3272 p 0.031. The Discussion says the three constructs relate "positively and significantly" to both PU and PEOU. Section 3.5 gives 0.70 as the reliability threshold and later "0.07" (a typo). 310 of a target 399 (78%). The Results text never mentions the five non-significant paths. The conclusions that the implementation process "significantly influences" acceptability and "can be considered successful" are not tested by Table 5 (the helper's analysis, which matches the table).
- Fairness: the chapter is neutral (a "Being fair" section) and says the likeliest explanation for Table 1 is swapped labels. LILY MAY WANT TO ANONYMISE the paper or swap the case, since it names a real published study in a critical way. The chapter does not name the authors in the prose, only in the citation.
- Excel case: Register (Karabus, 5 October 2020) and The Conversation (Clough, 7 October 2020), both read by a helper. 15,841 cases (the Register's exact figure), 25 September to 2 October, older .XLS with 65,536 rows, about 1,400 cases per sheet because each case took several rows. The BBC original was not read. The 48,000 contacts estimate and the Warwick 1,500 deaths estimate are NOT used.
- Base rates: numbers from Lily's Diagnostic Testing document (sensitivity 81.5%, specificity 99.1%, prevalence 2.2%, 10,000 people), computed in R (179 true positives, 88 false positives, 41 false negatives, 9,692 true negatives; 33% of positives false). My first R code laid the matrix out wrongly; fixed and rechecked.
- Simpson's Paradox: invented numbers shaped like Lily's Moodle example (Region A lower overall, but higher for boys and girls separately). Labelled invented.
- Row-limit simulation: invented, one row per case (the real limit was about 1,400 cases per sheet). Labelled.
- Threshold formula for the STACK spec: tested in R (numeric minimum 0.8884 versus formula 0.8884).

## Checklist answers for eCHIS

They come from the chapter 8 sources (stipend, training two to five days, households withholding information, supervisors seeing the dashboard, no community access reported). The feedback-loop answer is a question, not a finding.

## Things to check or decide

- Whether to keep a named published paper as the case, or anonymise it, or swap it.
- The Moodle slides and blog on how to peer review were not seen.
- The AI Use Cases in Sectors document is not used.
- The podcast question.
- The interactive STACK question (spec written).
- Maize thread: todo-maize.md.
