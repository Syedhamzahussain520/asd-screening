# 5. Harder questions an examiner may ask

**Q1. If a simple sum is 100% correct, why use machine learning at all?**
On the full questionnaire there is no reason to. That is the finding. A model is only useful when the rule cannot be applied directly, for example when some answers are missing. Even then it estimates the questionnaire result, not a diagnosis.

**Q2. Then what is your contribution?**
Showing, with evidence, why almost every model looks perfect on these datasets. Earlier studies report the high scores but do not explain them. The baseline, the sanity checks and the harder settings give that explanation.

**Q3. Earlier papers also removed the score column. What is different here?**
Removing the score is not enough. The ten answers that remain still fix the label, because the model can add them up itself. This project shows this and adds tests in which the rule cannot be recovered.

**Q4. What is the corrected resampled t-test, and why did you use it?**
A normal t-test thinks every result is separate. In cross-validation the 15 folds share most of their training records, so a normal test is too sure of itself.
The corrected test makes the spread bigger. Example with our numbers: the normal test uses 1/15 = 0.07. The corrected test uses 1/15 + 0.2/0.8 = 0.32.
The p-values were also adjusted with the Holm method, because nine comparisons were made in each age group.

**Q5. Why did the SHAP and EBM rankings differ in the earlier version?**
They are the same model and the same numbers. Only the reference point was different, which is the starting point that an effect is measured from.
Example: 8 of 10 people answer 1 to a question, and an answer of 1 adds 0.6. From a starting point of 0.3 the average size of the effect is 0.3. From a starting point of 0.5 it is 0.18.
When both use the same reference point, the correlation is exactly 1.00.

**Q6. What does SMOTENC do to calibration?**
SMOTENC makes the training data 50% positive, but the real share is different, for example 27% for adults. A model trained like this can give percentages that are too high for the smaller class. The order of people does not change, so ROC-AUC stays the same.
Here the effect was measured: without SMOTENC the calibration error changed by at most 0.023. So it made almost no difference.

**Q7. Your second adult dataset is synthetic. Is RQ2 answered?**
Only in part, and the report says so. The test shows what happens when the label rule changes. A test on independent data is still needed.

**Q8. What would you do differently next time?**
Check how the label was made in the first week, and report a simple baseline before choosing the models. Use a method only after checking what it assumes. And look for data with clinical diagnoses from the start.
