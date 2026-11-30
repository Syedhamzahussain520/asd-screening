# 3. Methods

**Q1. What is data leakage?**
Data leakage means the model gets information during training that it should not have. Then the test result looks better than it really is.
Example: a student who sees the exam answers before the exam gets full marks, but has not learned anything.

**Q2. How is leakage controlled in this project?**
- The total score is removed.
- Duplicate records are removed.
- SMOTENC, scaling and tuning all happen inside the training part of each fold only.
- A baseline and two sanity checks are reported.

**Q3. Is removing the total score enough?**
No. The model still gets the ten answers, and it can add them up by itself. That is why the project also uses harder tests.

**Q4. Which cross-validation is used here?**
Stratified 5-fold cross-validation, repeated 3 times. That gives 15 test folds for every model, and every model uses the same folds.

**Q5. What is SMOTE?**
Synthetic Minority Over-sampling Technique. It makes new, made-up rows for the smaller class, until both classes have the same number of rows.
Example: the training data has 400 "no" rows and 150 "yes" rows. SMOTE makes 250 new "yes" rows. Each new row is built from a real "yes" row and its nearest "yes" neighbours.

**Q6. What is SMOTENC and why is it used instead of SMOTE?**
SMOTE for Nominal and Continuous. Normal SMOTE would make answers such as 0.4, which is not possible for a yes or no question. SMOTENC keeps those answers as 0 or 1. Only age is treated as a real number.

**Q7. When is SMOTENC used? Is there a threshold?**
There is no threshold. It is used in every training fold, for every age group and every model. It always makes the two classes the same size (50% and 50%).
It is never used on the test fold.

**Q8. Was SMOTENC needed?**
No. The classes are only a little unbalanced (27% to 71% positive). When all models were trained again without SMOTENC, the results were almost the same.

**Q9. Why is SMOTENC put inside the pipeline?**
A pipeline is a chain of steps that run in order. When SMOTENC is one of the steps, it only sees the training part of a fold. No made-up record can reach the test data.

**Q10. What are the six models?**
1. Logistic Regression (LR): a simple model that adds up weighted inputs.
2. Random Forest (RF): many decision trees that vote.
3. XGBoost: trees built one after another, each fixing the mistakes of the ones before.
4. LightGBM: a faster kind of the same idea.
5. EBM: Explainable Boosting Machine. It learns one curve for each input and adds them up. A person can read it.
6. TabPFN: Tabular Prior-data Fitted Network. A model that was trained in advance on millions of made-up tables. It needs no training and no tuning on new data.

**Q11. Why were these six models chosen?**
- Logistic Regression: the simplest baseline, and it can copy a "sum above a cut-off" rule exactly.
- Random Forest: the most common model in earlier autism papers.
- XGBoost and LightGBM: usually the strongest models on tables of data.
- EBM: accurate and readable.
- TabPFN: a recent model made for small datasets.

**Q12. What is the scoring-rule baseline?**
No machine learning at all. Just add the ten answers and compare with the cut-off. It is right for 100% of records, because it is how the label was made.

**Q13. What are the two sanity checks?**
1. Shuffled labels: the labels are mixed up at random and the model is trained again. If the code is correct, the score must fall to about 0.5, which is the same as guessing.
2. Raw files: a plain Logistic Regression is trained on the raw downloaded files with no cleaning. Only the ten answers are used, not the total score. The test part is set aside before anything else.

**Q14. What is the cross-source test?**
The model is trained on all of one dataset and tested on all of another dataset from a different source. It is done in both directions, for toddlers and for adults.

**Q15. What are the two harder settings?**
1. Reduced questionnaire: the model only gets the 4, 6 or 8 most useful questions and must still predict the full result.
2. Noisy answers: 5%, 10% or 20% of the test answers are flipped at random (0 becomes 1, or 1 becomes 0). This is like a person who misreads a question.
