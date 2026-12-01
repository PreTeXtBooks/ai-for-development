# -*- coding: utf-8 -*-
"""The 20 contexts for the "Where do you draw the line?" STACK question.

All numbers (score scales, base rates, costs) are invented teaching values.
Tokens in the text: <<N>> population, <<PR>> rough base rate (per 100),
<<A0>>..<<B1>> typical ranges, @@FP:usd@@ and @@FN:usd@@ money totals
(usd per error; KES worked out at 130 to the dollar).
"""

C = []

def add(**k):
    C.append(k)

# ---------------------------------------------------------------- 1
add(
 key="cancer", smin=0, smax=40, mu0=10, sd0=3, pmin=20, pmax=80, dec=1,
 axis="Biomarker level (made-up units)", sw="biomarker level",
 items="people", pos_g="people with the cancer", neg_g="people without it",
 pos_pred="really had the cancer", neg_pred="didn't have the cancer",
 pos_col="Has the cancer", neg_col="Doesn't have it",
 fp_short="biopsies that weren't needed", fn_short="cancers that get missed",
 setup="""<p><strong>Cancer screening.</strong>
A county hospital in Kenya runs a screening day for <<N>> adults.
A blood test gives each person a biomarker level.
People with the cancer tend to have higher levels,
but plenty of people without it have high levels too.
The numbers here are invented.</p>""",
 base="From earlier screening days, the hospital knows that about <<PR>> in every 100 adults screened have this cancer.",
 action="""People at or above the line are called <em>positive</em> and referred for a biopsy.
People below it are called <em>negative</em> and sent home.
You can see everyone's level, but not who really has the cancer.""",
 fp_cost="""<p><strong>A false positive</strong> sends a healthy person for a biopsy.
That costs a day of travel and work, a procedure fee and some weeks of worry.
As a teaching figure, say about $60 (KES 7,800) each.
At that figure, your {#FP#} unneeded biopsies come to about @@FP:60@@,
before counting the worry.</p>""",
 fn_cost="""<p><strong>A false negative</strong> tells someone with cancer that they're fine.
The cancer is found later, when it's usually harder and more expensive to treat,
and some people die who could have been treated.
We haven't put a money figure on that, because the human cost is the point.</p>""",
 balanced="",
 second="""A positive result here isn't a diagnosis. It's a referral for a biopsy, which checks directly.
So most false positives get corrected, at a cost.
A false negative has no second look, because nobody is checking the people who were sent home.""",
 loop="""The hospital can compare the biopsy results with the biomarker levels of the people it referred.
Over months, that shows whether the line is too high or too low.
The people who were sent home are rarely followed up, so the missed cancers are the hardest ones to learn from.""",
 closer="Who decides what a missed cancer and a needless biopsy are worth? Would the patient, the hospital and the funder all agree?",
)

# ---------------------------------------------------------------- 2
add(
 key="bags", smin=0, smax=100, mu0=30, sd0=10, pmin=5, pmax=20, dec=1,
 axis="Anomaly score", sw="score",
 items="bags", pos_g="bags with something dangerous in them", neg_g="ordinary bags",
 pos_pred="really held something dangerous", neg_pred="were ordinary bags",
 pos_col="Something dangerous", neg_col="Ordinary bag",
 fp_short="bags searched for nothing", fn_short="dangerous bags waved through",
 setup="""<p><strong>Baggage scanner.</strong>
A security team at a busy shopping mall in Nairobi scans <<N>> bags at the entrance.
The scanner gives each bag an anomaly score.
Bags with something dangerous inside tend to score higher,
but plenty of ordinary bags score high too, because of things like laptops and metal tools.
The numbers here are invented.</p>""",
 base="On a normal day, only about <<PR>> in every 100 bags carries anything dangerous. In real life it's rarer still. We've made it common enough for you to see.",
 action="""Bags at or above the line are called <em>positive</em> and searched by hand.
Bags below it are called <em>negative</em> and go straight through.
You can see every bag's score, but not what's really inside.""",
 fp_cost="""<p><strong>A false positive</strong> costs a guard a minute or two and holds up the queue.
Each one is small.
But it happens hundreds of times a day.
After a while the guards get tired and stop looking closely, and that's when a real alert can get waved through.
So the cost of false positives isn't only the time they take.</p>""",
 fn_cost="""<p><strong>A false negative</strong> is a dangerous item getting through.
It happens rarely, but the harm can be severe and can't be undone.</p>""",
 balanced="",
 second="""A high score doesn't mean a bag is dangerous. It means a guard searches it by hand, which settles it.
So most false positives get corrected quickly.
A false negative has no second look.""",
 loop="""Guards can log what they find. If most searches of high-scoring bags find nothing, the line may be too low, and the scanner can be tuned.
Guard fatigue is a feedback loop too, but a bad one: more false alarms lead to less attention, which leads to more misses.""",
 closer="Who bears the cost of a missed item, and who bears the cost of a long queue? Are they the same people?",
)

