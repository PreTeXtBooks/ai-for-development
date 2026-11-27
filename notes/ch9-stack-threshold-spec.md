# STACK question spec: "Where do you draw the line?"

For Lily to flesh out. This is the Practise question for chapter 9 (and a good one to reuse in exercises). Written 2026-11-27. The idea is Lily's: an interactive question, different each time, with about ten contexts, each with a different graph; the student draws the line between "negative" and "positive" and gets feedback. Some contexts want more false positives, some more false negatives.

## What the student sees

1. A context, in one or two sentences, chosen at random from ten (below). It says what "positive" means in that context.
2. A graph of a score: two overlapping humps, negatives (grey) and positives (colour), as a histogram or as dots. Prevalence, separation and spread are randomised each attempt.
3. A draggable vertical line (JSXGraph; recent STACK versions have a JSXGraph input). Everything to the right of the line is called positive.
4. Live counts as they drag: true positives, false positives, false negatives, true negatives.
5. A short question box: which error matters more here, and why?

## What the student gets back

- Their counts at the line they chose.
- The "cost" of their line, using that context's relative cost of the two errors, shown next to the cost of the best line (revealed after they submit).
- A plain sentence: "You chose a line that gives more false positives than false negatives. In this context the worse mistake is the false negative, so a line further left would have served better."
- Partial credit by how close their cost is to the best cost (for example, full marks within 10% of the minimum, falling to zero beyond 100%). The mark is for the reasoning about costs, not a claim that there is one right answer.
- A prompt to compare with the context's other side: "who would want the line elsewhere?"

## The maths (tested in R)

Let the score be Normal with the same spread sigma in both groups: negatives centred at 0, positives at d. Let pi be the share who are positive. Draw the line at t, calling everyone with a score above t positive. Let cFP and cFN be the costs of one false positive and one false negative.

Expected cost per person: cost(t) = cFP * (1 - pi) * (1 - Phi(t / sigma)) + cFN * pi * Phi((t - d) / sigma)

Best line: t* = d/2 + (sigma^2 / d) * ln( cFP * (1 - pi) / (cFN * pi) )

Check: with cFP = 1, cFN = 5, pi = 0.2, d = 2, sigma = 1, numerical minimum 0.8884, formula 0.8884. So when false negatives cost more, the best line sits to the LEFT of the halfway point d/2 = 1, giving more false positives. When prevalence is low, the line moves right.

In STACK/Maxima: define the cost function with `cdf_normal`, and t* with the formula above. Counts at the student's line come from `cdf_normal`, times the (invented) population size, rounded.

Randomise per attempt: pi, d, sigma, the population size (say 1,000 people), and the context. Keep the cost ratios fixed per context so the feedback can name the context's logic.

## Ten contexts (all Kenyan, costs are teaching values and are meant to be argued about)

| # | Context ("positive" means) | Worse error | cFN : cFP | pi | Notes |
|---|----------------------------|-------------|-----------|----|-------|
| 1 | TB screening in a clinic (has TB) | FN | 8 : 1 | 0.05 to 0.15 | A missed case stays infectious. A false positive means a further test |
| 2 | Cash transfer targeting (eligible poor household) | FN | 4 : 1 | 0.3 to 0.5 | Links to chapter 2. Exclusion error. FP costs money that someone else needed |
| 3 | Crop disease alert (disease present) | FN | 3 : 1 | 0.2 | Links to chapter 1. FP means spraying for nothing |
| 4 | Flood early warning (flood coming) | FN | 10 : 1 | 0.05 | FP costs an evacuation and teaches people to ignore warnings, so keep cFP above zero |
| 5 | Exam cheating flag (cheated) | FP | 1 : 10 | 0.02 | A wrong accusation can end a student's year |
| 6 | Loan default prediction (will default), lender's view | FN | 2 : 1 | 0.15 | Add a variant: the borrower's view, where FP means a good borrower is refused |
| 7 | Maternal danger-sign referral (needs referral) | FN | 10 : 1 | 0.1 | Links to chapter 4. FP means a long journey to a hospital |
| 8 | Mobile money fraud flag (fraud) | FN | 2 : 1 | 0.01 | FP freezes a genuine customer's money. Very low prevalence, so base rates bite |
| 9 | School dropout early warning (will drop out) | FN | 3 : 1 | 0.15 | FP costs a home visit |
| 10 | Flagging abusive Swahili posts (abusive) | contested | 1 : 2 | 0.05 | Deliberately contested. FP silences someone, FN leaves harm up. Ask the student to argue |

Contexts 1, 4 and 7 want more false positives. Contexts 5 and 10 want more false negatives. The others are in between, which makes the point that there is no single threshold.

## Feedback variants worth writing

- Line too far left or right of best, with the context's reason.
- Line that gives zero false negatives (all the way left) or zero false positives (all the way right): "that is a rule that calls everyone positive (or no one positive)".
- Low prevalence warning: if pi < 0.05 and the student's line gives more false positives than true positives, say that most flagged people are not positive (the base-rate point from the Try It).
- A reflective question, ungraded: "Who decided the costs in this context? Who would disagree?"

## Things to decide

- Whether the costs are shown to the student, or the student has to argue for them (first attempt hidden, second shown).
- Whether to show ROC-style information, or keep it as counts.
- Whether a later version reuses the maize dataset (see todo-maize.md).
