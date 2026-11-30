# 5. Results

**Q1. What happened on the full questionnaire?**
Logistic Regression, EBM and TabPFN reached a ROC-AUC of 1.000 for toddlers, children and adults. EBM made no false positive and no false negative in these three groups (2,919, 840 and 2,073 test cases). Logistic Regression made 4 wrong predictions, TabPFN 11 and Random Forest 221.

**Q2. Why did three models get a perfect score?**
Because the label is the questionnaire score compared with a cut-off. The scoring-rule baseline, with no machine learning, is also 100% correct. The models have learned the rule.

**Q3. Does a perfect score mean the model can detect autism?**
No. No clinical diagnosis is used anywhere in the data. The model has only learned the scoring rule of the questionnaire.

**Q4. What did the sanity checks show?**
- With shuffled labels, ROC-AUC fell to between 0.47 and 0.52. That is chance level, so nothing leaks.
- On the raw files, with only the ten answers, a plain Logistic Regression still reached 1.000 with no errors.
So the perfect scores come from the data and not from the code.

**Q5. Are the differences between models real?**
After the Holm correction, EBM and TabPFN are significantly better than Random Forest for toddlers only (adjusted p = 0.021, a difference of 0.005 in ROC-AUC). No other difference is significant. Neither model is better than Logistic Regression.

**Q6. What did the cross-source test show for toddlers?**
The models transfer almost perfectly in both directions (ROC-AUC 0.986 to 1.000). This is expected, because both toddler datasets use the same Q-CHAT-10 rule. It is not strong proof that the models work on new data.

**Q7. What did the cross-source test show for adults?**
Trained on the UCI data and tested on the Kaggle data, ROC-AUC fell to between 0.871 and 0.903. The Kaggle labels follow the rule in only 80.5% of records. In the other direction Logistic Regression was best (0.998), then EBM (0.984).

**Q8. What happened with fewer questions?**
- 4 questions: ROC-AUC 0.84 to 0.96
- 6 questions: 0.91 to 0.98
- 8 questions: 0.92 to 0.99
Recall falls faster. With 8 questions it is 0.86 to 0.97, so up to one positive case in seven is missed.

**Q9. What happened with noisy answers?**
Flipping 5% of the answers costs about 0.02 in ROC-AUC. Flipping 20% costs about 0.10 to 0.17. All models lose accuracy at about the same rate.

**Q10. What did the fairness check show?**
For toddlers, children and adults the chosen model makes no errors in any subgroup, so no bias can be measured. For adolescents the false-positive rate is higher for girls (0.24) than boys (0.10), and higher for White European participants (0.33) than the rest (0.11).

**Q11. Which model is used in the web tool for each age group?**
EBM for toddlers, children and adults. Logistic Regression for adolescents. TabPFN is not used in the tool, because it is too large for a free hosting service.

**Q12. The main table shows only ROC-AUC and recall. How do you know EBM made no errors?**
Recall only counts missed positive cases. It cannot show false alarms. So the paper also has a table of false positives and false negatives.
Example: a model can have recall 1.000 and still mark healthy people as positive. That would show up as false positives.
For toddlers, children and adults the EBM has 0 false positives and 0 false negatives.

**Q13. Does SMOTENC change the results?**
Almost not at all. All six models were trained again without SMOTENC, on the same 15 test folds.
ROC-AUC changed by at most 0.006. The calibration error (ECE) changed by at most 0.013 for toddlers, children and adults, and at most 0.023 for adolescents.
EBM stayed the best-calibrated model and Random Forest the worst. So the calibration differences come from the models, not from SMOTENC.
