**Examples and verified source notes for Data Sufficiency.** Read the relevant example when coaching or checking a source question. Letters below use the standard A–E mapping in `SKILL.md`. Reassess the facts whenever the current question differs.

Sources used to develop this reference; the original files are not required at runtime:

| Code | Document | Scope |
|---|---|---|
| G | `GMAT Guide.md` | Data Sufficiency guidance and the card example |
| Q1 / S1 | `AdvancedNumericalReasoning1-Questions.md` / `AdvancedNumericalReasoning1-Solutions.md` | Questions 16–30 |
| Q2 / S2 | `AdvancedNumericalReasoning2-Questions.md` / `AdvancedNumericalReasoning2-Solutions.md` | Questions 16–30 |
| DS / DS-key | `Sufficiency of Information - Questions.md` / `Sufficiency of Information - Answers.md` | Reviewed inference and probability cases 33, 34, 69, 71, 74, 100 |

Examples are paraphrased from the source questions and reasoned through again. The Solutions files are comparison material and can contain errors. Identify a defective source question rather than turning its answer key into a general rule.

Find by topic: **cards / always No**, **revenue**, **oil price / D**, **ages / C**, **speed limit**, **integers**, **difference**, **net increase / B**, **profit**, **per visitor**, **emails**, **loaded dice**, **exchange rates**, **metals / inconsistency**, **possibility / defined success**, **can help / causation**, **coin tosses / independence**, **generally / scope**, **best solution / membership**, **subgroup benefits / disputed key**.

**Possibility and a supplied definition of success — DS 33.**

Success is defined as publication after blind peer review. The question asks whether interdisciplinary collaborations can sometimes succeed. Conflict in some groups establishes neither universal failure nor an instance of success. One collaboration that satisfies the publication criterion would establish Yes, even if its scientific finding is negative.

The source key selects B by treating the review described in (2) as a collaboration published after blind peer review. The statement itself says only peer-reviewed and interdisciplinary; the explanation supplies the stronger qualifications. Distinguish the intended B from the missing qualification rather than silently equating peer review with blind peer review. If those qualifications are established, (2) suffices; under the wording without them, the question remains unresolved. In a different problem, assess its actual definition and facts again.

**A capacity to help is weaker than a guarantee — DS 69.**

The question asks whether budgeting can help avoid debt. (1) attributes excessive spending and mounting debt to a lack of financial planning. In this context, budgeting identifies a way to address the stated cause of overspending, so it can help; it need not prevent every debt. (2) says responsible budgeting enables saving for emergencies and avoiding loans, also establishing a capacity to help. Each alone supports Yes under the ordinary contextual reading: D.

The decisive distinction is that a causal contribution is stated. If a changed question merely associates budgeting with less debt, or gives only an unsupported recommendation, do not promote that into a proven effect. If the target instead asks whether budgeting always prevents debt, the weaker claims would not establish that guarantee.

**Independent tosses are a model convention; fairness is a separate fact — DS 71.**

For an ordinary sequence of 100 physical tosses, use independent trials. Statement (1) establishes equal probabilities of heads and tails, so the probability of at least one tails is 1-(1/2)^100. Statement (2), an expectation of almost 50 heads, does not specify an exact probability. The conventional exam classification is A.

If independence is expressly under audit, equal marginal probabilities alone do not determine the probability of the sequence: choosing all heads or all tails with equal probability has different joint behavior. Reserve that distinction for a relevant ambiguity or audit; do not make it the default objection to an ordinary toss problem. Neither convention nor a vague approximate expectation makes an unspecified coin fair. The loaded-die examples below still require their own distributional information.

**A particular event does not establish a general tendency — DS 74.**

The question asks what to expect generally around road closures. One statement predicts congestion near a stadium on one event night; the other says that event will have shuttle buses. Each, and their combination, concerns that event and does not determine the requested general tendency: E. Do not silently narrow the question to the stadium. If a changed question specifically asks what is likely there that night, a stated strong likelihood can answer it without proving that congestion is certain.

**Check membership of the exact solution being asked about — DS 100.**

Funding impedes several identified solutions, but the question concerns the most effective solution. It could be an unidentified, affordable option, so (1) does not establish its limiting factor. Statement (2) explicitly says that the most effective solution requires resources beyond the budget, identifying cost as a constraint: B. The error is assuming membership, not failing to recognize that funding can be a constraint.

**Harm to one group does not exclude benefit to another — DS 34.**

The question asks whether a significant number of teenagers would receive an overall developmental or health benefit from a time restriction. Statement (1) gives an association between heavier use and anxiety or depression; it does not determine the restriction's causal effect. Statement (2) describes developmental benefits from certain kinds of use in about 28% of cases. Those benefits do not determine the net effect of restriction, or rule out a sizeable different group benefiting from it. Keep the stated percentage base; cases of certain kinds of use are not automatically all teenagers.

