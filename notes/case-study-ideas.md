# Case study ideas from Lily's course documents

Each chapter opens with a Kenya case study that leads into the key point of its podcasts. The documents below are mostly not about Kenya, so each chapter needs a Kenya opener found or checked. Nothing here has been fact-checked beyond reading the documents.

## The four documents

| Document | What it is | Best home |
|----------|------------|-----------|
| 809 False Positives and Negatives 1 (Diggle, 2022) | Sensitivity, specificity, and predictive values, with a table for 10,000 people (Se 81.5%, Sp 99.1%, prevalence 2.2%) | Ch 9 |
| 809 False Positives and Negatives 2 (Lily, 2022) | Two simulated groups, A ~ N(0,1) and B ~ N(2.5,1), and where to draw the line. Ends with Gigerenzer on breast cancer screening | Ch 9, as the data-first Try It |
| 809 AI Use Cases in Sectors | Agriculture, health and climate examples, with toolkits | Ch 1 (survey) and Ch 9 (what's been tried). Individual items open other chapters |
| Topic 10 Case Studies | Eight documented failures, with sources | Spread across Ch 2, 3, 7, 9 and 10 |

## Topic 10 cases, placed

| Case | Lesson | Chapter | Kenya link |
|------|--------|---------|------------|
| 1. 1987 Great Storm | Rare events, forecast uncertainty | spare | none (UK/France) |
| 2. US healthcare risk algorithm (Obermeyer 2019) | Proxy encodes inequality | 2 | none; pair with SHA |
| 3. Google Flu Trends (Lazer 2014) | Correlations are unstable | 3 (alternative) | none |
| 4. Incomplete health reporting (Gething 2015) | Missing data is not no need | 7 | sub-Saharan Africa; Kenya to check |
| 5. UK Covid Excel error (Kelion 2020) | Infrastructure limits matter | 9 | none; good data-first example (65,536 rows) |
| 6. Index-based crop insurance (Carter 2017) | Basis risk, local calibration | 10 | Kenyan schemes exist to my knowledge, check |
| 7. Vaccine hesitancy (Solis Arce 2021) | Data does not replace trust | 8 | Check whether Kenya is in the study |
| 8. Desert locust (FAO 2020, Cressman 2016) | Prediction is not intervention | 3 | East Africa outbreak 2019 to 2020, Kenya affected to my knowledge, check |

## Sector use cases, flagged

The items in AI Use Cases in Sectors are short descriptions, mostly without sources. Check each before use:

- PlantVillage Nuru: "East and West Africa", offline. Where, and what is it trained on? (Ch 1, 4)
- Drone crop monitoring "e.g. Kenya": no named project. (Ch 5, 6)
- Ada Health "including in Kenya": no source. (Ch 4)
- Zipline: Rwanda and Ghana in the document. Kenya link unknown. (Ch 5)
- Breast cancer screening in India from thermographic images: "under peer review", no source.
- Land use monitoring in Kenya from Earth Observation: no named project. (Ch 7 or 10)
- Google flood forecasting: the only item with a source link (Google Research blog).
- e-Soko (Ghana), mTrac (Uganda), DHIS2, CommCare, Digital Green: not Kenya as written.

## Does False Positives and Negatives belong in Ethics?

Not really. It's about how to judge a classifier, and the ethical question in it ("which error is worse?") is the context question, which is Evaluation. I would put both pieces in Ch 9, and have Ch 6 point forward to it. Principles of Responsible AI Ch 4 already has charts on exclusion errors, so check for overlap before reusing a Kenya case from there.

## Small things to fix in the False Positives and Negatives documents

- Document 2 is not consistent about which error is which. Figure 2 calls A values placed in group B false positives. Figure 3 calls B values placed in group A false positives, and A values placed in B false negatives. If B is the positive group, Figure 3 has them reversed. Pick which group is "positive" and say so.
- Document 1, end of page 2: the paragraph beginning "Taking the measure gives you the information" is hard to follow. It reads like a merged edit.
- The table in document 1 checks out: 179 + 88 = 267 positives, 88 of them false (33%).

## Moodle links

Same as in chapter-plan.md. The ecampus ids are 5986 to 5995.
