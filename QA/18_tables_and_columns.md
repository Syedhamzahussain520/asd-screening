# 18. Every table and figure in the paper: what each column means

This file goes through the paper table by table and figure by figure.
For each column name there is a short meaning and an example with a real number from the paper.

---

## Words used in many tables

**Q1. What is ROC-AUC (written as AUC in the tables)?**

ROC = Receiver Operating Characteristic. AUC = Area Under the Curve.
It tells how well the model puts positive people above negative people.

- 1.000 means perfect ranking.
- 0.500 means guessing, like tossing a coin.

Example: pick one positive person and one negative person at random.
A ROC-AUC of 0.99 means the model gives the higher number to the positive person 99 times out of 100.

**Q2. What is Recall (written as Rec. in the tables)?**

Recall is the share of real positive cases that the model finds.

Example: 100 toddlers are positive. The model finds 98 of them.
Recall = 98 / 100 = 0.98. The 2 missed toddlers get no follow-up, so recall matters most in screening.

**Q3. What is FPR?**

FPR = False-Positive Rate. It is the share of negative people who are wrongly marked positive.

Example: 20 people are negative. The model marks 5 of them as positive.
FPR = 5 / 20 = 0.25. These 5 people are sent for an assessment they did not need.

**Q4. What is the Brier score?**

It measures how far the predicted probabilities are from the truth. 0 is best. Lower is better.

Example: the model says 0.90 for a person who is really positive (1).
The error is (0.90 - 1) squared = 0.01. The Brier score is the average of this error over all people.

**Q5. What is ECE?**

ECE = Expected Calibration Error. It is the average gap between what the model says and what really happens.

Example: the model says "80%" for 10 people. If 8 of them are really positive, the gap is 0.
If only 6 are positive, the gap is 0.20. ECE is the average gap over ten such groups. 0 is best.

---

## Table I. Summary of related studies

**Q6. What does each column mean?**

| Column | Meaning | Example |
|---|---|---|
| Study | The paper, shown by its reference number | [16] is Bala et al. |
| Data | Which age groups the study used | "All four age groups" means toddler, child, adolescent and adult |
| Validation | How the study tested its model | "10-fold CV" means the data is cut into 10 parts and each part is used once for testing |
| Leakage control | What the study did to stop the answer from leaking into the inputs | "Score removed" means the total score column was dropped before training |
| Best reported result | The best score that the study itself reports | "Acc. 100% (MLP)" means 100% accuracy with a multilayer perceptron model |

The last row is this study, so its results can be compared with the earlier ones. "Not reported" means the paper does not say.

---

## Table II. Records in each dataset

**Q7. What does each column mean?**

| Column | Meaning | Example |
|---|---|---|
| Dataset | The name of the dataset. (A) is a main dataset, (B) is a second source | Toddler, Saudi (B) |
| Raw | Number of records in the file as downloaded | 506 |
| Dupl. | Records removed because they were exact copies of another record | 63 |
| Age | Records removed because the age was missing or outside the range of the questionnaire | 0 |
| Clean | Records left after cleaning | 443 |
| Pos. (%) | Share of people who screened positive | 69.1 means about 69 of every 100 |

Example: Raw minus Dupl. minus Age gives Clean. For the Saudi data: 506 - 63 - 0 = 443.

---

## Table III. ROC-AUC and recall on the full questionnaire

**Q8. How do I read this table?**

Each row is a model. Each age group has two columns: AUC and Rec.

| Short name | Full name |
|---|---|
| LR | Logistic Regression |
| RF | Random Forest |
| XGBoost | Extreme Gradient Boosting |
| LightGBM | Light Gradient Boosting Machine |
| EBM | Explainable Boosting Machine |
| TabPFN | Tabular Prior-data Fitted Network |

Example: the RF row shows 0.996 and 0.941 for adults.
This means Random Forest ranks adults very well (AUC 0.996) but finds only about 94 of every 100 positive adults (recall 0.941).

---

## Table IV. False positives and false negatives

**Q9. What do FP and FN mean?**

FP = false positive. The model says "ASD traits" but the questionnaire result is "no". A false alarm.
FN = false negative. The model says "no" but the questionnaire result is "ASD traits". A missed case.

The counts are added up over the 15 test folds. Each record is tested 3 times.

Example: RF for adults shows FP 25 and FN 33. Out of 2,073 tests, Random Forest gave 25 false alarms and missed 33 positive cases.
EBM shows 0 and 0 for toddlers, children and adults. This is what "EBM made no errors" means.

