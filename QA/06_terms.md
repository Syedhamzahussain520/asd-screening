# 6. Short forms and terms, with examples

**ASD.** Autism Spectrum Disorder. Many people simply say autism.

**AQ-10.** Autism Spectrum Quotient, short form with 10 questions. For children, adolescents and adults. Cut-off 6.

**Q-CHAT-10.** Quantitative Checklist for Autism in Toddlers, 10 questions. A parent answers it. Cut-off 3.

**Screening.** A quick first check. It shows who should see a specialist. It is not a diagnosis.

**Cut-off.** The score above which the result is positive. Example: an adult with a score of 7 is above the cut-off of 6.

**Label.** The answer the model tries to predict. Here: ASD traits, yes or no.

**Data leakage.** The model gets information it should not have. Example: a student who sees the exam answers before the exam.

**Cross-validation.** The data is cut into parts. The model learns from some parts and is tested on the part left out. Example: 5 parts, train on 4, test on 1.

**Fold.** One of those parts.

**SMOTE.** Synthetic Minority Over-sampling Technique. It makes new records for the smaller class. Example: 40 "yes" records become 100.

**SMOTENC.** SMOTE for Nominal and Continuous data. SMOTE for yes or no answers. It keeps every answer as 0 or 1.

**EBM.** Explainable Boosting Machine. A model that adds one value for each input, so it can be read directly.

**TabPFN.** Tabular Prior-data Fitted Network. A ready-trained model for small tables.

**Additive model.** A model whose prediction is a sum of one value per input.

**ROC-AUC.** How well the model puts positive people above negative people. 1.0 is perfect, 0.5 is guessing. Example: 0.99 means the positive person gets the higher number in 99 of 100 pairs.

**Recall.** The share of real positive cases that the model finds. Example: 9 found out of 10 is 0.9.

**False positive.** The model says yes, but the truth is no. A false alarm.

**False negative.** The model says no, but the truth is yes. A missed case.

**Brier score.** How far the percentages are from the truth. 0 is best. Example: the model says 0.9 and the truth is 1. The error is (0.9 - 1) squared = 0.01.

**Calibration.** Whether the percentages can be trusted. Example: of the people given 80%, about 80% are really positive.

**ECE.** Expected Calibration Error. The average gap between the percentage and the truth. Example: the model says 80% for ten people and six are positive. The gap is 0.20.

**PR-AUC.** Area under the precision-recall curve. Useful when one class is small. Example: guessing gives 0.27 for adults. Our models give 0.96 to 1.00.

**SHAP.** SHapley Additive exPlanations. It gives each input a share of one prediction.

**LIME.** Local Interpretable Model-agnostic Explanations. It changes one record a little, many times, and fits a simple model to what happens.

**Reference point.** The starting point that an effect is measured from. Example: a score of 8 is +3 from an average of 5, and +2 from an average of 6.

**Spearman correlation.** How similar two rankings are. 1 means the same order, 0 means no link.

**Top-five overlap.** How many of the five most important questions two methods share. Chance gives 2.5.

**p-value.** The chance of seeing such a difference if the two models were really equal. Below 0.05 is usually called significant.

**Holm method.** Makes p-values stricter when many tests are run.

**Synthetic data.** Data made by a computer, not collected from people.
