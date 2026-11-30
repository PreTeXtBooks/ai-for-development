# The maize thread

Written 2026-11-30. Lily asked for the maize example to run through all the chapters, following what the book now teaches (the podcast series), not the old Moodle order. This file records what the maize material says in the Moodle course, how it maps onto the new chapters, what is real and what we invented, and what to replace when the real dataset is available.

## What the Moodle maize material says (the seven PDFs Lily attached)

- **Introduction to the Maize Dataset (Topic 1):** a SIMULATED dataset of smallholder maize farmers. Two years (2017, 2018). Three fictional regions (one is called Aynek). Farmer variables: sex, region. Six plots per farmer. Plot variables: soil type (two categories), variety (two), compost (yes or no), weeding type. Outcome: yield. Multi-level: farmers, plots, yields. The brief used elsewhere: "Use AI to target agricultural support more efficiently" (a yield prediction model that decides who gets compost).
- **Feedback Loops blog:** inequality feeds the model (women on poorer land have lower yields, the model gives compost to the group already more productive, the gap widens over five years); failure disappears (farmers who struggle drop out, the data shows only success). Five questions to ask before deploying.
- **Maize Data: Innovation or Harm?:** the innovation claim, context ignored, exclusion (who is missing), ownership (who holds the power), responsible innovation (transparency, contestability, shared governance).
- **Peer Reviewing:** surface assumptions (yield means success, data represents everyone, equal access to inputs, sex and region are neutral, missing data is random), what the variables might really mean (sex as land and capital access, region as infrastructure, inputs as purchasing power, missing values as remote or poorer farmers), consequences, hard questions.
- **Data, AI, and Digital Equity (Topic 8):** connectivity, device access, language, literacy; whose data is used; who is excluded (farmers without phones, poorer farmers, women with restricted device access); deepening or bridging the divide.
- **Human-Centred AI:** model-centred versus human-centred questions; manual override, community governance boards, transparent decision rules, participatory data collection, local adaptation before scaling; dependency or capacity; power and agency.
- **Adapting the Maize Data (Topic 10):** the "beautiful idea" meets reality: climate variability (a drought year), infrastructure instability, behavioural responses, social dynamics; who is affected; adaptation (combine yield prediction with vulnerability indicators, fairness constraints, manual override, pilot locally) and contingency planning.

The Moodle checks from 5989 (are some regions much larger, is one sex more represented, is one variety concentrated in a region, is a variety better or just used in a high-performing region?) are used in chapters 1 and 9.

## How it maps onto the new chapters

Each chapter now ends its main teaching with a section called "Back to the Maize" (just before the exercises), with one data-first R example and two extra exercises ("Maize: ...").

| Ch | Podcast idea it tests | Maize question | What the code shows (our simulated data) |
|----|----------------------|----------------|-----------------------------------------|
| 1 | 137: AI for people who aren't a market | Meet the data: who is in it, and who is the market? | 8,400 rows (700 farmers, six plots, two years); regions of 300, 250 and 150 farmers; mean yield 535, 393 and 296 kg a plot; the generator code `make_maize()` |
| 2 | 172: proxies and feedback loops | What happens over five years if compost goes to the most productive? | Men's lead of 55 kg grows to 87 kg when compost goes to the most productive farmers, stays near 55 at random, and shrinks to 24 when it goes to the least productive |
| 3 | 263 and 264: hype, "do more with more", artificial wealth | Does a yield tool need a big model? | Typical error 149 kg (one average), 105 (region and soil), 78 (plus compost, variety, weeding), 75.5 with all interactions (72 parameters) |
| 4 | 265 and 266: rule, learner, "do more with less" | A rule, a learner and a guided learner on maize plots | The rule scores 62%; the learner is worse at 20 plots and better from 50; the guided learner is best at small samples (75% at 20, 81% at 50) |
| 5 | 267 and 268: the work behind the product | Who does the work behind a maize dataset? | 8,400 records, 700 enumerator days and 17 cleaning days, at invented working rates; nobody's wages in the data |
| 6 | 269: context lost in extraction | Do women farm worse? | Raw gap 56 kg; falls to under 5 kg once soil and region are added (70% of women's plots have poor soil against 30% of men's) |
| 7 | 270: the people and the follow-up | Who answers the phone? | A phone survey reports 460 kg against a true 422 (9% too high), because far fewer women and Cinda farmers have phones |
| 8 | 272: community, override, sharing | Who gets the compost? | Top predicted yield gives women 27% and Cinda 0%; reserving 40% for women costs nothing; giving to those who gain most helps 90% women and 17% Cinda and adds a third more gain |
| 9 | the checklist and pitfalls | Is the improved variety better, or just used in the best region? | Overall gap 138 kg; within each region about 80 kg; the checklist applied to the whole idea |
| 10 | 274: benchmark, realism | What happens in a drought year? | Typical error 77 kg in a normal year, 170 kg in the invented drought; over-predicts by 130 to 175 kg in every group |

## What is real and what is invented

REAL (from the Moodle maize material): the structure (two years, three regions, sex, soil in two categories, six plots, two varieties, compost yes or no, weeding types, yield), the region name Aynek, the brief, and the questions in each chapter.

INVENTED by us (and said so in chapter 1): the other two region names (Bora and Cinda), the numbers of farmers (300, 250, 150), the share of women in each region (37%, 44%, 47%), the soil probabilities (poor soil on 70% of women's plots and 30% of men's), the regional, soil, compost, variety and weeding effects on yield, the improved-seed use by region, the weeding categories (Once, Twice, Late), every parameter in the sections' sub-simulations (the 40 kg compost gift in chapter 2, the 12 plots a day in chapter 5, the phone ownership in chapter 7, the compost gain by soil in chapter 8, the drought shocks in chapter 10).

The generator is in chapter 1's code and saved as `pretext/assets/maize/make_maize.R`. If the real course dataset is available, replace `make_maize()` with code that reads it and returns a data frame with the same column names (year, farmer, region, sex, plot, soil, variety, compost, weeding, yield_kg). The numbers in the chapter text and the outputs would then need regenerating.

## Things to decide or check

- Whether the real dataset can be used, and whether Bora and Cinda are the right names.
- Whether the data should be a farmer-level or plot-level soil variable (we made it plot-level; the Moodle description lists soil among the farmer and plot variables).
- The weeding categories in the real data.
- Whether to make the maize section the main Try It in some chapters, rather than an extra.
- The maize sections are written in plain sentences; give them a voice pass with the rest.
- The five questions on the Feedback Loops blog, the Peer Review table of hidden meanings and the Human-Centred design checklist (override, governance boards, transparent rules, participatory data, local adaptation) are only partly used; see the coverage table.
