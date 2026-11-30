# 6. Explaining the model

**Q1. What is SHAP?**
SHapley Additive exPlanations. It shares out one prediction between the inputs. Each input gets a plus or minus value, and together they add up to the prediction.
Example: the model says 0.80, the average is 0.50, and question 1 gets +0.10 of that difference.

**Q2. What is LIME?**
Local Interpretable Model-agnostic Explanations. It takes one person's row, changes it a little many times, and watches how the prediction moves. Then it fits a very simple model to those changes.

**Q3. Is SHAP independent of the EBM?**
No. For an additive model, SHAP gives back the model's own values when both start from the same reference point.
I made both start from the same point: the average person in the background data.
Then the largest difference is smaller than 0.000001, and the two rankings are the same (correlation 1.00, overlap 5 of 5).
So this is only a check that the code is right. It is not new evidence.

**Q4. What is a reference point?**
It is the starting point that an effect is measured from.
Example: your score is 8. Measured from an average of 5, your effect is +3. Measured from an average of 6, it is +2. The score is the same. Only the starting point changed.

**Q5. Why did EBM and SHAP rank the questions differently in the earlier version?**
Because they used different reference points. The EBM measured from its training data after SMOTENC. SHAP measured from the original records.
The correlation was then only 0.65 for toddlers and 0.67 for adults. These are the two groups that SMOTENC changes most.
Example: 8 of 10 people answer 1 to a question, and an answer of 1 adds 0.6. From a starting point of 0.3 the average size of the effect is 0.3. From a starting point of 0.5 it is 0.18. It is the same model, but the importance changed.
All ten questions have almost the same importance, so a small shift like this is enough to change the order.

**Q6. Does LIME agree with the model?**
Partly. For adolescents it agrees well (correlation 0.88, overlap 4.2 of 5). For toddlers it agrees partly (0.62).
For children and adults the correlation is only 0.28 and 0.23, and the top-five overlap is 2.8 and 2.6. That is close to the chance level of 2.5.

**Q7. Which question is the most important?**
None can be named. For toddlers, children and adults each question gets between 0.08 and 0.11 of the total importance. That is close to 0.10, which is what an equal-weight rule gives. The rankings also change from split to split.

**Q8. Do these rankings tell us which question matters most for autism?**
No. They only describe the model and this sample. They should not be read as a clinical finding.
