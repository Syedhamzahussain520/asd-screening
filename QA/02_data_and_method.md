# 2. Data and method

**Q1. Which data were used?**
Six public datasets.
- Four main ones, collected with the ASDTests mobile app: toddlers, children, adolescents and adults.
- Two extra ones, used only for the cross-source test: toddlers from Saudi Arabia, and adults from a Kaggle competition. The Kaggle adult data is synthetic, which means it was made by a computer.

**Q2. What is in one record?**
Ten answers scored 0 or 1, the age, sex, ethnicity, jaundice at birth, family history of autism, the total score and the label.

**Q3. How is the label made?**
The ten answers are added up. If the total is above the cut-off, the label is "ASD traits". The cut-off is 3 for toddlers (Q-CHAT-10) and 6 for the others (AQ-10).
Example: an adult with a score of 7 is positive. An adult with a score of 6 is negative.
This rule matches the label in 100% of records in the four main datasets.

**Q4. What cleaning was done?**
Only two things were removed: exact duplicates, and records with a missing or impossible age.

| Dataset | Before | Duplicates | Age problem | After |
|---|---|---|---|---|
| Toddler | 1,054 | 81 | 0 | 973 |
| Child | 292 | 8 | 4 | 280 |
| Adolescent | 104 | 3 | 0 | 101 |
| Adult | 704 | 10 | 3 | 691 |
| Toddler, Saudi | 506 | 63 | 0 | 443 |
| Adult, Kaggle | 800 | 0 | 194 | 606 |

**Q5. Why remove duplicates?**
A copied record can land in both the training part and the test part. The model has then already seen the test record, and the result looks better than it is.

**Q6. Which six models were compared, and why these?**
- Logistic Regression: the simplest model. It adds up weighted inputs.
- Random Forest, XGBoost, LightGBM: tree models, the most common in earlier studies.
- EBM (Explainable Boosting Machine): a model that can be read directly. It adds one value for each input.
- TabPFN: a ready-trained model for small tables that needs no tuning.

**Q7. How were the models tested?**
With cross-validation. The data is cut into 5 parts. The model learns from 4 parts and is tested on the part it has not seen. This is repeated 3 times, so each model is tested 15 times on the same folds.

**Q8. What is data leakage, and how was it controlled?**
Leakage means the model gets information in training that it should not have.
Example: a student who sees the exam answers before the exam gets full marks, but has not learned anything.
Controls used here: the total score is never an input, duplicates are removed, and tuning, scaling and SMOTENC are done inside the training part only.

**Q9. What is SMOTENC, and when is it used?**
SMOTENC makes new, made-up records for the smaller class, until both classes have the same size. It keeps every answer as 0 or 1.
Example: 400 "no" records and 150 "yes" records become 400 and 400.
It is used in every training fold, for every age group. There is no threshold. It is never used on the test data.

**Q10. What extra tests were added?**
- A scoring-rule baseline: add the answers and apply the cut-off, with no learning.
- Two sanity checks: shuffled labels, and a plain model on the raw files.
- A cross-source test: train on one source, test on the other.
- Two harder settings: only 4, 6 or 8 questions, or 5% to 20% of the answers flipped.
- A fairness check by sex and ethnicity.

**Q11. How were the explanation methods compared?**
One EBM was explained in three ways: its own values, SHAP and LIME. All three used the same test records, the same scale and the same reference point, over 10 splits. The rankings of the ten questions were compared, next to the level that pure chance would give.
