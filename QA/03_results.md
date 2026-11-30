# 3. Results

**Q1. What happened on the full questionnaire?**
Logistic Regression, EBM and TabPFN reached a ROC-AUC of 1.000 for toddlers, children and adults. The EBM made no false positive and no false negative in these three groups. The tree models were a little behind. Adolescents were the hardest group, because that dataset has only 101 records.

**Q2. Why are the models perfect?**
Because the label is the questionnaire score compared with a cut-off. A rule with no learning, which only adds the answers, is also 100% correct. The models have learned this rule.

**Q3. Does a perfect score mean the model can detect autism?**
No. No clinical diagnosis is used anywhere in the data. The model has only learned how the questionnaire is scored.

**Q4. How do you know the perfect scores are not a mistake in the code?**
Two sanity checks.
- With shuffled labels the score falls to about 0.5, which is guessing. So nothing leaks.
- A plain model on the raw files, using only the ten answers, is still perfect. So the result comes from the data and not from the pipeline.

**Q5. Why are the tree models worse?**
A tree splits on one answer at a time. It cannot add ten answers exactly, so it only comes close to the rule.

**Q6. Are the differences between the models real?**
Almost none are. After a careful test, only one difference is significant: EBM and TabPFN are better than Random Forest for toddlers, by 0.005 in ROC-AUC. No model is better than Logistic Regression.

**Q7. What did the cross-source test show?**
- Toddlers: almost perfect in both directions. This is expected, because both datasets use the same scoring rule.
- Adults: ROC-AUC falls to about 0.87 to 0.90 on the Kaggle data. Its labels follow the rule in only 80.5% of records, and the data is synthetic.
So the test shows what happens when the label rule changes. It does not show how the models work on new people.

**Q8. What happened in the harder settings?**
- With only 4 questions, ROC-AUC falls to between 0.84 and 0.96.
- With 20% of the answers flipped, ROC-AUC falls by about 0.10 to 0.17.
All six models lose accuracy at the same rate. EBM and TabPFN show no advantage.

**Q9. What did the explanation methods show?**
- No question stands out. Each gets about one tenth of the importance.
- EBM and SHAP give the same numbers and the same ranking when they use the same reference point. So this is only a check of the code.
- LIME is the only second opinion. For children and adults it shares only 2.6 to 2.8 of the top five questions, and chance gives 2.5.
So no question can be called the most important.

**Q10. Does SMOTENC change the results?**
Almost not at all. All models were trained again without it. ROC-AUC changed by at most 0.006 and the calibration error by at most 0.023. So SMOTENC was not needed here.

**Q11. What did the fairness check show?**
For toddlers, children and adults the chosen model makes no mistake, so no bias can be measured. For adolescents, the false-alarm rate is higher for girls (0.24 against 0.10 for boys). This rests on only 10 to 31 cases in each group, so it is only a hint.