The source key selects B, reasoning that a restriction could deprive some teenagers of benefits. That establishes a possible loss for some cases, not a definitive No to the question asked. Both a world with a substantial benefiting group and a world without one remain compatible with the statements, including the reported association. E is supported by the written facts. When comparing answers, report the source's B and the logical issue separately; do not learn its unsupported inference as a rule.

**G — A definite No is sufficient.**

A deck contains 40 cards of four colors. Could someone draw 31 nonblue cards and then a blue card? Interpret consecutive draws as being without replacement.

- (1) lists the four colors: red, blue, green, and yellow. There could be 5 blue cards and 35 others, making the requested sequence possible, or 10 blue cards, making it impossible. Insufficient.
- (2) says that each color has the same number of cards: 10. If blue is one of the colors, only 30 cards are nonblue. If blue is absent, the final blue draw is impossible. Both cases answer No. Sufficient without borrowing the color list from (1).
- **B**. The exact probability of a particular sequence is unnecessary.

**Q1-16 — A percentage increase and its monetary amount determine original revenue.**

Background: revenue increased by 34%. (1) The increase was £573,000. (2) Profit was £1.3 million. Find revenue before the increase.

- (1) alone is sufficient: original revenue = 573000/0.34.
- (2) alone is insufficient: profit does not determine revenue without the relevant cost relationship.
- **A**. Stop at the uniquely determined expression unless the numerical amount is requested.

**Q1-21 — Each statement alone being sufficient means D.**

Background: oil prices fell by 25%. (1) The new price is £35.94. (2) The reduction is £11.98. Find the price before the fall.

- (1) alone: 35.94/0.75 = 47.92, sufficient.
- (2) alone: 11.98/0.25 = 47.92, sufficient.
- **D**. Adding 11.98 to the 35.94 taken from (1) does not prove that (2) alone is sufficient.
- S1 describes division by 25% while its expression divides by 0.75; its second check also mixes statements. Use the independent calculations above.

**Q1-19 — Complementary statements together can be sufficient.**

Background: John is older than Tom, who is older than Mike. (1) John is 7 years older than Tom. (2) John is 45 and Mike is half Tom's age. Find Mike's age.

- (1) alone leaves Mike undetermined.
- (2) alone allows Tom to be 20 and Mike 10, or Tom 30 and Mike 15, with John 45.
- Together: Tom = 45−7 = 38, Mike = 19. **C**.

**Q1-17 — A speed limit is not the actual speed.**

(1) The cities are 350 miles apart. (2) The train's speed limit is 110 mph. Find the journey time.

Neither statement alone is sufficient. Together, a trip at 70 mph and one at 100 mph both respect the limit but take 5 hours and 3.5 hours. **E**. These are two admissible counterexamples; they do not assume that every train always travels at constant speed.

**Q1-27 — Do not invent an integer restriction.**

(1) 17 < X < 19. (2) X/Y = 9. Find X. Together, (X,Y) = (18,2) and (17.1,1.9) satisfy the facts, so **E**.

If a new question explicitly makes X an integer in the background, (1) alone becomes sufficient. That is a different problem, not a restriction available in the original.

**Q1-28 — Determine a difference without determining each time.**

(1) A finished 0.34 seconds ahead of C. (2) B finished 0.43 seconds ahead of C. How much faster was B than A?

Each statement alone leaves the other runner undetermined. Together, tA = tC−0.34 and tB = tC−0.43, so tA−tB = **0.09 seconds**. **C**. S1 reports 0.1; the exact subtraction is 0.09.

**Q2-21 — A statement can answer the question directly.**

Find the percentage net change in headcount. (1) There were 5,460 employees initially and 187 left. (2) Headcount increased by 7% by year end.

- (1) alone does not give the number of hires.
- (2) alone directly states a +7% net change. **B under the source's reported-percentage interpretation**.
- If auditing exact numerical consistency, 5460×1.07 = 5842.2 is not an integer headcount. Acknowledge a rounded percentage or inconsistent data rather than treating 5842.2 as an actual count. This calculation is unnecessary for evaluating (2) alone.

**Q2-22 — Revenue can be known while profit remains unknown.**

Find profit from selling the maximum corn yield on 17 acres. (1) Maximum yield is 130 bushels per acre per year. (2) Price is £2.12 per bushel. Together they determine revenue, 17×130×2.12, but costs may differ. Neither statement alone nor both together determine profit: **E**.

**Q2-23 — Preserve the “per visitor” unit.**

Background: the website received 32,827 visits. (1) A visitor has a 1/5 probability of making a purchase. (2) The average purchase is £5.82. Find revenue per visitor.

Under the intended model in which each visitor makes either no purchase or one transaction, both are needed: expected revenue = (1/5)×5.82 = **£1.164 per visitor**. **C**. Total visits are unnecessary for this target. S2 multiplies by total visits and calculates total revenue. If a different question allows multiple transactions per buyer, check whether “average purchase” actually represents total spending per buyer.

