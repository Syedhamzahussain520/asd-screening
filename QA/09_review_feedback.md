# 9. Supervisor feedback and how each point was handled

The supervisor gave ten points on the paper in the first round, and seven more in the second round. This file lists each one, what it means in easy words, and what was done.

**Q1. Point 1: "The web tool contradicts your own finding." What does this mean and what was done?**
Meaning: the paper says the scoring rule is 100% correct, but the tool showed a model number called "likelihood of ASD traits". That looked like a medical probability, which it is not.
Done: the tool now shows the questionnaire score first. The model number is renamed "Model output" and has a note that it is not the chance of autism. The paper calls the tool a transparent demonstration. A note on ethics and regulation was added to the supporting material.

**Q2. Point 2: "Reported versus defined metrics." What does this mean and what was done?**
Meaning: the paper gave formulas for accuracy, precision, F1 and the Brier score, but the results only showed ROC-AUC and recall.
Done: the unused formulas were removed. The Brier score and calibration (ECE) are now reported in a table, and PR-AUC is reported in the text. The full numbers are in the supporting material.

**Q3. Point 3: "Explanation agreement." What does this mean and what was done?**
Meaning: for an additive EBM, SHAP should give the same values as the model itself. So agreement between them is not independent evidence, and the low correlations needed explaining.
Done: notebook 07 was rewritten and run again. All three methods now use the same test records and the same scale, over 10 splits, with the chance level reported. The paper now says that SHAP repeats the EBM values and only LIME is a separate view.

**Q4. Point 4: "Cross-source claim for adults." What does this mean and what was done?**
Meaning: the paper said the Kaggle adult data was synthetic in one place and "appears to be" synthetic in another. Also the abstract said four datasets when six were used.
Done: the paper now says "six public datasets". The Kaggle adult data is called synthetic and "not an independent source" everywhere. The toddler result is called "expected". RQ2 is described as answered only in part.

**Q5. Point 8: "Sanity check 2 is unclear." What does this mean and what was done?**
Meaning: if the raw file included the total-score column, a perfect result would be trivial.
Done: the text now says that only the ten answer columns are used and the total score is left out. It also says what question the check answers.

**Q6. Point 9: "Friedman and Nemenyi assume independent blocks." What does this mean and what was done?**
Meaning: these tests are made for separate datasets. Here they were run on overlapping folds of one dataset, so their p-values are too small.
Done: they are now described as a description only. Conclusions use the corrected t-test with the Holm correction, and effect sizes are reported. A table with the number of records in each dataset after cleaning was added.

**Q7. Did the main results change because of the feedback?**
The model comparison did not change. No model was trained again. What changed is the explanation analysis (RQ3) and how carefully the cross-source result (RQ2) is described.

## Second round of feedback

**Q8. "The abstract contradicts Table VI." What does this mean and what was done?**
Meaning: the abstract said SHAP gives the same values as the EBM, but the table showed a correlation of only 0.65 and 0.67 for two groups.
Done: EBM and SHAP now use the same reference point. The correlation is 1.00 in every group. The abstract, the table and the text now say the same thing.

**Q9. "Table III cannot support that EBM made no errors." What does this mean and what was done?**
Meaning: the table showed only ROC-AUC and recall. False alarms cannot be seen in those two numbers.
Done: a new table gives the false positives and false negatives of every model.

**Q10. "SMOTENC and calibration." What does this mean and what was done?**
Meaning: SMOTENC changes the share of positive cases in training. This could explain part of the calibration differences. The paper also did not say when SMOTENC is used.
Done: the paper now says SMOTENC is used in every training fold with no threshold. All models were trained again without it. The results are almost the same, and both are in one table.

**Q11. "Cleaning of the second sources." What does this mean and what was done?**
Meaning: the Saudi and Kaggle datasets lost many records, but the paper only explained the cleaning of the main datasets.
Done: the table of records now shows the number removed for each reason in all six datasets.

**Q12. "Table I and the text disagree." What does this mean and what was done?**
Meaning: the text said one study used a single split, but the table said "80/20 split with 5-fold CV".
Done: every cell of the table was checked against the papers. That study reports all its scores from a single 80/20 split and uses 5-fold cross-validation only for tuning. Both places now say this.

**Q13. "Existing Work compares methods, not results." What does this mean and what was done?**
Meaning: the table showed how earlier studies worked, but not what scores they got.
Done: the table has a new column with the best result each study reports, and the results of this study are in the last row. A paper on disagreement between explanation methods (Krishna and others) was added.

**Q14. What was added to the supporting material?**
The project lifecycle and tools, a Gantt chart and a risk table, ethics and regulation, sustainability, and a critical appraisal of the work.
