# 19. The notebooks, one by one

## Notebook 01: Downloading the datasets

**Q1. What does this notebook do?**
It downloads the six datasets and puts each one in its own folder under `data/raw/`.

## Notebook 02: Understanding the data

**Q2. What does this notebook do?**
It looks at what one row means, what each column holds, and how the class label was made. Nothing is changed here.

**Q3. What did the check find?**
The rule matches the label in 100% of rows in the four main datasets and in the Saudi data. In the Kaggle adult data it matches in 80.5%.

## Notebook 03: Preprocessing (cleaning the data)

**Q4. What does this notebook do?**
It cleans the six datasets and saves them in `data/processed/`.

**Q5. Section 2 "Duplicates": what was done?**
Rows that are exact copies of another row were removed: 81 for toddlers, 8 for children, 3 for adolescents and 10 for adults.

## Notebook 04: Exploratory data analysis (EDA)

**Q6. What does this notebook do?**
It makes seven kinds of charts and tables for the four main datasets after cleaning. The figures are saved in `results/figures/`.

## Notebook 05: Model training

**Q7. What does this notebook do?**
It trains and tests the six models for each age group, runs the cross-source test, chooses the model for the web tool and saves it.

**Q8. Can you walk through one fold with an example?**
Take adults (691 records). About 553 are for training and 138 for testing. SMOTENC balances the 553. The grid search picks the best setting using 3 folds inside the 553. The model then predicts the 138, and the measures are computed.

**Q9. Section 5 "Final model for the web app": how is the model chosen?**
By the highest average ROC-AUC, then recall, then a preference order that puts the most readable models first (EBM, then Logistic Regression). TabPFN is not offered to the app.

## Notebook 06: Results

**Q10. What does this notebook do?**
It turns the saved fold scores from notebook 05 into tables, figures and statistical tests. It does not train the six models again.

**Q11. What was the result of the tests?**
Only one difference is significant after correction: EBM and TabPFN against Random Forest for toddlers (adjusted p = 0.021).

## Notebook 07: Explainability

**Q12. What does this notebook do?**
It answers RQ3. It explains the same EBM in three ways (its own values, SHAP and LIME) and measures how well the three agree.

**Q13. Section 2 "Is SHAP independent of the EBM?": what is checked?**
The EBM scores are moved to the same starting point as SHAP, and the two are compared. The largest difference is practically zero, and the two rankings are the same. So SHAP gives back the EBM's own numbers.

## Notebook 08: Harder settings

**Q14. What does this notebook do?**
It tests the six models in two harder situations: with fewer questions and with noisy answers.

**Q15. Is noise added to the training data?**
No. The models are trained on clean data. Noise is added to the test answers only. This is like a model in real use that meets careless answers.

## Notebook 09: Calibration without SMOTENC

**Q16. What does this notebook do?**
It trains the six models again on the same 15 test folds, with the same settings to try, but without SMOTENC. Then it compares the two runs.

**Q17. What did it find?**
Almost no difference. ROC-AUC changed by at most 0.006 and the calibration error by at most 0.023. So SMOTENC is not the reason for the calibration differences between the models.