# ---------------------------------------------------------------- 3
add(
 key="spam", smin=0, smax=100, mu0=25, sd0=12, pmin=450, pmax=750, dec=1,
 axis="Spam score", sw="score",
 items="emails", pos_g="spam emails", neg_g="real emails",
 pos_pred="really were spam", neg_pred="were real",
 pos_col="Really spam", neg_col="Real email",
 fp_short="real emails sent to the spam folder", fn_short="spam emails let into the inbox",
 setup="""<p><strong>Spam filter.</strong>
A company in Nairobi gets <<N>> emails in a week.
The filter gives each email a spam score from 0 to 100.
Spam tends to score higher,
but plenty of real emails score high too.
The numbers here are invented.</p>""",
 base="From earlier weeks, the company knows that about <<PR>> in every 100 emails are spam.",
 action="""Emails at or above the line are called <em>positive</em> and go to the spam folder.
Emails below it are called <em>negative</em> and go to the inbox.
You can see every email's score, but not which ones are really spam.""",
 fp_cost="""<p><strong>A false positive</strong> puts a real email in the spam folder.
Usually that's a small thing.
Sometimes it's an invoice, a job offer or a school fee reminder that nobody sees in time.
The cost falls on whoever sent the email and whoever was waiting for it.</p>""",
 fn_cost="""<p><strong>A false negative</strong> lets spam into the inbox.
Each one costs a few seconds to delete.
A phishing email is different, because one click can cost someone real money.</p>""",
 balanced="",
 second="""Most people glance at the spam folder now and then, so a real email in there is sometimes rescued.
That softens a false positive.
A spam email in the inbox gets deleted by the person who sees it.
So each mistake has its own safety net, though neither net is reliable.""",
 loop="""When someone moves a message into or out of the spam folder, they're correcting the filter.
The company can retrain the filter on those corrections, so the scores get better and the line can move.
A real email that nobody ever finds in the spam folder never gets corrected, though.""",
 closer="Who decides what a lost email and an unwanted one are worth? Would the sender, the receiver and the company's IT team all agree?",
)

# ---------------------------------------------------------------- 4
add(
 key="drought", smin=0, smax=80, mu0=15, sd0=8, pmin=150, pmax=400, dec=1,
 axis="Rainfall deficit (% below normal)", sw="rainfall deficit",
 items="ward-seasons", pos_g="seasons that became a damaging drought", neg_g="other seasons",
 pos_pred="became a damaging drought", neg_pred="didn't",
 pos_col="Damaging drought", neg_col="No drought",
 fp_short="warnings for droughts that didn't come", fn_short="droughts with no warning",
 setup="""<p><strong>Drought early warning.</strong>
A county government in northern Kenya wants to give early warnings of drought.
For each ward in each season, it works out the rainfall deficit:
how far below normal the rain has fallen so far, as a percentage.
We'll call each ward in one season a ward-season, and look at <<N>> of them.
A bigger deficit makes a damaging drought more likely,
but some seasons with a large deficit turn out fine.
The numbers here are invented.</p>""",
 base="In past seasons, about <<PR>> in every 100 ward-seasons ended in a damaging drought.",
 action="""Ward-seasons at or above the line are called <em>positive</em>: a drought warning goes out and aid is prepared.
Those below it are called <em>negative</em>: no warning.
You can see every deficit, but not which seasons turn into a drought.""",
 fp_cost="""<p><strong>A false positive</strong> is a warning for a drought that doesn't come.
Money gets spent early on food and water, and some farmers sell livestock early, sometimes at a poor price.
Each time it happens, people trust the next warning a little less.</p>""",
 fn_cost="""<p><strong>A false negative</strong> is a drought that arrives with no warning.
Families run out of food and water, animals die, and aid comes late, when it costs more and does less.</p>""",
 balanced="""This one is genuinely arguable.
Acting early is cheaper and saves more, but a warning that cries wolf gets ignored.
Reasonable people would draw this line in different places.""",
 second="""After a warning, field teams can assess the wards on the ground before the larger spending starts.
That softens a false positive a little.
A drought that nobody warned about gets no such check until the damage shows.""",
 loop="""After each season, the county can review the warnings against what really happened.
Over time that shows whether the line is too high or too low.
It also affects trust. Farmers who've seen two false alarms may not react to a third warning, even if it's right.""",
 closer="Who decides when a dry season counts as a drought? Would a farmer, a county officer and an aid agency agree?",
)

# ---------------------------------------------------------------- 5
add(
 key="trial", smin=0, smax=100, mu0=40, sd0=14, pmin=250, pmax=550, dec=1,
 axis="Strength of evidence (0 to 100)", sw="evidence score",
 items="accused people", pos_g="people who really did it", neg_g="people who didn't",
 pos_pred="really did it", neg_pred="were innocent",
 pos_col="Did it", neg_col="Innocent",
 fp_short="wrongful convictions", fn_short="guilty people who go free",
 setup="""<p><strong>A criminal trial.</strong>
A court in Kenya hears <<N>> cases.
In each case, the strength of the evidence against the accused is rated from 0 to 100.
Stronger evidence is more common when the person really did it,
but weak evidence turns up in some guilty cases,
and strong evidence turns up against some people who are innocent.
This is a simplified model of a court, not a real one, and the numbers are invented.</p>""",
 base="Nobody knows the true share. For this exercise, say about <<PR>> in every 100 accused really did it.",
 action="""Cases at or above the line are called <em>positive</em> and end in a conviction.
Cases below it are called <em>negative</em> and end in an acquittal.
You can see the strength of the evidence in every case, but not who really did it.""",
 fp_cost="""<p><strong>A false positive</strong> is an innocent person convicted.
They lose their freedom, often their job and family life, and the person who really did it may still be free.
A conviction can be overturned years later, but the time can't be given back.</p>""",
 fn_cost="""<p><strong>A false negative</strong> is a guilty person who goes free.
A victim may never see justice, and the person might harm someone again.
Others may lose faith in the courts.</p>""",
 balanced="""There's no clear right answer here, and we won't nudge you.
Many legal systems hold that it's worse to convict an innocent person than to let a guilty one go.
Others point to the harm that a freed offender can do.
The line you choose says something about which harm you weigh more.""",
 second="""A conviction isn't always final. There's an appeal, which can catch some wrongful convictions.
But appeals take years and cost money, and not everyone can afford one.
A false negative usually has no second stage of its own: the case is closed.""",
 loop="""When a conviction is overturned, that's information. It shows where the bar for evidence was too low.
Courts and legal-aid groups can learn from it.
Guilty people who go free rarely leave the same kind of record, so what the system learns is lopsided.""",
 closer="Who decides how much evidence is enough? Would the accused, the victim and the judge all put it in the same place?",
)

