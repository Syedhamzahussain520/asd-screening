# 11. Hard questions an examiner may ask

**Q1. If a simple sum is 100% correct, why use machine learning at all?**
On the full questionnaire there is no reason, and the project says so. That is the main finding. Machine learning was used here to test the claims in earlier papers, not to replace the questionnaire.

**Q2. Is this not just data leakage in your own work?**
No. The total score was removed, and all learning steps happen inside the training folds. The perfect score comes from the label itself, which is a fixed function of the ten answers. The shuffled-label check proves there is no leak in the code.

**Q3. Earlier papers removed the score column too. What is different here?**
Removing the score is not enough, because the ten answers still fix the label. This project shows that directly with the scoring-rule baseline, and then tests the models where the rule cannot be recovered exactly.

**Q4. Can your model diagnose autism?**
No. The labels are questionnaire results, not diagnoses from a clinician. The model can only predict the questionnaire result.

**Q5. Why did you choose EBM if it is not more accurate than Logistic Regression?**
They are equal on accuracy. EBM is readable and gave the best-calibrated probabilities in three of the four age groups. For adolescents Logistic Regression is used.

**Q6. Your cross-source test uses a synthetic dataset. Is RQ2 answered?**
Only in part, and the paper says so. The toddler test shares the same rule and the adult test is not independent. A test on independent data is listed as future work.

**Q7. How do you know your results are not just luck?**
Repeated cross-validation gives 15 test folds for each model, results are reported with their spread, and the explanation analysis is repeated over 10 splits. Seeds are fixed so the runs can be repeated.

**Q8. What is the single most important sentence of your project?**
High accuracy on these datasets shows that a model has learned a screening rule, not that it can diagnose autism.
