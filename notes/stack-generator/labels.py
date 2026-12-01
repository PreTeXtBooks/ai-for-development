# -*- coding: utf-8 -*-
"""Plain-language actions for each context (replaces 'called positive/negative').

key -> (act_pos, act_neg, action text shown in the question)
act_pos / act_neg are short imperative phrases, used on the graph, in the
feedback table and in the feedback sentences.
The action text keeps the original detail about what happens next.
"""

L = {
 "cancer": ("refer for a biopsy", "send home",
  """People at or above the line: <em>refer for a biopsy</em>.
People below it: <em>send home</em>.
You can see everyone's level, but not who really has the cancer."""),
 "bags": ("search by hand", "let through",
  """Bags at or above the line: <em>search by hand</em>.
Bags below it: <em>let through</em> without a search.
You can see every score, but not which bags really hold something dangerous."""),
 "spam": ("send to the spam folder", "send to the inbox",
  """Emails at or above the line: <em>send to the spam folder</em>.
Emails below it: <em>send to the inbox</em>.
You can see every score, but not which emails are really spam."""),
 "drought": ("issue a drought warning", "issue no warning",
  """Ward-seasons at or above the line: <em>issue a drought warning</em>, and aid is prepared.
Those below it: <em>issue no warning</em>.
You can see every deficit, but not which seasons turn into a drought."""),
 "trial": ("convict", "acquit",
  """Cases at or above the line: <em>convict</em>.
Cases below it: <em>acquit</em>.
You can see the strength of the evidence in every case, but not who really did it."""),
 "fraud": ("hold the payment", "let the payment through",
  """Transactions at or above the line: <em>hold the payment</em> while the company contacts the customer.
Those below it: <em>let the payment through</em>.
You can see every score, but not which transactions are really fraud."""),
 "dropout": ("offer extra support", "offer no extra support",
  """Students at or above the line: <em>offer extra support</em>.
Those below it: <em>offer no extra support</em>.
You can see every student's score, but not who will really drop out."""),
 "crop": ("tell the farmer to treat the crop", "say the plant looks fine",
  """Photos at or above the line: <em>tell the farmer to treat the crop</em>.
Those below it: <em>say the plant looks fine</em>.
You can see every score, but not which plants are really diseased."""),
 "hiring": ("invite to interview", "turn down",
  """Applicants at or above the line: <em>invite to interview</em>.
Those below it: <em>turn down</em>.
You can see every test score, but not who'd really do well."""),
 "hiv": ("tell them the screening result is positive", "tell them they're clear",
  """People at or above the line: <em>tell them the screening result is positive</em>, and offer a confirmatory test.
People below it: <em>tell them they're clear</em>.
You can see every reading, but not who really has HIV."""),
 "pregnancy": ("tell her she's pregnant", "tell her she's not pregnant",
  """Women at or above the line: <em>tell her she's pregnant</em>.
Women below it: <em>tell her she's not pregnant</em>.
You can see every level, but not who is really pregnant."""),
 "malaria": ("treat for malaria", "do not treat for malaria",
  """Children at or above the line: <em>treat for malaria</em>.
Those below it: <em>do not treat for malaria</em>, and the clinician looks for another cause.
You can see every reading, but not which children really have malaria."""),
 "loan": ("refuse the loan", "approve the loan",
  """Applicants at or above the line: <em>refuse the loan</em>.
Those below it: <em>approve the loan</em>.
You can see every score, but not who would really repay."""),
 "aflatoxin": ("reject the bag", "pass the bag",
  """Bags at or above the line: <em>reject the bag</em> and keep it out of food.
Bags below it: <em>pass the bag</em>.
You can see every reading, but not which bags are really unsafe."""),
 "elephants": ("send an alert", "send no alert",
  """Nights at or above the line: <em>send an alert</em> to the farmers and the rangers.
Nights below it: <em>send no alert</em>.
You can see every score, but not on which nights elephants really come."""),
 "mastitis": ("diagnose with mastitis", "do not diagnose with mastitis",
  """Cows at or above the line: <em>diagnose with mastitis</em>, and hold the milk back until a lab culture comes in.
Cows below it: <em>do not diagnose with mastitis</em>, and the milk goes to market.
You can see every count, but not which cows really have mastitis."""),
 "flood": ("issue a flood warning", "issue no warning",
  """Days at or above the line: <em>issue a flood warning</em>, and people near the river are asked to move.
Days below it: <em>issue no warning</em>.
You can see every score, but not which days really come before a flood."""),
 "tb": ("send for a sputum test", "send home",
  """People at or above the line: <em>send for a sputum test</em>.
People below it: <em>send home</em>.
You can see every score, but not who really has TB."""),
 "cholera": ("raise an outbreak alert", "carry on normal monitoring",
  """Ward-weeks at or above the line: <em>raise an outbreak alert</em>, and a response team is sent.
Those below it: <em>carry on normal monitoring</em>.
You can see every count, but not which weeks are really outbreaks."""),
 "plagiarism": ("pass to a person to check", "mark as normal",
  """Essays at or above the line: <em>pass to a person to check</em>.
Essays below it: <em>mark as normal</em>.
You can see every score, but not which essays were really copied."""),
}