# ---------------------------------------------------------------- 6
add(
 key="fraud", smin=0, smax=100, mu0=20, sd0=9, pmin=5, pmax=20, dec=1,
 axis="Transaction anomaly score", sw="anomaly score",
 items="transactions", pos_g="fraudulent transactions", neg_g="genuine transactions",
 pos_pred="really were fraud", neg_pred="were genuine",
 pos_col="Fraud", neg_col="Genuine",
 fp_short="genuine payments held up", fn_short="frauds let through",
 setup="""<p><strong>Mobile money fraud.</strong>
A mobile money company in Kenya checks <<N>> transactions.
A model gives each one an anomaly score.
Fraud tends to score higher,
but unusual honest payments score high too, such as a big payment for school fees.
The numbers here are invented.</p>""",
 base="Fraud is rare. In this data, about <<PR>> in every 100 transactions is fraud. In real life it's rarer still. We've made it common enough for you to see.",
 action="""Transactions at or above the line are called <em>positive</em> and held while the company contacts the customer.
Those below it are called <em>negative</em> and go straight through.
You can see every score, but not which transactions are really fraud.""",
 fp_cost="""<p><strong>A false positive</strong> holds up a genuine payment.
The customer may be stuck at a shop till, or unable to pay a hospital bill, and may lose trust in the service.
If it happens too often, they might move to another provider.</p>""",
 fn_cost="""<p><strong>A false negative</strong> lets fraud through.
The customer loses money, often a lot to them, and the company may have to pay it back.</p>""",
 balanced="""Which mistake is worse can depend on the amount.
Say a held payment of KES 200 is a nuisance, and a missed fraud of KES 50,000 is not.
Those amounts are invented, to make the point.
Real systems often set a different line for different sizes of payment.""",
 second="""A held transaction isn't blocked for good. The company calls or sends an SMS to the customer to confirm.
If the customer says yes, the payment goes through, so many false positives get fixed within minutes.
A false negative has no such check, because nobody is asking.""",
 loop="""Customers confirm or deny flagged transactions, and those answers go back into the model.
It learns what fraud looks like and what honest but unusual looks like.
Fraud the customer never notices teaches it nothing.""",
 closer="Who pays when fraud gets through: the customer, the company or the agent? Does that change where you'd draw the line?",
)

# ---------------------------------------------------------------- 7
add(
 key="dropout", smin=0, smax=100, mu0=35, sd0=12, pmin=120, pmax=350, dec=1,
 axis="Risk score from attendance and grades", sw="risk score",
 items="students", pos_g="students who go on to drop out", neg_g="students who stay",
 pos_pred="went on to drop out", neg_pred="stayed in school",
 pos_col="Dropped out", neg_col="Stayed",
 fp_short="students given support they didn't need", fn_short="students who drop out without support",
 setup="""<p><strong>Students at risk of dropping out.</strong>
A secondary school in Kenya wants to support students who might drop out.
For each of <<N>> students, it combines attendance and grades into a risk score.
A higher score means more at risk.
Students who go on to drop out tend to score higher,
but plenty of students with a high score stay in school.
The numbers here are invented.</p>""",
 base="In earlier years, about <<PR>> in every 100 students dropped out.",
 action="""Students at or above the line are called <em>positive</em> and offered extra support.
Those below it are called <em>negative</em> and get none.
You can see every student's score, but not who will really drop out.""",
 fp_cost="""<p><strong>A false positive</strong> is support for a student who didn't need it.
It uses staff time and school funds that another student could have had.
It can also label the student as a problem, which may stigmatise them in front of classmates.</p>""",
 fn_cost="""<p><strong>A false negative</strong> is a student who needed help and didn't get it.
They drop out, which costs them years of schooling and later income, and the family loses the fees already paid.</p>
<p>Both mistakes cost money here, and both cost people.</p>""",
 balanced="",
 second="""Being flagged leads to a conversation with a teacher or counsellor, who may find that the student is doing fine.
That limits the damage of a false positive.
A missed student has no such conversation.""",
 loop="""The school can follow flagged and unflagged students over the next few years and see who dropped out.
That shows whether the line missed students.
It's harder to tell whether the support worked, because students who got support and stayed might have stayed anyway.""",
 closer="Who should decide who gets support when there's money for only some students? Would the students agree?",
)

