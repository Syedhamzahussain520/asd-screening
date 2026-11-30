# 21. Three topics to be ready for in the viva

The supervisor named these three topics. Each answer is in short sentences with an example.

---

**Q1. What is the corrected resampled t-test?**

It is a t-test made for cross-validation results.

A normal t-test thinks every result is separate from the others. In cross-validation this is not true. The 15 test folds share most of their training records.
Example: two folds of the same repeat share three quarters of their training data.

So the 15 results look more alike than 15 separate experiments would. A normal t-test is then too sure of itself. It finds differences that are not real.

**Q2. How does the corrected test fix this?**

It makes the spread bigger. The normal test multiplies the spread by 1 divided by the number of folds. The corrected test adds one more term: the size of the test part divided by the size of the training part.

Example with our numbers:
- Normal test: 1 / 15 = about 0.07
- Corrected test: 1 / 15 + 0.2 / 0.8 = 0.07 + 0.25 = about 0.32

The corrected number is almost five times bigger. So the test is much more careful.

**Q3. What else was done with this test, and what did it show?**

- EBM and TabPFN were each compared with every other model. That is nine comparisons in each age group.
- With many comparisons, some look significant by luck. So the p-values were adjusted with the Holm method.
- The effect size (Cohen's d) is reported too.

Result: only one difference is significant. EBM and TabPFN are better than Random Forest for toddlers. That difference is only 0.005 in ROC-AUC.

**Q4. Why are the Friedman and Nemenyi tests still in the work?**

They were in the proposal, so they are kept, but only as a description. They are made for separate datasets. Here the 15 folds come from one dataset and overlap, so their p-values are too small.

---

**Q5. Why did the SHAP and EBM rankings differ?**

They are the same model and the same numbers. Only the reference point was different.

The reference point is the starting point that an effect is measured from.
- The EBM measured from the average of its training data. That data was balanced with SMOTENC.
- SHAP measured from the average of the background records. Those are original records.

**Q6. Can you show with an example how the reference point changes the importance?**

Take one question. 8 of 10 people answer 1. An answer of 1 adds 0.6 to the score.

- Starting point 0.3: the effect has a size of 0.3 for every person. The average size is 0.3.
- Starting point 0.5: the size is 0.1 for the eight people and 0.5 for the other two. The average size is 0.18.

It is the same model. But the importance of this question went from 0.3 to 0.18. So the ranking can change.

**Q7. Why was the difference only large for toddlers and adults?**

SMOTENC changes those two groups the most. Toddlers are 71% positive and adults 27% positive. Children and adolescents are closer to half and half, so their starting point hardly moves.

Also, the ten importances are almost equal, about one tenth each. So a very small shift is enough to change the order.

**Q8. What happens when both use the same reference point?**

The values are the same. The largest difference is smaller than 0.000001. The two rankings are the same, so the correlation is 1.00 in every age group.

This shows that nothing is wrong in the pipeline. It also means that EBM against SHAP is only a check. LIME is the only second opinion.

---

**Q9. What does SMOTENC do to calibration?**

SMOTENC makes the two classes the same size in training. So the model learns from data that is 50% positive. The real share is different, for example 27% for adults.

A model trained like this can give percentages that are too high for the smaller class.
Example: the model says 60% for a group of people. In the real data only 40% of them are positive. The model is 20 points too high.

**Q10. Does SMOTENC change ROC-AUC too?**

Hardly. ROC-AUC only looks at the order of people, from the lowest number to the highest. Shifting all the percentages up or down does not change the order.
Calibration looks at the percentages themselves, so it can change.

**Q11. When is SMOTENC used in this project?**

In every training fold, for every age group and every model. There is no threshold. It is never used on the test fold.

**Q12. How did you check its effect, and what did you find?**

All six models were trained again without SMOTENC, on the same 15 test folds and with the same tuning.

- The calibration error (ECE) changed by at most 0.013 for toddlers, children and adults.
- It changed by at most 0.023 for adolescents, the smallest dataset.
- ROC-AUC changed by at most 0.006.
- EBM stayed the best-calibrated model and Random Forest the worst.

So the calibration differences come from the models and not from SMOTENC.

**Q13. Was SMOTENC needed then?**

No. The classes are only a little unbalanced, and the label is a simple rule that the models learn from either version of the data. The main results keep SMOTENC because it was the planned method. Without it the conclusions are the same.

**Q14. A paper on this topic was cited. What does it show?**

Van den Goorbergh and others (2022) tested class balancing methods, including SMOTE, with logistic regression. The balanced models gave percentages that were much too high for the smaller class, and their ROC-AUC was not better. This is the same idea as in this project: balancing can change the percentages without improving the ranking. Their study used one kind of model, so in this project the effect was measured directly for all six models.
