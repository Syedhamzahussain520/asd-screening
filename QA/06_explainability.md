# 6. Explaining the model

**Q1. What is SHAP?**
SHapley Additive exPlanations. It shares out one prediction between the inputs. Each input gets a plus or minus value, and together they add up to the prediction.
Example: the model says 0.80, the average is 0.50, and question 1 gets +0.10 of that difference.

**Q2. What is LIME?**
Local Interpretable Model-agnostic Explanations. It takes one person's row, changes it a little many times, and watches how the prediction moves. Then it fits a very simple model to those changes.

**Q3. Is SHAP independent of the EBM?**
No. For an additive model, SHAP gives back the model's own values once both start from the same reference point. I checked this: the largest difference was smaller than 0.000001. So when EBM and SHAP agree, it is only a consistency check. It is not new evidence.

**Q4. Then why do EBM and SHAP rank the questions differently for toddlers and adults?**
The only difference between them is the reference point. Toddlers and adults are the two unbalanced groups, so SMOTENC changes the training data most there. This is a likely reason, but it was not tested on its own. Because all ten questions have almost the same importance, a small shift is enough to change the order.

**Q5. Does LIME agree with the other two?**
Partly. For adolescents it agrees well (correlation about 0.9, overlap 4.2 of 5). For toddlers it agrees partly. For children and adults the top-five overlap is only 2.6 to 2.9, which is close to the chance level of 2.5.

**Q6. Which question is the most important?**
None can be named. For toddlers, children and adults each question gets between 0.08 and 0.11 of the total importance. That is close to 0.10, which is what an equal-weight rule gives. The rankings also change from split to split.

**Q7. Do these rankings tell us which question matters most for autism?**
No. They only describe the model and this sample. They should not be read as a clinical finding.