# ---------------------------------------------------------------- 8
add(
 key="crop", smin=0, smax=100, mu0=25, sd0=12, pmin=150, pmax=400, dec=1,
 axis="Disease score from the leaf photo", sw="disease score",
 items="photos", pos_g="photos of diseased plants", neg_g="photos of healthy plants",
 pos_pred="were of diseased plants", neg_pred="were of healthy plants",
 pos_col="Diseased", neg_col="Healthy",
 fp_short="healthy crops treated", fn_short="diseased crops left alone",
 setup="""<p><strong>Crop disease detection.</strong>
An app in Kenya lets farmers photograph a maize leaf.
A classifier gives each of <<N>> photos a disease score from 0 to 100.
A higher score means a disease is more likely.
Photos of diseased plants tend to score higher,
but healthy leaves with spots or dust score high too.
The numbers here are invented.</p>""",
 base="This season, about <<PR>> in every 100 photos are of diseased plants.",
 action="""Photos at or above the line are called <em>positive</em>: the app tells the farmer to treat the crop.
Those below it are called <em>negative</em>: the app says the plant looks fine.
You can see every score, but not which plants are really diseased.""",
 fp_cost="""<p><strong>A false positive</strong> tells a farmer to treat a healthy crop.
They spend money on chemicals and time on spraying, for nothing.
It may also teach them to ignore the app.
As a teaching figure, say about $15 (KES 1,950) per unneeded treatment.
At that figure, your {#FP#} unneeded treatments come to about @@FP:15@@.</p>""",
 fn_cost="""<p><strong>A false negative</strong> tells a farmer that a sick plant is fine.
The disease spreads through the field, and by the time it's obvious, a large part of the harvest may be lost.
For a small farm, that can be a year's income.</p>""",
 balanced="",
 second="""The app can suggest a visit from an extension officer before the farmer treats.
The officer looks at the plant in person, which catches many false positives.
But officers are few and can't visit everyone.""",
 loop="""Farmers can report whether the diagnosis was right.
Those reports let the developers retrain the classifier on local photos.
That works best if farmers keep reporting, even when the app got it wrong.""",
 closer="Who bears the cost of a wrong diagnosis: the farmer, the app company or the buyer? Does the app's maker have a reason to lean one way?",
)

# ---------------------------------------------------------------- 9
add(
 key="hiring", smin=0, smax=100, mu0=45, sd0=12, pmin=200, pmax=500, dec=1,
 axis="Aptitude test score (out of 100)", sw="test score",
 items="applicants", pos_g="applicants who'd do well in the job", neg_g="applicants who wouldn't",
 pos_pred="would have done well", neg_pred="wouldn't have",
 pos_col="Would do well", neg_col="Wouldn't",
 fp_short="interviews for people who wouldn't do well", fn_short="good applicants turned down",
 setup="""<p><strong>Hiring.</strong>
A company in Nairobi advertises a job and gets <<N>> applications.
Each applicant takes an aptitude test, scored out of 100.
Here, <em>positive</em> means the applicant would do well in the job.
People who'd do well tend to score higher,
but some who'd do well score low, and some who'd struggle score high.
The numbers here are invented.</p>""",
 base="From past hiring rounds, about <<PR>> in every 100 applicants would do well in the job.",
 action="""Applicants at or above the line are called <em>positive</em> and invited to interview.
Those below it are called <em>negative</em> and turned down.
You can see every test score, but not who'd really do well.""",
 fp_cost="""<p><strong>A false positive</strong> is an interview for someone who wouldn't have done well.
It costs the interviewers' time and the applicant's travel and hopes.
That's small, and the interview often catches it.</p>""",
 fn_cost="""<p><strong>A false negative</strong> is turning down someone who'd have done well.
The company loses a good worker, and the person loses a chance.
It's a quiet cost, because nobody ever sees the good worker they didn't hire.</p>""",
 balanced="",
 second="""The interview is the second stage.
It can screen out many applicants who passed the test but wouldn't do well.
An applicant who's turned down never gets an interview, so for them the test is the only chance.""",
 loop="""The company can track how its past hires perform, which shows whether high scorers did well.
It can't see how the people it turned down would have done.
So what it learns from is always one-sided.""",
 closer="What does a test score miss about a person? Who gets left out if a company leans hard on the test?",
)

# ---------------------------------------------------------------- 10
add(
 key="hiv", smin=0, smax=6, mu0=1.5, sd0=0.6, pmin=10, pmax=100, dec=2,
 axis="Screening test reading (made-up units)", sw="reading",
 items="adults", pos_g="people with HIV", neg_g="people without HIV",
 pos_pred="really had HIV", neg_pred="didn't have HIV",
 pos_col="Has HIV", neg_col="Doesn't have HIV",
 fp_short="false positive results", fn_short="people with HIV told they're fine",
 setup="""<p><strong>HIV test.</strong>
A community health centre in Kenya offers a first HIV screening test to <<N>> adults.
The test gives each person a reading.
Higher readings are more common in people with HIV,
but some people without HIV have high readings, and some with HIV have low ones.
Real tests are more accurate than this one.
We've made the readings overlap so you can see the trade-off.
The numbers here are invented.</p>""",
 base="In this area, about <<PR>> in every 100 adults screened have HIV. In other regions it's different.",
 action="""People at or above the line are called <em>positive</em>: they're told the screening result is positive, and offered a confirmatory test.
People below it are called <em>negative</em> and told they're clear.
You can see every reading, but not who really has HIV.""",
 fp_cost="""<p><strong>A false positive</strong> can do real harm before the confirmatory test corrects it.
Even a few days of believing you have HIV can bring deep distress.
If a person tells a partner, it can damage the relationship, sometimes badly.</p>""",
 fn_cost="""<p><strong>A false negative</strong> tells someone with HIV that they're clear.
They may not start treatment, so their health suffers.
The virus can also be passed on to partners and, in pregnancy, to a baby, without anyone knowing.</p>""",
 balanced="",
 second="""That's why a positive screening result is followed by a confirmatory test before anyone is told they have HIV.
The second test is more specific, so it catches most false positives.
The harm that's left is in the wait, and in how the first result is given.
A person who's told they're clear gets no second look.""",
 loop="",
 closer="How should a first result be given, so that a false positive does less harm? Who should be there when someone hears it?",
)

