# 20. The measures, calculated step by step with a real-world example

This file shows how each measure is calculated by hand.
The numbers here are made up to keep the sums easy. They are not results from the project.

---

## The example

A clinic screens **100 toddlers** with the model.

- 40 toddlers really are positive.
- 60 toddlers really are negative.

The model marks 44 toddlers as positive. We compare this with the truth:

| | Model says positive | Model says negative | Total |
|---|---|---|---|
| Really positive | 36 | 4 | 40 |
| Really negative | 8 | 52 | 60 |

These four numbers have names:

| Name | Short form | Meaning | Here |
|---|---|---|---|
| True positive | TP | Positive, and the model found it | 36 |
| False negative | FN | Positive, but the model missed it | 4 |
| False positive | FP | Negative, but the model gave a false alarm | 8 |
| True negative | TN | Negative, and the model said negative | 52 |

This table is called a **confusion matrix**.

---

## Accuracy

The share of all toddlers that the model got right.

Accuracy = (TP + TN) / all = (36 + 52) / 100 = **0.88**

In words: the model is right for 88 of 100 toddlers.

## Recall

The share of the positive toddlers that the model found.

Recall = TP / (TP + FN) = 36 / 40 = **0.90**

In words: the model found 36 of the 40 positive toddlers. It missed 4.
These 4 toddlers get no follow-up. This is why recall matters most in screening.

## Precision

The share of the model's "positive" answers that are correct.

Precision = TP / (TP + FP) = 36 / 44 = **0.82**

In words: of the 44 toddlers sent to a specialist, 36 really needed it. 8 did not.

## F1-score

One number that mixes precision and recall.

F1 = 2 x precision x recall / (precision + recall) = 2 x 0.82 x 0.90 / (0.82 + 0.90) = **0.86**

It is high only when both precision and recall are high.

## False-positive rate (FPR)

The share of the negative toddlers that were wrongly marked positive.

FPR = FP / (FP + TN) = 8 / 60 = **0.13**

In words: about 13 of every 100 healthy toddlers get a false alarm.
In the fairness check, this number is compared between groups, for example girls and boys.

---

## ROC-AUC

ROC = Receiver Operating Characteristic. AUC = Area Under the Curve.

The model does not only say yes or no. It gives each person a number from 0 to 1.
ROC-AUC asks: does a positive person get a higher number than a negative person?

Small example with 5 people:

| Person | Truth | Model output |
|---|---|---|
| A | positive | 0.9 |
| B | positive | 0.6 |
| C | negative | 0.7 |
| D | negative | 0.4 |
| E | negative | 0.2 |

Make every pair of one positive and one negative person. There are 2 x 3 = 6 pairs.

- A against C, D, E: A is higher in all 3 pairs.
- B against C, D, E: B is higher than D and E, but lower than C. That is 2 of 3.

ROC-AUC = pairs won / all pairs = 5 / 6 = **0.83**

1.0 means every positive person is above every negative person. 0.5 means guessing.

## PR-AUC

PR = Precision-Recall. It looks only at how well the positive people are found.

Use the same 5 people, sorted from the highest model output to the lowest: A, C, B, D, E.

- At A (positive): 1 of the first 1 is positive. Precision = 1/1 = 1.00
- At B (positive): 2 of the first 3 are positive. Precision = 2/3 = 0.67

PR-AUC = average of these = (1.00 + 0.67) / 2 = **0.83**

A model that guesses gets the share of positive people, here 2/5 = 0.40.
So 0.83 is far better than guessing. This is why PR-AUC is useful when one class is small.

---

## Brier score

It checks the percentages the model gives. For each person: (model output - truth) squared. Then take the average.

| Person | Model output | Truth | Error squared |
|---|---|---|---|
| 1 | 0.9 | 1 | (0.9 - 1)² = 0.01 |
| 2 | 0.8 | 1 | (0.8 - 1)² = 0.04 |
| 3 | 0.3 | 0 | (0.3 - 0)² = 0.09 |
| 4 | 0.6 | 0 | (0.6 - 0)² = 0.36 |

Brier score = (0.01 + 0.04 + 0.09 + 0.36) / 4 = **0.125**

0 is perfect. Lower is better. Person 4 hurts the most, because the model said 60% for a negative person.

## ECE (Expected Calibration Error)

It checks if "80%" from the model really means 80%.

Put people in groups by what the model said. Here are two groups of 10 people:

| Group | Model says | Really positive | Gap |
|---|---|---|---|
| 1 | about 0.8 | 6 of 10 = 0.6 | 0.8 - 0.6 = 0.2 |
| 2 | about 0.2 | 2 of 10 = 0.2 | 0.2 - 0.2 = 0.0 |

ECE = average gap, weighted by group size = (10/20 x 0.2) + (10/20 x 0.0) = **0.10**

0 is perfect. In the project ten groups are used, not two.

---

## Spearman correlation

It tells how similar two rankings are. Example: two methods rank five questions.

| Question | Rank by method 1 | Rank by method 2 | Difference | Difference squared |
|---|---|---|---|---|
| Q1 | 1 | 2 | 1 | 1 |
| Q2 | 2 | 1 | 1 | 1 |
| Q3 | 3 | 3 | 0 | 0 |
| Q4 | 4 | 5 | 1 | 1 |
| Q5 | 5 | 4 | 1 | 1 |

Sum of the squared differences = 4. Number of questions n = 5.

Spearman = 1 - (6 x 4) / (5 x (5² - 1)) = 1 - 24 / 120 = **0.80**

1 means the same order. 0 means no link.

## Top-five overlap

Each method names its five most important questions out of ten.

- Method 1: Q1, Q2, Q3, Q4, Q5
- Method 2: Q1, Q2, Q3, Q8, Q9

Three questions are in both lists. Overlap = **3 of 5**.

Two lists made by pure luck share 2.5 on average. So a result near 2.5 means the methods do not really agree.

---

## Which file in the project calculates these?

| Measure | Where |
|---|---|
| Accuracy, precision, recall, F1, ROC-AUC, Brier score | Notebook 05, function `scores` |
| PR-AUC, ECE, false-positive rate | Notebook 06 |
| Spearman correlation, top-five overlap | Notebook 07 |