**Q10. Why is this table needed when recall is already shown?**

Recall only counts the missed positive cases. It cannot show false alarms.
Example: a model that says "positive" for everyone has recall 1.000, but it gives a false alarm for every negative person.

---

## Table V. Brier score, with ECE in brackets, with and without SMOTENC

**Q11. How do I read "0.008 (0.038)"?**

The first number is the Brier score. The number in brackets is the ECE. For both, lower is better.

Example: EBM for toddlers shows 0.000 (0.000). Its probabilities are exact.
RF for children shows 0.075 (0.144). Its probabilities are on average about 14 points away from the truth.

**Q12. Why are there two blocks, "With SMOTENC" and "Without SMOTENC"?**

SMOTENC makes the two classes the same size in training. This could change the percentages a model gives.
So all models were trained twice, once with SMOTENC and once without. The two blocks are almost the same.

Example: LR for toddlers shows 0.008 (0.038) with SMOTENC and 0.009 (0.043) without. The difference is tiny.

---

## Table VI. Cross-source ROC-AUC

**Q13. What does "Train to test" mean?**

The model learns on the first dataset and is tested on the second one.

| Row | Meaning |
|---|---|
| Thabtah to Saudi | Train on the Thabtah toddler data, test on the Saudi toddler data |
| Saudi to Thabtah | The other way round |
| UCI to Kaggle | Train on the UCI adult data, test on the Kaggle adult data |
| Kaggle to UCI | The other way round |

Example: EBM shows 0.879 for UCI to Kaggle.
On its own data EBM had 1.000, so it loses about 0.12 when the labels are made in a different way.

---

## Table VII. Agreement between explanation methods

**Q14. What do the two columns mean?**

| Column | Meaning | Example |
|---|---|---|
| EBM vs SHAP (check) | How well the EBM's own ranking and the SHAP ranking agree. Both use the same reference point, so they must be the same | 1.00 (5.0) in every row |
| LIME vs EBM and SHAP | How well the LIME ranking agrees with the other two. This is the real comparison | 0.28 (2.8) for children |

**Q15. How do I read "0.28 (2.8)"?**

The first number is the Spearman correlation. The number in brackets is the top-five overlap.

**Q16. What is the Spearman correlation?**

It tells how similar two rankings are. 1 means the same order. 0 means no link.

Example: method A ranks the questions Q5, Q8, Q3. Method B also ranks them Q5, Q8, Q3. The correlation is 1.
If method B ranks them in a very different order, the number is close to 0.

**Q17. What is the top-five overlap?**

Each method names its five most important questions. The overlap is how many questions are in both lists.

Example: method A says Q1, Q2, Q3, Q4, Q5. Method B says Q1, Q2, Q3, Q8, Q9. The overlap is 3 of 5.

**Q18. What is the chance level of 2.5?**

Two lists made by pure luck share 2.5 of their top five on average.
So an overlap of 2.8 is almost the same as luck. An overlap of 4.8 is real agreement.

---

## Table VIII. Fairness check for adolescents

**Q19. What does each column mean?**

| Column | Meaning | Example |
|---|---|---|
| Subgroup | The group of people | Female |
| n | Number of people in the group | 52 girls |
| Pos. | Number of positive cases in the group | 34 girls are positive |
| Neg. | Number of negative cases in the group | 18 girls are negative |
| Recall | Share of the positive cases that the model finds | 0.961 means about 96 of every 100 |
| FPR | Share of the negative cases wrongly marked positive | 0.241 means about 1 in 4 |

**Q20. Why are there two parts, "By sex" and "By ethnicity"?**

They split the same 101 adolescents in two ways.
52 + 49 = 101 and 39 + 62 = 101. The two parts must not be added together.

---

## The figures

**Q21. Which figures are in the paper?**

| Figure | What it shows | How to read it |
|---|---|---|
| Fig. 1 | The steps of the method | From top to bottom: data, cleaning, models, tests, explanations, web tool |
| Fig. 2 | The questionnaire score for each class | Blue is "no ASD traits", red is "ASD traits". The two never overlap at the dashed cut-off line |
| Fig. 3 | Calibration curves | A model on the dashed line gives exact percentages |
| Fig. 4 | ROC-AUC with 4, 6, 8 or 10 questions | Fewer questions give a lower score |
| Fig. 5 | ROC-AUC with noisy answers | More flipped answers give a lower score |
| Fig. 6 | Importance of each input by method | Almost every question has about 0.10 |
| Fig. 7 | The result page of the web tool | The score is shown first, the model output second |