# ---------------------------------------------------------------- 11
add(
 key="pregnancy", smin=0, smax=60, mu0=12, sd0=5, pmin=250, pmax=600, dec=1,
 axis="hCG level (made-up units)", sw="hCG level",
 items="women", pos_g="women who are pregnant", neg_g="women who aren't",
 pos_pred="were pregnant", neg_pred="weren't",
 pos_col="Pregnant", neg_col="Not pregnant",
 fp_short="women wrongly told they're pregnant", fn_short="pregnant women told they're not",
 setup="""<p><strong>Pregnancy test.</strong>
A clinic in Kenya tests <<N>> women who think they might be pregnant.
The test measures hCG, a hormone, and gives each woman a level.
Higher levels are more common in pregnancy,
but early on the level can be low,
and some other things can raise it too.
The numbers here are invented.</p>""",
 base="About <<PR>> in every 100 women who come to the clinic with this question are pregnant.",
 action="""Women at or above the line are called <em>positive</em> and told they're pregnant.
Women below it are called <em>negative</em> and told they're not.
You can see every level, but not who is really pregnant.""",
 fp_cost="""<p><strong>A false positive</strong> tells a woman she's pregnant when she isn't.
Plans may change for a few days, and hope can turn to disappointment.
It's upsetting, but it's short.</p>""",
 fn_cost="""<p><strong>A false negative</strong> tells a pregnant woman she isn't.
She may carry on with things that aren't safe in pregnancy, such as some medicines, or start antenatal care later.
That's usually short too.</p>""",
 balanced="""Both mistakes get corrected within weeks, so this one is more balanced than most.
The costs are real, but brief.
Where you put the line matters less here.""",
 second="""A repeat test a few days later, or an ultrasound, settles it.
A missed period usually settles it too.
Most women do at least one of these anyway.""",
 loop="",
 closer="Does it matter who gets the news, and how? Would your answer change for a woman who badly wants a baby, or one who badly doesn't?",
)

# ---------------------------------------------------------------- 12
add(
 key="malaria", smin=0, smax=100, mu0=20, sd0=8, pmin=100, pmax=500, dec=1,
 axis="Parasite density (made-up units)", sw="parasite density",
 items="children", pos_g="children with malaria", neg_g="children whose fever has another cause",
 pos_pred="really had malaria", neg_pred="had another cause for the fever",
 pos_col="Has malaria", neg_col="Other cause",
 fp_short="children treated for malaria who don't have it", fn_short="children with malaria sent home",
 setup="""<p><strong>Malaria test.</strong>
A health centre by Lake Victoria tests <<N>> children who have a fever.
A blood test gives each child a parasite density.
Children with malaria tend to have higher densities,
but low numbers of parasites turn up in children whose fever has another cause,
and some children with malaria read low.
The numbers here are invented.</p>""",
 base="In this district, about <<PR>> in every 100 children with a fever have malaria. In the highlands it's much lower, and in some lakeside areas it's higher.",
 action="""Children at or above the line are called <em>positive</em> and treated for malaria.
Those below it are called <em>negative</em>: no malaria treatment, and the clinician looks for another cause.
You can see every reading, but not which children really have malaria.""",
 fp_cost="""<p><strong>A false positive</strong> is a child given malaria treatment they don't need.
The bigger harm is that the real cause of the fever, such as typhoid or pneumonia, goes untreated
while everyone believes it's malaria.</p>""",
 fn_cost="""<p><strong>A false negative</strong> is a child with malaria sent home untreated.
Malaria can kill a young child within a day or two, so this mistake can be fatal.</p>""",
 balanced="",
 second="""A doubtful reading can be checked by microscopy, and a clinician can review the child.
A child who's sent home as negative may come back if they get worse.
But for malaria, that may be too late.""",
 loop="",
 closer="How should the line change between the highlands and the lake shore, with the same test? Who should set it?",
)

