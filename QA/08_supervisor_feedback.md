# 8. Supervisor feedback and how each point was handled

The supervisor gave ten points on the paper. This file lists each one, what it means in easy words, and what was done.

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
