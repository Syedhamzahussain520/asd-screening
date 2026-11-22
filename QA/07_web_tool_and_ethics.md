# 7. Web tool and ethics

**Q1. What is the web tool?**
A small web app made with Streamlit. A user picks an age group, answers the ten questions and gets a result with an explanation.

**Q2. What does the result page show?**
1. The questionnaire score and the cut-off. This is the main result.
2. The model output, shown second, with a note that it is not the chance that the person has autism.
3. A bar chart of the answers that pushed the model output up or down.
4. A statement that the result is not a diagnosis.

**Q3. Why is the score shown first and not the model?**
Because the results show that on the full questionnaire a model adds nothing to the score. The label is the score. The supervisor pointed out that showing "likelihood of ASD traits: 100%" was misleading.

**Q4. Then what does the model add?**
On the full questionnaire, nothing. It is in the tool to demonstrate how an interpretable model can explain a result. A model could only be useful when the rule cannot be applied directly, for example when some answers are missing.

**Q5. Does the tool store my answers?**
No. Answers are only used to make the result on the screen. Nothing is saved or logged, and no name is asked.

**Q6. Is this tool a medical device?**
No. It is a research demonstration, it is not meant for clinical use and it has not been assessed as a medical device. Before any real use it would need a clinical evaluation and the correct approval.