# ---------------------------------------------------------------- 13
add(
 key="loan", smin=0, smax=100, mu0=35, sd0=12, pmin=100, pmax=300, dec=1,
 axis="Risk score (higher means more likely to default)", sw="risk score",
 items="applicants", pos_g="applicants who'd default", neg_g="applicants who'd repay",
 pos_pred="would have defaulted", neg_pred="would have repaid",
 pos_col="Would default", neg_col="Would repay",
 fp_short="good borrowers refused", fn_short="loans that default",
 setup="""<p><strong>Mobile loan app.</strong>
A mobile loan app in Kenya gives each of <<N>> applicants a risk score.
A higher score means the applicant is more likely to default, which here means not repaying the loan.
Here, <em>positive</em> means the person would default.
Defaulters tend to score higher,
but plenty of people with a high score repay in full.
The numbers here are invented.</p>""",
 base="In the app's past data, about <<PR>> in every 100 borrowers defaulted.",
 action="""Applicants at or above the line are called <em>positive</em>: the loan is <strong>refused</strong>.
Those below it are called <em>negative</em>: the loan is <strong>approved</strong>.
You can see every score, but not who would really repay.""",
 fp_cost="""<p><strong>A false positive</strong> refuses someone who'd have repaid.
They miss a loan that could have paid for stock or school fees, and the lender loses the interest it would have earned.
If it happens a lot, whole groups of people are shut out for no good reason.
As a teaching figure, say a refused good borrower costs the lender about $4 (KES 520) in lost interest.
At that figure, your {#FP#} refused good borrowers cost about @@FP:4@@.</p>""",
 fn_cost="""<p><strong>A false negative</strong> lends to someone who defaults.
The lender loses the money, and the borrower can end up in debt with a bad record on a credit list.
As a teaching figure, say a default costs the lender about $30 (KES 3,900).
At that figure, your {#FN#} defaults cost about @@FN:30@@.</p>""",
 balanced="",
 second="""A refusal isn't always final. A refused applicant can go back and plead their case, and the app can send those cases, and others near the line, to a person for a manual review.
That makes a false positive cheaper than it first looks, because a good borrower can still be found and approved.
So the app can afford to be careful. It can also offer a small trial loan first, which risks little and tests the borrower.
The catch is that someone has to know they can appeal, and not everyone does. A review also costs staff time.""",
 loop="""Repayment data feeds back into the score.
Each repaid or defaulted loan teaches the app something.
But it only learns about the people it lent to.
People it refused never get the chance to show that they'd have repaid.""",
 closer="Who gets left out when a score decides who can borrow? Is it fair if the same group is refused again and again?",
)

# ---------------------------------------------------------------- 14
add(
 key="aflatoxin", smin=0, smax=30, mu0=6, sd0=2.5, pmin=80, pmax=250, dec=1,
 axis="Aflatoxin reading (ppb)", sw="reading",
 items="bags", pos_g="unsafe bags", neg_g="safe bags",
 pos_pred="were really unsafe", neg_pred="were safe",
 pos_col="Unsafe", neg_col="Safe",
 fp_short="safe bags rejected", fn_short="unsafe bags passed",
 setup="""<p><strong>Aflatoxin test on maize.</strong>
A maize buyer in Kenya tests <<N>> bags at a depot.
A quick test gives each bag an aflatoxin reading in parts per billion (ppb).
Aflatoxin is a poison made by mould.
Unsafe maize tends to read higher,
but the quick test is rough, so some safe bags read high and some unsafe bags read low.
The numbers here are invented.</p>""",
 base="In this season's deliveries, about <<PR>> in every 100 bags are unsafe.",
 action="""Bags at or above the line are called <em>positive</em>: rejected and kept out of food.
Bags below it are called <em>negative</em>: passed.
You can see every reading, but not which bags are really unsafe.""",
 fp_cost="""<p><strong>A false positive</strong> rejects safe maize.
The farmer loses the sale, and the maize may end up sold as animal feed at a lower price.
For a small farmer, a rejected bag can be a week's income.
As a teaching figure, say about $30 (KES 3,900) of lost value per bag.
At that figure, your {#FP#} rejected safe bags cost farmers about @@FP:30@@.</p>""",
 fn_cost="""<p><strong>A false negative</strong> passes unsafe maize into food.
Aflatoxin can damage the liver, and it can affect children's growth.
The harm is slow and spread out, so nobody connects it to one bag.</p>""",
 balanced="",
 second="""Bags with a high or doubtful reading can go to a lab test, which is accurate but slow and costs money.
That limits the harm of a false positive for the bags that get tested.
A bag that's passed doesn't get one.""",
 loop="",
 closer="The farmer loses at once when a good bag is rejected. The harm from a bad bag falls on someone else, later. How should that change where the line goes?",
)

# ---------------------------------------------------------------- 15
add(
 key="elephants", smin=0, smax=100, mu0=25, sd0=10, pmin=20, pmax=80, dec=1,
 axis="Proximity score from the collar sensors", sw="proximity score",
 items="nights", pos_g="nights when elephants came onto farms", neg_g="quiet nights",
 pos_pred="elephants really came onto the farms", neg_pred="were quiet",
 pos_col="Elephants came", neg_col="Quiet night",
 fp_short="false alerts", fn_short="nights with elephants and no warning",
 setup="""<p><strong>Elephants approaching farms.</strong>
A conservancy in Kenya uses collar sensors to warn farmers when elephants approach their farms.
For each of <<N>> nights, the system gives a proximity score.
A higher score means elephants are more likely to be heading for a farm.
Nights when elephants do come tend to score higher,
but elephants often walk near farms without going in.
The numbers here are invented.</p>""",
 base="On about <<PR>> in every 100 nights, elephants really come onto farms.",
 action="""Nights at or above the line are called <em>positive</em>: an alert goes to the farmers and the rangers.
Nights below it are called <em>negative</em>: no alert.
You can see every score, but not on which nights elephants really come.""",
 fp_cost="""<p><strong>A false alert</strong> wakes farmers and sends rangers out in the dark for nothing.
Farmers lose sleep, and fuel and ranger time cost money.
After a few false alerts, people stop getting up, and the next real alert may be ignored.
As a teaching figure, say about $10 (KES 1,300) per call-out.
At that figure, your {#FP#} false alerts cost about @@FP:10@@.</p>""",
 fn_cost="""<p><strong>A missed night</strong> means elephants on a farm with no warning.
A harvest can be trampled in a night, and people can be hurt or killed.</p>""",
 balanced="",
 second="""A ranger can drive out and check before the farmers are told to act.
That helps if a ranger is nearby.
But it takes time, which the elephants don't wait for.""",
 loop="""Rangers log whether each alert was real.
Those logs show how often the system cried wolf, and let the team move the line.
They also show whether farmers are still responding.""",
 closer="Who bears the cost of a false alert, and who bears the cost of a missed one? Are they the same people?",
)

