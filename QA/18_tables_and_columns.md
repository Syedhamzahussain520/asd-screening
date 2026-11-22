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
| External test | Whether the model was tested on data from a different source | "No" means it was only tested on the same data it came from |

---

## Table III. ROC-AUC and recall on the full questionnaire

**Q7. How do I read this table?**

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

## Table IV. Brier score, with ECE in brackets

**Q8. How do I read "0.008 (0.038)"?**

The first number is the Brier score. The number in brackets is the ECE. For both, lower is better.

Example: EBM for toddlers shows 0.000 (0.000). Its probabilities are exact.
RF for children shows 0.075 (0.144). Its probabilities are on average about 14 points away from the truth.

---

## Table V. Cross-source ROC-AUC

**Q9. What does "Train to test" mean?**

The model learns on the first dataset and is tested on the second one.

| Row | Meaning |
|---|---|
| Thabtah to Saudi | Train on the Thabtah toddler data, test on the Saudi toddler data |
| Saudi to Thabtah | The other way round |
| UCI to Kaggle | Train on the UCI adult data, test on the Kaggle adult data |
| Kaggle to UCI | The other way round |

Example: EBM shows 0.879 for UCI to Kaggle.
On its own data EBM had 1.000, so it loses about 0.12 when the labels are made in a different way.

**Q10. How do I read "0.22 (2.8)"?**

The first number is the Spearman correlation. The number in brackets is the top-five overlap.

**Q11. What is the Spearman correlation?**

It tells how similar two rankings are. 1 means the same order. 0 means no link.

Example: method A ranks the questions Q5, Q8, Q3. Method B also ranks them Q5, Q8, Q3. The correlation is 1.
If method B ranks them in a very different order, the number is close to 0.

**Q12. What is the top-five overlap?**

Each method names its five most important questions. The overlap is how many questions are in both lists.

Example: method A says Q1, Q2, Q3, Q4, Q5. Method B says Q1, Q2, Q3, Q8, Q9. The overlap is 3 of 5.

**Q13. What is the chance level of 2.5?**

Two lists made by pure luck share 2.5 of their top five on average.
So an overlap of 2.8 is almost the same as luck. An overlap of 4.8 is real agreement.

---

## Table VII. Fairness check for adolescents

**Q14. What does each column mean?**

| Column | Meaning | Example |
|---|---|---|
| Subgroup | The group of people | Female |
| n | Number of people in the group | 52 girls |
| Pos. | Number of positive cases in the group | 34 girls are positive |
| Neg. | Number of negative cases in the group | 18 girls are negative |
| Recall | Share of the positive cases that the model finds | 0.961 means about 96 of every 100 |
| FPR | Share of the negative cases wrongly marked positive | 0.241 means about 1 in 4 |

**Q15. Why are there two parts, "By sex" and "By ethnicity"?**

They split the same 101 adolescents in two ways.
52 + 49 = 101 and 39 + 62 = 101. The two parts must not be added together.