**Q2-27 — A remainder probability does not require the total email count.**

(1) Email categories are 2/3 legitimate messages from contacts, 12.5% advertisements, and 15% legitimate messages from other senders; the remainder are phishing. (2) Average email counts on weekdays and weekends. Find the phishing probability.

(1) alone is sufficient: 1−2/3−0.125−0.15 = 7/120, approximately 5.8333%. (2) alone is insufficient. **A**. Subtraction uses the source's partition into categories; do not apply it to overlapping categories in a different problem.

**For loaded dice, separate the stated constraints from the key's assumptions.**

| Question | Key | What the wording establishes |
|---|---|---|
| Q1-23 | C | Six sides and a “doubled” chance of rolling 5 do not fully specify P(6). S1 assumes weights (1,1,1,1,2,1), producing an expected 24/7 sixes. That is an additional model, not the only consequence of the wording. |
| Q2-29 | A | A doubled chance of rolling 6 and P(2)=0 do not by themselves fix P(5). S2 keeps P(5)=1/6 by assuming something about the other faces. Earlier observed rolls do not identify the exact probability. |

Insufficiency persists even if “doubled” is interpreted as P(favored face)=1/3, twice its probability on a fair die:

- Q1-23: distributions in face order 1–6 can be (1/6,1/6,1/12,1/12,1/3,1/6) or (1/6,1/6,1/12,1/6,1/3,1/12). Both give P(5)=1/3, but P(6) differs. **E under these stated constraints**; C requires the key's additional weight model.
- Q2-29: distributions can be (1/6,0,1/6,1/6,1/6,1/3) or (1/6,0,1/6,1/4,1/12,1/3). Both give P(6)=1/3 and P(2)=0, but P(5) differs. A history containing five fours in seven rolls has positive probability in both models. **E under these constraints**; A requires the key's assumption.

Distinguish probability from odds when interpreting the wording mathematically. These source files use the terms loosely; do not generalize that usage into a terminology rule.

**Other source corrections and interpretation notes.**

| Question | Key | Verified note |
|---|---|---|
| Q1-18 | C | The key treats week 1 as the initial value and divides the week-4 value by 2^3. A week-0 starting point would change the number of doublings; establish the timeline before giving a number. |
| Q1-22 | B | With one winning ticket and equal chances per ticket, (2) gives P=1/750. The winner may own multiple tickets, so (1) is insufficient. Do not equate mathematical odds with probability expressed as a percentage. |
| Q1-24 | A | 342/0.18 = 1900 is the pretax gain; the after-tax amount is 1900−342 = 1558 under the problem's definition. Do not return 1900 for the after-tax target. |
| Q1-25 | E | An average annual gain of 2% of the initial investment does not mean the latest year gained exactly 2%. Total gain and the last year's gain do not determine principal without the investment duration. |
| Q1-29 | C | If asking for a funding share with strictly distinct ranks, HR is between 5% and 15% in 5% steps, hence 10%. An absolute monetary amount would still require the total budget. |
| Q1-30 | D | The statements separately imply 1.461049 and approximately 1.466486 USD/GBP. These are inconsistent as exact rates. Explain the intended D and the inconsistency when relevant; do not claim both correctly round to 1.46. |
| Q2-16 | A | (1) gives the week-4 value as 2×12763/0.987. The unit prices in (2) do not give the amount of silver. The £24.21 quote may be £24.205 rounded. |
| Q2-18 | C | The author treats investment income as capital appreciation plus dividends. The three-year holding period is in (1), so it is unavailable when evaluating (2) alone. If the target means total sale proceeds, initial purchase value is also missing. |
| Q2-20 | C | S2's sentence about four employees' incomes is a copying error. Cargo value is 4×275×0.75×30303.03. |
| Q2-26 | D | A 20% gross profit margin means profit/selling price. Selling price = 12.75/0.20. The verbal division description in S2 is reversed, although the displayed expression is correct. |
| Q2-28 | E | Missing gold price per ounce is the intended issue, but the platinum spend of 5671 and silver spend of 1215.21 also violate their stated 7:3 ratio: 5671/7 differs from 1215.21/3. The original problem is inconsistent, not a valid standard E problem. |

**Newly authored variant isolating the missing gold price.** These are new consistent figures, not the original Q2-28.

Background: spending on gold, silver, and platinum is in the ratio 4:3:7. (1) Platinum spending is £700 and silver spending is £300. (2) Platinum costs £70 per ounce and silver £10 per ounce. Find ounces of gold purchased.

(1) fixes gold spending at £400 but lacks its unit price. (2) lacks the purchase scale and gold price. Together they still allow gold priced at £100 per ounce, giving 4 ounces, or £200 per ounce, giving 2 ounces. All other facts are unchanged. **E**. The variant repairs consistency to teach a specific point; it does not remove the need to flag the original question's defect.