# ---------------------------------------------------------------- 16
add(
 key="mastitis", smin=0, smax=600, mu0=150, sd0=60, pmin=150, pmax=350, dec=1,
 axis="Somatic cell count (thousands of cells per mL)", sw="cell count",
 items="cows", pos_g="cows with mastitis", neg_g="healthy cows",
 pos_pred="really had mastitis", neg_pred="were healthy",
 pos_col="Has mastitis", neg_col="Healthy",
 fp_short="healthy cows held back", fn_short="infected cows missed",
 setup="""<p><strong>Mastitis test in dairy cows.</strong>
A dairy cooperative in Kenya checks <<N>> cows with a milk test that counts somatic cells.
Mastitis is an infection of the udder.
Cows with mastitis tend to have higher counts,
but healthy cows' counts vary too.
The numbers here are invented.</p>""",
 base="In this group of herds, about <<PR>> in every 100 cows have mastitis.",
 action="""Cows at or above the line are called <em>positive</em>: the milk is held back until a lab culture comes in.
Cows below it are called <em>negative</em>: the milk goes to market.
You can see every count, but not which cows really have mastitis.""",
 fp_cost="""<p><strong>A false positive</strong> holds back the milk of a healthy cow until the lab results arrive.
That's a day or two of milk lost, plus the lab fee.
As a teaching figure, say about $8 (KES 1,040) per cow.
At that figure, your {#FP#} healthy cows held back cost about @@FP:8@@.</p>""",
 fn_cost="""<p><strong>A false negative</strong> leaves an infected cow in the herd.
Her milk is poorer, the infection can spread to other cows, and her yield falls.
A bad case can mean losing the cow.</p>""",
 balanced="",
 second="""A lab culture on a flagged cow shows whether she really has mastitis, and which germ is causing it.
That corrects most false positives, at a cost and with a delay.""",
 loop="",
 closer="Who is hurt most by a missed case: the farmer, the cooperative or the people who drink the milk? How does that change the line?",
)

# ---------------------------------------------------------------- 17
add(
 key="flood", smin=0, smax=300, mu0=80, sd0=30, pmin=30, pmax=100, dec=1,
 axis="Flood score from river level and rainfall forecast", sw="flood score",
 items="days", pos_g="days before a damaging flood", neg_g="other days",
 pos_pred="came before a damaging flood", neg_pred="didn't",
 pos_col="Flood followed", neg_col="No flood",
 fp_short="warnings for floods that didn't come", fn_short="floods with no warning",
 setup="""<p><strong>Flood warning on the Tana River.</strong>
The Tana River in Kenya floods in some years.
A warning team looks at <<N>> past days in the rainy season.
For each day, the river level and the rainfall forecast are combined into one score.
A higher score means a flood is more likely.
Days before a real flood tend to score higher,
but the river often rises without flooding.
The numbers here are invented.</p>""",
 base="In the past, about <<PR>> in every 100 of these days were followed by a damaging flood.",
 action="""Days at or above the line are called <em>positive</em>: a warning goes out and people near the river are asked to move.
Days below it are called <em>negative</em>: no warning.
You can see every score, but not which days really come before a flood.""",
 fp_cost="""<p><strong>A false warning</strong> means families move their belongings and animals, children miss school, and people leave their homes for nothing.
It costs time and money, and if it happens often, people stop moving when they're told.</p>""",
 fn_cost="""<p><strong>A missed flood</strong> arrives with no warning.
People can drown, homes and crops are lost, and the damage can set a household back for years.</p>""",
 balanced="",
 second="""Local gauge readings can be checked as the river rises.
A warning can then be confirmed, raised or cancelled as the water gets closer.
That helps with false positives, but it leaves less time to act if the flood is real.""",
 loop="""After each season, the team can compare the past floods with the past warnings.
That shows how often the warnings were wrong in either direction.
It also helps rebuild trust after a false alarm.""",
 closer="Who gets to decide when a whole community moves? What should happen for the people who moved for nothing?",
)

# ---------------------------------------------------------------- 18
add(
 key="tb", smin=0, smax=100, mu0=30, sd0=12, pmin=50, pmax=150, dec=1,
 axis="X-ray AI score", sw="score",
 items="people", pos_g="people with TB", neg_g="people without TB",
 pos_pred="really had TB", neg_pred="didn't have TB",
 pos_col="Has TB", neg_col="Doesn't have TB",
 fp_short="people sent for a test they didn't need", fn_short="people with TB sent home",
 setup="""<p><strong>TB screening.</strong>
A clinic in Kenya screens <<N>> people who have a cough.
An AI reads each chest X-ray and gives a score from 0 to 100.
A higher score means TB is more likely.
People with TB tend to score higher,
but many other chest conditions score high too.
Real AI tools are better than this one.
We've made the scores overlap so you can see the trade-off.
The numbers here are invented.</p>""",
 base="In this clinic, about <<PR>> in every 100 people with a cough have TB.",
 action="""People at or above the line are called <em>positive</em> and sent for a sputum test.
People below it are called <em>negative</em> and sent home.
You can see every score, but not who really has TB.""",
 fp_cost="""<p><strong>A false positive</strong> sends someone for a sputum test they didn't need.
That's a trip, a sample, a day or two of waiting and some worry.
As a teaching figure, say about $15 (KES 1,950) per person.
At that figure, your {#FP#} unneeded tests cost about @@FP:15@@.</p>""",
 fn_cost="""<p><strong>A false negative</strong> sends a person with TB home.
They stay unwell, and can spread TB to the people around them, including children.
Untreated TB can kill.</p>""",
 balanced="",
 second="""The sputum test, such as GeneXpert, is the second stage.
It confirms TB directly, so it catches most false positives.
A person who's sent home after a low X-ray score gets no such test.""",
 loop="",
 closer="The cost of a false alarm falls on one person's day. The cost of a miss can fall on a household and maybe a village. Should those weigh the same?",
)

# ---------------------------------------------------------------- 19
add(
 key="cholera", smin=0, smax=50, mu0=10, sd0=4, pmin=20, pmax=80, dec=0,
 axis="Diarrhoea cases reported that week", sw="case count",
 items="ward-weeks", pos_g="weeks with a real cholera outbreak", neg_g="other weeks",
 pos_pred="had a real cholera outbreak", neg_pred="didn't",
 pos_col="Outbreak", neg_col="No outbreak",
 fp_short="alerts for outbreaks that weren't there", fn_short="outbreaks missed",
 setup="""<p><strong>Cholera outbreak surveillance.</strong>
A county health team in Kenya tracks diarrhoea cases at clinics.
For each ward and each week, it has the number of cases reported.
We'll call that a ward-week, and look at <<N>> of them.
A higher count makes a cholera outbreak more likely.
Weeks with a real outbreak tend to have higher counts,
but ordinary diarrhoea peaks too.
The numbers here are invented.</p>""",
 base="In past data, about <<PR>> in every 100 ward-weeks were real cholera outbreaks.",
 action="""Ward-weeks at or above the line are called <em>positive</em>: an outbreak alert goes out and a response team is sent.
Those below it are called <em>negative</em>: normal monitoring carries on.
You can see every count, but not which weeks are really outbreaks.""",
 fp_cost="""<p><strong>A false alert</strong> sends a response team and supplies to a ward with no outbreak.
It uses staff time and chlorine that another ward could have used. It may also worry a community.</p>""",
 fn_cost="""<p><strong>A missed outbreak</strong> spreads.
Cholera can kill within hours, and each day of delay means more cases.
It can reach the next ward too.</p>""",
 balanced="",
 second="""Lab culture of stool samples confirms whether it's cholera.
The response team can take samples when it arrives.
That sorts out a false alarm, though by then the team has already travelled.""",
 loop="",
 closer="Who decides how many false alerts are acceptable when resources are limited? What does a ward lose if the team goes somewhere else?",
)

# ---------------------------------------------------------------- 20
add(
 key="plagiarism", smin=0, smax=100, mu0=15, sd0=8, pmin=30, pmax=100, dec=1,
 axis="Similarity (%)", sw="similarity score",
 items="essays", pos_g="copied essays", neg_g="honest essays",
 pos_pred="really involved copying", neg_pred="were honest",
 pos_col="Copied", neg_col="Honest",
 fp_short="honest students suspected", fn_short="copied essays let through",
 setup="""<p><strong>Plagiarism and exam cheating.</strong>
A university in Kenya runs <<N>> student essays through a similarity checker.
It gives each essay a similarity percentage, which says how much of the text matches other sources.
Copied essays tend to score higher,
but honest essays match too, because of quotations, references and common phrases.
The numbers here are invented.</p>""",
 base="In past years, about <<PR>> in every 100 essays involved copying.",
 action="""Essays at or above the line are called <em>positive</em> and passed to a person to look at.
Essays below it are called <em>negative</em> and marked as normal.
You can see every score, but not which essays were really copied.""",
 fp_cost="""<p><strong>A false positive</strong> means an honest student is suspected of cheating.
Even if they are cleared, they may feel accused and lose sleep over it. In some places their marks are held back while it is looked into.
It can damage their trust in the course.</p>""",
 fn_cost="""<p><strong>A false negative</strong> lets copying through.
Honest students lose out when a copied essay scores well, and the marks mean less for everyone.</p>""",
 balanced="",
 second="""A person looks at the flagged work. A similarity percentage is a pointer, not a verdict.
The reviewer checks whether the matches are quotations and references or copied passages.
That catches most false positives.""",
 loop="""Instructors' decisions can be fed back.
If reviewers keep clearing essays at a certain score, the line can go up.
If they keep finding copying below it, the line can come down.""",
 closer="Who is most likely to be wrongly flagged, such as students writing in a second language? Does the line treat them fairly?",
)
